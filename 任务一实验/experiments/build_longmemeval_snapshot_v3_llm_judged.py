#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_longmemeval_snapshot_v3_llm_judged.py
─────────────────────────────────────────────
Path 3a — 用 LLM (Claude Sonnet 4.6) 直接判断每个粒子的"个性化记忆价值"作为 m。

Why this might work where v2 axiom-cosine failed:
  v2 用 cosine(generic_axiom, particle) 作为 m, 但 LongMemEval 答案模式
  ("I bought X / I attended N / I spent $M") 与 axiom 抽象相似度脱钩。
  LLM 能理解 "user-stated specific facts vs assistant generic content"
  的语义区别 → m 可能首次与"答案承载粒子"对齐。

Compliance:
  • 只生成新 snapshot，不动 v1/v2 任何文件
  • 使用 lemonapi (用户提供凭证: $API_KEY env or ~/memory/credentials/lemonapi.txt)
  • 不在代码或日志中泄漏凭证
  • 严格 JSON 解析，模型输出非数字时 fall back 到中位数
  • 落盘 metadata 含模型名、prompt hash、聚合统计
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Optional

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

DEFAULT_MODEL = "claude-sonnet-4-6"
DEFAULT_BASE_URL = "https://new.lemonapi.site/v1"
DEFAULT_MAX_CHARS = 600   # truncate raw_text 控制成本


PROMPT_TEMPLATE_LONGMEMEVAL = """You are evaluating short snippets of past conversation stored as long-term memory.

Each snippet is one chunk of dialogue between a user and an assistant. The user will later ask questions like:
- "What did I buy?"
- "How many sessions did I attend?"
- "How much did I spend?"
- "Where did I go?"
- "Which event did I participate in?"

Rate this snippet's value as personalized episodic memory for answering such future user-specific questions, on a scale 0.0 to 1.0:

- 1.0: snippet contains specific user-stated facts (events the user did, things the user bought, exact quantities, dates, named entities tied to user actions)
- 0.5: snippet has some user-specific content but is partially generic
- 0.0: snippet is purely generic — instructions, advice, lists, recipes, or assistant responses with no user-specific facts

SNIPPET:
\"\"\"{snippet}\"\"\"

Respond with ONLY a single number between 0.0 and 1.0. No words, no explanation."""


PROMPT_TEMPLATE_LOCOMO = """You are evaluating short snippets of multi-speaker chat history stored as long-term memory.

Each snippet captures one chunk of casual conversation between named speakers (e.g., "Maria D19:23:", "John D7:14:"). Future questions will ask about who-said-what, who-did-what, what-event-happened-when, and how speakers' situations evolved over time.

Rate this snippet's value as conversational episodic memory for answering such future questions, on a scale 0.0 to 1.0:

- 1.0: snippet contains specific named speakers stating concrete events, plans, possessions, places, dates, quantities, or named entities tied to themselves or others
- 0.5: snippet has some speaker-specific content but is partially backchannel or generic
- 0.0: snippet is pure backchannel ("Yeah totally", "Wow that's nice", short reactions, or generic advice with no speaker-specific facts)

SNIPPET:
\"\"\"{snippet}\"\"\"

Respond with ONLY a single number between 0.0 and 1.0. No words, no explanation."""


PROMPT_TEMPLATE_LAMP_QA = """You are evaluating short snippets stored as long-term memory for a question-answering system.

Future queries will be domain questions (about religion, finance, history, programming, science, lifestyle, etc.) and will retrieve from this memory store. Useful memory snippets should contain factual claims, technical details, examples, named references, or substantive arguments that could support an answer.

Rate this snippet's value as retrievable factual / informative content, on a scale 0.0 to 1.0:

- 1.0: snippet contains substantive factual claims, technical specifics, named references, code, equations, doctrinal statements, historical events, or worked examples
- 0.5: snippet has some informative content but is partially generic or filler
- 0.0: snippet is pure pleasantry, signature line, polite filler, or repetitive padding with no retrievable content

SNIPPET:
\"\"\"{snippet}\"\"\"

Respond with ONLY a single number between 0.0 and 1.0. No words, no explanation."""


_PROMPT_REGISTRY = {
    "longmemeval": PROMPT_TEMPLATE_LONGMEMEVAL,
    "locomo":      PROMPT_TEMPLATE_LOCOMO,
    "lamp_qa":     PROMPT_TEMPLATE_LAMP_QA,
}


def get_prompt_template(name: str) -> str:
    if name not in _PROMPT_REGISTRY:
        raise ValueError(f"Unknown prompt template: {name}; choose from {list(_PROMPT_REGISTRY)}")
    return _PROMPT_REGISTRY[name]


# Backwards-compat alias (existing callers use PROMPT_TEMPLATE)
PROMPT_TEMPLATE = PROMPT_TEMPLATE_LONGMEMEVAL


def parse_score(raw: str) -> Optional[float]:
    """Parse model output to a float in [0,1]. Returns None on failure."""
    raw = raw.strip()
    # strict numeric
    m = re.search(r"-?\d*\.?\d+", raw)
    if not m:
        return None
    try:
        x = float(m.group(0))
    except ValueError:
        return None
    return max(0.0, min(1.0, x))


def call_llm(client, model: str, prompt: str, retries: int = 3) -> Optional[float]:
    for attempt in range(retries):
        try:
            resp = client.chat.completions.create(
                model=model,
                temperature=0.0,
                stream=False,
                max_tokens=10,
                messages=[
                    {"role": "user", "content": prompt},
                ],
            )
            txt = (resp.choices[0].message.content or "").strip()
            score = parse_score(txt)
            if score is not None:
                return score
        except Exception as exc:
            if attempt == retries - 1:
                print(f"  [warn] call failed (attempt {attempt+1}): {type(exc).__name__}: {exc}",
                      flush=True)
            time.sleep(1.5 * (attempt + 1))
    return None


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot-v1",
                   default="data/longmemeval_s_100k_snapshot.json")
    p.add_argument("--output",
                   default="data/longmemeval_s_100k_snapshot_v3_llm_judged.json")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--base-url", default=DEFAULT_BASE_URL)
    p.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS)
    p.add_argument("--workers", type=int, default=12,
                   help="concurrent LLM calls (sonnet-4-6 typically OK at 10-20)")
    p.add_argument("--api-key-env", default="API_KEY",
                   help="env var holding API key; also tries OPENAI_API_KEY")
    p.add_argument("--limit", type=int, default=0,
                   help="cap particles for testing (0=all)")
    p.add_argument("--prompt-template", choices=["longmemeval", "locomo", "lamp_qa"],
                   default="longmemeval",
                   help="bench-specific LLM judge prompt (longmemeval=user-stated facts; locomo=multi-speaker chat; lamp_qa=domain QA factual)")
    args = p.parse_args()

    snap_path = PROJECT_ROOT / args.snapshot_v1
    out_path = PROJECT_ROOT / args.output

    api_key = os.getenv(args.api_key_env) or os.getenv("OPENAI_API_KEY")
    if not api_key:
        # try .env in repo
        env_path = PROJECT_ROOT / ".env"
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                line = line.strip()
                if line.startswith("API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
                if line.startswith("OPENAI_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    # also try ~/memory/credentials/lemonapi.txt (parse LEMONAPI_KEY=value)
    if not api_key:
        home_cred = Path.home() / "memory" / "credentials" / "lemonapi.txt"
        if home_cred.exists():
            for line in home_cred.read_text().splitlines():
                line = line.strip()
                if line.startswith("#") or not line:
                    continue
                if line.startswith("LEMONAPI_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
                if line.startswith("API_KEY=") or line.startswith("OPENAI_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
                if line.startswith("sk-"):
                    api_key = line
                    break
    if not api_key:
        raise SystemExit(
            "No API key found. Set API_KEY env or put it in .env / ~/memory/credentials/lemonapi.txt"
        )

    print(f"[v3-llm] reading snapshot: {snap_path.name}")
    snap = json.loads(snap_path.read_text(encoding="utf-8"))
    particles = snap["particles"]
    if args.limit > 0:
        particles = particles[: args.limit]
    n = len(particles)
    print(f"[v3-llm] particles: {n}    model: {args.model}    workers: {args.workers}")

    from openai import OpenAI                                # noqa
    client = OpenAI(api_key=api_key, base_url=args.base_url, timeout=60.0)

    template = get_prompt_template(args.prompt_template)
    prompts = [template.format(
        snippet=str(p.get("raw_text", ""))[:args.max_chars]
    ) for p in particles]
    prompt_hash = hashlib.sha1(template.encode("utf-8")).hexdigest()[:12]
    print(f"[v3-llm] prompt_template={args.prompt_template}  hash={prompt_hash}  max_chars={args.max_chars}")

    scores: list[Optional[float]] = [None] * n
    t0 = time.time()
    completed = 0

    def task(i: int):
        return i, call_llm(client, args.model, prompts[i])

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = [ex.submit(task, i) for i in range(n)]
        for fut in concurrent.futures.as_completed(futures):
            idx, score = fut.result()
            scores[idx] = score
            completed += 1
            if completed % 50 == 0 or completed == n:
                el = time.time() - t0
                rate = completed / max(1.0, el)
                eta = (n - completed) / max(0.001, rate)
                done_scores = [s for s in scores if s is not None]
                mean_so_far = (sum(done_scores) / len(done_scores)) if done_scores else 0.0
                print(f"  [{completed:>5}/{n}] elapsed={el:.0f}s  rate={rate:.1f}/s  "
                      f"ETA={eta:.0f}s   mean(m)={mean_so_far:.3f}",
                      flush=True)

    # impute missing with median of successful
    valid = [s for s in scores if s is not None]
    median = float(np.median(valid)) if valid else 0.5
    n_missing = n - len(valid)
    m_new = np.array([s if s is not None else median for s in scores], dtype=np.float64)

    print()
    print(f"[v3-llm] LLM call summary:  n_total={n}  n_ok={len(valid)}  "
          f"n_missing={n_missing}  median(impute)={median:.3f}")

    m_old = np.array([float(p["physics"]["m"]) for p in particles])
    print(f"[v3-llm] m_old: mean={m_old.mean():.4f} std={m_old.std():.4f}")
    print(f"[v3-llm] m_new (LLM): mean={m_new.mean():.4f} std={m_new.std():.4f} "
          f"min={m_new.min():.3f} max={m_new.max():.3f}")
    print(f"[v3-llm] m_new std / m_old std = {m_new.std()/max(1e-9, m_old.std()):.2f}x")

    # quick sanity: top 5 / bottom 5
    order = np.argsort(-m_new)
    print()
    print("[v3-llm] TOP 5 (highest LLM-judged value, expect user-specific facts):")
    for i in order[:5]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:130].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.3f}  {p['particle_id']}  {txt}...")
    print("[v3-llm] BOTTOM 5 (lowest LLM-judged value, expect generic content):")
    for i in order[-5:]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:130].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.3f}  {p['particle_id']}  {txt}...")

    # write snapshot
    new_particles = []
    for old_p, new_m in zip(particles, m_new):
        new_particles.append({
            "particle_id": old_p["particle_id"],
            "raw_text":    old_p.get("raw_text", ""),
            "physics": {
                "m": float(new_m),
                "v": float(old_p["physics"]["v"]),
                "m_v1_axiom_single": float(old_p["physics"]["m"]),
            },
            "triples": old_p.get("triples", []),
        })

    out = {
        "metadata": {
            "schema_version":   "v3.0-llm-judged",
            "source_snapshot":  args.snapshot_v1,
            "scoring_method":   "LLM-judged value, single call per particle",
            "model":            args.model,
            "base_url":         args.base_url,
            "prompt_template":  args.prompt_template,
            "prompt_hash":      prompt_hash,
            "max_chars":        args.max_chars,
            "n_particles":      n,
            "n_llm_ok":         len(valid),
            "n_imputed":        n_missing,
            "imputation_value": median,
            "rebuild_date":     "2026-04-18",
            "owner":            "#3-EA",
            "rationale":        "Path 3a — replace axiom-cosine m with LLM-judged value to bridge axiom→answer-bearing gap on episodic memory benchmarks",
            "m_old_stats":      {"mean": float(m_old.mean()), "std": float(m_old.std())},
            "m_new_stats":      {"mean": float(m_new.mean()), "std": float(m_new.std()),
                                  "min": float(m_new.min()), "max": float(m_new.max())},
        },
        "particles": new_particles,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\n[v3-llm] saved -> {out_path}")
    print(f"[v3-llm] file size: {out_path.stat().st_size/1024:.1f} KB")


if __name__ == "__main__":
    main()

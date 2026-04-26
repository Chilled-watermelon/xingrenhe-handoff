#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
longmemeval_downstream_answer_eval.py
------------------------------------
Evaluate downstream answer quality on LongMemEval with a fixed answer model while
changing only the retriever/context source:

  - PPR            (from baseline_top4 in v1_llm full JSON)
  - H2-proxy       (from baseline_top4 in v1_llm_proxy full JSON)
  - HDMM           (from hdmm_top4 in v1_llm full JSON)

This script produces:
  1) JSON with per-question predictions + EM/F1 aggregates
  2) Markdown audit for writer / reviewer handoff

The goal is to test whether HDMM's retrieval gains translate into downstream
answer gains under the same answer generator.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import string
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, Optional


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BASE_URL = "https://new.lemonapi.site/v1"
DEFAULT_MODEL = "[L]gpt-5.4-medium"
DEFAULT_MAX_CONTEXT_CHARS = 800
DEFAULT_MAX_TOKENS = 160
DEFAULT_WORKERS = 8

DEFAULT_PPR_JSON = (
    "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
)
DEFAULT_PROXY_JSON = (
    "data/ablation/v1_llm_proxy/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
)
DEFAULT_QA = "data/longmemeval_s_100k_qa.json"
DEFAULT_SNAPSHOT = "data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json"
DEFAULT_OUT_JSON = "data/ablation/longmemeval_downstream_answer_eval_v1.json"
DEFAULT_OUT_MD = "docs/rebuttal/longmemeval/downstream_answer_audit_v1.md"
DEFAULT_CACHE = "data/llm_cache_v3/longmemeval_downstream_answer_eval_gpt54med.jsonl"


ANSWER_PROMPT_TEMPLATE = """You are answering a user's question from retrieved long-term memory snippets.

Rules:
1. Use only the memory snippets below.
2. If the snippets contain the needed facts but require simple arithmetic, date comparison, or resolving a later correction, do that reasoning.
3. If the snippets do not contain enough evidence to answer, answer exactly: INSUFFICIENT
4. Output only the answer, with no explanation.
5. Be concise for factoid questions; for preference questions, answer in 1-3 sentences.

Question:
{question}

Retrieved memory snippets:
{context}

Answer:
"""


def normalize_answer(s: str) -> str:
    s = s.lower()
    s = s.replace("insufficient.", "insufficient")
    s = s.translate(str.maketrans("", "", string.punctuation))
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def exact_match(pred: str, gold: str) -> float:
    return 1.0 if normalize_answer(pred) == normalize_answer(gold) else 0.0


def token_f1(pred: str, gold: str) -> float:
    pred_toks = normalize_answer(pred).split()
    gold_toks = normalize_answer(gold).split()
    if not pred_toks and not gold_toks:
        return 1.0
    if not pred_toks or not gold_toks:
        return 0.0
    common: Dict[str, int] = {}
    for tok in pred_toks:
        common[tok] = common.get(tok, 0) + 1
    overlap = 0
    for tok in gold_toks:
        cnt = common.get(tok, 0)
        if cnt > 0:
            overlap += 1
            common[tok] = cnt - 1
    if overlap == 0:
        return 0.0
    precision = overlap / len(pred_toks)
    recall = overlap / len(gold_toks)
    return 2 * precision * recall / (precision + recall)


def build_context(top_ids: Iterable[str], pid_to_text: Dict[str, str], max_chars: int) -> str:
    lines = []
    for idx, pid in enumerate(top_ids, start=1):
        txt = pid_to_text.get(pid, "")
        txt = txt.replace("\n", " ").strip()
        if max_chars > 0:
            txt = txt[:max_chars]
        lines.append(f"[{idx}] {pid}: {txt}")
    return "\n".join(lines)


def load_api_key(api_key_env: str) -> str:
    api_key = (
        os.getenv(api_key_env)
        or os.getenv("LEMON_API_KEY")
        or os.getenv("LEMONAPI_KEY")
    )
    if not api_key:
        home_cred = Path.home() / "memory" / "credentials" / "lemonapi.txt"
        if home_cred.exists():
            for line in home_cred.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line.startswith("#") or not line:
                    continue
                if line.startswith("LEMON_API_KEY=") or line.startswith("LEMONAPI_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
                if line.startswith("sk-"):
                    api_key = line
                    break
    if not api_key:
        env_path = PROJECT_ROOT / ".env"
        if env_path.exists():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line.startswith("LEMON_API_KEY=") or line.startswith("LEMONAPI_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
                if line.startswith("API_KEY=") or line.startswith("OPENAI_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    if not api_key:
        api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit(
            "No API key found. Set API_KEY/OPENAI_API_KEY or put it in .env / ~/memory/credentials/lemonapi.txt"
        )
    return api_key


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_cache(path: Path) -> Dict[str, str]:
    cache: Dict[str, str] = {}
    if not path.exists():
        return cache
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            key = str(row["key"])
            cache[key] = str(row["prediction"])
        except Exception:
            continue
    return cache


def append_cache(path: Path, key: str, prediction: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"key": key, "prediction": prediction}, ensure_ascii=False) + "\n")


def call_llm(client, model: str, prompt: str, *, max_tokens: int, retries: int = 3) -> Optional[str]:
    for attempt in range(retries):
        try:
            resp = client.chat.completions.create(
                model=model,
                temperature=0.0,
                stream=False,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            txt = (resp.choices[0].message.content or "").strip()
            if txt:
                return txt
        except Exception as exc:
            if attempt == retries - 1:
                print(
                    f"  [warn] answer call failed (attempt {attempt+1}): {type(exc).__name__}: {exc}",
                    flush=True,
                )
            time.sleep(1.5 * (attempt + 1))
    return None


def make_cache_key(model: str, question: str, system: str, top_ids: Iterable[str], prompt_hash: str) -> str:
    payload = "||".join([model, system, prompt_hash, question, *list(top_ids)])
    return hashlib.sha1(payload.encode("utf-8")).hexdigest()


def write_markdown(out_md: Path, result: Dict[str, Any]) -> None:
    meta = result["metadata"]
    agg = result["aggregate"]
    by_type = result["by_question_type"]

    lines = [
        "# LongMemEval Downstream Answer Audit — v1",
        "",
        f"> **Model**: `{meta['answer_model']}`  ",
        f"> **Question slice**: `{meta['n_questions_evaluated']}`  ",
        "> **Purpose**: test whether HDMM's retrieval gains transfer to downstream answer quality under a fixed answer generator.",
        "",
        "## Aggregate",
        "",
        "| System | EM | F1 | INSUFFICIENT rate |",
        "|---|---:|---:|---:|",
    ]
    for system in ("ppr", "proxy", "hdmm"):
        row = agg[system]
        lines.append(
            f"| `{system}` | {row['em']:.3f} | {row['f1']:.3f} | {row['insufficient_rate']:.3f} |"
        )

    delta = agg["delta_vs_hdmm"]
    lines.extend(
        [
            "",
            "## HDMM Delta",
            "",
            f"- vs `ppr`: Δ EM = `{delta['vs_ppr_em']:+.3f}`, Δ F1 = `{delta['vs_ppr_f1']:+.3f}`",
            f"- vs `proxy`: Δ EM = `{delta['vs_proxy_em']:+.3f}`, Δ F1 = `{delta['vs_proxy_f1']:+.3f}`",
            "",
            "## Reading",
            "",
            "- `EM` is strict and will under-credit long-form preference answers.",
            "- `F1` is the main downstream metric in this audit.",
            "- `INSUFFICIENT rate` helps identify whether the retriever gives enough answer-bearing context to the same generator.",
            "",
            "## By Question Type",
            "",
            "| Question type | System | EM | F1 | n |",
            "|---|---|---:|---:|---:|",
        ]
    )

    for qtype in sorted(by_type):
        for system in ("ppr", "proxy", "hdmm"):
            row = by_type[qtype][system]
            lines.append(
                f"| `{qtype}` | `{system}` | {row['em']:.3f} | {row['f1']:.3f} | {row['n']} |"
            )

    examples = result.get("examples", {})
    for title, rows in examples.items():
        lines.extend(["", f"## {title}", ""])
        for row in rows:
            lines.extend(
                [
                    f"- **Q**: {row['question']}",
                    f"  - gold: `{row['gold_answer']}`",
                    f"  - ppr: `{row['ppr_prediction']}` (F1={row['ppr_f1']:.3f})",
                    f"  - proxy: `{row['proxy_prediction']}` (F1={row['proxy_f1']:.3f})",
                    f"  - hdmm: `{row['hdmm_prediction']}` (F1={row['hdmm_f1']:.3f})",
                ]
            )

    lines.extend(
        [
            "",
            "## One-line Conclusion",
            "",
            result["one_line_conclusion"],
            "",
        ]
    )

    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def mean(xs: Iterable[float]) -> float:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0


def pick_examples(per_question: list[dict]) -> Dict[str, list[dict]]:
    scored = sorted(
        per_question,
        key=lambda r: (r["systems"]["hdmm"]["f1"] - r["systems"]["ppr"]["f1"]),
        reverse=True,
    )
    best = scored[:3]
    worst = sorted(
        per_question,
        key=lambda r: (r["systems"]["hdmm"]["f1"] - r["systems"]["ppr"]["f1"]),
    )[:3]

    def simplify(rows: list[dict]) -> list[dict]:
        out = []
        for row in rows:
            out.append(
                {
                    "question": row["question"],
                    "gold_answer": row["gold_answer"],
                    "ppr_prediction": row["systems"]["ppr"]["prediction"],
                    "proxy_prediction": row["systems"]["proxy"]["prediction"],
                    "hdmm_prediction": row["systems"]["hdmm"]["prediction"],
                    "ppr_f1": row["systems"]["ppr"]["f1"],
                    "proxy_f1": row["systems"]["proxy"]["f1"],
                    "hdmm_f1": row["systems"]["hdmm"]["f1"],
                }
            )
        return out

    return {
        "Examples Where HDMM Helps Most vs PPR": simplify(best),
        "Examples Where HDMM Hurts vs PPR": simplify(worst),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ppr-json", default=DEFAULT_PPR_JSON)
    ap.add_argument("--proxy-json", default=DEFAULT_PROXY_JSON)
    ap.add_argument("--qa", default=DEFAULT_QA)
    ap.add_argument("--snapshot", default=DEFAULT_SNAPSHOT)
    ap.add_argument("--out-json", default=DEFAULT_OUT_JSON)
    ap.add_argument("--out-md", default=DEFAULT_OUT_MD)
    ap.add_argument("--cache", default=DEFAULT_CACHE)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--base-url", default=DEFAULT_BASE_URL)
    ap.add_argument("--api-key-env", default="API_KEY")
    ap.add_argument("--n-questions", type=int, default=100)
    ap.add_argument("--workers", type=int, default=DEFAULT_WORKERS)
    ap.add_argument("--max-context-chars", type=int, default=DEFAULT_MAX_CONTEXT_CHARS)
    ap.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    args = ap.parse_args()

    ppr_path = PROJECT_ROOT / args.ppr_json
    proxy_path = PROJECT_ROOT / args.proxy_json
    qa_path = PROJECT_ROOT / args.qa
    snapshot_path = PROJECT_ROOT / args.snapshot
    out_json = PROJECT_ROOT / args.out_json
    out_md = PROJECT_ROOT / args.out_md
    cache_path = PROJECT_ROOT / args.cache

    print(f"[answer-audit] ppr_json={ppr_path.name}")
    print(f"[answer-audit] proxy_json={proxy_path.name}")
    print(f"[answer-audit] qa={qa_path.name}  snapshot={snapshot_path.name}")

    ppr_json = load_json(ppr_path)
    proxy_json = load_json(proxy_path)
    qa_rows = load_json(qa_path)[: args.n_questions]
    snapshot = load_json(snapshot_path)
    pid_to_text = {str(p["particle_id"]): str(p.get("raw_text", "")) for p in snapshot["particles"]}

    ppr_by_q = {row["question"]: row for row in ppr_json["per_question"]}
    proxy_by_q = {row["question"]: row for row in proxy_json["per_question"]}

    prompt_hash = hashlib.sha1(ANSWER_PROMPT_TEMPLATE.encode("utf-8")).hexdigest()[:12]
    cache = load_cache(cache_path)

    api_key = load_api_key(args.api_key_env)
    from openai import OpenAI  # noqa: E402

    client = OpenAI(api_key=api_key, base_url=args.base_url, timeout=60.0)

    jobs: list[dict] = []
    per_question: list[dict] = []

    for qa in qa_rows:
        question = str(qa["question"])
        gold = str(qa.get("answer", ""))
        qtype = str(qa.get("question_type", "unknown"))
        qid = str(qa.get("id", ""))

        ppr_row = ppr_by_q[question]
        proxy_row = proxy_by_q[question]
        hdmm_row = ppr_row

        systems = {
            "ppr": list(ppr_row["baseline_top4"]),
            "proxy": list(proxy_row["baseline_top4"]),
            "hdmm": list(hdmm_row["hdmm_top4"]),
        }

        item = {
            "question_id": qid,
            "question": question,
            "gold_answer": gold,
            "question_type": qtype,
            "n_supporting": int(qa.get("n_supporting", ppr_row.get("n_supporting", 0))),
            "systems": {},
        }

        for system, top_ids in systems.items():
            context = build_context(top_ids, pid_to_text, args.max_context_chars)
            prompt = ANSWER_PROMPT_TEMPLATE.format(question=question, context=context)
            key = make_cache_key(args.model, question, system, top_ids, prompt_hash)
            prediction = cache.get(key)
            item["systems"][system] = {
                "top4": top_ids,
                "cache_key": key,
                "context": context,
                "prediction": prediction,
            }
            if prediction is None:
                jobs.append(
                    {
                        "question": question,
                        "system": system,
                        "cache_key": key,
                        "prompt": prompt,
                    }
                )
        per_question.append(item)

    print(f"[answer-audit] total questions={len(per_question)}")
    print(f"[answer-audit] uncached generations={len(jobs)}")

    def task(job: dict) -> tuple[str, str, str, Optional[str]]:
        pred = call_llm(
            client,
            args.model,
            job["prompt"],
            max_tokens=args.max_tokens,
        )
        return job["question"], job["system"], job["cache_key"], pred

    failed_jobs: list[tuple[str, str]] = []

    if jobs:
        t0 = time.time()
        done = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futures = [ex.submit(task, job) for job in jobs]
            for fut in concurrent.futures.as_completed(futures):
                question, system, key, pred = fut.result()
                done += 1
                if pred is None:
                    failed_jobs.append((question, system))
                else:
                    cache[key] = pred
                    append_cache(cache_path, key, pred)
                if done % 20 == 0 or done == len(jobs):
                    elapsed = time.time() - t0
                    rate = done / max(1.0, elapsed)
                    eta = (len(jobs) - done) / max(0.001, rate)
                    print(
                        f"  [{done:>3}/{len(jobs)}] elapsed={elapsed:.0f}s rate={rate:.2f}/s ETA={eta:.0f}s",
                        flush=True,
                    )

    if failed_jobs:
        examples = "; ".join(f"{system}: {question[:80]}" for question, system in failed_jobs[:5])
        raise SystemExit(
            f"Answer generation failed for {len(failed_jobs)} calls; aborting without writing metrics. "
            f"First failures: {examples}"
        )

    for row in per_question:
        gold = row["gold_answer"]
        for system in ("ppr", "proxy", "hdmm"):
            pred = row["systems"][system]["prediction"] or cache[row["systems"][system]["cache_key"]]
            row["systems"][system]["prediction"] = pred
            row["systems"][system]["em"] = exact_match(pred, gold)
            row["systems"][system]["f1"] = token_f1(pred, gold)
            row["systems"][system]["insufficient"] = 1.0 if normalize_answer(pred) == "insufficient" else 0.0
            del row["systems"][system]["cache_key"]
            del row["systems"][system]["context"]

    aggregate: Dict[str, Any] = {}
    for system in ("ppr", "proxy", "hdmm"):
        aggregate[system] = {
            "em": mean(row["systems"][system]["em"] for row in per_question),
            "f1": mean(row["systems"][system]["f1"] for row in per_question),
            "insufficient_rate": mean(row["systems"][system]["insufficient"] for row in per_question),
        }

    aggregate["delta_vs_hdmm"] = {
        "vs_ppr_em": aggregate["hdmm"]["em"] - aggregate["ppr"]["em"],
        "vs_ppr_f1": aggregate["hdmm"]["f1"] - aggregate["ppr"]["f1"],
        "vs_proxy_em": aggregate["hdmm"]["em"] - aggregate["proxy"]["em"],
        "vs_proxy_f1": aggregate["hdmm"]["f1"] - aggregate["proxy"]["f1"],
    }

    by_question_type: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(dict)
    qtypes = sorted({row["question_type"] for row in per_question})
    for qtype in qtypes:
        rows = [row for row in per_question if row["question_type"] == qtype]
        for system in ("ppr", "proxy", "hdmm"):
            by_question_type[qtype][system] = {
                "n": len(rows),
                "em": mean(r["systems"][system]["em"] for r in rows),
                "f1": mean(r["systems"][system]["f1"] for r in rows),
            }

    if aggregate["hdmm"]["f1"] > max(aggregate["ppr"]["f1"], aggregate["proxy"]["f1"]):
        conclusion = (
            f"Under the fixed answer model `{args.model}`, HDMM's retrieval gains do translate into downstream answer gains: "
            f"HDMM reaches EM={aggregate['hdmm']['em']:.3f}, F1={aggregate['hdmm']['f1']:.3f}, "
            f"beating PPR by ΔF1={aggregate['delta_vs_hdmm']['vs_ppr_f1']:+.3f} and "
            f"H2-proxy by ΔF1={aggregate['delta_vs_hdmm']['vs_proxy_f1']:+.3f}."
        )
    else:
        conclusion = (
            f"Under the fixed answer model `{args.model}`, HDMM's retrieval gains do not cleanly translate into downstream answer gains: "
            f"HDMM reaches EM={aggregate['hdmm']['em']:.3f}, F1={aggregate['hdmm']['f1']:.3f}. "
            f"This means the paper should not claim answer-level improvement from retrieval-only gains without qualification."
        )

    result = {
        "metadata": {
            "task": "longmemeval_downstream_answer_eval",
            "answer_model": args.model,
            "base_url": args.base_url,
            "prompt_hash": prompt_hash,
            "context_source": "retrieved top4 particle ids from frozen PPR/H2-proxy/HDMM JSONs",
            "invalid_response_policy": "failed generation aborts; explicit INSUFFICIENT is scored as insufficient, not silently zeroed",
            "ppr_json": args.ppr_json,
            "proxy_json": args.proxy_json,
            "qa": args.qa,
            "snapshot": args.snapshot,
            "cache": args.cache,
            "n_questions_evaluated": len(per_question),
            "max_context_chars": args.max_context_chars,
            "max_tokens": args.max_tokens,
        },
        "aggregate": aggregate,
        "by_question_type": by_question_type,
        "per_question": per_question,
        "examples": pick_examples(per_question),
        "one_line_conclusion": conclusion,
    }

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(out_md, result)

    print()
    print(f"[answer-audit] saved json -> {out_json}")
    print(f"[answer-audit] saved md   -> {out_md}")
    print(f"[answer-audit] HDMM EM={aggregate['hdmm']['em']:.3f} F1={aggregate['hdmm']['f1']:.3f}")
    print(f"[answer-audit] PPR  EM={aggregate['ppr']['em']:.3f} F1={aggregate['ppr']['f1']:.3f}")
    print(f"[answer-audit] H2   EM={aggregate['proxy']['em']:.3f} F1={aggregate['proxy']['f1']:.3f}")
    print(f"[answer-audit] conclusion: {conclusion}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_second_backbone_musique.py
==============================

Agent 2 (HDMM) — E7 第二基座泛化 (MuSiQue)

目标:
  证明 HDMM 的提升不依赖 GPT-4o-mini OpenIE 这一具体 backbone.

实现:
  - 用任意 OpenAI-兼容的 backbone 重做 musique 的 OpenIE
    (默认: meta-llama/Llama-3.1-8B-Instruct)
  - 重建 artifacts (passage/phrase/triple embeddings + 图)
  - 重跑 PPR / H2-proxy / HDMM 的 retrieval 评测 (R@2/4/5/10)
  - 落盘到 data/official_bench/musique/eval_<llm-tag>_n{N}.json

前置条件 (任一可):
  A. 本地 vLLM / OLLAMA / MLX 跑 OpenAI-compatible API (推荐 vLLM)
     例:  vllm serve meta-llama/Llama-3.1-8B-Instruct --port 6578
     使用:  --llm-base-url http://localhost:6578/v1 --llm-name meta-llama/Llama-3.1-8B-Instruct

  B. 外部 OpenAI-兼容 API (OpenRouter / Together / Fireworks / Anyscale / Groq / DeepInfra)
     例:  --llm-base-url https://api.together.xyz/v1 --llm-name meta-llama/Llama-3.1-8B-Instruct-Turbo
     需要在环境变量里有匹配的 API key.

  C. 同 Paratera GLM-4-Flash 作为 "non-GPT 第二 backbone" 替代证据
     例:  --llm-base-url https://llmapi.paratera.com/v1/ --llm-name GLM-4-Flash
     (Paratera 当前不提供 Llama; GLM-4-Flash 仍可证明 "not backbone-bound")

用法:
  # 1) 仅做 OpenIE
  .venv_eval/bin/python experiments/run_second_backbone_musique.py openie \\
      --llm-name meta-llama/Llama-3.1-8B-Instruct \\
      --llm-base-url http://localhost:6578/v1 \\
      --n-passages 11656

  # 2) 重建 artifacts + 跑评测
  .venv_eval/bin/python experiments/run_second_backbone_musique.py eval \\
      --llm-tag llama31_8b --n-questions 1000

  # 3) 一键 (openie + build + eval)
  .venv_eval/bin/python experiments/run_second_backbone_musique.py all \\
      --llm-name meta-llama/Llama-3.1-8B-Instruct \\
      --llm-base-url http://localhost:6578/v1 \\
      --llm-tag llama31_8b \\
      --n-questions 1000

依赖:
  - openai >= 1.0  (.venv_eval pip install openai)
  - 与现有 build_bench_artifacts.py / run_hdmm_on_hipporag2_bench.py 复用 graph 构建
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HR2_ROOT = PROJECT_ROOT / "third_party" / "HippoRAG"
BENCH_DIR = PROJECT_ROOT / "data" / "official_bench"
OPENIE_OUT_BASE = HR2_ROOT / "outputs" / "musique"
sys.path.insert(0, str(PROJECT_ROOT))

# ── OpenIE prompt (与 HippoRAG2 官方一致) ────────────────────────────────────

OPENIE_SYSTEM = (
    "Your task is to construct an RDF (Resource Description Framework) graph from the given passages "
    "and named entity lists. Respond with a JSON list of triples, with each triple representing a "
    "relationship in the RDF graph. Pay attention to the following requirements:\n"
    "- Each triple should contain at least one, but preferably two, of the named entities in the list "
    "for each passage.\n"
    "- Clearly resolve pronouns to their specific names to maintain clarity.\n"
    "Convert the paragraph into a JSON dict containing a list of named entities as well as a list of triples."
)

NER_USER_TEMPLATE = (
    "Extract a list of all the named entities (people, places, organizations, dates, "
    "and other proper nouns) appearing in the following passage. "
    "Output a JSON dict with a single field \"named_entities\".\n\n"
    "Passage:\n{passage}\n"
)

OPENIE_USER_TEMPLATE = (
    "From the following passage and the list of named entities, build an RDF graph.\n"
    "Output a JSON dict with a single field \"triples\" whose value is a list of [subject, predicate, object] lists.\n\n"
    "Passage:\n{passage}\n\nNamed Entities:\n{entities}\n"
)


# ══════════════════════════════════════════════════════════════════════════════
# Helpers
# ══════════════════════════════════════════════════════════════════════════════

def _read_json(p: Path):
    return json.loads(p.read_text())


def _safe_json_extract(s: str) -> Optional[dict]:
    """从可能含解释文字的 LLM 回复中抽出第一个 JSON 对象."""
    if not s:
        return None
    s = s.strip()
    # 直接尝试
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        pass
    # 找 ```json ... ```
    m = re.search(r"```json\s*(\{[\s\S]*?\})\s*```", s)
    if m:
        try:
            return json.loads(m.group(1))
        except json.JSONDecodeError:
            pass
    # 找第一个 {...}
    m = re.search(r"\{[\s\S]*\}", s)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            return None
    return None


def _slugify(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower() or "backbone"


# ══════════════════════════════════════════════════════════════════════════════
# Step 1: OpenIE
# ══════════════════════════════════════════════════════════════════════════════

def _openie_one(client, args, doc, idx):
    """Single passage OpenIE (NER + triples) — used by ThreadPoolExecutor."""
    passage = f"{doc['title']}\n{doc['text']}"
    try:
        ner = client.chat.completions.create(
            model=args.llm_name,
            messages=[
                {"role": "system", "content": OPENIE_SYSTEM},
                {"role": "user", "content": NER_USER_TEMPLATE.format(passage=passage)},
            ],
            response_format={"type": "json_object"} if args.json_mode else None,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            timeout=args.req_timeout_s,
            stream=False,
        )
        ner_text = ner.choices[0].message.content or ""
        ner_obj = _safe_json_extract(ner_text) or {}
        entities = ner_obj.get("named_entities") or ner_obj.get("entities") or []
        if not isinstance(entities, list):
            entities = []
        entities = [str(e).strip() for e in entities if e and str(e).strip()]

        triples_msg = client.chat.completions.create(
            model=args.llm_name,
            messages=[
                {"role": "system", "content": OPENIE_SYSTEM},
                {"role": "user", "content": OPENIE_USER_TEMPLATE.format(
                    passage=passage,
                    entities=json.dumps(entities, ensure_ascii=False),
                )},
            ],
            response_format={"type": "json_object"} if args.json_mode else None,
            temperature=args.temperature,
            max_tokens=args.max_tokens,
            timeout=args.req_timeout_s,
            stream=False,
        )
        tri_text = triples_msg.choices[0].message.content or ""
        tri_obj = _safe_json_extract(tri_text) or {}
        triples = tri_obj.get("triples") or []
        cleaned = []
        for t in triples:
            if isinstance(t, list) and len(t) >= 3 and all(t[:3]):
                cleaned.append([str(t[0]).strip(), str(t[1]).strip(), str(t[2]).strip()])
        return idx, {
            "idx": f"doc-{idx:06d}",
            "title": doc["title"],
            "extracted_entities": entities,
            "extracted_triples": cleaned,
            "openie_source": f"{args.llm_name} via {args.llm_base_url}",
        }, None
    except Exception as exc:
        return idx, {
            "idx": f"doc-{idx:06d}",
            "title": doc["title"],
            "extracted_entities": [],
            "extracted_triples": [],
            "openie_source": f"{args.llm_name} via {args.llm_base_url}",
            "error": repr(exc)[:300],
        }, repr(exc)[:300]


def step_openie(args) -> Path:
    from concurrent.futures import ThreadPoolExecutor, as_completed
    from openai import OpenAI

    out_dir = OPENIE_OUT_BASE / args.llm_tag
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "openie_results.json"

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("API_KEY")
    if not api_key:
        raise SystemExit("OPENAI_API_KEY (or API_KEY) env var is not set")
    client = OpenAI(api_key=api_key, base_url=args.llm_base_url, max_retries=4)

    corpus_path = HR2_ROOT / "reproduce" / "dataset" / "musique_corpus.json"
    corpus = _read_json(corpus_path)
    n_total = len(corpus)
    n_target = min(args.n_passages, n_total)
    print(f"[openie] corpus={n_total}  target={n_target}  llm={args.llm_name}  "
          f"base={args.llm_base_url}  workers={args.workers}")

    docs_by_idx: Dict[str, dict] = {}
    if out_path.exists() and not args.force:
        existing = _read_json(out_path)
        for d in existing.get("docs", []):
            docs_by_idx[d["idx"]] = d
        print(f"[openie] resume: {len(docs_by_idx)} cached docs")

    pending = [(i, d) for i, d in enumerate(corpus[:n_target])
               if f"doc-{i:06d}" not in docs_by_idx]
    print(f"[openie] pending={len(pending)}  workers={args.workers}")
    if not pending:
        out_path.write_text(json.dumps({"docs": list(docs_by_idx.values())}, ensure_ascii=False))
        print(f"[openie] nothing to do, all cached. saved → {out_path}")
        return out_path

    err_log_path = out_dir / "openie_errors.jsonl"
    err_log = err_log_path.open("a")

    t0 = time.time()
    n_done = 0
    save_every = max(50, args.workers * 10)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(_openie_one, client, args, d, i): (i, d["title"]) for i, d in pending}
        for fut in as_completed(futures):
            idx, doc_out, err = fut.result()
            docs_by_idx[doc_out["idx"]] = doc_out
            if err:
                err_log.write(json.dumps({"i": idx, "idx_id": doc_out["idx"],
                                          "title": doc_out["title"], "err": err},
                                          ensure_ascii=False) + "\n")
                err_log.flush()
            n_done += 1
            if n_done % save_every == 0 or n_done == len(pending):
                out_path.write_text(json.dumps({"docs": list(docs_by_idx.values())},
                                                ensure_ascii=False))
                elapsed = time.time() - t0
                rate = n_done / max(0.1, elapsed)
                eta = (len(pending) - n_done) / max(0.001, rate)
                print(f"[openie] {n_done}/{len(pending)}  "
                      f"elapsed={elapsed:.0f}s  rate={rate:.2f}/s  ETA={eta:.0f}s",
                      flush=True)

    err_log.close()

    out_path.write_text(json.dumps({"docs": list(docs_by_idx.values())}, ensure_ascii=False))
    md5 = hashlib.md5(out_path.read_bytes()).hexdigest()
    print(f"[openie] saved → {out_path}  total={len(docs_by_idx)}  md5={md5}")

    legacy_name = f"openie_results_ner_{args.llm_tag}.json"
    legacy_path = OPENIE_OUT_BASE / legacy_name
    if not legacy_path.exists() or args.force:
        legacy_path.write_text(json.dumps({"docs": list(docs_by_idx.values())}, ensure_ascii=False))
        print(f"[openie] wrote alias → {legacy_path}")

    return out_path


# ══════════════════════════════════════════════════════════════════════════════
# Step 2: rebuild artifacts using new OpenIE
# ══════════════════════════════════════════════════════════════════════════════

def step_build(args) -> Path:
    """Patch build_bench_artifacts.load_corpus_and_openie 让它读 llm_tag 版的 OpenIE."""
    from experiments import build_bench_artifacts as bba

    legacy_name = f"openie_results_ner_{args.llm_tag}.json"
    legacy_path = OPENIE_OUT_BASE / legacy_name
    if not legacy_path.exists():
        raise SystemExit(f"OpenIE alias not found: {legacy_path}; run `openie` step first")

    # 临时把 legacy_path 拷成 build_bench_artifacts.py 默认期待的 GPT 名, 再 build
    # 思路: 直接重写 BENCH_DIR/musique/ 下的 artifacts, 同时把 build_info.json 标记 llm_tag.
    target_dir = BENCH_DIR / f"musique_{args.llm_tag}"
    target_dir.mkdir(parents=True, exist_ok=True)

    # 复用 bba.build_dataset 但要替换默认 OpenIE 路径
    orig_load = bba.load_corpus_and_openie

    def patched_load(dataset: str):
        corpus_path = HR2_ROOT / "reproduce" / "dataset" / "musique_corpus.json"
        corpus = _read_json(corpus_path)
        oi = _read_json(legacy_path)
        # NOTE: musique 含同名标题 (e.g. 多个 "FC Barcelona"), 必须按 idx 匹配
        oi_by_idx = {od.get("idx", ""): od for od in oi.get("docs", [])}
        enriched = []
        miss = 0
        for i, doc in enumerate(corpus):
            idx_id = f"doc-{i:06d}"
            od = oi_by_idx.get(idx_id, {})
            if not od:
                miss += 1
            enriched.append({
                "idx": idx_id,
                "title": doc["title"],
                "text": doc["text"],
                "passage": f"{doc['title']}\n{doc['text']}",
                "entities": od.get("extracted_entities", []),
                "triples": od.get("extracted_triples", []),
            })
        if miss:
            print(f"[build] WARNING: {miss}/{len(corpus)} corpus docs missing OpenIE results "
                  f"(likely OpenIE step incomplete or partial)")
        src_note = f"{args.llm_name or args.llm_tag} via run_second_backbone_musique.py"
        return enriched, src_note

    bba.load_corpus_and_openie = patched_load

    # 临时把 BENCH_DIR/musique 重定向到 musique_<tag>
    orig_bench = bba.BENCH_DIR
    bba.BENCH_DIR = BENCH_DIR
    out = bba.build_dataset(
        "musique",  # 数据集名仍是 musique (corpus 不变); artifacts 写到 musique_<tag> 子目录
        embedder_name=args.embedder,
        force=True,
    )
    # 把生成的 artifacts 移到 musique_<tag>
    src_dir = BENCH_DIR / "musique"
    for p in src_dir.iterdir():
        if p.is_file() and p.name not in {"build_info.json"}:
            # 只移动 build_bench_artifacts 产出的核心 7 个文件 + npy
            if p.name in {
                "passage_ids.json", "phrase_ids.json", "triple_meta.json",
                "passage_texts.json", "phrase_texts.json", "edges.json",
                "pass_emb.npy", "phrase_emb.npy", "triple_emb.npy",
            }:
                p.replace(target_dir / p.name)
    # build_info 需要标记 llm_tag
    info = _read_json(src_dir / "build_info.json")
    info["llm_tag"] = args.llm_tag
    info["openie_source"] = f"{args.llm_name or args.llm_tag} via run_second_backbone_musique.py"
    (target_dir / "build_info.json").write_text(json.dumps(info, ensure_ascii=False))

    bba.BENCH_DIR = orig_bench
    bba.load_corpus_and_openie = orig_load
    print(f"[build] artifacts ready at {target_dir}")
    return target_dir


# ══════════════════════════════════════════════════════════════════════════════
# Step 3: re-eval retrieval with the new artifacts
# ══════════════════════════════════════════════════════════════════════════════

def step_eval(args) -> Path:
    """复用 run_hdmm_on_hipporag2_bench.eval_dataset, 让它读 musique_<tag>."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "hdmm_runner", PROJECT_ROOT / "experiments" / "run_hdmm_on_hipporag2_bench.py"
    )
    mod = importlib.util.module_from_spec(spec)  # type: ignore
    assert spec and spec.loader
    spec.loader.exec_module(mod)

    src_dir = BENCH_DIR / f"musique_{args.llm_tag}"
    if not (src_dir / "build_info.json").exists():
        raise SystemExit(f"artifacts missing at {src_dir}; run `build` step first")

    # 临时重写 BENCH_DIR -> 让 load_artifacts('musique') 从 src_dir 读
    orig_bench = mod.BENCH_DIR
    mod.BENCH_DIR = BENCH_DIR
    # load_artifacts 用 BENCH_DIR / dataset; 我们做 symlink: BENCH_DIR / musique <- musique_<tag>
    # 干净做法: 暂时重命名
    cur_musique = BENCH_DIR / "musique"
    backup = BENCH_DIR / f"_musique_backup_for_{args.llm_tag}"
    if cur_musique.exists():
        cur_musique.rename(backup)
    src_dir.rename(cur_musique)
    try:
        result = mod.eval_dataset(
            dataset="musique",
            n_questions=args.n_questions,
            gamma=args.gamma,
            sq=args.sq,
            delta_tau=args.delta_tau,
            embedder_name=args.embedder,
        )
    finally:
        cur_musique.rename(src_dir)
        if backup.exists():
            backup.rename(cur_musique)
        mod.BENCH_DIR = orig_bench

    out = (
        BENCH_DIR / "musique" /
        f"eval_{args.llm_tag}_gamma{args.gamma}_sq{args.sq}_n{args.n_questions}.json"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    # 标注来源
    result["aggregate"]["openie_backbone"] = args.llm_tag
    result["aggregate"]["openie_backbone_full_name"] = args.llm_name
    result["generated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"[eval] saved → {out}")
    return out


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def add_common_args(p):
    p.add_argument("--llm-name", default="meta-llama/Llama-3.1-8B-Instruct")
    p.add_argument(
        "--llm-base-url",
        default=os.environ.get("OPENAI_BASE_URL", "http://localhost:6578/v1"),
    )
    p.add_argument("--llm-tag", default=None,
                   help="短标签 (默认 = llm-name 的 slug), 决定 artifacts/eval 命名")
    p.add_argument("--embedder", default="sentence-transformers/all-MiniLM-L6-v2")


def main():
    ap = argparse.ArgumentParser(description="HDMM E7 second-backbone validation on MuSiQue")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_oi = sub.add_parser("openie", help="redo OpenIE on musique corpus")
    add_common_args(p_oi)
    p_oi.add_argument("--n-passages", type=int, default=11656)
    p_oi.add_argument("--temperature", type=float, default=0.0)
    p_oi.add_argument("--max-tokens", type=int, default=1024)
    p_oi.add_argument("--req-timeout-s", type=float, default=120.0)
    p_oi.add_argument("--workers", type=int, default=8,
                      help="ThreadPoolExecutor 并发量 (默认 8, 大模型 / 限速 API 建议降至 2-4)")
    p_oi.add_argument("--json-mode", action="store_true",
                      help="启用 OpenAI response_format=json_object (HippoRAG2 默认开)")
    p_oi.add_argument("--force", action="store_true")

    p_bd = sub.add_parser("build", help="rebuild artifacts using new OpenIE")
    add_common_args(p_bd)

    p_ev = sub.add_parser("eval", help="re-run PPR/proxy/HDMM evaluation on new artifacts")
    add_common_args(p_ev)
    p_ev.add_argument("--n-questions", type=int, default=1000)
    p_ev.add_argument("--gamma", type=float, default=1.0)
    p_ev.add_argument("--sq", type=float, default=0.6)
    p_ev.add_argument("--delta-tau", type=float, default=500.0)

    p_all = sub.add_parser("all", help="openie + build + eval")
    add_common_args(p_all)
    p_all.add_argument("--n-passages", type=int, default=11656)
    p_all.add_argument("--n-questions", type=int, default=1000)
    p_all.add_argument("--gamma", type=float, default=1.0)
    p_all.add_argument("--sq", type=float, default=0.6)
    p_all.add_argument("--delta-tau", type=float, default=500.0)
    p_all.add_argument("--temperature", type=float, default=0.0)
    p_all.add_argument("--max-tokens", type=int, default=1024)
    p_all.add_argument("--req-timeout-s", type=float, default=120.0)
    p_all.add_argument("--workers", type=int, default=8)
    p_all.add_argument("--json-mode", action="store_true")
    p_all.add_argument("--force", action="store_true")

    args = ap.parse_args()
    if not getattr(args, "llm_tag", None):
        args.llm_tag = _slugify(args.llm_name or "")

    if args.cmd == "openie":
        step_openie(args)
    elif args.cmd == "build":
        step_build(args)
    elif args.cmd == "eval":
        step_eval(args)
    elif args.cmd == "all":
        step_openie(args)
        step_build(args)
        step_eval(args)


if __name__ == "__main__":
    main()

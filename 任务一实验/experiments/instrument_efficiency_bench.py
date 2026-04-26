#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
instrument_efficiency_bench.py
==============================

Agent 2 (HDMM 效率与泛化数据收割机) — E4 仪表化测算

为 HDMM/PPR/HippoRAG2-proxy 三套检索系统在 HippoRAG2 官方 benchmark
(musique / hotpotqa / 2wikimultihopqa) 上抓取以下"硬核物理指标"：

    * retrieval_latency_ms_avg / p95
    * context_tokens_avg / p95   (top-k=5 拼接后的 cl100k_base token 数)
    * peak_memory_rss_mb         (psutil 进程级)
    * peak_memory_torch_mb       (有 CUDA 时记录, mac 走 mps 时为 None)

输出:
    data/official_bench/efficiency_runs/{dataset}_n{N}_{ts}.json
        - per_query 时延 / token 数
        - aggregate 指标
        - 系统/embedder/artifact 信息

仅仪表化, 不改写主干 retrieval 实现, 复用 run_hdmm_on_hipporag2_bench.py
里的 hipporag_ppr / hipporag2_proxy / hdmm_rank 三个函数.

用法:
    .venv_eval/bin/python experiments/instrument_efficiency_bench.py \\
        --dataset musique --n-questions 100 --ks 2,4,5,10
"""
from __future__ import annotations

import argparse
import gc
import importlib.util
import json
import os
import resource
import sys
import time
import math
import random
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

import numpy as np
import psutil

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HR2_ROOT = PROJECT_ROOT / "third_party" / "HippoRAG"
BENCH_DIR = PROJECT_ROOT / "data" / "official_bench"
OUT_DIR = BENCH_DIR / "efficiency_runs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(PROJECT_ROOT))

DATASETS = ["musique", "hotpotqa", "2wikimultihopqa"]
DEFAULT_KS = [2, 4, 5, 10]
TOPK_CONTEXT_DEFAULT = 5  # context_tokens 默认在 k=5 处统计 (覆盖论文 R@5 主表)


def _ndcg_at_k(ranked_ids: List[str], gold_texts: List[str], passage_texts: Dict[str, str], k: int) -> float:
    """nDCG@k 二值相关性: rel_i = 1 if passage in gold else 0; gain = 2^rel - 1; discount = log2(rank+1)."""
    if not gold_texts:
        return 0.0
    gold_set = set(gold_texts)
    dcg = 0.0
    for rank_i, pid in enumerate(ranked_ids[:k], start=1):
        rel = 1.0 if passage_texts.get(pid, "") in gold_set else 0.0
        if rel > 0:
            dcg += (2.0 ** rel - 1.0) / math.log2(rank_i + 1)
    ideal_hits = min(k, len(gold_set))
    idcg = sum((2.0 ** 1.0 - 1.0) / math.log2(rank_i + 1)
               for rank_i in range(1, ideal_hits + 1))
    if idcg == 0:
        return 0.0
    return dcg / idcg


def _mrr_at_k(ranked_ids: List[str], gold_texts: List[str], passage_texts: Dict[str, str], k: int) -> float:
    """MRR@k: 1 / rank of first relevant in top-k, else 0."""
    if not gold_texts:
        return 0.0
    gold_set = set(gold_texts)
    for rank_i, pid in enumerate(ranked_ids[:k], start=1):
        if passage_texts.get(pid, "") in gold_set:
            return 1.0 / rank_i
    return 0.0


def _load_runner_module():
    """动态加载 run_hdmm_on_hipporag2_bench 以复用 retrieval 函数."""
    src = PROJECT_ROOT / "experiments" / "run_hdmm_on_hipporag2_bench.py"
    spec = importlib.util.spec_from_file_location("hdmm_runner", src)
    mod = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def _peak_rss_mb() -> float:
    """跨平台获取当前进程 peak RSS (MB)."""
    ru = resource.getrusage(resource.RUSAGE_SELF)
    # macOS: ru_maxrss in bytes; Linux: kilobytes
    if sys.platform == "darwin":
        return ru.ru_maxrss / (1024 * 1024)
    return ru.ru_maxrss / 1024


def _torch_peak_mb():
    try:
        import torch  # type: ignore
        if torch.cuda.is_available():
            return torch.cuda.max_memory_allocated() / (1024 * 1024)
    except Exception:
        return None
    return None


def _try_tokenizer():
    """优先 tiktoken cl100k_base, 失败回退 sentencepiece, 再回退按空格切."""
    try:
        import tiktoken
        enc = tiktoken.get_encoding("cl100k_base")
        return ("tiktoken-cl100k_base", lambda s: len(enc.encode(s, disallowed_special=())))
    except Exception:
        pass
    return ("whitespace-fallback", lambda s: len(s.split()))


def _percentile(xs: List[float], p: float) -> float:
    if not xs:
        return float("nan")
    return float(np.percentile(np.asarray(xs, dtype=float), p))


def _safe_mean(xs: List[float]) -> float:
    if not xs:
        return float("nan")
    return float(np.mean(np.asarray(xs, dtype=float)))


def instrument(
    dataset: str,
    n_questions: int,
    gamma: float,
    sq: float,
    delta_tau: float,
    embedder_name: str,
    topk_context: int,
    ks_recall: List[int],
    shuffle_seed: int | None = None,
) -> Dict[str, Any]:
    runner = _load_runner_module()

    proc = psutil.Process(os.getpid())
    rss_before_mb = proc.memory_info().rss / (1024 * 1024)

    print(f"\n{'='*78}")
    print(f" INSTRUMENTED EFFICIENCY EVAL — {dataset}  N={n_questions}")
    print(f" γ={gamma}  sq={sq}  Δτ={delta_tau}  embedder={embedder_name}")
    print(f" topk_context={topk_context}  ks_recall={ks_recall}")
    print(f" rss_before={rss_before_mb:.1f} MB")
    print(f"{'='*78}")

    # ── 1) artifacts ────────────────────────────────────────────────────────
    t_load0 = time.time()
    (G, passage_ids, phrase_ids, triple_meta, passage_texts,
     pass_emb, phrase_emb, triple_emb, art_info) = runner.load_artifacts(dataset)
    art_load_ms = (time.time() - t_load0) * 1000.0

    # ── 2) embedder ─────────────────────────────────────────────────────────
    from sentence_transformers import SentenceTransformer
    print(f"  Loading embedder for queries: {embedder_name}…")
    t_emb0 = time.time()
    embedder = SentenceTransformer(embedder_name)
    emb_load_ms = (time.time() - t_emb0) * 1000.0

    # ── 3) tokenizer ────────────────────────────────────────────────────────
    tok_name, tok_fn = _try_tokenizer()
    print(f"  Tokenizer for context_tokens: {tok_name}")

    # ── 4) QA ───────────────────────────────────────────────────────────────
    qa_path = HR2_ROOT / "reproduce" / "dataset" / f"{dataset}.json"
    qa_pool = json.loads(qa_path.read_text())
    if shuffle_seed is not None:
        rng = random.Random(shuffle_seed)
        idx_perm = list(range(len(qa_pool)))
        rng.shuffle(idx_perm)
        qa_list = [qa_pool[i] for i in idx_perm[:n_questions]]
        print(f"  Questions loaded: {len(qa_list)} / pool={len(qa_pool)}  shuffle_seed={shuffle_seed}")
    else:
        qa_list = qa_pool[:n_questions]
        print(f"  Questions loaded: {len(qa_list)} (head, no shuffle)")

    rss_after_load_mb = proc.memory_info().rss / (1024 * 1024)
    peak_after_load_mb = _peak_rss_mb()

    per_q: List[Dict[str, Any]] = []
    accum_recall = {sys_: {k: [] for k in ks_recall} for sys_ in ("ppr", "proxy", "hdmm")}
    accum_ndcg = {sys_: {k: [] for k in ks_recall} for sys_ in ("ppr", "proxy", "hdmm")}
    accum_mrr = {sys_: {k: [] for k in ks_recall} for sys_ in ("ppr", "proxy", "hdmm")}
    lat_per = {sys_: [] for sys_ in ("ppr", "proxy", "hdmm")}
    ctx_per = {sys_: [] for sys_ in ("ppr", "proxy", "hdmm")}

    t_eval0 = time.time()
    n_evaluated = 0

    for qi, sample in enumerate(qa_list):
        gold = runner.get_gold_docs(sample, dataset)
        if not gold:
            continue

        # 编码问句
        q_emb = runner.sanitize_emb(
            embedder.encode([sample["question"]], normalize_embeddings=True,
                            show_progress_bar=False)
        )

        # PPR
        t0 = time.perf_counter()
        ppr_pairs = runner.hipporag_ppr(G, q_emb, phrase_emb, phrase_ids, passage_ids)
        lat_per["ppr"].append((time.perf_counter() - t0) * 1000.0)

        # H2-proxy
        t0 = time.perf_counter()
        proxy_pairs = runner.hipporag2_proxy(
            G, q_emb, phrase_emb, phrase_ids, passage_ids, triple_emb, triple_meta
        )
        lat_per["proxy"].append((time.perf_counter() - t0) * 1000.0)

        # HDMM
        t0 = time.perf_counter()
        hdmm_pairs = runner.hdmm_rank(
            passage_ids, q_emb, pass_emb,
            s_q=sq, gamma=gamma, delta_tau=delta_tau,
        )
        lat_per["hdmm"].append((time.perf_counter() - t0) * 1000.0)

        ranked = {
            "ppr": [p for p, _ in ppr_pairs],
            "proxy": [p for p, _ in proxy_pairs],
            "hdmm": [p for p, _ in hdmm_pairs],
        }

        # context_tokens@topk_context
        ctx_top = {}
        for sys_ in ("ppr", "proxy", "hdmm"):
            top_ids = ranked[sys_][:topk_context]
            joined = "\n".join(passage_texts.get(pid, "") for pid in top_ids)
            tok_n = int(tok_fn(joined))
            ctx_per[sys_].append(tok_n)
            ctx_top[sys_] = tok_n

        # recall@k + nDCG@k + MRR@k
        recalls: Dict[str, Dict[int, float]] = {sys_: {} for sys_ in ("ppr", "proxy", "hdmm")}
        ndcgs: Dict[str, Dict[int, float]] = {sys_: {} for sys_ in ("ppr", "proxy", "hdmm")}
        mrrs: Dict[str, Dict[int, float]] = {sys_: {} for sys_ in ("ppr", "proxy", "hdmm")}
        for k in ks_recall:
            for sys_ in ("ppr", "proxy", "hdmm"):
                r = runner.recall_at_k(ranked[sys_], gold, passage_texts, k)
                accum_recall[sys_][k].append(r)
                recalls[sys_][k] = r

                nd = _ndcg_at_k(ranked[sys_], gold, passage_texts, k)
                accum_ndcg[sys_][k].append(nd)
                ndcgs[sys_][k] = nd

                mr = _mrr_at_k(ranked[sys_], gold, passage_texts, k)
                accum_mrr[sys_][k].append(mr)
                mrrs[sys_][k] = mr

        per_q.append({
            "qi": qi,
            "question": sample["question"][:160],
            "n_gold": len(gold),
            "latency_ms": {
                "ppr": lat_per["ppr"][-1],
                "proxy": lat_per["proxy"][-1],
                "hdmm": lat_per["hdmm"][-1],
            },
            "context_tokens@k": {
                "topk": topk_context,
                **ctx_top,
            },
            "recall@k": {
                str(k): {sys_: recalls[sys_][k] for sys_ in ("ppr", "proxy", "hdmm")}
                for k in ks_recall
            },
            "ndcg@k": {
                str(k): {sys_: ndcgs[sys_][k] for sys_ in ("ppr", "proxy", "hdmm")}
                for k in ks_recall
            },
            "mrr@k": {
                str(k): {sys_: mrrs[sys_][k] for sys_ in ("ppr", "proxy", "hdmm")}
                for k in ks_recall
            },
        })
        n_evaluated += 1

        if (qi + 1) % 25 == 0:
            elapsed = time.time() - t_eval0
            eta = elapsed / max(1, qi + 1) * (len(qa_list) - qi - 1)
            print(f"  Q {qi+1:>4}/{len(qa_list)}  "
                  f"elapsed={elapsed:.0f}s  ETA={eta:.0f}s  "
                  f"PPR={lat_per['ppr'][-1]:.1f}ms "
                  f"H2={lat_per['proxy'][-1]:.1f}ms "
                  f"HDMM={lat_per['hdmm'][-1]:.1f}ms")

    eval_elapsed_s = time.time() - t_eval0

    rss_end_mb = proc.memory_info().rss / (1024 * 1024)
    peak_end_mb = _peak_rss_mb()
    torch_peak_mb = _torch_peak_mb()

    # ── 5) artifact 大小 (on-disk, MB) ─────────────────────────────────────
    ds_dir = BENCH_DIR / dataset
    artifact_size_mb = sum(
        p.stat().st_size for p in ds_dir.iterdir()
        if p.is_file() and p.suffix in {".json", ".npy"}
    ) / (1024 * 1024)

    # ── 6) aggregate 写入 ───────────────────────────────────────────────────
    def _agg_for(system_key: str) -> Dict[str, Any]:
        lat = lat_per[system_key]
        ctx = ctx_per[system_key]
        rec = {f"recall@{k}_avg": _safe_mean(accum_recall[system_key][k]) for k in ks_recall}
        nd = {f"ndcg@{k}_avg": _safe_mean(accum_ndcg[system_key][k]) for k in ks_recall}
        mr = {f"mrr@{k}_avg": _safe_mean(accum_mrr[system_key][k]) for k in ks_recall}
        return {
            "system": {"ppr": "PPR", "proxy": "H2-proxy", "hdmm": "HDMM"}[system_key],
            "n_queries_evaluated": len(lat),
            "retrieval_latency_ms_avg": _safe_mean(lat),
            "retrieval_latency_ms_p50": _percentile(lat, 50),
            "retrieval_latency_ms_p95": _percentile(lat, 95),
            "retrieval_latency_ms_max": float(max(lat)) if lat else float("nan"),
            f"context_tokens_avg@{topk_context}": _safe_mean(ctx),
            f"context_tokens_p50@{topk_context}": _percentile(ctx, 50),
            f"context_tokens_p95@{topk_context}": _percentile(ctx, 95),
            f"context_tokens_max@{topk_context}": float(max(ctx)) if ctx else float("nan"),
            **{k: round(v, 4) for k, v in rec.items()},
            **{k: round(v, 4) for k, v in nd.items()},
            **{k: round(v, 4) for k, v in mr.items()},
        }

    out = {
        "schema_version": "instrument_efficiency_v0.1",
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "dataset": dataset,
        "n_questions_load_cap": n_questions,
        "n_questions_evaluated": n_evaluated,
        "ks_recall": ks_recall,
        "topk_context": topk_context,
        "config": {
            "gamma": gamma,
            "sq": sq,
            "delta_tau": delta_tau,
            "embedder": embedder_name,
            "tokenizer": tok_name,
        },
        "artifact_info": art_info,
        "graph": {
            "n_passages": len(passage_ids),
            "n_phrases": len(phrase_ids),
            "n_triples": len(triple_meta),
            "n_nodes": G.number_of_nodes(),
            "n_edges": G.number_of_edges(),
            "avg_degree": (2.0 * G.number_of_edges() / max(1, G.number_of_nodes())),
        },
        "memory": {
            "rss_before_mb": round(rss_before_mb, 1),
            "rss_after_load_mb": round(rss_after_load_mb, 1),
            "rss_end_mb": round(rss_end_mb, 1),
            "peak_rss_after_load_mb": round(peak_after_load_mb, 1),
            "peak_rss_end_mb": round(peak_end_mb, 1),
            "torch_peak_mb": torch_peak_mb,
            "artifact_size_mb": round(artifact_size_mb, 4),
        },
        "timings": {
            "artifact_load_ms": round(art_load_ms, 1),
            "embedder_load_ms": round(emb_load_ms, 1),
            "eval_elapsed_s": round(eval_elapsed_s, 2),
        },
        "aggregate_per_system": [
            _agg_for("ppr"),
            _agg_for("proxy"),
            _agg_for("hdmm"),
        ],
        "per_query": per_q,
    }

    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Instrumented efficiency benchmark for HDMM/PPR/H2-proxy")
    parser.add_argument("--dataset", choices=DATASETS, default="musique")
    parser.add_argument("--n-questions", type=int, default=100)
    parser.add_argument("--gamma", type=float, default=1.0)
    parser.add_argument("--sq", type=float, default=0.6)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument(
        "--embedder", default="sentence-transformers/all-MiniLM-L6-v2"
    )
    parser.add_argument(
        "--ks",
        default=",".join(map(str, DEFAULT_KS)),
        help="Comma-separated recall ks, default 2,4,5,10",
    )
    parser.add_argument(
        "--topk-context",
        type=int,
        default=TOPK_CONTEXT_DEFAULT,
        help="topk passages used to compute context_tokens (default 5)",
    )
    parser.add_argument(
        "--out-suffix",
        default=None,
        help="Optional suffix appended before .json (default = timestamp)",
    )
    parser.add_argument(
        "--shuffle-seed",
        type=int,
        default=None,
        help="若设置则用此 seed 对 QA pool 做 random.shuffle 后取前 n 题, 用于 multi-seed CI",
    )
    args = parser.parse_args()

    ks = sorted({int(x.strip()) for x in args.ks.split(",") if x.strip()})

    res = instrument(
        dataset=args.dataset,
        n_questions=args.n_questions,
        gamma=args.gamma,
        sq=args.sq,
        delta_tau=args.delta_tau,
        embedder_name=args.embedder,
        topk_context=args.topk_context,
        ks_recall=ks,
        shuffle_seed=args.shuffle_seed,
    )

    suffix = args.out_suffix or datetime.now().strftime("%Y%m%dT%H%M%S")
    out_path = OUT_DIR / f"{args.dataset}_n{args.n_questions}_{suffix}.json"
    out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2))

    print(f"\n[instrument_efficiency_bench] Saved → {out_path}")
    # 终端简报
    for row in res["aggregate_per_system"]:
        print(
            f"  {row['system']:<9}  "
            f"lat_avg={row['retrieval_latency_ms_avg']:.1f}ms  "
            f"lat_p95={row['retrieval_latency_ms_p95']:.1f}ms  "
            f"ctx_avg@{args.topk_context}={row[f'context_tokens_avg@{args.topk_context}']:.0f}  "
            f"ctx_p95@{args.topk_context}={row[f'context_tokens_p95@{args.topk_context}']:.0f}"
        )

    gc.collect()


if __name__ == "__main__":
    main()

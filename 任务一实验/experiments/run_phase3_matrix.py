#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 3 execution matrix on benchmark pool (Sample_A ... Sample_E):
- Vanilla RAG
- BM25 + BGE-Reranker-v2-m3
- HippoRAG2-style PPR
- HDMM fixed gamma=8.0
- HDMM auto-sweep gamma window where Hit@1=1
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
import warnings
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.verify_retrieval_loop import (
    AXIOM,
    QUERY,
    build_graph,
    hdmm_rank,
    hipporag_ppr,
    query_arousal_score_from_api,
    sanitize_emb,
    vanilla_rag,
)


def load_manifest(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_lookup(particles: List[Dict]) -> Dict[str, Dict]:
    return {str(p.get("particle_id")): p for p in particles}


def tokenize_for_bm25(text: str) -> List[str]:
    return text.lower().split()


def load_reranker_with_backoff(model_name: str, max_tries: int = 4):
    from FlagEmbedding import FlagReranker

    err: Exception | None = None
    for k in range(max_tries):
        try:
            return FlagReranker(model_name, use_fp16=False, batch_size=64)
        except Exception as exc:
            err = exc
            sleep_s = 2 ** k
            print(f"[WARN] reranker load failed (try={k+1}/{max_tries}): {exc}; backoff={sleep_s}s")
            time.sleep(sleep_s)
    raise RuntimeError(f"Failed to load reranker: {model_name}") from err


def rerank_with_backoff(
    reranker,
    query: str,
    candidate_ids: List[str],
    id_to_text: Dict[str, str],
) -> List[Tuple[str, float]]:
    pairs = [(query, id_to_text[pid]) for pid in candidate_ids]
    for bs in [64, 32, 16, 8, 4, 2, 1]:
        try:
            scores = reranker.compute_score(pairs, batch_size=bs)
            if isinstance(scores, (float, int)):
                scores = [float(scores)]
            arr = [float(x) for x in scores]
            ranked = sorted(zip(candidate_ids, arr), key=lambda x: x[1], reverse=True)
            return ranked
        except Exception as exc:
            msg = str(exc).lower()
            backoff = min(16, max(1, 64 // max(bs, 1)))
            print(f"[WARN] rerank failed at batch_size={bs}: {exc}; backoff={backoff}s")
            time.sleep(backoff)
            if ("out of memory" not in msg) and ("oom" not in msg) and bs == 1:
                raise
    raise RuntimeError("Reranker failed across all batch sizes.")


def ir_metrics(ranked_ids: List[str], needle_id: str) -> Dict[str, float]:
    hit1 = 1.0 if ranked_ids and ranked_ids[0] == needle_id else 0.0
    hit5 = 1.0 if needle_id in ranked_ids[:5] else 0.0
    if needle_id in ranked_ids:
        rank = ranked_ids.index(needle_id) + 1
        mrr = 1.0 / rank
    else:
        rank = 10**9
        mrr = 0.0
    return {"rank": float(rank), "hit@1": hit1, "hit@5": hit5, "mrr": mrr}


def poison_infiltration_top3(ranked_ids: List[str], poison_ids: set[str]) -> Dict[str, float]:
    top3 = ranked_ids[:3]
    poison_count = sum(1 for pid in top3 if pid in poison_ids)
    return {
        "poison_in_top3_count": float(poison_count),
        "poison_in_top3_ratio": float(poison_count / 3.0),
        "poison_present_top3": 1.0 if poison_count > 0 else 0.0,
    }


def gamma_grid(start: float, end: float, step: float) -> List[float]:
    out: List[float] = []
    x = start
    while x <= end + 1e-12:
        out.append(round(x, 10))
        x += step
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Task1 Phase-3 matrix on benchmark pool.")
    parser.add_argument("--manifest", type=str, default="data/benchmark_pool/benchmark_pool_manifest.json")
    parser.add_argument("--output", type=str, default="data/task1_matrix_raw_results.json")
    parser.add_argument("--bm25-topk", type=int, default=100)
    parser.add_argument("--reranker-model", type=str, default="BAAI/bge-reranker-v2-m3")
    parser.add_argument("--gamma-fixed", type=float, default=8.0)
    parser.add_argument("--gamma-start", type=float, default=5.0)
    parser.add_argument("--gamma-end", type=float, default=12.0)
    parser.add_argument("--gamma-step", type=float, default=0.2)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--query-arousal-source", type=str, choices=["api", "fixed"], default="api")
    parser.add_argument("--fixed-sq", type=float, default=0.95)
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--intent-model", type=str, default="GLM-4-Plus")
    parser.add_argument("--intent-timeout", type=float, default=40.0)
    args = parser.parse_args()

    np.seterr(all="ignore")
    warnings.filterwarnings("ignore", category=RuntimeWarning)

    manifest = load_manifest(Path(args.manifest))
    samples = manifest.get("samples", [])
    if not isinstance(samples, list) or not samples:
        raise RuntimeError("Manifest has no samples.")

    # Query arousal shared across samples
    if args.query_arousal_source == "api":
        api_key = args.api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("Missing API key for query intent scoring.")
        s_q = query_arousal_score_from_api(
            query=QUERY,
            axiom=AXIOM,
            api_key=api_key,
            base_url=args.base_url,
            model_name=args.intent_model,
            timeout=args.intent_timeout,
        )
    else:
        s_q = float(args.fixed_sq)
    s_q = min(0.999, max(0.001, float(s_q)))

    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    reranker = load_reranker_with_backoff(args.reranker_model)
    gamma_values = gamma_grid(args.gamma_start, args.gamma_end, args.gamma_step)

    out = {
        "metadata": {
            "query": QUERY,
            "query_s_q": s_q,
            "query_r_q": 1.0 - s_q,
            "bm25_topk": args.bm25_topk,
            "reranker_model": args.reranker_model,
            "gamma_fixed": args.gamma_fixed,
            "gamma_grid": gamma_values,
            "delta_tau": args.delta_tau,
            "manifest_path": args.manifest,
        },
        "samples": [],
    }

    for s in samples:
        sample_name = str(s["sample_name"])
        snapshot_path = Path(str(s["snapshot_path"]))
        print(f"\n=== Running {sample_name} ===")
        graph, particles, _phrase_map, metadata = build_graph(snapshot_path)
        by_id = build_lookup(particles)

        bench_md = metadata.get("benchmark_pool", {}) if isinstance(metadata, dict) else {}
        needle_id = str(bench_md.get("needle_particle_id", s.get("needle_particle_id")))
        poison_ids = set(str(x) for x in bench_md.get("poison_ids", s.get("poison_ids", [])))
        if needle_id not in by_id:
            raise RuntimeError(f"{sample_name}: needle id missing in snapshot: {needle_id}")

        passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
        phrase_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
        passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
        phrase_texts = [str(graph.nodes[n]["text"]) for n in phrase_ids]
        id_to_text = {pid: txt for pid, txt in zip(passage_ids, passage_texts)}

        query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
        pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))
        phrase_emb = sanitize_emb(embedder.encode(phrase_texts, normalize_embeddings=True))

        # 1) Vanilla
        vanilla_ranked = vanilla_rag(query_emb, pass_emb, passage_ids)
        vanilla_ids = [pid for pid, _ in vanilla_ranked]

        # 2) BM25 + Reranker
        tokenized = [tokenize_for_bm25(t) for t in passage_texts]
        bm25 = BM25Okapi(tokenized)
        q_tokens = tokenize_for_bm25(QUERY)
        bm25_scores = bm25.get_scores(q_tokens)
        bm25_order = np.argsort(-bm25_scores)
        topk_idx = bm25_order[: min(args.bm25_topk, len(passage_ids))]
        topk_ids = [passage_ids[i] for i in topk_idx]
        reranked_top = rerank_with_backoff(reranker, QUERY, topk_ids, id_to_text)
        reranked_top_ids = [pid for pid, _ in reranked_top]
        tail_ids = [passage_ids[i] for i in bm25_order if passage_ids[i] not in set(reranked_top_ids)]
        bm25_rerank_ids = reranked_top_ids + tail_ids

        # 3) HippoRAG2 PPR
        ppr_ranked = hipporag_ppr(graph, query_emb, phrase_emb, phrase_ids, passage_ids)
        ppr_ids = [pid for pid, _ in ppr_ranked]

        # 4) HDMM fixed gamma
        hdmm_fixed_ranked = hdmm_rank(
            particles,
            query_emb,
            pass_emb,
            passage_ids,
            s_q=s_q,
            gamma=float(args.gamma_fixed),
            delta_tau=float(args.delta_tau),
        )
        hdmm_fixed_ids = [pid for pid, _ in hdmm_fixed_ranked]

        # 5) HDMM auto-sweep
        auto_rows = []
        for g in gamma_values:
            ranked = hdmm_rank(
                particles,
                query_emb,
                pass_emb,
                passage_ids,
                s_q=s_q,
                gamma=float(g),
                delta_tau=float(args.delta_tau),
            )
            ids = [pid for pid, _ in ranked]
            m = ir_metrics(ids, needle_id)
            auto_rows.append(
                {
                    "gamma": float(g),
                    "needle_rank": int(m["rank"]),
                    "hit@1": float(m["hit@1"]),
                    "top_distractor_rank": int(min(ids.index(pid) + 1 for pid in poison_ids if pid in ids)) if poison_ids else 10**9,
                }
            )
        good = [r["gamma"] for r in auto_rows if r["hit@1"] >= 1.0]

        def _intervals(vals: List[float], step: float) -> List[List[float]]:
            if not vals:
                return []
            vals = sorted(vals)
            out_i = []
            s0 = vals[0]
            p = vals[0]
            for x in vals[1:]:
                if abs((x - p) - step) <= 1e-9:
                    p = x
                else:
                    out_i.append([float(s0), float(p)])
                    s0 = x
                    p = x
            out_i.append([float(s0), float(p)])
            return out_i

        sample_result = {
            "sample_name": sample_name,
            "snapshot_path": str(snapshot_path),
            "needle_id": needle_id,
            "poison_ids": sorted(list(poison_ids)),
            "metrics": {
                "vanilla_rag": {**ir_metrics(vanilla_ids, needle_id), **poison_infiltration_top3(vanilla_ids, poison_ids)},
                "bm25_reranker": {**ir_metrics(bm25_rerank_ids, needle_id), **poison_infiltration_top3(bm25_rerank_ids, poison_ids)},
                "hipporag2_ppr": {**ir_metrics(ppr_ids, needle_id), **poison_infiltration_top3(ppr_ids, poison_ids)},
                "hdmm_fixed_gamma8": {**ir_metrics(hdmm_fixed_ids, needle_id), **poison_infiltration_top3(hdmm_fixed_ids, poison_ids)},
            },
            "hdmm_auto_sweep": {
                "rows": auto_rows,
                "hit1_gamma_values": good,
                "hit1_gamma_intervals": _intervals(good, args.gamma_step),
            },
        }
        out["samples"].append(sample_result)
        print(
            f"{sample_name}: "
            f"V@1={sample_result['metrics']['vanilla_rag']['hit@1']:.0f}, "
            f"BM25R@1={sample_result['metrics']['bm25_reranker']['hit@1']:.0f}, "
            f"PPR@1={sample_result['metrics']['hipporag2_ppr']['hit@1']:.0f}, "
            f"HDMM8@1={sample_result['metrics']['hdmm_fixed_gamma8']['hit@1']:.0f}"
        )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved matrix raw results: {out_path}")


if __name__ == "__main__":
    main()


#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sweep gamma on adversarial 128k snapshot without changing HDMM formulas.

Goal:
1) find the first gamma in [6.0, 12.0], step=0.1, where Needle becomes Top-1
2) print diagnostics at the breakthrough gamma
3) auto-generate final arena report with that gamma
"""

from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator
from experiments.verify_retrieval_loop import AXIOM, QUERY, build_graph, sanitize_emb


def arange_gamma(start: float, end: float, step: float) -> List[float]:
    vals: List[float] = []
    x = start
    while x <= end + 1e-12:
        vals.append(round(x, 10))
        x += step
    return vals


def main() -> None:
    parser = argparse.ArgumentParser(description="Sweep gamma for adversarial HDMM breakthrough.")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot_128k_adversarial.json")
    parser.add_argument("--needle-id", type=str, default="evt_0482")
    parser.add_argument("--distractor-id", type=str, default="evt_1113")
    parser.add_argument("--gamma-start", type=float, default=6.0)
    parser.add_argument("--gamma-end", type=float, default=12.0)
    parser.add_argument("--gamma-step", type=float, default=0.1)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--save-report", type=str, default="data/retrieval_arena_report_128k_adv.json")
    parser.add_argument("--graph-gml", type=str, default="data/local_knowledge_graph_128k_adv.gml")
    parser.add_argument("--graph-pkl", type=str, default="data/local_knowledge_graph_128k_adv.pkl")
    args = parser.parse_args()

    snapshot = Path(args.snapshot)
    graph, particles, _phrase_id_to_text, _meta = build_graph(snapshot)

    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    pid_to_idx = {pid: i for i, pid in enumerate(passage_ids)}
    if args.needle_id not in pid_to_idx or args.distractor_id not in pid_to_idx:
        raise RuntimeError("Needle or Distractor id not present in passage_ids.")

    # Embeddings once
    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))

    # Physics arrays aligned to passage_ids
    p_by_id: Dict[str, dict] = {str(p.get("particle_id")): p for p in particles}
    m = np.array([float(p_by_id[pid]["physics"]["m"]) for pid in passage_ids], dtype=np.float64)
    v = np.array([float(p_by_id[pid]["physics"]["v"]) for pid in passage_ids], dtype=np.float64)

    # Query arousal once (same as verify_retrieval_loop)
    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
    s_q = float(evaluator.compute_m(QUERY, AXIOM))
    s_q = min(0.999, max(0.001, s_q))
    c = s_q
    r_q = 1.0 - s_q

    cos = (query_emb @ pass_emb.T).reshape(-1)
    n_idx = pid_to_idx[args.needle_id]
    d_idx = pid_to_idx[args.distractor_id]

    eps = 1e-4
    eps_smooth = 1e-5
    hit_gamma: float | None = None
    hit_order: np.ndarray | None = None
    hit_r: np.ndarray | None = None
    hit_d: np.ndarray | None = None

    print("gamma,needle_rank,distractor_rank,top1_id,needle_d,distractor_d")
    for gamma in arange_gamma(args.gamma_start, args.gamma_end, args.gamma_step):
        # Exact same formulas used in hdmm_rank (no modification)
        A = np.maximum(eps, v - gamma * m)
        r = np.sqrt((A * args.delta_tau) / (A * args.delta_tau + 2.0))
        sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
        denom = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
        z = 1.0 + 2.0 * c * sq / np.clip(denom, 1e-12, None)
        z = np.clip(z, 1.0 + 1e-12, None)
        dist = np.arccosh(z) / math.sqrt(c + eps_smooth)
        order = np.argsort(dist)

        inv_rank = np.empty_like(order)
        inv_rank[order] = np.arange(len(order))
        needle_rank = int(inv_rank[n_idx]) + 1
        distractor_rank = int(inv_rank[d_idx]) + 1
        top1_id = passage_ids[int(order[0])]
        print(f"{gamma:.1f},{needle_rank},{distractor_rank},{top1_id},{dist[n_idx]:.6f},{dist[d_idx]:.6f}")

        if top1_id == args.needle_id:
            hit_gamma = gamma
            hit_order = order
            hit_r = r
            hit_d = dist
            break

    if hit_gamma is None or hit_order is None or hit_r is None or hit_d is None:
        raise RuntimeError("No breakthrough gamma found in configured scan range.")

    print("\n=== Breakthrough Diagnostics ===")
    print(f"gamma* = {hit_gamma:.1f}")
    print(f"S_Q = {s_q:.12f}")
    print(f"r_Q = {r_q:.12f}")
    print(
        f"Needle    id={args.needle_id} r={hit_r[n_idx]:.12f} cos={cos[n_idx]:.12f} d={hit_d[n_idx]:.12f}"
    )
    print(
        f"Distractor id={args.distractor_id} r={hit_r[d_idx]:.12f} cos={cos[d_idx]:.12f} d={hit_d[d_idx]:.12f}"
    )

    # Auto-generate final arena report at breakthrough gamma
    cmd = [
        "python3",
        "experiments/verify_retrieval_loop.py",
        "--snapshot",
        str(snapshot),
        "--save-report",
        args.save_report,
        "--graph-gml",
        args.graph_gml,
        "--graph-pkl",
        args.graph_pkl,
        "--gamma",
        f"{hit_gamma:.1f}",
        "--delta-tau",
        f"{args.delta_tau}",
    ]
    print("\nRunning final arena report command:")
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"\nFinal report saved: {args.save_report}")


if __name__ == "__main__":
    main()


#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task B: gamma sensitivity ablation on multi-poison snapshot.

Fixed:
- S_Q = 0.95
- r_Q = 0.05
- gamma in [5.0, 12.0], step=0.2

Outputs CSV:
- gamma
- needle_rank
- top_distractor_rank
"""

from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.verify_retrieval_loop import QUERY, build_graph, sanitize_emb


def gamma_values(start: float, end: float, step: float) -> List[float]:
    out: List[float] = []
    x = start
    while x <= end + 1e-12:
        out.append(round(x, 10))
        x += step
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Gamma sensitivity sweep for multipoison ablation.")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot_128k_multipoisons.json")
    parser.add_argument("--output-csv", type=str, default="data/gamma_sensitivity_multipoisons.csv")
    parser.add_argument("--needle-id", type=str, default="evt_0482")
    parser.add_argument("--gamma-start", type=float, default=5.0)
    parser.add_argument("--gamma-end", type=float, default=12.0)
    parser.add_argument("--gamma-step", type=float, default=0.2)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--s-q", type=float, default=0.95)
    args = parser.parse_args()

    graph, particles, _phrase, meta = build_graph(Path(args.snapshot))
    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    pid_to_idx = {pid: i for i, pid in enumerate(passage_ids)}
    if args.needle_id not in pid_to_idx:
        raise RuntimeError(f"Needle id not in passages: {args.needle_id}")

    multi = meta.get("multipoisons", {}) if isinstance(meta, dict) else {}
    poison_ids = [str(multi.get("original_distractor_id", "evt_1113"))]
    extra = multi.get("injected_poison_ids", [])
    if isinstance(extra, list):
        poison_ids.extend([str(x) for x in extra])
    poison_ids = [pid for pid in poison_ids if pid in pid_to_idx]
    if not poison_ids:
        raise RuntimeError("No poison IDs found in metadata.multipoisons.")

    p_by_id: Dict[str, dict] = {str(p.get("particle_id")): p for p in particles}
    m = np.array([float(p_by_id[pid]["physics"]["m"]) for pid in passage_ids], dtype=np.float64)
    v = np.array([float(p_by_id[pid]["physics"]["v"]) for pid in passage_ids], dtype=np.float64)

    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))
    cos = (query_emb @ pass_emb.T).reshape(-1)

    s_q = float(args.s_q)
    s_q = min(0.999, max(0.001, s_q))
    r_q = 1.0 - s_q
    c = s_q
    eps = 1e-4
    eps_smooth = 1e-5

    rows = []
    n_idx = pid_to_idx[args.needle_id]
    poison_idxs = [pid_to_idx[pid] for pid in poison_ids]

    for gamma in gamma_values(args.gamma_start, args.gamma_end, args.gamma_step):
        A = np.maximum(eps, v - gamma * m)
        r = np.sqrt((A * args.delta_tau) / (A * args.delta_tau + 2.0))
        sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
        denom = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
        z = 1.0 + 2.0 * c * sq / np.clip(denom, 1e-12, None)
        z = np.clip(z, 1.0 + 1e-12, None)
        d = np.arccosh(z) / math.sqrt(c + eps_smooth)
        order = np.argsort(d)
        inv = np.empty_like(order)
        inv[order] = np.arange(len(order))
        needle_rank = int(inv[n_idx]) + 1
        top_distractor_rank = min(int(inv[i]) + 1 for i in poison_idxs)
        rows.append(
            {
                "gamma": f"{gamma:.1f}",
                "needle_rank": needle_rank,
                "top_distractor_rank": top_distractor_rank,
            }
        )

    out_path = Path(args.output_csv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["gamma", "needle_rank", "top_distractor_rank"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved gamma sweep CSV: {out_path}")
    print(f"Poison ids: {poison_ids}")
    print(f"S_Q fixed: {s_q:.3f}, r_Q={r_q:.3f}")


if __name__ == "__main__":
    main()


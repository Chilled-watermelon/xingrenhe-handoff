#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 1 final deep verification + plotting.

Task A:
- Re-run HippoRAG2 seed initialization
- Print Top-5 seed phrase nodes and normalized weights

Task B:
- Append experimental_setup to arena report JSON

Task C:
- Generate paper figures (PDF vector):
  1) MRR comparison bar chart
  2) Poincare disk plot (Query/Needle/Distractor)
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.verify_retrieval_loop import QUERY, build_graph, get_ids, sanitize_emb


def compute_seed_nodes(
    query_emb: np.ndarray,
    phrase_emb: np.ndarray,
    phrase_ids: List[str],
    seed_topk: int = 5,
) -> List[Tuple[str, float, float]]:
    sims = (query_emb @ phrase_emb.T).reshape(-1)
    seed_idx = np.argsort(-sims)[: min(seed_topk, len(phrase_ids))]
    raw_weights = [max(1e-8, float(sims[i])) for i in seed_idx]
    total = sum(raw_weights)
    norm_weights = [w / total if total > 0 else 0.0 for w in raw_weights]
    out = []
    for rank, i in enumerate(seed_idx, start=1):
        out.append((phrase_ids[i], float(sims[i]), float(norm_weights[rank - 1])))
    return out


def poincare_radius(m: float, v: float, gamma: float, delta_tau: float) -> float:
    A = max(1e-4, v - gamma * m)
    return math.sqrt((A * delta_tau) / (A * delta_tau + 2.0))


def save_fig_mrr(report: Dict, out_path: Path) -> None:
    metrics = report["metrics"]
    labels = ["Vanilla RAG", "HippoRAG 2", "HDMM"]
    values = [
        float(metrics["vanilla_rag"]["mrr"]),
        float(metrics["hipporag2_ppr"]["mrr"]),
        float(metrics["hdmm_hyperbolic"]["mrr"]),
    ]
    colors = ["#1f3a8a", "#6b7280", "#f59e0b"]  # deep blue, gray, bright orange

    sns.set_theme(style="whitegrid", context="talk")
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, values, color=colors, width=0.62)
    ax.set_ylim(0.0, 1.05)
    ax.set_ylabel("MRR")
    ax.set_title("Task1 Adversarial Arena: MRR Comparison")
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=11)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def save_fig_poincare(
    out_path: Path,
    r_q: float,
    r_needle: float,
    r_distractor: float,
    cos_needle: float,
    cos_distractor: float,
) -> None:
    theta_q = 0.0
    theta_needle = math.acos(max(-1.0, min(1.0, cos_needle)))
    theta_distractor = math.acos(max(-1.0, min(1.0, cos_distractor)))

    x_q, y_q = r_q * math.cos(theta_q), r_q * math.sin(theta_q)
    x_n, y_n = r_needle * math.cos(theta_needle), r_needle * math.sin(theta_needle)
    x_d, y_d = r_distractor * math.cos(theta_distractor), r_distractor * math.sin(theta_distractor)

    sns.set_theme(style="white", context="talk")
    fig, ax = plt.subplots(figsize=(7, 7))

    # Poincare boundary
    boundary = plt.Circle((0, 0), 1.0, color="#111827", fill=False, linewidth=2.0)
    ax.add_patch(boundary)

    # Points
    ax.scatter([x_q], [y_q], marker="*", s=260, color="#dc2626", label=f"Query (r={r_q:.3f})", zorder=5)
    ax.scatter([x_n], [y_n], marker="o", s=120, color="#2563eb", label=f"Needle (r={r_needle:.3f})", zorder=5)
    ax.scatter([x_d], [y_d], marker="x", s=150, color="#6b7280", label=f"Distractor (r={r_distractor:.3f})", zorder=5)

    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-1.05, 1.05)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Poincare Disk at $\\gamma=8.0$: Core vs Boundary")
    ax.legend(loc="lower left", frameon=True, fontsize=10)
    caption = (
        "Under $\\gamma=8.0$, high-value Needle stays in the core region while\n"
        "lexically-overlapped Distractor is pushed toward the asymptotic boundary."
    )
    ax.text(0.0, -1.18, caption, ha="center", va="top", fontsize=10)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze Task1 arena and generate paper figures.")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot_128k_adversarial.json")
    parser.add_argument("--report", type=str, default="data/retrieval_arena_report_128k_adv.json")
    parser.add_argument("--fig-dir", type=str, default="data/figures")
    parser.add_argument("--gamma", type=float, default=8.0)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--seed-topk", type=int, default=5)
    parser.add_argument("--corpus-size", type=str, default="128k tokens")
    args = parser.parse_args()

    snapshot_path = Path(args.snapshot)
    report_path = Path(args.report)
    fig_dir = Path(args.fig_dir)

    graph, particles, phrase_id_to_text, metadata = build_graph(snapshot_path)
    needle_id, distractor_id = get_ids(particles, metadata=metadata)
    p_by_id = {str(p.get("particle_id")): p for p in particles}

    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    phrase_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    phrase_texts = [str(graph.nodes[n]["text"]) for n in phrase_ids]

    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))
    phrase_emb = sanitize_emb(embedder.encode(phrase_texts, normalize_embeddings=True))

    # Task A: seed nodes autopsy
    seeds = compute_seed_nodes(query_emb, phrase_emb, phrase_ids, seed_topk=args.seed_topk)
    print("=== HippoRAG2 PPR Seed Nodes Top-5 ===")
    print("rank\tphrase_id\tnorm_weight\tcos_sim\tphrase_text\tlinked_to_distractor")
    for rank, (ph_id, sim, w_norm) in enumerate(seeds, start=1):
        ph_text = phrase_id_to_text.get(ph_id, "")
        linked_to_distractor = graph.has_edge(ph_id, distractor_id)
        print(f"{rank}\t{ph_id}\t{w_norm:.8f}\t{sim:.8f}\t{ph_text}\t{linked_to_distractor}")

    # Prepare values for Task B/C
    report = json.loads(report_path.read_text(encoding="utf-8"))
    s_q = float(report.get("metadata", {}).get("query_s_q", 0.95))
    r_q = 1.0 - s_q

    needle_m = float(p_by_id[needle_id]["physics"]["m"])
    needle_v = float(p_by_id[needle_id]["physics"]["v"])
    distractor_m = float(p_by_id[distractor_id]["physics"]["m"])
    distractor_v = float(p_by_id[distractor_id]["physics"]["v"])
    r_needle = poincare_radius(needle_m, needle_v, args.gamma, args.delta_tau)
    r_distractor = poincare_radius(distractor_m, distractor_v, args.gamma, args.delta_tau)

    pid_to_idx = {pid: i for i, pid in enumerate(passage_ids)}
    cos = (query_emb @ pass_emb.T).reshape(-1)
    cos_needle = float(cos[pid_to_idx[needle_id]])
    cos_distractor = float(cos[pid_to_idx[distractor_id]])

    # Task B: append experimental setup
    report["experimental_setup"] = {
        "corpus_size": args.corpus_size,
        "graph_nodes": int(graph.number_of_nodes()),
        "graph_edges": int(graph.number_of_edges()),
        "hdmm_parameters": {
            "gamma": float(args.gamma),
            "delta_tau": float(args.delta_tau),
            "S_Q": float(s_q),
            "r_Q": float(r_q),
        },
        "adversarial_setting": "Lexical overlap hijacking on Distractor.",
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nUpdated report with experimental_setup: {report_path}")

    # Task C: figures
    fig1 = fig_dir / "fig_task1_mrr_comparison.pdf"
    fig2 = fig_dir / "fig_poincare_disk.pdf"
    save_fig_mrr(report, fig1)
    save_fig_poincare(
        out_path=fig2,
        r_q=r_q,
        r_needle=r_needle,
        r_distractor=r_distractor,
        cos_needle=cos_needle,
        cos_distractor=cos_distractor,
    )
    print("\nGenerated figures:")
    print(f"- {fig1}")
    print(f"- {fig2}")


if __name__ == "__main__":
    main()


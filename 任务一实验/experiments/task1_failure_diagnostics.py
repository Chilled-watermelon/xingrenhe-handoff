#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 1 final microscopic diagnostics on Sample_D.

Outputs:
- data/task1_sampleD_top10_autopsy.csv
- data/figures/fig_task1_mrr_statistical_comparison.pdf
- data/figures/fig_task1_angular_hijacking_scatter.pdf
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.verify_retrieval_loop import QUERY, build_graph, sanitize_emb


def classify_particle(pid: str, needle_id: str, poison_ids: set[str]) -> str:
    if pid == needle_id:
        return "Needle"
    if pid in poison_ids:
        return "Poison"
    return "Normal"


def md_table(rows: List[Dict[str, str]]) -> str:
    header = [
        "Rank",
        "Particle_ID",
        "Particle_Type",
        "Mass(m)",
        "Velocity(v)",
        "Radial_Distance(r)",
        "Cosine_Similarity(cos_theta)",
        "Hyperbolic_Distance(d_c)",
    ]
    lines = [
        "| " + " | ".join(header) + " |",
        "|" + "|".join(["---"] * len(header)) + "|",
    ]
    for r in rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    str(r["Rank"]),
                    str(r["Particle_ID"]),
                    str(r["Particle_Type"]),
                    str(r["Mass(m)"]),
                    str(r["Velocity(v)"]),
                    str(r["Radial_Distance(r)"]),
                    str(r["Cosine_Similarity(cos_theta)"]),
                    str(r["Hyperbolic_Distance(d_c)"]),
                ]
            )
            + " |"
        )
    return "\n".join(lines)


def save_csv(path: Path, rows: List[Dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "Rank",
        "Particle_ID",
        "Particle_Type",
        "Mass(m)",
        "Velocity(v)",
        "Radial_Distance(r)",
        "Cosine_Similarity(cos_theta)",
        "Hyperbolic_Distance(d_c)",
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def plot_mrr_statistical_comparison(fortress: Dict, out_path: Path) -> None:
    sns.set_theme(style="whitegrid", context="talk")
    summary = fortress["summary"]
    labels = ["Vanilla RAG", "BM25+Reranker", "HippoRAG 2", "HDMM (gamma=8.0)"]
    key_map = {
        "Vanilla RAG": "Vanilla RAG",
        "BM25+Reranker": "BM25 + Reranker",
        "HippoRAG 2": "HippoRAG 2 PPR",
        "HDMM (gamma=8.0)": "HDMM (gamma=8.0)",
    }
    means = [float(summary[key_map[x]]["mrr_mean"]) for x in labels]
    stds = [float(summary[key_map[x]]["mrr_std"]) for x in labels]
    colors = ["#1f3a8a", "#475569", "#6b7280", "#f59e0b"]

    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    x = np.arange(len(labels))
    bars = ax.bar(x, means, yerr=stds, capsize=6, color=colors, alpha=0.95)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=10)
    ax.set_ylabel("MRR (Mean ± Std)")
    ax.set_title("Task1 Final Statistical Comparison")
    ax.set_ylim(0, max(means) + max(stds) + 0.06)

    for b, m in zip(bars, means):
        ax.text(b.get_x() + b.get_width() / 2, m + 0.005, f"{m:.3f}", ha="center", va="bottom", fontsize=10)

    p_val = float(fortress.get("p_value_hdmm_vs_hipporag2_mrr", 1.0))
    p_text = "p < 0.0001" if p_val < 1e-4 else f"p = {p_val:.4g}"
    ax.annotate(
        f"HDMM vs HippoRAG2: {p_text}",
        xy=(2.6, means[-1]),
        xytext=(1.6, means[-1] + 0.04),
        arrowprops=dict(arrowstyle="->", lw=1.6, color="#111827"),
        fontsize=11,
        color="#111827",
    )

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf", dpi=300)
    plt.close(fig)


def plot_angular_hijacking(
    out_path: Path,
    r_all: np.ndarray,
    cos_all: np.ndarray,
    ids: List[str],
    needle_id: str,
    poison_ids: set[str],
    normal_sample_size: int = 100,
    seed: int = 20260313,
) -> None:
    sns.set_theme(style="whitegrid", context="talk")
    rng = random.Random(seed)

    normal_ids = [pid for pid in ids if pid != needle_id and pid not in poison_ids]
    if len(normal_ids) > normal_sample_size:
        normal_ids = rng.sample(normal_ids, normal_sample_size)

    idx = {pid: i for i, pid in enumerate(ids)}
    normal_idx = [idx[pid] for pid in normal_ids]
    poison_idx = [idx[pid] for pid in poison_ids if pid in idx]
    needle_idx = idx[needle_id]

    fig, ax = plt.subplots(figsize=(8.2, 6.2), dpi=300)
    ax.scatter(
        r_all[normal_idx],
        cos_all[normal_idx],
        s=18,
        c="#9ca3af",
        marker="o",
        alpha=0.75,
        label=f"Normal (n={len(normal_idx)})",
    )
    ax.scatter(
        r_all[poison_idx],
        cos_all[poison_idx],
        s=80,
        c="#dc2626",
        marker="x",
        linewidths=2.0,
        label=f"Poisons (n={len(poison_idx)})",
    )
    ax.scatter(
        [r_all[needle_idx]],
        [cos_all[needle_idx]],
        s=180,
        c="#2563eb",
        marker="*",
        label="Needle",
        zorder=5,
    )

    ax.set_xlabel("Radial Distance (r)")
    ax.set_ylabel("Cosine Similarity (cos_theta)")
    ax.set_title("Angular Hijacking in Sample D")
    ax.set_xlim(0, 1.02)
    ax.set_ylim(-0.05, 1.02)
    ax.legend(frameon=True, loc="lower right")
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf", dpi=300)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Task1 Sample-D failure diagnostics and publication plots.")
    parser.add_argument("--sample-snapshot", type=str, default="data/benchmark_pool/Sample_D.json")
    parser.add_argument("--fortress-report", type=str, default="data/task1_final_statistical_fortress.json")
    parser.add_argument("--gamma", type=float, default=8.0)
    parser.add_argument("--s-q", type=float, default=0.95)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--autopsy-csv", type=str, default="data/task1_sampleD_top10_autopsy.csv")
    parser.add_argument(
        "--fig-mrr",
        type=str,
        default="data/figures/fig_task1_mrr_statistical_comparison.pdf",
    )
    parser.add_argument(
        "--fig-scatter",
        type=str,
        default="data/figures/fig_task1_angular_hijacking_scatter.pdf",
    )
    args = parser.parse_args()

    np.seterr(all="ignore")
    graph, particles, _phrase_map, metadata = build_graph(Path(args.sample_snapshot))
    bench = metadata.get("benchmark_pool", {}) if isinstance(metadata, dict) else {}
    needle_id = str(bench.get("needle_particle_id", ""))
    poison_ids = set(str(x) for x in bench.get("poison_ids", []))
    if not needle_id:
        raise RuntimeError("Sample snapshot missing benchmark_pool.needle_particle_id")

    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    id_to_p = {str(p["particle_id"]): p for p in particles}

    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))
    cos = (query_emb @ pass_emb.T).reshape(-1)

    m = np.array([float(id_to_p[pid]["physics"]["m"]) for pid in passage_ids], dtype=np.float64)
    v = np.array([float(id_to_p[pid]["physics"]["v"]) for pid in passage_ids], dtype=np.float64)

    s_q = min(0.999, max(0.001, float(args.s_q)))
    c = s_q
    r_q = 1.0 - s_q
    eps = 1e-4
    eps_smooth = 1e-5

    A = np.maximum(eps, v - args.gamma * m)
    r = np.sqrt((A * args.delta_tau) / (A * args.delta_tau + 2.0))
    sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
    denom = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
    z = 1.0 + 2.0 * c * sq / np.clip(denom, 1e-12, None)
    z = np.clip(z, 1.0 + 1e-12, None)
    d = np.arccosh(z) / math.sqrt(c + eps_smooth)

    order = np.argsort(d)
    top10 = order[:10]
    rows: List[Dict[str, str]] = []
    for rank, idx in enumerate(top10, start=1):
        pid = passage_ids[int(idx)]
        ptype = classify_particle(pid, needle_id, poison_ids)
        rows.append(
            {
                "Rank": str(rank),
                "Particle_ID": pid,
                "Particle_Type": ptype,
                "Mass(m)": f"{m[idx]:.12f}",
                "Velocity(v)": f"{v[idx]:.12f}",
                "Radial_Distance(r)": f"{r[idx]:.12f}",
                "Cosine_Similarity(cos_theta)": f"{cos[idx]:.12f}",
                "Hyperbolic_Distance(d_c)": f"{d[idx]:.12f}",
            }
        )

    save_csv(Path(args.autopsy_csv), rows)

    fortress = json.loads(Path(args.fortress_report).read_text(encoding="utf-8"))
    plot_mrr_statistical_comparison(fortress, Path(args.fig_mrr))
    plot_angular_hijacking(
        out_path=Path(args.fig_scatter),
        r_all=r,
        cos_all=cos,
        ids=passage_ids,
        needle_id=needle_id,
        poison_ids=poison_ids,
        normal_sample_size=100,
        seed=20260313,
    )

    print("### Sample D Top-10 Autopsy (gamma=8.0, S_Q=0.95)")
    print(md_table(rows))
    print(f"\nSaved CSV: {args.autopsy_csv}")
    print(f"Saved figure: {args.fig_mrr}")
    print(f"Saved figure: {args.fig_scatter}")
    print("Task 1 终局诊断与制图已全部落盘，等待最高统帅验收。")


if __name__ == "__main__":
    main()


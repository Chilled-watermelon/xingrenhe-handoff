#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 4/5 final statistics + p-value + plots.

Inputs:
- data/task1_matrix_raw_results.json

Outputs:
- data/task1_final_statistical_fortress.json
- data/figures/fig_task1_box_plot.pdf
- data/figures/fig_gamma_distribution.pdf
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from scipy.stats import ttest_ind


def mean_std(vals: List[float]) -> Dict[str, float]:
    arr = np.array(vals, dtype=np.float64)
    return {"mean": float(np.mean(arr)), "std": float(np.std(arr, ddof=0))}


def extract_metric(samples: List[Dict], model_key: str, metric_key: str) -> List[float]:
    return [float(s["metrics"][model_key][metric_key]) for s in samples]


def build_markdown_table(summary: Dict[str, Dict[str, float]]) -> str:
    lines = [
        "| Model | Hit@1 (Mean±Std) | Hit@5 (Mean±Std) | MRR (Mean±Std) | Poison Infiltration (Mean±Std) |",
        "|---|---:|---:|---:|---:|",
    ]
    for model, vals in summary.items():
        lines.append(
            f"| {model} | "
            f"{vals['hit1_mean']:.3f}±{vals['hit1_std']:.3f} | "
            f"{vals['hit5_mean']:.3f}±{vals['hit5_std']:.3f} | "
            f"{vals['mrr_mean']:.3f}±{vals['mrr_std']:.3f} | "
            f"{vals['poison_ratio_mean']:.3f}±{vals['poison_ratio_std']:.3f} |"
        )
    return "\n".join(lines)


def save_boxplot(samples: List[Dict], out_path: Path) -> None:
    sns.set_theme(style="whitegrid", context="talk")
    labels = ["Vanilla RAG", "BM25+Reranker", "HippoRAG2 PPR", "HDMM (gamma=8.0)"]
    series = [
        extract_metric(samples, "vanilla_rag", "mrr"),
        extract_metric(samples, "bm25_reranker", "mrr"),
        extract_metric(samples, "hipporag2_ppr", "mrr"),
        extract_metric(samples, "hdmm_fixed_gamma8", "mrr"),
    ]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.boxplot(series, labels=labels, showmeans=True)
    ax.set_ylabel("MRR")
    ax.set_title("Task1 Final: MRR Distribution Across 5 Adversarial Samples")
    plt.xticks(rotation=12)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def save_gamma_distribution(samples: List[Dict], out_path: Path) -> None:
    sns.set_theme(style="whitegrid", context="talk")
    fig, ax = plt.subplots(figsize=(9, 4.8))

    y_labels = []
    for i, s in enumerate(samples):
        y = i + 1
        name = s["sample_name"]
        y_labels.append(name)
        intervals = s["hdmm_auto_sweep"]["hit1_gamma_intervals"]
        if intervals:
            for st, ed in intervals:
                ax.plot([st, ed], [y, y], color="#2563eb", linewidth=5, solid_capstyle="round")
        else:
            ax.plot([np.nan], [y], color="#6b7280")
        ax.scatter([8.0], [y], marker="|", s=220, color="#dc2626", zorder=4)

    ax.set_xlabel("Gamma")
    ax.set_yticks(range(1, len(samples) + 1))
    ax.set_yticklabels(y_labels)
    ax.set_title("Effective Hit@1 Gamma Intervals per Sample (red mark = 8.0)")
    ax.set_xlim(5.0, 12.0)
    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, format="pdf")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute final Task1 statistical fortress report.")
    parser.add_argument("--input", type=str, default="data/task1_matrix_raw_results.json")
    parser.add_argument("--output", type=str, default="data/task1_final_statistical_fortress.json")
    parser.add_argument("--boxplot", type=str, default="data/figures/fig_task1_box_plot.pdf")
    parser.add_argument("--gamma-fig", type=str, default="data/figures/fig_gamma_distribution.pdf")
    args = parser.parse_args()

    raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
    samples = raw.get("samples", [])
    if not isinstance(samples, list) or not samples:
        raise RuntimeError("No samples found in matrix raw results.")

    model_keys = [
        ("vanilla_rag", "Vanilla RAG"),
        ("bm25_reranker", "BM25 + Reranker"),
        ("hipporag2_ppr", "HippoRAG 2 PPR"),
        ("hdmm_fixed_gamma8", "HDMM (gamma=8.0)"),
    ]

    summary: Dict[str, Dict[str, float]] = {}
    for key, name in model_keys:
        hit1 = extract_metric(samples, key, "hit@1")
        hit5 = extract_metric(samples, key, "hit@5")
        mrr = extract_metric(samples, key, "mrr")
        poison_ratio = extract_metric(samples, key, "poison_in_top3_ratio")
        h1 = mean_std(hit1)
        h5 = mean_std(hit5)
        mr = mean_std(mrr)
        pr = mean_std(poison_ratio)
        summary[name] = {
            "hit1_mean": h1["mean"],
            "hit1_std": h1["std"],
            "hit5_mean": h5["mean"],
            "hit5_std": h5["std"],
            "mrr_mean": mr["mean"],
            "mrr_std": mr["std"],
            "poison_ratio_mean": pr["mean"],
            "poison_ratio_std": pr["std"],
        }

    # P-value: HDMM vs HippoRAG2 on MRR
    hdmm_mrr = np.array(extract_metric(samples, "hdmm_fixed_gamma8", "mrr"), dtype=np.float64)
    ppr_mrr = np.array(extract_metric(samples, "hipporag2_ppr", "mrr"), dtype=np.float64)
    t_stat, p_value = ttest_ind(hdmm_mrr, ppr_mrr, equal_var=False)

    # gamma stability: success rate of fixed gamma=8.0 hit@1
    gamma8_hits = extract_metric(samples, "hdmm_fixed_gamma8", "hit@1")
    gamma_stability = float(np.mean(np.array(gamma8_hits, dtype=np.float64)))

    final = {
        "metadata": raw.get("metadata", {}),
        "n_samples": len(samples),
        "summary": summary,
        "p_value_hdmm_vs_hipporag2_mrr": float(p_value),
        "t_stat_hdmm_vs_hipporag2_mrr": float(t_stat),
        "gamma_stability_success_rate_at_8_0": gamma_stability,
        "samples": samples,
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding="utf-8")

    save_boxplot(samples, Path(args.boxplot))
    save_gamma_distribution(samples, Path(args.gamma_fig))

    table_md = build_markdown_table(summary)
    print("=== Task1 Final Statistical Summary ===")
    print(table_md)
    print(f"\nP-value (HDMM vs HippoRAG2 MRR): {p_value:.8f}")
    print(f"Gamma stability @8.0 (Hit@1 success rate): {gamma_stability:.3f}")
    print(f"Saved final report: {out_path}")
    print(f"Saved figure: {args.boxplot}")
    print(f"Saved figure: {args.gamma_fig}")


if __name__ == "__main__":
    main()


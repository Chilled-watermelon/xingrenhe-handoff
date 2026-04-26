#!/usr/bin/env python3
"""Plot disease-bin bar charts for HDMM main-text figures.

Owner       : #2b-PW (Paper Writer 2 / figures owner)
Created     : 2026-04-18 18:15
Spec source : docs/plans/2026-04-18-disease-narrative-v0.md v1 §3.1, §3.2, §3.4
Coords      : docs/coords/agents_alignment_2026-04-18.md §6 #2b-PW W2 K6-3
Notes       : This script is the figure side of the K6 closure.
              It consumes per-bin csv files produced by #3-EA (LongMemEval
              question_type bins) and #4-EB (multi-hop n_supporting bins)
              and renders 3-color (PPR / H2-proxy / HDMM) bar charts with
              delta annotations on top of each HDMM bar.

CLI
---
    python experiments/plot_disease_bins.py --bench longmem
    python experiments/plot_disease_bins.py --bench multihop --multihop-bench all
    python experiments/plot_disease_bins.py --bench longmem --mode demo

Inputs (real mode, when csv is available)
-----------------------------------------
    longmem  : data/figures/memory/longmem_question_type_bins.csv
               schema columns required:
                 bin_label    : str   (one of LongMemEval question_type values)
                 PPR_R2       : float (Recall@2 for PPR)
                 H2_R2        : float (Recall@2 for HippoRAG2-style proxy)
                 HDMM_R2      : float (Recall@2 for HDMM)
                 n_questions  : int   (count, used for sanity check & error bar)

    multihop : data/figures/multihop/multihop_n_supporting_bins.csv
               schema columns required:
                 bin_label    : str   (one of {"2", "3", "4", "5+"})
                 bench        : str   (one of {"musique", "2wiki", "hotpot"})
                 PPR_R5       : float
                 H2_R5        : float
                 HDMM_R5      : float
                 n_questions  : int

Outputs
-------
    HDMM_NeurIPS_2026/figures/fig_disease_bins.png            (longmem)
    HDMM_NeurIPS_2026/figures/fig_disease_bins_multihop.png   (multihop, all 3 benches)

Visual spec (disease v1 §3.4)
-----------------------------
    PPR       = grey         (#7f7f7f)
    H2-proxy  = light blue   (#a6c8e0)
    HDMM      = dark blue    (#1f4e79)
    Delta annotation on HDMM bar : "+0.234" or "-0.060" (vs PPR), 2-decimal precision
    No title (disease v1 prefers caption-only)
    Y-axis   : Recall@k, fixed [0, 1.0]
    X-axis   : bin label, rotated 30 degrees if longmem (long names)
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parent.parent

LONGMEM_CSV = PROJECT_ROOT / "data" / "figures" / "memory" / "longmem_question_type_bins.csv"
MULTIHOP_CSV = PROJECT_ROOT / "data" / "figures" / "multihop" / "multihop_n_supporting_bins.csv"

OUT_DIR = PROJECT_ROOT / "HDMM_NeurIPS_2026" / "figures"
OUT_LONGMEM = OUT_DIR / "fig_disease_bins.png"
OUT_MULTIHOP = OUT_DIR / "fig_disease_bins_multihop.png"

COLOR_PPR = "#7f7f7f"
COLOR_H2 = "#a6c8e0"
COLOR_HDMM = "#1f4e79"

LONGMEM_TYPE_ORDER = [
    "single-session-user",
    "single-session-assistant",
    "single-session-preference",
    "multi-session",
    "temporal-reasoning",
    "knowledge-update",
]
MULTIHOP_BIN_ORDER = ["2", "3", "4", "5+"]
MULTIHOP_BENCH_ORDER = ["musique", "2wiki", "hotpot"]


def _read_csv_rows(path: Path) -> List[Dict[str, str]]:
    with path.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def _ensure_outdir() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)


def _render_bars(
    bin_labels: List[str],
    ppr: List[float],
    h2: List[float],
    hdmm: List[float],
    out_path: Path,
    *,
    y_label: str,
    x_label: str,
    label_rotation: int = 0,
    width_per_bin: float = 1.4,
    figsize: Tuple[float, float] | None = None,
) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    n_bins = len(bin_labels)
    if figsize is None:
        figsize = (max(6.0, n_bins * width_per_bin), 4.2)

    fig, ax = plt.subplots(figsize=figsize)
    x = np.arange(n_bins)
    w = 0.27

    bars_ppr = ax.bar(x - w, ppr, width=w, color=COLOR_PPR, label="PPR")
    bars_h2 = ax.bar(x, h2, width=w, color=COLOR_H2, label="H2-proxy")
    bars_hdmm = ax.bar(x + w, hdmm, width=w, color=COLOR_HDMM, label="HDMM")

    for i, (h_val, p_val) in enumerate(zip(hdmm, ppr)):
        delta = h_val - p_val
        sign = "+" if delta >= 0 else ""
        ax.text(
            x[i] + w,
            h_val + 0.012,
            f"{sign}{delta:.3f}",
            ha="center",
            va="bottom",
            fontsize=8,
            color=COLOR_HDMM,
            fontweight="bold",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(bin_labels, rotation=label_rotation, ha="right" if label_rotation else "center")
    ax.set_xlabel(x_label, fontsize=10)
    ax.set_ylabel(y_label, fontsize=10)
    ax.set_ylim(0.0, 1.0)
    ax.legend(loc="upper right", fontsize=9, frameon=False)
    ax.grid(axis="y", alpha=0.25, linestyle="--")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(out_path, dpi=200)
    plt.close(fig)


def plot_longmem(rows: List[Dict[str, str]]) -> None:
    by_label = {row["bin_label"]: row for row in rows}

    bin_labels: List[str] = []
    ppr: List[float] = []
    h2: List[float] = []
    hdmm: List[float] = []

    for label in LONGMEM_TYPE_ORDER:
        row = by_label.get(label)
        if row is None:
            print(f"[WARN] longmem bin_label '{label}' missing from csv; skipping.", file=sys.stderr)
            continue
        bin_labels.append(label)
        ppr.append(float(row["PPR_R2"]))
        h2.append(float(row["H2_R2"]))
        hdmm.append(float(row["HDMM_R2"]))

    if not bin_labels:
        sys.exit("[ERROR] longmem csv produced 0 plottable bins; check bin_label values.")

    _render_bars(
        bin_labels=bin_labels,
        ppr=ppr,
        h2=h2,
        hdmm=hdmm,
        out_path=OUT_LONGMEM,
        y_label="Recall@2 (postgt)",
        x_label="LongMemEval question_type",
        label_rotation=30,
    )
    print(f"[OK] wrote {OUT_LONGMEM}")


def plot_multihop(rows: List[Dict[str, str]], bench_filter: str = "all") -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    benches = MULTIHOP_BENCH_ORDER if bench_filter == "all" else [bench_filter]
    fig, axes = plt.subplots(1, len(benches), figsize=(5.0 * len(benches), 4.2), sharey=True)
    if len(benches) == 1:
        axes = [axes]

    for ax, bench in zip(axes, benches):
        bench_rows = [r for r in rows if r.get("bench") == bench]
        by_label = {r["bin_label"]: r for r in bench_rows}

        bin_labels: List[str] = []
        ppr: List[float] = []
        h2: List[float] = []
        hdmm: List[float] = []
        for label in MULTIHOP_BIN_ORDER:
            row = by_label.get(label)
            if row is None:
                print(f"[WARN] multihop[{bench}] bin '{label}' missing; skipping.", file=sys.stderr)
                continue
            bin_labels.append(label)
            ppr.append(float(row["PPR_R5"]))
            h2.append(float(row["H2_R5"]))
            hdmm.append(float(row["HDMM_R5"]))

        if not bin_labels:
            ax.text(0.5, 0.5, f"no data\n({bench})", ha="center", va="center", transform=ax.transAxes)
            ax.set_title(bench, fontsize=10)
            continue

        x = np.arange(len(bin_labels))
        w = 0.27
        ax.bar(x - w, ppr, width=w, color=COLOR_PPR, label="PPR")
        ax.bar(x, h2, width=w, color=COLOR_H2, label="H2-proxy")
        ax.bar(x + w, hdmm, width=w, color=COLOR_HDMM, label="HDMM")

        for i, (h_val, p_val) in enumerate(zip(hdmm, ppr)):
            delta = h_val - p_val
            sign = "+" if delta >= 0 else ""
            ax.text(
                x[i] + w,
                h_val + 0.012,
                f"{sign}{delta:.3f}",
                ha="center",
                va="bottom",
                fontsize=8,
                color=COLOR_HDMM,
                fontweight="bold",
            )

        ax.set_xticks(x)
        ax.set_xticklabels(bin_labels)
        ax.set_xlabel("n_supporting", fontsize=10)
        ax.set_title(bench, fontsize=10)
        ax.set_ylim(0.0, 1.0)
        ax.grid(axis="y", alpha=0.25, linestyle="--")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if ax is axes[0]:
            ax.set_ylabel("Recall@5", fontsize=10)
        if ax is axes[-1]:
            ax.legend(loc="upper right", fontsize=9, frameon=False)

    fig.tight_layout()
    fig.savefig(OUT_MULTIHOP, dpi=200)
    plt.close(fig)
    print(f"[OK] wrote {OUT_MULTIHOP}")


def _write_demo_longmem_csv(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["bin_label", "PPR_R2", "H2_R2", "HDMM_R2", "n_questions"])
        demo_rows = [
            ("single-session-user", 0.180, 0.220, 0.300, 60),
            ("single-session-assistant", 0.150, 0.190, 0.250, 50),
            ("single-session-preference", 0.110, 0.140, 0.190, 45),
            ("multi-session", 0.060, 0.090, 0.260, 80),
            ("temporal-reasoning", 0.045, 0.078, 0.245, 70),
            ("knowledge-update", 0.038, 0.069, 0.235, 55),
        ]
        for r in demo_rows:
            writer.writerow(r)


def _write_demo_multihop_csv(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["bin_label", "bench", "PPR_R5", "H2_R5", "HDMM_R5", "n_questions"])
        demo_rows = []
        for bench, base in [("musique", 0.10), ("2wiki", 0.30), ("hotpot", 0.40)]:
            for i, label in enumerate(MULTIHOP_BIN_ORDER):
                step = 0.05 * i
                ppr = round(base + step * 0.4, 3)
                h2 = round(base + step * 0.7, 3)
                hdmm = round(base + step * 1.6 + 0.10, 3)
                demo_rows.append((label, bench, ppr, h2, hdmm, 200 - i * 20))
        for r in demo_rows:
            writer.writerow(r)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--bench", choices=["longmem", "multihop"], required=True, help="Which figure to plot.")
    parser.add_argument(
        "--multihop-bench",
        choices=["all", "musique", "2wiki", "hotpot"],
        default="all",
        help="When --bench multihop, which sub-bench to render (default: all).",
    )
    parser.add_argument(
        "--mode",
        choices=["real", "demo"],
        default="real",
        help=(
            "real: read csv from data/figures/{memory|multihop}/. "
            "demo: synthesize a placeholder csv with plausible numbers and render — "
            "for sanity-checking the pipeline before #3-EA / #4-EB land their csvs."
        ),
    )
    args = parser.parse_args()

    _ensure_outdir()

    if args.bench == "longmem":
        csv_path = LONGMEM_CSV
        if args.mode == "demo":
            _write_demo_longmem_csv(csv_path)
            print(f"[demo] wrote synthesized csv to {csv_path}")
        if not csv_path.exists():
            sys.exit(
                f"[ERROR] {csv_path} does not exist. Either rerun with --mode demo, "
                "or wait for #3-EA to land it (handshake jsonl ts=2026-04-18T17:52)."
            )
        rows = _read_csv_rows(csv_path)
        plot_longmem(rows)
    else:
        csv_path = MULTIHOP_CSV
        if args.mode == "demo":
            _write_demo_multihop_csv(csv_path)
            print(f"[demo] wrote synthesized csv to {csv_path}")
        if not csv_path.exists():
            sys.exit(
                f"[ERROR] {csv_path} does not exist. Either rerun with --mode demo, "
                "or wait for #4-EB to land it (handshake jsonl ts=2026-04-18T17:54)."
            )
        rows = _read_csv_rows(csv_path)
        plot_multihop(rows, bench_filter=args.multihop_bench)


if __name__ == "__main__":
    main()

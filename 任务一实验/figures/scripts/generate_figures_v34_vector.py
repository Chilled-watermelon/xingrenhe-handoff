#!/usr/bin/env python3
"""Generate deterministic vector-style Figures 2--4.

The goal is to replace low-resolution stochastic image outputs with
publication-ready, reproducible diagrams that share the same visual language as
Figure 1.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.path import Path as MplPath


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "paper" / "figures"

COLORS = {
    "navy": "#183A5A",
    "blue": "#2F6FAD",
    "blue_light": "#DCEAF7",
    "teal": "#2A9D8F",
    "teal_light": "#CDEFEA",
    "slate": "#5F6F7A",
    "slate_light": "#EEF2F5",
    "grid": "#C8D0D7",
    "amber": "#D99A2B",
    "amber_light": "#F8E4B4",
    "red": "#B94A48",
    "red_light": "#F3D6D5",
    "green": "#1F8A70",
}


def setup(figsize=(17.2, 9.6), dpi=320):
    plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})
    fig = plt.figure(figsize=figsize, dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return fig, ax


def save(fig, stem: str):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    png = OUT_DIR / f"{stem}.png"
    pdf = OUT_DIR / f"{stem}.pdf"
    fig.savefig(png, dpi=320, facecolor="white")
    fig.savefig(pdf, facecolor="white")
    plt.close(fig)
    print(png)
    print(pdf)


def box(ax, xy, w, h, text, fc, ec=None, fontsize=12, weight="normal", color=None, radius=0.02, lw=1.5):
    patch = patches.FancyBboxPatch(
        xy,
        w,
        h,
        boxstyle=f"round,pad=0.012,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec or COLORS["navy"],
        linewidth=lw,
    )
    ax.add_patch(patch)
    if color is None:
        color = "white" if fc in (COLORS["navy"], COLORS["blue"], COLORS["teal"], COLORS["red"]) else COLORS["navy"]
    ax.text(
        xy[0] + w / 2,
        xy[1] + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight=weight,
        color=color,
        linespacing=1.08,
    )
    return patch


def arrow(ax, start, end, color=None, lw=1.8, rad=0.0, dashed=False):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle="-|>",
            color=color or COLORS["navy"],
            lw=lw,
            linestyle=(0, (4, 3)) if dashed else "solid",
            shrinkA=2,
            shrinkB=2,
            connectionstyle=f"arc3,rad={rad}",
        ),
    )


def panel_title(ax, x, label, title):
    ax.text(x - 0.13, 0.92, label, ha="left", va="center", fontsize=21, fontweight="bold")
    ax.text(x, 0.92, title, ha="center", va="center", fontsize=18, fontweight="bold")


def draw_figure2():
    fig, ax = setup()
    for x in [0.335, 0.665]:
        ax.plot([x, x], [0.11, 0.88], color=COLORS["grid"], lw=1.2)

    panel_title(ax, 0.17, "A", "Similarity / PPR\ncan miss value")
    box(ax, (0.035, 0.45), 0.08, 0.11, "Query\nq", COLORS["blue"], fontsize=13, weight="bold")
    box(ax, (0.205, 0.60), 0.095, 0.12, "stale\nsimilar\ndistractor", COLORS["red_light"], COLORS["red"], fontsize=11, weight="bold")
    box(ax, (0.205, 0.30), 0.095, 0.14, "needed\nhigh-value\nsupport", COLORS["teal"], COLORS["teal"], fontsize=11, weight="bold")
    arrow(ax, (0.115, 0.51), (0.205, 0.66), COLORS["red"], lw=1.6, dashed=True)
    arrow(ax, (0.115, 0.49), (0.205, 0.37), COLORS["slate"], lw=1.3, dashed=True)
    ax.text(0.145, 0.62, "semantic\nmatch", fontsize=11, color=COLORS["red"], ha="center")
    ax.text(0.145, 0.33, "missed\nsupport", fontsize=11, color=COLORS["slate"], ha="center")

    panel_title(ax, 0.50, "B", "Memory state\nupdate")
    box(ax, (0.40, 0.64), 0.20, 0.09, r"value $m_i$", COLORS["blue"], fontsize=14, weight="bold")
    box(ax, (0.40, 0.47), 0.20, 0.09, r"retention $r_i(t)$", COLORS["amber_light"], COLORS["amber"], fontsize=14, weight="bold")
    box(ax, (0.40, 0.30), 0.20, 0.09, "availability state", COLORS["teal"], fontsize=13, weight="bold")
    arrow(ax, (0.50, 0.64), (0.50, 0.56), COLORS["navy"])
    arrow(ax, (0.50, 0.47), (0.50, 0.39), COLORS["navy"])

    panel_title(ax, 0.83, "C", "Geodesic rank\nrecovers support")
    disk = patches.Circle((0.835, 0.55), 0.165, facecolor="#DDE6EE", edgecolor=COLORS["slate"], lw=1.6)
    ax.add_patch(disk)
    q = (0.815, 0.54)
    support = (0.895, 0.43)
    distractor = (0.755, 0.65)
    ax.plot(*q, "o", color=COLORS["blue"], ms=8)
    ax.plot(*support, "o", color=COLORS["teal"], ms=8)
    ax.plot(*distractor, "o", color=COLORS["red"], ms=8)
    path_short = MplPath([q, (0.84, 0.48), support], [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3])
    path_long = MplPath([q, (0.90, 0.70), distractor], [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3])
    ax.add_patch(patches.PathPatch(path_short, edgecolor=COLORS["blue"], lw=2.4, facecolor="none"))
    ax.add_patch(patches.PathPatch(path_long, edgecolor=COLORS["red"], lw=2.0, facecolor="none"))
    ax.text(q[0] - 0.03, q[1], "q", fontsize=13, color=COLORS["navy"], fontweight="bold")
    ax.text(support[0] + 0.012, support[1] - 0.02, "support", fontsize=11)
    ax.text(distractor[0] - 0.07, distractor[1] + 0.02, "distractor", fontsize=11)
    ax.text(0.875, 0.68, "longer path", fontsize=9.5, color=COLORS["red"])
    ax.text(0.85, 0.47, "shorter path", fontsize=9.5, color=COLORS["blue"])
    box(ax, (0.74, 0.18), 0.20, 0.045, "#1 high-value support", COLORS["blue"], fontsize=11, weight="bold")
    box(ax, (0.74, 0.12), 0.20, 0.045, "#2 stale distractor", COLORS["red"], fontsize=11, weight="bold")

    save(fig, "figure2_failure_regime_mechanism_v34_vector")


def draw_figure3():
    fig, ax = setup()
    ax.text(0.50, 0.94, "Evidence Boundary Map", ha="center", fontsize=24, fontweight="bold", color=COLORS["navy"])
    ax.text(0.50, 0.89, "Core claim is narrow; supporting rows diagnose scope; boundary rows prevent overclaiming.", ha="center", fontsize=14, color=COLORS["slate"])

    # Three clean tiers reduce the clutter of the earlier ring layout while
    # preserving the same claim-boundary semantics.
    tiers = [
        (0.64, 0.54, 0.20, COLORS["blue_light"], COLORS["blue"], "Core evidence"),
        (0.58, 0.34, 0.17, COLORS["teal_light"], COLORS["teal"], "Diagnostic support"),
        (0.58, 0.16, 0.16, "#F6EEE1", COLORS["amber"], "Boundary / limitation"),
    ]
    for x, y, h, fc, ec, label in tiers:
        patch = patches.FancyBboxPatch(
            (0.08, y),
            0.84,
            h,
            boxstyle="round,pad=0.012,rounding_size=0.025",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.8,
            alpha=0.92,
        )
        ax.add_patch(patch)
        ax.text(0.115, y + h - 0.035, label, ha="left", va="center", fontsize=15, fontweight="bold", color=ec)

    box(ax, (0.41, 0.655), 0.18, 0.07, "Amygdala claim\nvalue -> retention -> geodesic", COLORS["navy"], fontsize=11.5, weight="bold")
    core_items = [
        (0.16, 0.59, "LongMemEval\n(postgt)"),
        (0.31, 0.59, "R@2 / R@4\ngains"),
        (0.61, 0.59, "module\nablations"),
        (0.76, 0.59, "PPR-miss\nrecovery"),
        (0.46, 0.545, "score-margin\ntraces"),
    ]
    for x, y, t in core_items:
        box(ax, (x - 0.06, y - 0.035), 0.12, 0.07, t, "white", COLORS["blue"], fontsize=10.5, color=COLORS["navy"])

    diag_items = [
        (0.22, 0.415, "multi-hop\nretrieval fidelity"),
        (0.42, 0.415, "LaMP-QA\nslice audit"),
        (0.62, 0.415, "scorer\nrobustness"),
        (0.78, 0.415, "LoCoMo\nextension"),
    ]
    for x, y, t in diag_items:
        box(ax, (x - 0.065, y - 0.035), 0.13, 0.07, t, COLORS["teal_light"], COLORS["teal"], fontsize=10.5, color=COLORS["navy"])

    bound_items = [
        (0.20, 0.225, "not a broad\nleaderboard claim"),
        (0.40, 0.225, "not a replacement\nclaim"),
        (0.60, 0.225, "Mem0\nboundary"),
        (0.80, 0.225, "revision =\nsafety hook"),
    ]
    for x, y, t in bound_items:
        box(ax, (x - 0.07, y - 0.035), 0.14, 0.07, t, COLORS["slate_light"], COLORS["slate"], fontsize=10.5, color=COLORS["navy"])

    ax.text(0.50, 0.07, "Rows are not averaged into a single leaderboard score.", ha="center", fontsize=12.5, color=COLORS["slate"])
    save(fig, "figure3_evidence_boundary_map_v34_vector")


def draw_figure4():
    fig, ax = setup()
    ax.text(0.26, 0.88, "Allowed", ha="center", fontsize=26, fontweight="bold", color=COLORS["blue"])
    ax.text(0.74, 0.88, "Blocked", ha="center", fontsize=26, fontweight="bold", color=COLORS["red"])

    # Allowed flow
    box(ax, (0.08, 0.72), 0.32, 0.075, "600-char memory snippet", COLORS["blue_light"], COLORS["blue"], fontsize=16, weight="bold", color=COLORS["navy"])
    box(ax, (0.12, 0.60), 0.24, 0.065, "memory-only metadata", COLORS["teal_light"], COLORS["teal"], fontsize=13, weight="bold", color=COLORS["navy"])
    box(ax, (0.08, 0.45), 0.32, 0.08, "one-time value scorer", "white", COLORS["blue"], fontsize=16, weight="bold", color=COLORS["blue"])
    box(ax, (0.13, 0.31), 0.22, 0.07, r"value snapshot $m_i$", COLORS["teal_light"], COLORS["teal"], fontsize=15, weight="bold", color=COLORS["navy"])
    box(ax, (0.10, 0.18), 0.28, 0.065, "retrieval runs reuse snapshot", "white", COLORS["blue"], fontsize=14, weight="bold", color=COLORS["navy"])
    arrow(ax, (0.24, 0.72), (0.24, 0.665), COLORS["blue"])
    arrow(ax, (0.24, 0.60), (0.24, 0.53), COLORS["blue"])
    arrow(ax, (0.24, 0.45), (0.24, 0.38), COLORS["blue"])
    arrow(ax, (0.24, 0.31), (0.24, 0.245), COLORS["blue"])

    blocked = ["test question", "answer", "gold support IDs", "retrieved candidates", "metric feedback"]
    y0 = 0.74
    for idx, text in enumerate(blocked):
        y = y0 - idx * 0.12
        box(ax, (0.61, y), 0.28, 0.065, text, COLORS["red_light"], COLORS["red"], fontsize=15, weight="bold", color=COLORS["navy"])
        ax.add_patch(patches.Circle((0.585, y + 0.033), radius=0.025, facecolor="white", edgecolor=COLORS["red"], lw=2.2))
        ax.plot([0.57, 0.60], [y + 0.018, y + 0.048], color=COLORS["red"], lw=2.0)

    ax.plot([0.50, 0.50], [0.15, 0.82], color=COLORS["grid"], lw=1.2)
    box(ax, (0.13, 0.065), 0.32, 0.07, "No query/gold/metric access\nduring value annotation", COLORS["slate_light"], COLORS["slate"], fontsize=13, weight="bold", color=COLORS["navy"])
    box(ax, (0.56, 0.065), 0.38, 0.07, "No retrieval-time LLM call\nafter snapshot", COLORS["slate_light"], COLORS["slate"], fontsize=13, weight="bold", color=COLORS["navy"])
    save(fig, "figure4_value_scorer_safety_v34_vector")


def main():
    draw_figure2()
    draw_figure3()
    draw_figure4()


if __name__ == "__main__":
    main()

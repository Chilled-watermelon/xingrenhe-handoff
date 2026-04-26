#!/usr/bin/env python3
"""Generate a deterministic vector-style Figure 1 architecture diagram.

This script avoids paid image-generation calls. It reconstructs the best
single-thread iteration concept as a publication-ready, high-resolution figure.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.path import Path as MplPath


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "paper" / "figures"
PNG_OUT = OUT_DIR / "figure1_architecture_v33_vector.png"
PDF_OUT = OUT_DIR / "figure1_architecture_v33_vector.pdf"


COLORS = {
    "navy": "#183A5A",
    "blue": "#2F6FAD",
    "light_blue": "#DCEAF7",
    "teal": "#2A9D8F",
    "teal_light": "#CDEFEA",
    "slate": "#5F6F7A",
    "slate_light": "#EEF2F5",
    "amber": "#D99A2B",
    "amber_light": "#F8E4B4",
    "red": "#B94A48",
    "red_light": "#F3D6D5",
    "grid": "#C8D0D7",
}


def box(ax, xy, w, h, text, fc, ec=None, fontsize=13, weight="normal", radius=0.03):
    patch = patches.FancyBboxPatch(
        xy,
        w,
        h,
        boxstyle=f"round,pad=0.012,rounding_size={radius}",
        linewidth=1.6,
        facecolor=fc,
        edgecolor=ec or COLORS["navy"],
    )
    ax.add_patch(patch)
    ax.text(
        xy[0] + w / 2,
        xy[1] + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        color=COLORS["navy"] if fc not in (COLORS["navy"], COLORS["blue"], COLORS["teal"]) else "white",
        fontweight=weight,
        linespacing=1.1,
    )
    return patch


def arrow(ax, start, end, color=None, lw=1.8, style="-|>", connectionstyle="arc3,rad=0"):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle=style,
            color=color or COLORS["navy"],
            lw=lw,
            shrinkA=2,
            shrinkB=2,
            connectionstyle=connectionstyle,
        ),
    )


def dashed_arrow(ax, start, end, color=None, lw=1.4, rad=0.0):
    ax.annotate(
        "",
        xy=end,
        xytext=start,
        arrowprops=dict(
            arrowstyle="-|>",
            color=color or COLORS["amber"],
            lw=lw,
            linestyle=(0, (4, 3)),
            shrinkA=2,
            shrinkB=2,
            connectionstyle=f"arc3,rad={rad}",
        ),
    )


def title(ax, x, text):
    ax.text(x, 0.93, text, ha="center", va="center", fontsize=17, fontweight="bold", color="#111111")


def draw_stage_separators(ax):
    for x in [0.25, 0.43, 0.75]:
        ax.plot([x, x], [0.14, 0.90], color=COLORS["grid"], lw=1.3)


def draw_query_stage(ax):
    title(ax, 0.125, "Query & Dense Seeds")
    box(ax, (0.025, 0.50), 0.065, 0.085, r"$q$", COLORS["blue"], fontsize=18, weight="bold")
    pool = patches.FancyBboxPatch(
        (0.125, 0.34),
        0.105,
        0.32,
        boxstyle="round,pad=0.018,rounding_size=0.02",
        linewidth=1.5,
        facecolor=COLORS["slate_light"],
        edgecolor=COLORS["slate"],
    )
    ax.add_patch(pool)
    ax.text(0.178, 0.69, "seed pool", ha="center", va="center", fontsize=11, color=COLORS["slate"])
    box(ax, (0.138, 0.515), 0.08, 0.115, "stale\nsimilar\ndistractor", COLORS["red_light"], COLORS["red"], fontsize=11, weight="bold")
    box(ax, (0.138, 0.35), 0.08, 0.14, "needed\nhigh-value\nsupport", COLORS["teal"], COLORS["teal"], fontsize=10.5, weight="bold")
    arrow(ax, (0.09, 0.542), (0.125, 0.52))


def draw_state_stage(ax):
    title(ax, 0.34, "Dynamic Memory State")
    outer = patches.FancyBboxPatch(
        (0.295, 0.28),
        0.09,
        0.45,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        linewidth=1.6,
        facecolor=COLORS["navy"],
        edgecolor=COLORS["navy"],
    )
    ax.add_patch(outer)
    ax.text(0.34, 0.695, r"$z_i$", ha="center", va="center", fontsize=16, color="white", fontweight="bold")
    fields = [(r"$x_i$", 0.60), (r"$e_i$", 0.51), (r"$t_i$", 0.42), (r"$m_i$", 0.33), (r"$r_i(t)$", 0.24)]
    for txt, y in fields:
        box(ax, (0.315, y), 0.05, 0.055, txt, COLORS["light_blue"], COLORS["light_blue"], fontsize=13, weight="bold", radius=0.012)
    arrow(ax, (0.235, 0.50), (0.295, 0.50), COLORS["slate"], lw=1.5)


def draw_mechanism_stage(ax):
    title(ax, 0.59, "Value -> Retention -> Availability")
    box(ax, (0.465, 0.45), 0.06, 0.08, r"$m_i$", COLORS["navy"], fontsize=16, weight="bold")
    box(ax, (0.565, 0.45), 0.065, 0.08, r"$r_i(t)$", COLORS["teal"], fontsize=15, weight="bold")
    box(ax, (0.665, 0.45), 0.075, 0.08, "available\nstate", COLORS["teal"], fontsize=10, weight="bold")
    arrow(ax, (0.525, 0.49), (0.565, 0.49), COLORS["navy"])
    arrow(ax, (0.63, 0.49), (0.665, 0.49), COLORS["navy"])
    ax.text(0.57, 0.59, "valuable facts\nstay reachable", ha="center", va="center", fontsize=11, color=COLORS["slate"])
    ax.text(0.58, 0.36, "stale facts\ndrift outward", ha="center", va="center", fontsize=11, color=COLORS["slate"])
    box(ax, (0.515, 0.70), 0.155, 0.048, "optional conflict revision", COLORS["amber_light"], COLORS["amber"], fontsize=10.5)
    dashed_arrow(ax, (0.535, 0.70), (0.50, 0.53), COLORS["amber"], rad=0.25)
    dashed_arrow(ax, (0.66, 0.70), (0.705, 0.53), COLORS["amber"], rad=-0.25)


def draw_rank_stage(ax):
    title(ax, 0.875, "Geodesic Rank")
    disk = patches.Circle((0.875, 0.58), 0.12, facecolor="#DDE6EE", edgecolor=COLORS["slate"], lw=1.6)
    ax.add_patch(disk)
    q = (0.86, 0.57)
    s = (0.915, 0.65)
    d = (0.845, 0.48)
    ax.plot(*q, marker="o", ms=7, color=COLORS["blue"])
    ax.plot(*s, marker="o", ms=7, color=COLORS["teal"])
    ax.plot(*d, marker="o", ms=7, color=COLORS["red"])
    path1 = MplPath([q, (0.875, 0.63), s], [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3])
    path2 = MplPath([q, (0.86, 0.51), d], [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3])
    ax.add_patch(patches.PathPatch(path1, lw=2.2, edgecolor=COLORS["blue"], facecolor="none"))
    ax.add_patch(patches.PathPatch(path2, lw=2.2, edgecolor=COLORS["red"], facecolor="none"))
    ax.text(q[0] - 0.03, q[1] + 0.01, r"$q$", fontsize=13, color=COLORS["navy"], fontweight="bold")
    ax.text(s[0] + 0.01, s[1] + 0.015, r"support $i$", fontsize=12)
    ax.text(d[0] - 0.06, d[1] - 0.04, r"distractor $j$", fontsize=12)
    ax.text(0.875, 0.36, "rank list:", ha="center", fontsize=12.5, fontweight="bold")
    box(ax, (0.785, 0.31), 0.18, 0.045, "#1  needed support", COLORS["blue"], COLORS["blue"], fontsize=11.5, weight="bold", radius=0.012)
    box(ax, (0.785, 0.255), 0.18, 0.045, "#2  stale distractor", COLORS["red"], COLORS["red"], fontsize=11.5, weight="bold", radius=0.012)
    ax.text(0.875, 0.17, r"$S_{\mathrm{LME}}(q,i)=-d_{\mathrm{geom}}(i,q)$", ha="center", fontsize=16.5, color="#111111")
    arrow(ax, (0.74, 0.49), (0.755, 0.49), COLORS["slate"], lw=1.5)


def draw_side_lane(ax):
    lane = patches.FancyBboxPatch(
        (0.045, 0.045),
        0.91,
        0.045,
        boxstyle="round,pad=0.01,rounding_size=0.01",
        linewidth=1.0,
        facecolor="#F3F5F7",
        edgecolor=COLORS["grid"],
    )
    ax.add_patch(lane)
    ax.text(0.50, 0.067, "PPR / graph diffusion: baseline + audit", ha="center", va="center", fontsize=12, color=COLORS["slate"])


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "dejavusans",
    })
    fig = plt.figure(figsize=(17.2, 9.6), dpi=320)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    draw_stage_separators(ax)
    draw_query_stage(ax)
    draw_state_stage(ax)
    draw_mechanism_stage(ax)
    draw_rank_stage(ax)
    draw_side_lane(ax)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(PNG_OUT, dpi=320, facecolor="white")
    fig.savefig(PDF_OUT, facecolor="white")
    print(PNG_OUT)
    print(PDF_OUT)


if __name__ == "__main__":
    main()

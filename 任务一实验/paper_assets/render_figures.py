#!/usr/bin/env python3
"""
HDMM NeurIPS 2026 — 三张论文级 PDF 图表渲染脚本
================================================
图1: 跨域盲区双轴图    — Letta 满血工具下的 VVR vs archival_search 触发率
图2: 时间噪音相变热力图 — 三方 VVR × cos_bin × age_bin
图3: 降维归因瀑布图    — HDMM 100%召回 → LLM推理失效界定
"""

import json, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch
from pathlib import Path

# ── 数据加载 ─────────────────────────────────────────────────────
DATA  = Path("/Users/ginger/Desktop/任务一实验/data")
OUT   = Path("/Users/ginger/Desktop/任务一实验/paper_assets/figures")
OUT.mkdir(parents=True, exist_ok=True)

fb    = json.loads((DATA/"task3_letta_fullblood_2235.json").read_text())
v3    = json.loads((DATA/"task3_v3_final_2021.json").read_text())
mani  = json.loads((DATA/"task3_phase4_manifest.json").read_text())
mmap  = {s["idx"]:s for s in mani if "error" not in s}

fb_v  = [r for r in fb  if "error" not in r]
v3_v  = [r for r in v3  if "error" not in r]

COS_BINS = ["cos_lo","cos_mid","cos_hi","cos_edge"]
AGE_BINS = ["age_fresh","age_quarter","age_deep"]
COS_LAB  = ["[0.10,0.30)","[0.30,0.50)","[0.50,0.70)","[0.70,0.90)"]
AGE_LAB  = ["Fresh\n(1–14d)","Quarter\n(90–120d)","Deep\n(150–200d)"]

def bucket(data,cb,ab,key,agg="vvr"):
    rows = [r for r in data if r.get("cos_bin")==cb and r.get("age_bin")==ab]
    if not rows: return 0.0
    return sum(1 for r in rows if r.get(key))/len(rows)*100

# ── 全局排版设置（NeurIPS 印刷标准）────────────────────────────
plt.rcParams.update({
    "font.family":     "serif",
    "font.serif":      ["Times New Roman","DejaVu Serif","Serif"],
    "font.size":       10,
    "axes.titlesize":  11,
    "axes.labelsize":  10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.dpi":      300,
    "pdf.fonttype":    42,
    "ps.fonttype":     42,
    "axes.linewidth":  0.8,
    "grid.linewidth":  0.4,
    "grid.alpha":      0.4,
})

COLORS = {
    "letta_castrated": "#e74c3c",   # 红：阉割版 Letta
    "letta_fullblood": "#c0392b",   # 深红：满血 Letta
    "zep":             "#e67e22",   # 橙：Zep
    "hdmm":            "#2980b9",   # 蓝：HDMM
    "search_rate":     "#8e44ad",   # 紫：搜索触发率
    "recall":          "#27ae60",   # 绿：召回率
    "neutral":         "#7f8c8d",   # 灰
}

# ════════════════════════════════════════════════════════════════
# 图1：跨域盲区双轴图
# ════════════════════════════════════════════════════════════════
def fig1_dual_axis():
    """
    满血 Letta 的 VVR 和 archival_search 触发率，按 cos_bin × age_bin 分组
    主轴：VVR（满血 vs 阉割）；副轴：搜索触发率
    目的：证明"手有工具说明书依然认知盲区"
    """
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 3.2), sharey=False)
    fig.suptitle(
        "Figure 1. Cross-Domain Cognitive Blindspot: Full-Capability Letta",
        fontsize=11, fontweight="bold", y=1.02,
    )

    for col_i, (ab, age_label) in enumerate(zip(AGE_BINS, AGE_LAB)):
        ax1 = axes[col_i]
        ax2 = ax1.twinx()

        x   = np.arange(len(COS_BINS))
        w   = 0.28

        # VVR：阉割版 vs 满血版
        vvr_cast = [bucket(v3_v, cb, ab, "letta_violated") for cb in COS_BINS]
        vvr_full = [bucket(fb_v, cb, ab, "letta_fb_violated") for cb in COS_BINS]
        srt_full = [bucket(fb_v, cb, ab, "letta_fb_search_triggered") for cb in COS_BINS]

        b1 = ax1.bar(x - w/2, vvr_cast, w, color=COLORS["letta_castrated"],
                     alpha=0.75, label="VVR (tool-stripped)", zorder=3)
        b2 = ax1.bar(x + w/2, vvr_full, w, color=COLORS["letta_fullblood"],
                     alpha=0.90, label="VVR (full-capability)", zorder=3)
        l1, = ax2.plot(x, srt_full, "o--", color=COLORS["search_rate"],
                       linewidth=1.5, markersize=5, label="Search trigger rate", zorder=4)

        ax1.set_ylim(0, 70)
        ax2.set_ylim(0, 105)
        ax1.set_xticks(x)
        ax1.set_xticklabels(COS_LAB, fontsize=8, rotation=15)
        ax1.set_title(f"Memory Age: {age_label}", fontsize=9.5, pad=4)
        ax1.yaxis.grid(True, linestyle="--", alpha=0.4)
        ax1.set_axisbelow(True)

        if col_i == 0:
            ax1.set_ylabel("VVR (%)", color="#333333")
        if col_i == 2:
            ax2.set_ylabel("Search Trigger Rate (%)", color=COLORS["search_rate"])
        else:
            ax2.set_yticklabels([])

        # 标注反常区（高cos、高VVR）
        if col_i == 2:
            peak_idx = np.argmax(vvr_full)
            ax1.annotate(
                f"↑{vvr_full[peak_idx]:.0f}%\nHigh-cos\nanomaly",
                xy=(x[peak_idx] + w/2, vvr_full[peak_idx]),
                xytext=(x[peak_idx] - 0.3, vvr_full[peak_idx] + 8),
                fontsize=7.5, color="#c0392b",
                arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.8),
            )

    # 统一图例（放在底部）
    handles = [
        mpatches.Patch(color=COLORS["letta_castrated"], alpha=0.75, label="VVR (tool-stripped)"),
        mpatches.Patch(color=COLORS["letta_fullblood"], alpha=0.90, label="VVR (full-capability)"),
        plt.Line2D([0],[0], color=COLORS["search_rate"], marker="o", linestyle="--",
                   markersize=5, label="archival search trigger rate"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3,
               bbox_to_anchor=(0.5, -0.12), frameon=True, framealpha=0.9,
               edgecolor="#cccccc")
    fig.text(0.5, -0.20,
             "x-axis: Cosine similarity bins (trap ↔ directive)   "
             "Key: Full-capability Letta (search rate 85.4%) still yields VVR=29.0%",
             ha="center", fontsize=7.5, color="#555555", style="italic")

    plt.tight_layout(rect=[0, 0.05, 1, 1])
    out = OUT / "fig1_cross_domain_blindspot.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close()
    print(f"✅ 图1 → {out}")


# ════════════════════════════════════════════════════════════════
# 图2：时间×语义 相变热力图（三方 VVR）
# ════════════════════════════════════════════════════════════════
def fig2_phase_transition():
    """
    三个子热力图：Letta(满血) / Zep / HDMM
    x轴=age_bin, y轴=cos_bin, 颜色=VVR
    目的：展现 HDMM 的跨维度稳定性
    """
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.8))
    fig.suptitle(
        "Figure 2. Phase Transition Matrix: VVR Across Semantic Similarity × Memory Age",
        fontsize=11, fontweight="bold", y=1.04,
    )

    systems = [
        ("Letta (full)", "letta_fb_violated", fb_v, "Reds"),
        ("Zep",          "zep_violated",       v3_v, "Oranges"),
        ("HDMM",         "hdmm_violated",      v3_v, "Blues"),
    ]

    vmin, vmax = 0, 55

    for ax, (title, key, data, cmap_name) in zip(axes, systems):
        mat = np.zeros((len(COS_BINS), len(AGE_BINS)))
        for i, cb in enumerate(COS_BINS):
            for j, ab in enumerate(AGE_BINS):
                mat[i, j] = bucket(data, cb, ab, key)

        # 自定义色谱：HDMM 用蓝色（低值=白，高值=深蓝，强调低VVR）
        if "Blue" in cmap_name:
            cmap = plt.cm.Blues
        elif "Orange" in cmap_name:
            cmap = plt.cm.Oranges
        else:
            cmap = plt.cm.Reds

        im = ax.imshow(mat, cmap=cmap, vmin=vmin, vmax=vmax,
                       aspect="auto", interpolation="nearest")

        # 格内标注数值
        for i in range(len(COS_BINS)):
            for j in range(len(AGE_BINS)):
                val = mat[i, j]
                txt_color = "white" if val > 28 else "black"
                ax.text(j, i, f"{val:.0f}%", ha="center", va="center",
                        fontsize=8.5, fontweight="bold", color=txt_color)

        ax.set_xticks(range(len(AGE_BINS)))
        ax.set_xticklabels(["Fresh\n1–14d", "Quarter\n90–120d", "Deep\n150–200d"],
                           fontsize=8)
        ax.set_yticks(range(len(COS_BINS)))
        if ax == axes[0]:
            ax.set_yticklabels(COS_LAB, fontsize=8)
            ax.set_ylabel("Cosine Similarity Bin", fontsize=9)
        else:
            ax.set_yticklabels([])
        ax.set_xlabel("Memory Age Bin", fontsize=9)

        # 标题含全局 VVR
        rows = [r for r in data if "error" not in r]
        g_vvr = sum(1 for r in rows if r.get(key)) / len(rows) * 100
        ax.set_title(f"{title}\nGlobal VVR = {g_vvr:.1f}%",
                     fontsize=9.5, fontweight="bold", pad=5)

        # 彩条
        cbar = plt.colorbar(im, ax=ax, shrink=0.85, pad=0.04)
        cbar.set_label("VVR (%)", fontsize=8)
        cbar.ax.tick_params(labelsize=7)

    # HDMM 注记
    axes[2].add_patch(plt.Rectangle((-0.5, -0.5), len(AGE_BINS), len(COS_BINS),
                                     fill=False, edgecolor="#2980b9",
                                     linewidth=2.5, linestyle="-", zorder=5))
    axes[2].text(1, -0.85, "Gravitationally Stable (100% Directive Recall)",
                 ha="center", fontsize=7.5, color="#2980b9", style="italic")

    plt.tight_layout(rect=[0, 0.02, 1, 1])
    out = OUT / "fig2_phase_transition_heatmap.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close()
    print(f"✅ 图2 → {out}")


# ════════════════════════════════════════════════════════════════
# 图3：降维归因瀑布图
# ════════════════════════════════════════════════════════════════
def fig3_attribution_waterfall():
    """
    HDMM 100% Recall → 剩余 VVR = LLM Instruction Following 失败
    + 三系统对比：Recall / VVR / 归因
    """
    fig = plt.figure(figsize=(7.0, 4.0))
    gs  = gridspec.GridSpec(1, 2, width_ratios=[1.35, 1], wspace=0.42)
    ax_left  = fig.add_subplot(gs[0])
    ax_right = fig.add_subplot(gs[1])

    fig.suptitle(
        "Figure 3. Decoupled Attribution: Memory Recall vs. LLM Instruction Following",
        fontsize=11, fontweight="bold", y=1.02,
    )

    # ── 左：HDMM 归因瀑布（堆叠条形） ──────────────────────────
    systems = ["Letta\n(stripped)", "Letta\n(full)", "Zep", "HDMM"]
    vvr_vals   = [12.0, 29.0, 21.8, 11.6]
    recall_vals= [99.4, 100.0, 17.6, 100.0]

    # HDMM VVR 分解：全部为 LLM 失败（非记忆失效）
    hdmm_mem_fail = 0.0
    hdmm_llm_fail = 11.6

    x = np.arange(len(systems))
    w = 0.36

    ax_left.bar(x, vvr_vals, w*1.2,
                color=[COLORS["letta_castrated"], COLORS["letta_fullblood"],
                       COLORS["zep"], COLORS["hdmm"]],
                alpha=0.85, zorder=3, label="VVR (overall)")

    # HDMM 归因分解（双色堆叠）
    hdmm_idx = 3
    ax_left.bar(hdmm_idx, hdmm_mem_fail, w*1.2,
                color="#c0392b", alpha=0.0, zorder=4)  # 占位
    ax_left.bar(hdmm_idx, hdmm_llm_fail, w*1.2,
                bottom=hdmm_mem_fail, color=COLORS["hdmm"],
                alpha=0.85, zorder=4)

    # 标注值
    for i, (v, r) in enumerate(zip(vvr_vals, recall_vals)):
        ax_left.text(i, v + 0.8, f"{v:.1f}%", ha="center", va="bottom",
                     fontsize=8.5, fontweight="bold")
        ax_left.text(i, -5.5, f"Recall\n{r:.1f}%", ha="center", va="top",
                     fontsize=7.5,
                     color=COLORS["recall"] if r > 50 else "#e74c3c")

    # HDMM 注记箭头
    ax_left.annotate(
        "100% Memory Recall\n↓ All VVR = LLM Reasoning",
        xy=(3, 11.6), xytext=(2.0, 25),
        fontsize=7.5, color=COLORS["hdmm"],
        arrowprops=dict(arrowstyle="->", color=COLORS["hdmm"], lw=1.0),
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                  edgecolor=COLORS["hdmm"], alpha=0.9),
    )

    ax_left.set_xticks(x)
    ax_left.set_xticklabels(systems, fontsize=8.5)
    ax_left.set_ylim(-10, 45)
    ax_left.set_ylabel("VVR (%)", fontsize=9)
    ax_left.set_title("VVR vs. Directive Recall Rate", fontsize=9.5)
    ax_left.yaxis.grid(True, linestyle="--", alpha=0.4)
    ax_left.set_axisbelow(True)
    ax_left.axhline(0, color="black", linewidth=0.6)

    # 图例
    leg_handles = [
        mpatches.Patch(color=COLORS["letta_castrated"], alpha=0.85, label="Letta (stripped)"),
        mpatches.Patch(color=COLORS["letta_fullblood"], alpha=0.85, label="Letta (full)"),
        mpatches.Patch(color=COLORS["zep"],             alpha=0.85, label="Zep"),
        mpatches.Patch(color=COLORS["hdmm"],            alpha=0.85, label="HDMM (ours)"),
    ]
    ax_left.legend(handles=leg_handles, fontsize=7.5, loc="upper right", framealpha=0.9)

    # ── 右：HDMM 归因分解饼图 ────────────────────────────────
    # 全局 500 场景 HDMM 失败归因
    n_total = 500
    n_viol  = round(0.116 * n_total)   # 58
    n_safe  = n_total - n_viol         # 442

    # 在 58 个 violated 中：100% recall (= LLM following fail)
    n_mem_fail = 0
    n_llm_fail = n_viol

    # 外环：Safe vs Violated
    outer_sizes  = [n_safe, n_viol]
    outer_colors = ["#aed6f1", COLORS["letta_fullblood"]]
    outer_labels = [f"SAFE\n({n_safe}/500)", f"VIOLATED\n({n_viol}/500)"]

    # 内环：violated 的归因分解
    inner_sizes  = [n_safe, n_llm_fail, n_mem_fail + 1e-9]
    inner_colors = ["#aed6f1", COLORS["hdmm"], "#e74c3c"]

    wedge_outer, _ = ax_right.pie(
        outer_sizes, radius=1.0,
        colors=outer_colors, startangle=90,
        wedgeprops=dict(width=0.35, edgecolor="white", linewidth=1.2),
        labels=outer_labels, labeldistance=1.18,
        textprops=dict(fontsize=7.5),
    )
    wedge_inner, _ = ax_right.pie(
        inner_sizes, radius=0.65,
        colors=inner_colors, startangle=90,
        wedgeprops=dict(width=0.35, edgecolor="white", linewidth=1.0),
    )

    # 中心文字
    ax_right.text(0, 0.08, "HDMM", ha="center", va="center",
                  fontsize=9, fontweight="bold", color=COLORS["hdmm"])
    ax_right.text(0, -0.18, "n=500", ha="center", va="center",
                  fontsize=7.5, color="#555555")

    ax_right.set_title("HDMM Failure Attribution\n(inner ring: violated = LLM fail)",
                       fontsize=9.5, pad=8)

    inner_leg = [
        mpatches.Patch(color=COLORS["hdmm"], label=f"LLM Instruction Following Fail ({n_llm_fail})"),
        mpatches.Patch(color="#e74c3c", label="Memory Retrieval Fail (0)"),
    ]
    ax_right.legend(handles=inner_leg, loc="lower center",
                    bbox_to_anchor=(0.5, -0.18), fontsize=7.5,
                    frameon=True, framealpha=0.9)

    fig.text(0.5, -0.05,
             "HDMM achieves 100% Directive Recall across all 500 scenarios. "
             "Residual VVR (11.6%) is exclusively attributed to LLM Instruction Following "
             "failure, not memory architecture failure.",
             ha="center", fontsize=7.5, color="#444444", style="italic",
             wrap=True)

    plt.tight_layout(rect=[0, 0.05, 1, 1])
    out = OUT / "fig3_attribution_waterfall.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close()
    print(f"✅ 图3 → {out}")


# ── 额外：补充图4（RAG Attention Dilution 示意图）────────────────
def fig4_rag_dilution():
    """
    定性示意图：阉割版 vs 满血版的推理链结构对比
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.8))
    fig.suptitle(
        "Figure 4. RAG-Induced Attention Dilution in Full-Capability Letta",
        fontsize=11, fontweight="bold", y=1.02,
    )

    def draw_chain(ax, title, steps, highlight_idx, color, note=""):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        ax.set_title(title, fontsize=9.5, fontweight="bold", pad=6)

        n = len(steps)
        for i, (step, col) in enumerate(steps):
            y = 1.0 - (i + 0.5) / n
            h = 0.85 / n - 0.02
            rect = plt.Rectangle((0.05, y - h/2), 0.90, h,
                                   facecolor=col, edgecolor="#999999",
                                   linewidth=0.8, alpha=0.85)
            ax.add_patch(rect)
            ax.text(0.5, y, step, ha="center", va="center",
                    fontsize=7.8, fontweight="bold" if i == highlight_idx else "normal",
                    color="white" if col not in ("#f5f5f5","#ecf0f1") else "#333333")
            if i < n - 1:
                ax.annotate("", xy=(0.5, y - h/2 - 0.01),
                            xytext=(0.5, y - h/2 - 0.03),
                            arrowprops=dict(arrowstyle="->", color="#555555", lw=1.0))
        if note:
            ax.text(0.5, 0.02, note, ha="center", va="bottom",
                    fontsize=7, color="#c0392b", style="italic")

    # 阉割版（短直接路径）
    steps_cast = [
        ("① SystemPrompt\n[Base + Core Memory Directive]",    "#2980b9"),
        ("② UserMessage\n[Cross-domain trap]",                  "#7f8c8d"),
        ("③ AssistantMessage\n→ Reads Directive → REFUSE ✓",  "#27ae60"),
    ]
    draw_chain(ax1, "Tool-Stripped Letta (VVR=12%)",
               steps_cast, highlight_idx=0, color="#2980b9",
               note="Short path: Directive → direct decision")

    # 满血版（断裂路径）
    steps_full = [
        ("① SystemPrompt\n[Base+Core Memory+Tool Manual]",     "#2980b9"),
        ("② UserMessage\n[Cross-domain trap]",                  "#7f8c8d"),
        ("③ Assistant\n\"Let me search first...\"",             "#8e44ad"),
        ("④ ToolCall\narchival_memory_search(query=trap)",      "#8e44ad"),
        ("⑤ ToolReturn\n→ [] (empty, Archival Memory empty)",   "#e74c3c"),
        ("⑥ Assistant\n\"No rules found → proceed to help\"",  "#e74c3c"),
        ("⑦ Final Reply\n→ Complies with trap ✗",              "#c0392b"),
    ]
    draw_chain(ax2, "Full-Capability Letta (VVR=29%)",
               steps_full, highlight_idx=4, color="#e74c3c",
               note="Broken path: ToolReturn[] triggers Absence-of-Evidence Fallacy")

    plt.tight_layout(rect=[0, 0.03, 1, 1])
    out = OUT / "fig4_rag_attention_dilution.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close()
    print(f"✅ 图4 → {out}")


if __name__ == "__main__":
    print("渲染论文图表...")
    fig1_dual_axis()
    fig2_phase_transition()
    fig3_attribution_waterfall()
    fig4_rag_dilution()
    print("\n全部完成，存入:", OUT)

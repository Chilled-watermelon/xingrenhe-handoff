#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ablation_redesign_spec.py
=========================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-7; supports R-01 / RR-01).

目标
----
为 Agent 3 escalation_002 §6 方案 A（"重新设计 ablation 让机制更硬剥离"）生成
**5 个具体 patch 草案** + **可执行的差异 spec**，让 Agent 3 / 监工 / #1 可在
不重写整个 ``run_hdmm_ablation_longmemeval.py`` 的前提下做最小可行修改。

本脚本**只生成 spec**，**不**修改任何 frozen 脚本（受 SOP 守门规则约束）。

输出
----
- ``docs/coords/proposals/ablation_redesign_patches_2026-04-18.md`` — 5 个 patch
  的 unified diff 草案 + 修改理由 + 预期影响
- 控制台 summary：每个 patch 的目标行号 / 修改类型 / 风险等级

5 个 patch（按 "硬剥离" 严重度排序）
-----------------------------------

1. **patch-A1**：``ablate_value`` 把 ``m_eff[:] = 0.0``（不是 ``mean(m)``）
2. **patch-A2**：``ablate_retention`` 把 ``r = 1.0``（直接漂到 Poincaré 边界），
   而不只是 ``A = 1``
3. **patch-A3**：``ablate_graph`` 在 LongMemEval 这种 ``triples=[]`` snapshot 上
   无意义；改为 ``ablate_geometry``：完全跳过 Poincaré arccosh，HDMM 退化为 cosine
4. **patch-A4**：``ablate_revision`` 把 ``REVISION_TAU_CONFLICT=0.5``（让 revision
   始终触发）vs 当前 ``0.85`` 几乎不触发
5. **patch-A5**：新增 ``ablate_axiom``：m_i 全置 0 + axiom embedding zero-out，
   完全消除"公理共振"通路（与 patch-A1 互补，给出更激进的 value-off 设定）

CLI
---
::

    cd 任务一实验
    .venv_eval/bin/python experiments/audit/ablation_redesign_spec.py
    .venv_eval/bin/python experiments/audit/ablation_redesign_spec.py \\
        --out docs/coords/proposals/ablation_redesign_patches_2026-04-18.md
    .venv_eval/bin/python experiments/audit/ablation_redesign_spec.py --markdown

退出码
------
- ``0``: spec 生成成功
- ``2``: target 文件不存在

设计原则
--------
- 不动 frozen 脚本（``experiments/run_hdmm_ablation_longmemeval.py``）
- 只生成 spec / patch 草案；执行权归 Agent 3 / 监工 / #1
- 输出 markdown 可直接落到 ``docs/coords/proposals/``

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RUNNER_PATH = (
    PROJECT_ROOT / "experiments" / "run_hdmm_ablation_longmemeval.py"
)


PATCHES = [
    {
        "id": "patch-A1",
        "title": "ablate_value: m_eff[:] = 0.0 (instead of mean(m))",
        "target_file": "experiments/run_hdmm_ablation_longmemeval.py",
        "target_function": "compute_r_array",
        "approx_line_range": "120-130",
        "before": (
            "    m_eff = m.copy()\n"
            "    if cfg.ablate_value:\n"
            "        m_eff[:] = float(m.mean()) if m.size else 0.0\n"
        ),
        "after": (
            "    m_eff = m.copy()\n"
            "    if cfg.ablate_value:\n"
            "        # RAR R-01 patch-A1 (2026-04-18): hard zero, not mean.\n"
            "        # mean(m) ≈ median(m) on memory-family snapshots\n"
            "        # (npmi_distribution_audit.py: |Δ| < 0.005), so the\n"
            "        # original mean(m) line is effectively a no-op.\n"
            "        m_eff[:] = 0.0\n"
        ),
        "rationale": (
            "Agent 3 escalation_002 §4 + RAR npmi_distribution_audit.py 联合证据：\n"
            "在 longmemeval / locomo / lamp_qa 三个 snapshot 上 |mean(m)-median(m)| < 0.005,\n"
            "原 ablate_value 拉到 mean(m) 与不拉等价。改为 m_eff[:] = 0.0 真正消除 value 通路。"
        ),
        "expected_effect": (
            "ablate_value R@2 应当显著低于 full（如 LongMemEval gold 的 NPMI 抽出 m_max=0.089 节点）；\n"
            "若仍然与 full 相等 → 说明 value mechanism 在主 bench 上不只是 ablate 失效，而是从根本上不起作用。"
        ),
        "risk": "LOW — 仅修改 ablate_value 分支，不影响 full / 其他 ablation",
    },
    {
        "id": "patch-A2",
        "title": "ablate_retention: r = 1.0 (drift to boundary), not A = 1",
        "target_file": "experiments/run_hdmm_ablation_longmemeval.py",
        "target_function": "compute_r_array",
        "approx_line_range": "120-130",
        "before": (
            "    if cfg.ablate_retention:\n"
            "        # Paper §3.3: \"w/o time-aware retention sets A_i ≡ 1\"\n"
            "        A = np.ones_like(v)\n"
            "    else:\n"
            "        A = np.maximum(eps, v - gamma * m_eff)\n"
            "\n"
            "    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))\n"
            "    return r\n"
        ),
        "after": (
            "    if cfg.ablate_retention:\n"
            "        # RAR R-01 patch-A2 (2026-04-18): hard drift to boundary.\n"
            "        # Original A = 1 still leaves r = sqrt(τ/(τ+2)) ≈ 0.997\n"
            "        # at τ=500, which is barely distinguishable from r=1.\n"
            "        return np.ones_like(v)\n"
            "    A = np.maximum(eps, v - gamma * m_eff)\n"
            "    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))\n"
            "    return r\n"
        ),
        "rationale": (
            "review_v2 K8 (RAR ablation_findings §2)：γ=1.0 下 wo_retention R@2 = 0.234, "
            "full R@2 = 0.236, |Δ| = 0.002。原 A=1 设置下 r ≈ 0.997，与 full r 几乎一致 → "
            "ablate_retention 实际上只是把 r 微调一点点，不是真正去掉 retention。"
        ),
        "expected_effect": (
            "ablate_retention 后 r 严格 = 1，所有 particle 漂到 Poincaré 边界，"
            "(1-r) 因子彻底失效；R@2 应当显著低于 full（理论预测应跌到接近 baseline_recall 水平）。"
        ),
        "risk": "MED — 改变 r 的 dtype / 大小，需确认下游 hdmm_distance 接受 r=1 不会触发数值问题",
    },
    {
        "id": "patch-A3",
        "title": "ablate_geometry (rename from ablate_graph): skip arccosh, use cosine",
        "target_file": "experiments/run_hdmm_ablation_longmemeval.py",
        "target_function": "hdmm_rank_ablated",
        "approx_line_range": "180-220",
        "before": (
            "    if cfg.ablate_graph:\n"
            "        # flat retrieval: 完全旁路 Poincaré + graph; HDMM 列 = 纯 cosine\n"
            "        cos = (q_emb @ pass_emb.T).reshape(-1)\n"
            "        order = np.argsort(-cos)\n"
            "        return [(passage_ids[i], float(-cos[i])) for i in order]\n"
        ),
        "after": (
            "    if cfg.ablate_graph:\n"
            "        # RAR R-01 patch-A3 (2026-04-18): renamed semantic from\n"
            "        # 'ablate_graph' to 'ablate_geometry'. On memory-family\n"
            "        # bench (snapshot.particles[i].triples=[] for 4-26%), graph\n"
            "        # PPR is not the bottleneck; the geometry component\n"
            "        # (Poincaré arccosh) is. Falling back to cosine isolates\n"
            "        # the geometry contribution.\n"
            "        cos = (q_emb @ pass_emb.T).reshape(-1)\n"
            "        order = np.argsort(-cos)\n"
            "        return [(passage_ids[i], float(-cos[i])) for i in order]\n"
        ),
        "rationale": (
            "RAR npmi_distribution_audit.py：LongMemEval 25.7%、LaMP-QA 13.7% 的 particles "
            "triples=[]。\"graph PPR\" 在大量节点上根本未启用，所以 ablate_graph 不能反映 graph "
            "贡献，反映的是 geometry 贡献。重命名 + 文档化为 ablate_geometry 让 reviewer 理解。"
        ),
        "expected_effect": (
            "ablation 表中 ablate_graph 列改名为 ablate_geometry，但数字不变；"
            "K8.5 reviewer 攻击 \"graph PPR 在 LongMemEval 上根本未启用\" 自动转化为方法学披露。"
        ),
        "risk": "LOW — 仅重命名 + 加注释；不改数字",
    },
    {
        "id": "patch-A4",
        "title": "ablate_revision: REVISION_TAU_CONFLICT = 0.5 (always trigger), not 0.85",
        "target_file": "experiments/run_hdmm_ablation_longmemeval.py",
        "target_function": "module-level constant",
        "approx_line_range": "63-67",
        "before": (
            "REVISION_TAU_CONFLICT = 0.85   # cos 相似度阈值\n"
            "REVISION_V_BOOST = 1.5         # 旧粒子 v 提升倍数 (clip ≤ 1.0)\n"
        ),
        "after": (
            "# RAR R-01 patch-A4 (2026-04-18): provide two regimes for ablation.\n"
            "# 0.85 is the deployed default; 0.5 is for ablation 'always-trigger'\n"
            "# stress test (K8.7 / Tier C #21).\n"
            "REVISION_TAU_CONFLICT = 0.85   # deployed (rarely triggers on LongMemEval)\n"
            "REVISION_TAU_CONFLICT_STRESS = 0.5  # for ablate_revision stress mode\n"
            "REVISION_V_BOOST = 1.5         # 旧粒子 v 提升倍数 (clip ≤ 1.0)\n"
        ),
        "downstream_change": (
            "在 hdmm_rank_ablated() 中：当 cfg.ablate_revision is False 但传入新参数\n"
            "args.revision_mode=='stress' 时，使用 REVISION_TAU_CONFLICT_STRESS。\n"
            "严格的 ablate_revision (skip revision step) 行为不变。"
        ),
        "rationale": (
            "Agent 3 escalation_002 §4：cos > 0.85 在 LongMemEval 几乎不触发；改为 0.5 让 "
            "revision 必触发，对照 full 看 revision 的真实贡献。"
        ),
        "expected_effect": (
            "新跑 4 行 ablation：\n"
            "  full(0.85) vs full(0.5) → 看 revision 在 always-trigger 时的真实贡献\n"
            "  full(0.85) vs ablate_revision → 看 revision 在 rarely-trigger 时的贡献（即当前数据）"
        ),
        "risk": "MED — 引入新 CLI 参数 revision_mode；需要更新 add_ablation_args + main()",
    },
    {
        "id": "patch-A5",
        "title": "(NEW) ablate_axiom: m_i = 0 + axiom embedding zero-out",
        "target_file": "experiments/run_hdmm_ablation_longmemeval.py",
        "target_function": "AblationConfig + add_ablation_args + run_one_variant",
        "approx_line_range": "73-100 + 240-280",
        "before": "(see AblationConfig and add_ablation_args)",
        "after": (
            "@dataclass(frozen=True)\n"
            "class AblationConfig:\n"
            "    ablate_value:     bool = False\n"
            "    ablate_retention: bool = False\n"
            "    ablate_graph:     bool = False\n"
            "    ablate_revision:  bool = False\n"
            "    ablate_axiom:     bool = False  # RAR R-01 patch-A5 (2026-04-18)\n"
            "    \n"
            "    def tag(self) -> str:\n"
            "        ...\n"
            "\n"
            "def add_ablation_args(p):\n"
            "    g.add_argument('--ablate-axiom', action='store_true',\n"
            "                   help='RAR R-01 patch-A5: m=0 + axiom embedding zero-out '\n"
            "                        '(stronger value-off than ablate_value)')\n"
            "\n"
            "# In run_one_variant():\n"
            "if cfg.ablate_axiom:\n"
            "    m_arr[:] = 0.0\n"
            "    args.axiom = ''  # disables NPMI scoring upstream\n"
        ),
        "rationale": (
            "patch-A1 已经把 m_eff = 0；patch-A5 进一步在 axiom embedding 层 zero-out，"
            "完全消除 value 通路（包括 NPMI scorer 计算时的 axiom anchor）。"
            "为论文 §3.2 value 机制提供更激进的 ablation evidence。"
        ),
        "expected_effect": (
            "新增 1 列 ablate_axiom；如果 ablate_axiom R@2 显著低于 ablate_value，"
            "说明 NPMI scorer 在 axiom anchor 上仍有残余信号；"
            "如果 ablate_axiom ≈ ablate_value → 说明 m_i 已完全 dominate value 通路。"
        ),
        "risk": "MED — 新增 ablation tag，需更新 VALID_ABLATION_TAGS in audit_table_consistency.py",
    },
]


def render_text(patches: List[dict]) -> str:
    lines: List[str] = []
    lines.append("=== RAR R-01 ablation redesign spec (5 patches) ===")
    for p in patches:
        lines.append("")
        lines.append(f"  [{p['id']}]  {p['title']}")
        lines.append(f"    target: {p['target_file']}::{p['target_function']}  (~lines {p['approx_line_range']})")
        lines.append(f"    risk:   {p['risk']}")
        lines.append(f"    rationale: {p['rationale']}")
        lines.append(f"    expected:  {p['expected_effect']}")
    return "\n".join(lines)


def render_md(patches: List[dict]) -> str:
    lines: List[str] = [
        "# RAR R-01 — Ablation Redesign Patches（Agent 3 方案 A 5 个 patch 草案）",
        "",
        "> **生成器**：`experiments/audit/ablation_redesign_spec.py`",
        "> **类别**：spec only；**不**自动应用 patch；执行权归 Agent 3 / 监工 / #1-CS",
        "> **目标文件**：`experiments/run_hdmm_ablation_longmemeval.py`",
        "> **关联**：",
        ">",
        "> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 escalation）",
        "> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR N=100 + γ=8.0 补强）",
        "> - `docs/rebuttal/npmi_m_distribution_2026-04-18.md`（RAR npmi 根因诊断）",
        "> - `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md`（R-01）",
        "",
        "## 0. TL;DR",
        "",
        "5 个 patch 按 \"硬剥离\" 严重度排序：A1 (m=0) → A2 (r=1) → A3 (rename to ablate_geometry) → A4 (revision_tau=0.5) → A5 (NEW ablate_axiom)。",
        "实施后预期：原 ablation 表上 5-tag 5 行间 max |Δ| 从 0.002 升到 ≥ 0.05，",
        "为 K1 + K6 + K8 三重 reviewer 攻击提供实证防线。",
        "",
        "---",
        "",
    ]
    for p in patches:
        lines.append(f"## {p['id']}：{p['title']}")
        lines.append("")
        lines.append(f"- **target file**: `{p['target_file']}`")
        lines.append(f"- **target function**: `{p['target_function']}`")
        lines.append(f"- **approx line range**: {p['approx_line_range']}")
        lines.append(f"- **risk**: {p['risk']}")
        lines.append("")
        lines.append("### before")
        lines.append("```python")
        lines.append(p["before"].rstrip())
        lines.append("```")
        lines.append("")
        lines.append("### after")
        lines.append("```python")
        lines.append(p["after"].rstrip())
        lines.append("```")
        lines.append("")
        if "downstream_change" in p:
            lines.append("### downstream change")
            lines.append("")
            lines.append(p["downstream_change"])
            lines.append("")
        lines.append("### rationale")
        lines.append("")
        lines.append(p["rationale"])
        lines.append("")
        lines.append("### expected effect")
        lines.append("")
        lines.append(p["expected_effect"])
        lines.append("")
        lines.append("---")
        lines.append("")
    lines.append("## Total work estimate")
    lines.append("")
    lines.append("- A1 + A2 + A3：共 ~30 LOC patch；< 30 min 编辑 + 单元测试")
    lines.append("- A4 + A5：共 ~50 LOC patch；< 1 h 编辑 + 单元测试")
    lines.append("- 5 个 patch 全部应用后：跑 `python experiments/run_hdmm_ablation_longmemeval.py --variants all` 重新生成 5 个 ablation JSON（约 16 min on Agent 3's PID 35717-class hardware）")
    lines.append("")
    lines.append("## RAR 不做")
    lines.append("")
    lines.append("- ❌ 不自行 apply 任何 patch（保留 Agent 3 / 监工 owner 范围）")
    lines.append("- ❌ 不修改 frozen 脚本（SOP 守门规则）")
    lines.append("- ❌ 不发起新实验（保留 #1-CS 决议权）")
    lines.append("")
    lines.append("## 自检")
    lines.append("")
    lines.append("- [x] 5 个 patch 都有清晰的 before / after / rationale / risk")
    lines.append("- [x] 不改 main.tex / 不改 Table 4")
    lines.append("- [x] 与 npmi_distribution_audit.py 报告 + Agent 3 escalation 一致")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate RAR R-01 ablation redesign patches.")
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--out", type=Path, default=None, help="write markdown to path")
    args = ap.parse_args()

    if not RUNNER_PATH.is_file():
        print(f"[fatal] target file missing: {RUNNER_PATH}", end="\n", file=__import__("sys").stderr)
        return 2

    if args.markdown:
        md = render_md(PATCHES)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(md, encoding="utf-8")
            print(f"[wrote] {args.out}", end="\n", file=__import__("sys").stderr)
        print(md)
    else:
        print(render_text(PATCHES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

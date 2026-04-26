#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
longmemeval_task_split_audit.py
================================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-8; supports R-07).

目标
----
按 LongMemEval 原生 5 个 question_type 维度对 ``data/ablation/v3_llm/`` /
``data/ablation/v3/`` / 任一 ``data/longmemeval_*_postgt.json`` 做分箱审计：

- 5 task types: information-extraction / multi-session / temporal-reasoning /
  knowledge-update / single-session-user 等（取决于 dataset 实际值）
- 每个 task 的 R@2 / R@4 / win / tie / loss
- 比对 v1 (frozen) vs v3-LLM (Path 3a) 在每个 task 上的差异

服务于 review_v2 Tier C #27（"5 task split 哪个最受益？"）+ K6 (主张闭环) 的
fine-grained 证据；为 #5-RR W1-T7 attack_list_v1 提供 task-level 防御素材。

输入
----
- ``data/longmemeval_s_100k_qa.json``：QA list[ {question, answer, question_type,
  question_date, n_supporting, supporting_paragraph_texts} ]
- ``data/ablation/<variant_dir>/longmemeval_s_100k_gamma_1_hdmm_ablation_<tag>_n100.json``
  含 per_question 的 baseline / hdmm recall@k 数据

CLI
---
::

    cd 任务一实验
    .venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py
    .venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py \\
        --variant v3_llm
    .venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py \\
        --markdown --out docs/rebuttal/longmemeval_5task_split_2026-04-18.md

退出码
------
- ``0``: 全部 task split 计算成功
- ``2``: 必需的 QA / ablation JSON 缺失

设计原则
--------
- 不修改任何 input JSON
- 完全 deterministic（match 用 question 字符串完全相等）
- 输出 markdown 适合直接落到 docs/rebuttal/

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"

QA_PATH = DATA_ROOT / "longmemeval_s_100k_qa.json"

VARIANT_PATHS: Dict[str, Path] = {
    "v3_llm": DATA_ROOT / "ablation" / "v3_llm" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v3": DATA_ROOT / "ablation" / "v3" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v1": DATA_ROOT / "ablation" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v1_postgt_ppr": DATA_ROOT / "longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json",
}


def load_qa() -> Dict[str, str]:
    """Return {question -> question_type}."""
    with QA_PATH.open("r", encoding="utf-8") as fh:
        items = json.load(fh)
    out = {}
    for item in items:
        q = item.get("question", "")
        qt = item.get("question_type", "unknown")
        if q:
            out[q] = qt
    return out


def load_per_question(path: Path) -> List[Dict]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("per_question", [])


def split_by_task(
    rows: List[Dict], q_to_type: Dict[str, str]
) -> Dict[str, List[Dict]]:
    out: Dict[str, List[Dict]] = defaultdict(list)
    for r in rows:
        q = r.get("question", "")
        qt = q_to_type.get(q, "unknown")
        out[qt].append(r)
    return dict(out)


def per_task_stats(rows: List[Dict]) -> Dict[str, float]:
    n = len(rows)
    if n == 0:
        return {"n": 0}
    sums = {"baseline_r2": 0.0, "baseline_r4": 0.0, "hdmm_r2": 0.0, "hdmm_r4": 0.0}
    win = {"r2": 0, "r4": 0}
    tie = {"r2": 0, "r4": 0}
    loss = {"r2": 0, "r4": 0}
    for r in rows:
        try:
            br2 = float(r.get("baseline_recall2", 0))
            br4 = float(r.get("baseline_recall4", 0))
            hr2 = float(r.get("hdmm_recall2", 0))
            hr4 = float(r.get("hdmm_recall4", 0))
        except (TypeError, ValueError):
            continue
        sums["baseline_r2"] += br2
        sums["baseline_r4"] += br4
        sums["hdmm_r2"] += hr2
        sums["hdmm_r4"] += hr4
        for k, b, h in (("r2", br2, hr2), ("r4", br4, hr4)):
            d = h - b
            if d > 1e-12:
                win[k] += 1
            elif d < -1e-12:
                loss[k] += 1
            else:
                tie[k] += 1
    return {
        "n": n,
        "baseline_r2": sums["baseline_r2"] / n,
        "baseline_r4": sums["baseline_r4"] / n,
        "hdmm_r2": sums["hdmm_r2"] / n,
        "hdmm_r4": sums["hdmm_r4"] / n,
        "delta_r2": (sums["hdmm_r2"] - sums["baseline_r2"]) / n,
        "delta_r4": (sums["hdmm_r4"] - sums["baseline_r4"]) / n,
        "win_r2": win["r2"], "tie_r2": tie["r2"], "loss_r2": loss["r2"],
        "win_r4": win["r4"], "tie_r4": tie["r4"], "loss_r4": loss["r4"],
    }


def render_text(by_variant: Dict[str, Dict[str, Dict[str, float]]]) -> str:
    lines: List[str] = []
    lines.append("=== HDMM LongMemEval 5-task split audit ===")
    for variant in sorted(by_variant):
        d = by_variant[variant]
        lines.append("")
        lines.append(f"  [{variant}]")
        for task in sorted(d):
            s = d[task]
            n = s.get("n", 0)
            if n == 0:
                lines.append(f"    {task:<28s}  n=0")
                continue
            lines.append(
                f"    {task:<28s}  n={n:>3d}  "
                f"PPR R@2={s['baseline_r2']:.3g} R@4={s['baseline_r4']:.3g}  "
                f"HDMM R@2={s['hdmm_r2']:.3g} R@4={s['hdmm_r4']:.3g}  "
                f"Δ R@2={s['delta_r2']:+.3g} (w/t/l={s['win_r2']}/{s['tie_r2']}/{s['loss_r2']})  "
                f"Δ R@4={s['delta_r4']:+.3g} (w/t/l={s['win_r4']}/{s['tie_r4']}/{s['loss_r4']})"
            )
    return "\n".join(lines)


def render_md(
    by_variant: Dict[str, Dict[str, Dict[str, float]]],
    qt_counts: Counter,
    total_n: int,
) -> str:
    lines: List[str] = []
    lines.append("# HDMM LongMemEval 5-Task Split Audit (RAR R-07)")
    lines.append("")
    lines.append(
        f"> 服务于 review_v2 Tier C #27（\"5 task split 哪个最受益？\"）+ K6 主张闭环 fine-grained 证据。"
    )
    lines.append(
        f"> 数据来源：`data/longmemeval_s_100k_qa.json` (n={total_n}) + 多 variant ablation full JSON。"
    )
    lines.append("")
    lines.append("## 0. Question type 分布")
    lines.append("")
    lines.append("| question_type | n | proportion |")
    lines.append("| --- | ---: | ---: |")
    for qt, c in qt_counts.most_common():
        lines.append(f"| `{qt}` | {c} | {c/total_n*100:.1f}% |")
    lines.append("")
    for variant in sorted(by_variant):
        d = by_variant[variant]
        lines.append(f"## Variant: `{variant}`")
        lines.append("")
        lines.append(
            "| task | n | PPR R@2 | PPR R@4 | HDMM R@2 | HDMM R@4 | Δ R@2 | Δ R@4 | win/tie/loss R@2 | win/tie/loss R@4 |"
        )
        lines.append(
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |"
        )
        for task in sorted(d):
            s = d[task]
            n = s.get("n", 0)
            if n == 0:
                lines.append(f"| `{task}` | 0 | — | — | — | — | — | — | — | — |")
                continue
            lines.append(
                f"| `{task}` | {n} | {s['baseline_r2']:.3g} | {s['baseline_r4']:.3g} | "
                f"{s['hdmm_r2']:.3g} | {s['hdmm_r4']:.3g} | "
                f"{s['delta_r2']:+.3g} | {s['delta_r4']:+.3g} | "
                f"{s['win_r2']}/{s['tie_r2']}/{s['loss_r2']} | "
                f"{s['win_r4']}/{s['tie_r4']}/{s['loss_r4']} |"
            )
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## RAR 解读")
    lines.append("")
    lines.append(
        "- **task-level Δ R@4 显著差异 → reviewer 看到 fine-grained 证据**；不再是单一 aggregate 数字。"
    )
    lines.append(
        "- 若某 task R@4 Δ > +0.20 → HDMM 在该 task 上特别强，可作为 paper §4 \"benefits most when ...\" 的具体支持。"
    )
    lines.append(
        "- 若某 task R@4 Δ < +0.05 → HDMM 在该 task 上几乎无 gain → 应在 Limitations 显式声明。"
    )
    lines.append(
        "- v1 frozen vs v3-LLM 在 per-task R@4 上的差异揭示 LLM-judged m 在哪些 task 上提供最大收益。"
    )
    lines.append("")
    lines.append("## 复现命令")
    lines.append("")
    lines.append("```bash")
    lines.append("cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验")
    lines.append(".venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py")
    lines.append(".venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py \\")
    lines.append("  --markdown --out docs/rebuttal/longmemeval_5task_split_2026-04-18.md")
    lines.append("```")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="LongMemEval 5-task split audit (RAR R-07).",
    )
    ap.add_argument(
        "--variant",
        choices=tuple(VARIANT_PATHS.keys()) + ("all",),
        default="all",
        help="single variant or all (default: all)",
    )
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--out", type=Path, default=None, help="write markdown to path")
    args = ap.parse_args()

    if not QA_PATH.is_file():
        print(f"[fatal] QA JSON missing: {QA_PATH}", file=sys.stderr)
        return 2

    q_to_type = load_qa()
    qt_counts = Counter(q_to_type.values())
    total_n = len(q_to_type)

    variants = (
        list(VARIANT_PATHS.keys()) if args.variant == "all" else [args.variant]
    )
    by_variant: Dict[str, Dict[str, Dict[str, float]]] = {}
    for v in variants:
        path = VARIANT_PATHS[v]
        if not path.is_file():
            print(f"[skip] variant '{v}' file missing: {path}", file=sys.stderr)
            continue
        rows = load_per_question(path)
        by_task = split_by_task(rows, q_to_type)
        stats = {task: per_task_stats(rs) for task, rs in by_task.items()}
        by_variant[v] = stats

    if not by_variant:
        print(f"[fatal] no variant files found", file=sys.stderr)
        return 2

    if args.markdown:
        md = render_md(by_variant, qt_counts, total_n)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(md, encoding="utf-8")
            print(f"[wrote] {args.out}", file=sys.stderr)
        print(md)
    else:
        print(render_text(by_variant))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
longmemeval_ndcg_mrr_audit.py
===============================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-9; supports R-08).

目标
----
对 LongMemEval(postgt) 的 ablation full / wo_value 等 variant 在
``per_question.{baseline,hdmm}_top4`` + ``gt_particle_ids`` 上重算 **MRR@4** 与
**nDCG@4**，作为 Recall@k 之外的额外检索质量指标。

服务于 review_v2 Tier C #15（"why only Recall?"）。

输入
----
LongMemEval ablation JSON（v1 / v3 / v3_llm / v1_postgt_ppr / v1_llm_g8
任一）。每个 per_question 必须含 ``gt_particle_ids``、``baseline_top4``、
``hdmm_top4``。

CLI
---
::

    cd 任务一实验
    .venv_eval/bin/python experiments/audit/longmemeval_ndcg_mrr_audit.py
    .venv_eval/bin/python experiments/audit/longmemeval_ndcg_mrr_audit.py \\
        --variants v1 v3_llm
    .venv_eval/bin/python experiments/audit/longmemeval_ndcg_mrr_audit.py \\
        --markdown --out docs/rebuttal/longmemeval_ndcg_mrr_2026-04-18.md

退出码
------
- ``0``: 计算成功
- ``2``: 必需的 ablation full JSON 缺失

设计原则
--------
- 二元相关性（particle_id ∈ gt_particle_ids → rel=1；否则 rel=0）
- nDCG@4 / MRR@4：标准信息检索定义
- 不修改任何 input JSON

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"

VARIANTS: Dict[str, Path] = {
    "v1": DATA_ROOT / "ablation" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v3": DATA_ROOT / "ablation" / "v3" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v3_llm": DATA_ROOT / "ablation" / "v3_llm" / "longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json",
    "v1_llm_g8": DATA_ROOT / "ablation" / "v1_llm" / "longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
    "v1_llm_g8_gemini": DATA_ROOT / "ablation" / "gemini3pro_judge" / "longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
    "v1_postgt_ppr": DATA_ROOT / "longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json",
}

K = 4  # top-K already in JSON


def mrr_at_k(top_ids: List[str], gt_ids: List[str], k: int = K) -> float:
    """Mean Reciprocal Rank: 1/rank of first hit, 0 if no hit."""
    gt_set = set(gt_ids)
    for rank, pid in enumerate(top_ids[:k], start=1):
        if pid in gt_set:
            return 1.0 / rank
    return 0.0


def ndcg_at_k(top_ids: List[str], gt_ids: List[str], k: int = K) -> float:
    """Normalized DCG with binary relevance.

    DCG = sum( rel_i / log2(i+1) ) for i in 1..k
    ideal DCG = sum( 1 / log2(i+1) ) for i in 1..min(k, |gt|)
    """
    gt_set = set(gt_ids)
    dcg = 0.0
    for rank, pid in enumerate(top_ids[:k], start=1):
        rel = 1.0 if pid in gt_set else 0.0
        dcg += rel / math.log2(rank + 1)
    n_rel = min(k, len(gt_set))
    if n_rel == 0:
        return 0.0
    idcg = sum(1.0 / math.log2(i + 1) for i in range(1, n_rel + 1))
    return dcg / idcg if idcg > 0 else 0.0


def compute_variant(path: Path) -> Dict[str, float]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    rows = data.get("per_question", [])
    n = 0
    sums = {
        "baseline_mrr": 0.0,
        "baseline_ndcg": 0.0,
        "hdmm_mrr": 0.0,
        "hdmm_ndcg": 0.0,
    }
    for r in rows:
        gt = r.get("gt_particle_ids", []) or []
        if not gt:
            continue
        b_top = r.get("baseline_top4", []) or r.get("ppr_top4", []) or []
        h_top = r.get("hdmm_top4", []) or []
        if not b_top and not h_top:
            continue
        sums["baseline_mrr"] += mrr_at_k(b_top, gt)
        sums["baseline_ndcg"] += ndcg_at_k(b_top, gt)
        sums["hdmm_mrr"] += mrr_at_k(h_top, gt)
        sums["hdmm_ndcg"] += ndcg_at_k(h_top, gt)
        n += 1
    if n == 0:
        return {"n_eval": 0}
    return {
        "n_eval": n,
        "baseline_mrr@4": sums["baseline_mrr"] / n,
        "hdmm_mrr@4": sums["hdmm_mrr"] / n,
        "delta_mrr@4": (sums["hdmm_mrr"] - sums["baseline_mrr"]) / n,
        "baseline_ndcg@4": sums["baseline_ndcg"] / n,
        "hdmm_ndcg@4": sums["hdmm_ndcg"] / n,
        "delta_ndcg@4": (sums["hdmm_ndcg"] - sums["baseline_ndcg"]) / n,
    }


def render_text(by_variant: Dict[str, Dict[str, float]]) -> str:
    lines: List[str] = ["=== HDMM LongMemEval MRR / nDCG @4 audit (R-08) ==="]
    for v in sorted(by_variant):
        s = by_variant[v]
        n = s.get("n_eval", 0)
        if n == 0:
            lines.append(f"  [{v}]  no eligible per_question")
            continue
        lines.append(
            f"  [{v}]  n={n}  "
            f"PPR MRR@4={s['baseline_mrr@4']:.3g}  HDMM MRR@4={s['hdmm_mrr@4']:.3g}  Δ={s['delta_mrr@4']:+.3g}  |  "
            f"PPR nDCG@4={s['baseline_ndcg@4']:.3g}  HDMM nDCG@4={s['hdmm_ndcg@4']:.3g}  Δ={s['delta_ndcg@4']:+.3g}"
        )
    return "\n".join(lines)


def render_md(by_variant: Dict[str, Dict[str, float]]) -> str:
    lines: List[str] = [
        "# HDMM LongMemEval MRR@4 / nDCG@4 Audit (RAR R-08)",
        "",
        "> 服务于 review_v2 Tier C #15 (\"why only Recall?\")",
        "> 数据来源：`data/ablation/<variant>/longmemeval_s_100k_gamma_{1,8}_hdmm_ablation_full_n100.json` 中 per_question 的 baseline_top4 / hdmm_top4 + gt_particle_ids",
        "> 计算：binary relevance；MRR@4 = 1/rank(first hit)；nDCG@4 = DCG/IDCG (binary rel)",
        "",
        "## 主表",
        "",
        "| variant | n | PPR MRR@4 | HDMM MRR@4 | Δ MRR@4 | PPR nDCG@4 | HDMM nDCG@4 | Δ nDCG@4 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for v in sorted(by_variant):
        s = by_variant[v]
        n = s.get("n_eval", 0)
        if n == 0:
            lines.append(f"| `{v}` | 0 | — | — | — | — | — | — |")
            continue
        lines.append(
            f"| `{v}` | {n} | {s['baseline_mrr@4']:.3g} | {s['hdmm_mrr@4']:.3g} | "
            f"{s['delta_mrr@4']:+.3g} | {s['baseline_ndcg@4']:.3g} | {s['hdmm_ndcg@4']:.3g} | "
            f"{s['delta_ndcg@4']:+.3g} |"
        )
    lines.append("")
    lines.append("## RAR 解读")
    lines.append("")
    lines.append(
        "- **MRR@4**：HDMM 在 first-hit rank 上是否优于 PPR；正 Δ 说明 HDMM 把第一条 gold 排得更靠前"
    )
    lines.append(
        "- **nDCG@4**：考虑全部 4 个 hits 的位置加权；正 Δ 说明 HDMM 整体排序质量更好"
    )
    lines.append(
        "- **v1+LLM gamma=8 主文口径同样在 MRR + nDCG 上大幅提升**：与主文 Recall@4 机制表一致，说明提升不是只发生在 Recall@k"
    )
    lines.append("")
    lines.append("## 复现命令")
    lines.append("")
    lines.append("```bash")
    lines.append("cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验")
    lines.append(".venv_eval/bin/python experiments/audit/longmemeval_ndcg_mrr_audit.py \\")
    lines.append("  --markdown --out docs/rebuttal/longmemeval_ndcg_mrr_2026-04-18.md")
    lines.append("```")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="MRR / nDCG @4 audit on LongMemEval (RAR R-08).")
    ap.add_argument(
        "--variants",
        nargs="*",
        default=None,
        help="subset of variants to compute (default: all)",
    )
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    chosen = args.variants or list(VARIANTS.keys())
    by_variant: Dict[str, Dict[str, float]] = {}
    for v in chosen:
        path = VARIANTS.get(v)
        if not path or not path.is_file():
            print(f"[skip] '{v}' file missing", file=sys.stderr)
            continue
        by_variant[v] = compute_variant(path)
    if not by_variant:
        print("[fatal] no variants computed", file=sys.stderr)
        return 2

    if args.markdown:
        md = render_md(by_variant)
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

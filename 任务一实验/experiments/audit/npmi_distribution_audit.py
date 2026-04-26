#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
npmi_distribution_audit.py
==========================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-6; supports R-04 / RR-03).

目标
----
对 LongMemEval / LoCoMo / LaMP-QA 等 memory family bench 的 snapshot.json 中
每个 particle 的 ``physics.m``（NPMI value mass）做分布诊断：

- min / max / mean / median / std / quartiles
- 直方图（10 bin / 25 bin）
- "soul candidate" 计数（m > 0.5）— SOP 铁律三的 mass separation 验证
- ablate_value 等价性诊断：mean(m) - m 的分布（如果两者接近 0，
  ``compute_r_array`` 中 ablate_value 把 m 拉到 mean(m) 与原值差距 ≈ 0，
  即 Agent 3 escalation_002 §4 + RAR ablation_findings §3 K8.8 的根因）
- 与 SOP 铁律三的对照（m > 0.5 灵魂节点占比、m 与 v 的相关系数等）

服务于 review_v2 Tier C #19 + K8.8（"为什么 m 普遍接近 0"）。

CLI
---
::

    cd 任务一实验
    .venv_eval/bin/python experiments/audit/npmi_distribution_audit.py
    .venv_eval/bin/python experiments/audit/npmi_distribution_audit.py --bench longmemeval
    .venv_eval/bin/python experiments/audit/npmi_distribution_audit.py --bench locomo
    .venv_eval/bin/python experiments/audit/npmi_distribution_audit.py --markdown \\
        --out docs/rebuttal/npmi_m_distribution_2026-04-18.md

退出码
------
- ``0``: 全部 bench 诊断完成（即便 m 分布不健康，仍 exit 0；不阻塞主线）
- ``2``: 必需的 snapshot JSON 缺失

设计原则
--------
- 不做 GPU 调用；纯统计 + 文本输出
- 不修改任何 input JSON
- 输出可选 markdown，便于直接落到 docs/rebuttal/

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"

DEFAULT_SNAPSHOTS: Dict[str, Path] = {
    "longmemeval": DATA_ROOT / "longmemeval_s_100k_snapshot.json",
    "locomo": DATA_ROOT / "locomo_100k_snapshot.json",
    "lamp_qa": DATA_ROOT / "lamp_qa_sc_100k_snapshot.json",
}

SOUL_M_THRESHOLD = 0.5
LOW_M_BIN = (0.001, 0.01)
GAMMA_DEFAULTS = {"longmemeval": 1.0, "locomo": 8.0, "lamp_qa": 8.0}


def load_particles(snapshot_path: Path) -> List[Dict]:
    with snapshot_path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("particles", [])


def percentiles(values: List[float], pcts: Tuple[float, ...]) -> List[float]:
    s = sorted(values)
    n = len(s)
    if n == 0:
        return [float("nan")] * len(pcts)
    out: List[float] = []
    for p in pcts:
        idx = max(0, min(n - 1, int(round(p * (n - 1)))))
        out.append(s[idx])
    return out


def histogram(values: List[float], n_bins: int = 10) -> List[Tuple[float, float, int]]:
    if not values:
        return []
    lo = min(values)
    hi = max(values)
    if lo == hi:
        return [(lo, hi, len(values))]
    width = (hi - lo) / n_bins
    bins: List[int] = [0] * n_bins
    for v in values:
        idx = min(n_bins - 1, int((v - lo) / width))
        bins[idx] += 1
    return [
        (lo + i * width, lo + (i + 1) * width, c) for i, c in enumerate(bins)
    ]


def diagnose_bench(bench: str, snapshot_path: Path) -> Optional[Dict]:
    if not snapshot_path.is_file():
        return None
    particles = load_particles(snapshot_path)
    if not particles:
        return None
    m_vals = []
    v_vals = []
    triples_lens = []
    for p in particles:
        phys = p.get("physics", {})
        try:
            m = float(phys.get("m", 0.0))
            v = float(phys.get("v", 0.0))
        except (TypeError, ValueError):
            continue
        m_vals.append(m)
        v_vals.append(v)
        triples = p.get("triples", [])
        triples_lens.append(len(triples) if isinstance(triples, list) else 0)

    n = len(m_vals)
    m_mean = statistics.mean(m_vals)
    m_med = statistics.median(m_vals)
    m_std = statistics.stdev(m_vals) if n > 1 else 0.0
    m_pcts = percentiles(m_vals, (0.05, 0.25, 0.50, 0.75, 0.95))

    soul_count = sum(1 for x in m_vals if x > SOUL_M_THRESHOLD)
    low_count = sum(1 for x in m_vals if LOW_M_BIN[0] <= x <= LOW_M_BIN[1])
    zero_count = sum(1 for x in m_vals if x == 0)

    gamma = GAMMA_DEFAULTS.get(bench, 1.0)
    am_eff = max(1e-4, statistics.mean(v_vals) - gamma * m_mean)
    am_full = max(1e-4, statistics.mean(v_vals) - gamma * statistics.mean(v_vals[:1]))

    triples_zero = sum(1 for x in triples_lens if x == 0)

    return {
        "bench": bench,
        "snapshot_path": str(snapshot_path),
        "n_particles": n,
        "m": {
            "min": min(m_vals),
            "max": max(m_vals),
            "mean": m_mean,
            "median": m_med,
            "std": m_std,
            "p05": m_pcts[0],
            "p25": m_pcts[1],
            "p50": m_pcts[2],
            "p75": m_pcts[3],
            "p95": m_pcts[4],
        },
        "v": {
            "min": min(v_vals),
            "max": max(v_vals),
            "mean": statistics.mean(v_vals),
            "median": statistics.median(v_vals),
            "std": statistics.stdev(v_vals) if n > 1 else 0.0,
        },
        "soul_count": soul_count,
        "low_m_count": low_count,
        "zero_m_count": zero_count,
        "triples_zero_count": triples_zero,
        "gamma_assumed": gamma,
        "ablate_value_diagnosis": {
            "mean_m_minus_individual_m": m_mean - m_med,
            "interpretation": (
                "ablate_value 把 m_i 拉到 mean(m); "
                "若 |mean(m) - median(m)| < 0.005，则 ablate_value ≈ no-op"
            ),
            "no_op_risk": "HIGH" if abs(m_mean - m_med) < 0.005 else "LOW",
        },
        "histogram_m_10bin": histogram(m_vals, 10),
        "k8_root_cause_signals": {
            "max_m_below_soul_threshold": max(m_vals) < SOUL_M_THRESHOLD,
            "no_soul_candidate": soul_count == 0,
            "median_m_near_zero": m_med < 0.05,
            "triples_empty_pct": (triples_zero / n) * 100.0 if n else 0.0,
        },
    }


def render_text(reports: List[Dict]) -> str:
    if not reports:
        return "[no bench snapshot found]"
    lines: List[str] = []
    lines.append("=== HDMM NPMI / m distribution audit ===")
    for r in reports:
        b = r["bench"]
        n = r["n_particles"]
        m = r["m"]
        v = r["v"]
        lines.append("")
        lines.append(f"  [{b}]  particles={n}  γ_assumed={r['gamma_assumed']}")
        lines.append(
            f"    m: min={m['min']:.4g}  max={m['max']:.4g}  mean={m['mean']:.4g}  "
            f"median={m['median']:.4g}  std={m['std']:.4g}"
        )
        lines.append(
            f"    m percentiles: p05={m['p05']:.4g}  p25={m['p25']:.4g}  "
            f"p50={m['p50']:.4g}  p75={m['p75']:.4g}  p95={m['p95']:.4g}"
        )
        lines.append(
            f"    v: min={v['min']:.4g}  max={v['max']:.4g}  mean={v['mean']:.4g}  "
            f"median={v['median']:.4g}  std={v['std']:.4g}"
        )
        lines.append(
            f"    soul (m > {SOUL_M_THRESHOLD}): {r['soul_count']} / {n}  "
            f"low [{LOW_M_BIN[0]}, {LOW_M_BIN[1]}]: {r['low_m_count']} / {n}  "
            f"m=0: {r['zero_m_count']} / {n}"
        )
        lines.append(
            f"    triples=[]: {r['triples_zero_count']} / {n} "
            f"({r['triples_zero_count']/n*100:.1f}%)"
        )
        diag = r["ablate_value_diagnosis"]
        lines.append(
            f"    ablate_value diagnosis: |mean(m)-median(m)|="
            f"{abs(diag['mean_m_minus_individual_m']):.4g}  no_op_risk={diag['no_op_risk']}"
        )
        signals = r["k8_root_cause_signals"]
        signal_str = ", ".join(
            f"{k}={v}" for k, v in signals.items()
        )
        lines.append(f"    K8 signals: {signal_str}")
        lines.append("    histogram(m, 10 bins):")
        for lo, hi, c in r["histogram_m_10bin"]:
            bar = "#" * (c * 40 // n if n > 0 else 0)
            lines.append(f"      [{lo:.4g}, {hi:.4g})  {c:5d}  {bar}")
    return "\n".join(lines)


def render_md(reports: List[Dict]) -> str:
    lines: List[str] = ["# HDMM NPMI / m Distribution Audit", ""]
    if not reports:
        lines.append("_no bench snapshot found._")
        return "\n".join(lines)
    lines.append(
        "> 服务于 review_v2 Tier C #19（NPMI estimator 选择）+ K8.8（m 普遍接近 0 的根因）。"
    )
    lines.append("")
    lines.append("## Summary table")
    lines.append("")
    lines.append(
        "| bench | n | γ | m_min | m_max | m_mean | m_median | soul | triples=[] | no_op_risk |"
    )
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |")
    for r in reports:
        m = r["m"]
        lines.append(
            f"| {r['bench']} | {r['n_particles']} | {r['gamma_assumed']} | "
            f"{m['min']:.4g} | {m['max']:.4g} | {m['mean']:.4g} | {m['median']:.4g} | "
            f"{r['soul_count']} | {r['triples_zero_count']} ({r['triples_zero_count']/max(1,r['n_particles'])*100:.1f}%) | "
            f"**{r['ablate_value_diagnosis']['no_op_risk']}** |"
        )
    lines.append("")
    for r in reports:
        b = r["bench"]
        lines.append(f"## {b}")
        lines.append("")
        lines.append(f"- snapshot: `{r['snapshot_path']}`")
        lines.append(f"- particles: **{r['n_particles']}**")
        lines.append(f"- γ assumed: **{r['gamma_assumed']}**")
        lines.append("")
        lines.append("### m distribution")
        m = r["m"]
        lines.append(
            f"- min/max: [{m['min']:.4g}, {m['max']:.4g}]"
        )
        lines.append(
            f"- mean / median / std: {m['mean']:.4g} / {m['median']:.4g} / {m['std']:.4g}"
        )
        lines.append(
            f"- percentiles: p05={m['p05']:.4g}, p25={m['p25']:.4g}, "
            f"p50={m['p50']:.4g}, p75={m['p75']:.4g}, p95={m['p95']:.4g}"
        )
        lines.append("")
        lines.append("### Histogram (10 bins)")
        lines.append("")
        lines.append("| bin lo | bin hi | count | bar |")
        lines.append("| ---: | ---: | ---: | --- |")
        n = r["n_particles"]
        for lo, hi, c in r["histogram_m_10bin"]:
            bar = "█" * (c * 40 // n if n > 0 else 0)
            lines.append(f"| {lo:.4g} | {hi:.4g} | {c} | {bar} |")
        lines.append("")
        lines.append("### K8 root cause signals")
        lines.append("")
        for k, v in r["k8_root_cause_signals"].items():
            lines.append(f"- `{k}`: **{v}**")
        diag = r["ablate_value_diagnosis"]
        lines.append("")
        lines.append("### ablate_value diagnosis")
        lines.append("")
        lines.append(
            f"- |mean(m) - median(m)| = **{abs(diag['mean_m_minus_individual_m']):.4g}**"
        )
        lines.append(f"- no_op_risk: **{diag['no_op_risk']}**")
        lines.append(f"- {diag['interpretation']}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Diagnose particle physics.m distribution + ablate_value no-op risk.",
    )
    ap.add_argument(
        "--bench",
        choices=tuple(DEFAULT_SNAPSHOTS.keys()),
        default=None,
        help="single bench (default: all available)",
    )
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument(
        "--out",
        type=Path,
        default=None,
        help="write markdown report to path (only with --markdown)",
    )
    args = ap.parse_args()

    benches = [args.bench] if args.bench else list(DEFAULT_SNAPSHOTS.keys())
    reports: List[Dict] = []
    missing: List[str] = []
    for b in benches:
        snapshot = DEFAULT_SNAPSHOTS[b]
        if not snapshot.is_file():
            missing.append(f"{b}: {snapshot}")
            continue
        rep = diagnose_bench(b, snapshot)
        if rep is not None:
            reports.append(rep)

    if missing and not reports:
        for m in missing:
            print(f"[fatal] snapshot not found: {m}", file=sys.stderr)
        return 2

    if args.markdown:
        md = render_md(reports)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(md, encoding="utf-8")
            print(f"[wrote] {args.out}", file=sys.stderr)
        print(md)
    else:
        print(render_text(reports))
    if missing:
        for m in missing:
            print(f"[skip] {m}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

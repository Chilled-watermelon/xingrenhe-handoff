#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bootstrap_ci_single_audit.py
=============================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-9; supports R-03).

目标
----
对**单个** evaluation JSON 做 bootstrap resample，给出 R@k 与 Δ vs PPR 的
mean + 95% / 99% bootstrap CI。

不需要 multi-seed 数据；对现有 n=100 ablation full / wo_value 等 JSON 直接出
统计置信区间，**关闭 review_v2 Tier C #16 + #17**（"主表 6 行无 CI"）。

输入
----
任一含 ``per_question`` 字段的 evaluation JSON（multi-hop trio / memory family /
ablation 都支持）。

CLI
---
::

    cd 任务一实验
    .venv_eval/bin/python experiments/audit/bootstrap_ci_single_audit.py \\
        --json data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json
    .venv_eval/bin/python experiments/audit/bootstrap_ci_single_audit.py \\
        --json data/ablation/v3_llm/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json \\
        --confidence 0.95
    .venv_eval/bin/python experiments/audit/bootstrap_ci_single_audit.py \\
        --multi data/ablation/v3_llm/*.json data/ablation/v3_llm_locomo/*.json \\
        --markdown --out docs/rebuttal/bootstrap_ci_2026-04-18.md

退出码
------
- ``0``: 成功
- ``2``: 输入文件缺失

设计原则
--------
- 1000 次 bootstrap resample（standard），seed=42 复现
- 95% percentile method（standard）
- 同时对 baseline / hdmm / delta 三组指标算 CI
- 不修改输入 JSON

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BOOTSTRAP_N = 1000
DEFAULT_RNG_SEED = 42

KEY_PAIRS_PER_Q = (
    ("baseline_recall2", "hdmm_recall2", "R@2"),
    ("baseline_recall4", "hdmm_recall4", "R@4"),
    ("ppr_r2", "hdmm_r2", "R@2"),
    ("ppr_r4", "hdmm_r4", "R@4"),
    ("ppr_r5", "hdmm_r5", "R@5"),
    ("ppr_r10", "hdmm_r10", "R@10"),
    ("proxy_r2", "hdmm_r2", "R@2 (vs proxy)"),
    ("proxy_r4", "hdmm_r4", "R@4 (vs proxy)"),
)


def bootstrap_ci(
    arr: np.ndarray,
    confidence: float,
    n_resample: int,
    rng: np.random.Generator,
) -> Tuple[float, float, float]:
    """Return (mean, ci_lo, ci_hi) via percentile bootstrap."""
    n = len(arr)
    if n < 2:
        m = float(arr[0]) if n == 1 else float("nan")
        return m, m, m
    idx = rng.integers(0, n, size=(n_resample, n))
    means = arr[idx].mean(axis=1)
    alpha = (1.0 - confidence) / 2.0
    lo = float(np.quantile(means, alpha))
    hi = float(np.quantile(means, 1.0 - alpha))
    return float(arr.mean()), lo, hi


def compute_for_file(
    path: Path,
    confidence: float,
    n_resample: int,
    rng_seed: int,
) -> Optional[Dict]:
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"[skip] {path}: {exc}", file=sys.stderr)
        return None
    rows = d.get("per_question", [])
    if not rows:
        return None
    rng = np.random.default_rng(rng_seed)
    out: Dict[str, Dict] = {}
    for b_key, h_key, label in KEY_PAIRS_PER_Q:
        b_vals = []
        h_vals = []
        for r in rows:
            if b_key not in r or h_key not in r:
                continue
            try:
                b_vals.append(float(r[b_key]))
                h_vals.append(float(r[h_key]))
            except (TypeError, ValueError):
                continue
        if not b_vals:
            continue
        b_arr = np.asarray(b_vals, dtype=np.float64)
        h_arr = np.asarray(h_vals, dtype=np.float64)
        d_arr = h_arr - b_arr
        b_mean, b_lo, b_hi = bootstrap_ci(b_arr, confidence, n_resample, rng)
        h_mean, h_lo, h_hi = bootstrap_ci(h_arr, confidence, n_resample, rng)
        d_mean, d_lo, d_hi = bootstrap_ci(d_arr, confidence, n_resample, rng)
        out[f"{b_key}->{h_key} ({label})"] = {
            "n": len(b_vals),
            "baseline_mean": b_mean,
            "baseline_ci_lo": b_lo,
            "baseline_ci_hi": b_hi,
            "hdmm_mean": h_mean,
            "hdmm_ci_lo": h_lo,
            "hdmm_ci_hi": h_hi,
            "delta_mean": d_mean,
            "delta_ci_lo": d_lo,
            "delta_ci_hi": d_hi,
            "delta_significant": d_lo > 0,  # 95% CI excludes 0
        }
    return out


def render_text(by_file: Dict[str, Dict]) -> str:
    lines: List[str] = ["=== HDMM bootstrap CI audit (R-03 single-file mode) ==="]
    for fname in sorted(by_file):
        info = by_file[fname]
        lines.append("")
        lines.append(f"  [{fname}]")
        for key, s in sorted(info.items()):
            sig = "**SIG**" if s["delta_significant"] else "  ns "
            lines.append(
                f"    {key:<35s}  n={s['n']:<3d}  PPR mean={s['baseline_mean']:.3g} "
                f"[{s['baseline_ci_lo']:.3g},{s['baseline_ci_hi']:.3g}]  "
                f"HDMM mean={s['hdmm_mean']:.3g} [{s['hdmm_ci_lo']:.3g},{s['hdmm_ci_hi']:.3g}]  "
                f"Δ mean={s['delta_mean']:+.3g} [{s['delta_ci_lo']:+.3g},{s['delta_ci_hi']:+.3g}]  {sig}"
            )
    return "\n".join(lines)


def render_md(by_file: Dict[str, Dict], confidence: float) -> str:
    lines: List[str] = [
        f"# HDMM Bootstrap {int(confidence*100)}% CI Audit (RAR R-03 single-file mode)",
        "",
        f"> 服务于 review_v2 Tier C #16 (\"主表 6 行无 CI\") + #17 (\"single-seed?\")",
        f"> 1000 次 bootstrap resample, percentile method, seed={DEFAULT_RNG_SEED}",
        f"> Δ significant = 95% bootstrap CI excludes 0",
        "",
    ]
    for fname in sorted(by_file):
        info = by_file[fname]
        lines.append(f"## `{fname}`")
        lines.append("")
        if not info:
            lines.append("_no eligible per_question fields_")
            lines.append("")
            continue
        lines.append("| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |")
        lines.append("| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |")
        for key, s in sorted(info.items()):
            sig = "**✓**" if s["delta_significant"] else "ns"
            lines.append(
                f"| `{key}` | {s['n']} | "
                f"{s['baseline_mean']:.3g} | [{s['baseline_ci_lo']:.3g},{s['baseline_ci_hi']:.3g}] | "
                f"{s['hdmm_mean']:.3g} | [{s['hdmm_ci_lo']:.3g},{s['hdmm_ci_hi']:.3g}] | "
                f"{s['delta_mean']:+.3g} | [{s['delta_ci_lo']:+.3g},{s['delta_ci_hi']:+.3g}] | "
                f"{sig} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Bootstrap CI on single eval JSON (RAR R-03 helper).")
    ap.add_argument("--json", type=Path, default=None, help="single JSON file")
    ap.add_argument("--multi", nargs="*", default=None, help="glob list of multiple JSON files")
    ap.add_argument("--confidence", type=float, default=0.95)
    ap.add_argument("--bootstrap-n", type=int, default=DEFAULT_BOOTSTRAP_N)
    ap.add_argument("--rng-seed", type=int, default=DEFAULT_RNG_SEED)
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    files: List[Path] = []
    if args.json:
        files.append(args.json)
    if args.multi:
        for pat in args.multi:
            files.extend(Path(p) for p in glob.glob(pat))
    if not files:
        print("[fatal] no input file(s); use --json or --multi", file=sys.stderr)
        return 2

    by_file: Dict[str, Dict] = {}
    for f in files:
        if not f.is_file():
            print(f"[skip] {f}: not a file", file=sys.stderr)
            continue
        result = compute_for_file(f, args.confidence, args.bootstrap_n, args.rng_seed)
        if result:
            by_file[str(f.relative_to(PROJECT_ROOT)) if f.is_absolute() else str(f)] = result

    if not by_file:
        print("[fatal] no eligible files", file=sys.stderr)
        return 2

    if args.markdown:
        md = render_md(by_file, args.confidence)
        if args.out is not None:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(md, encoding="utf-8")
            print(f"[wrote] {args.out}", file=sys.stderr)
        print(md)
    else:
        print(render_text(by_file))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

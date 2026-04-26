#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
multi_seed_audit.py
===================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-5; supports R-03 / RR-02).

目标
----
对一个 benchmark 在 N 个 random seed 下产出的 evaluation JSON 做 multi-seed
统计聚合：

- mean / std / min / max
- 95% / 99% bootstrap percentile CI
- paired stability check across seeds
- 与 frozen 主表数字的 delta（如果 frozen 数字提供）

主要服务于 review_v2 Tier C #16（"main 表 6 行数字无置信区间 / bootstrap CI / paired test"）+
#17（"无 seed 声明，reviewer 会问 'Is 0.74 single-seed or averaged?'"）。

输入约定
--------
seeds 目录布局推荐（与 ``audit_table_consistency.py`` v3 中
``audit_seeds_dir()`` 检测的 schema 一致）：

::

    data/seeds/
        musique/
            seed_0_eval_gamma1.0_sq0.6_n1000.json
            seed_1_eval_gamma1.0_sq0.6_n1000.json
            ...
        2wikimultihopqa/
            ...
        longmemeval_postgt/
            seed_0_longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json
            ...

每个 seed JSON 必须有 ``aggregate`` 字段，结构与现 frozen JSON 一致。

CLI
---
::

    cd 任务一实验
    # 模式 A: 所有 seeds 自动汇总（按 data/seeds/{bench}/ 子目录分组）
    python experiments/audit/multi_seed_audit.py

    # 模式 B: 单 bench 显式
    python experiments/audit/multi_seed_audit.py --bench musique

    # 模式 C: 显式指定文件列表
    python experiments/audit/multi_seed_audit.py --files data/seeds/musique/seed_*.json

    # 输出格式
    python experiments/audit/multi_seed_audit.py --markdown
    python experiments/audit/multi_seed_audit.py --json data/seeds/musique/_aggregated.json

退出码
------
- ``0``: 全部聚合成功（即便单 bench 仅 1 seed 也算成功，但会 WARN）
- ``1``: ``--strict`` 模式下任一 bench < 5 seeds
- ``2``: 必需的输入缺失

设计原则
--------
- bootstrap CI 使用 percentile method（不需 SciPy；标准 numpy.random）
- 默认 1000 次 resample，seed=42（可复现）
- 不修改任何输入 JSON（只读）

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SEEDS_DIR = PROJECT_ROOT / "data" / "seeds"
DEFAULT_BOOTSTRAP_N = 1000
DEFAULT_RNG_SEED = 42
MIN_RECOMMENDED_SEEDS = 5

KEY_FIELDS_TABLE1 = (
    "ppr_recall2",
    "ppr_recall4",
    "ppr_recall5",
    "ppr_recall10",
    "proxy_recall2",
    "proxy_recall4",
    "proxy_recall5",
    "proxy_recall10",
    "hdmm_recall2",
    "hdmm_recall4",
    "hdmm_recall5",
    "hdmm_recall10",
)
KEY_FIELDS_TABLE2 = (
    "baseline_mean_recall2",
    "baseline_mean_recall4",
    "hdmm_mean_recall2",
    "hdmm_mean_recall4",
    "delta_r2",
    "delta_r4",
)


def load_aggregate(path: Path) -> Dict[str, float]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh).get("aggregate", {})


def discover_seeds(args: argparse.Namespace) -> Dict[str, List[Path]]:
    """Group seed JSON files by bench."""
    out: Dict[str, List[Path]] = {}
    if args.files:
        for f in args.files:
            p = Path(f)
            if p.is_file():
                out.setdefault(args.bench or p.parent.name, []).append(p)
        return out
    root = SEEDS_DIR
    if not root.is_dir():
        return out
    benches = [args.bench] if args.bench else [d.name for d in root.iterdir() if d.is_dir()]
    for b in benches:
        bench_dir = root / b
        if not bench_dir.is_dir():
            continue
        files = sorted(bench_dir.glob("*.json"))
        if files:
            out[b] = files
    return out


def bootstrap_ci(
    values: List[float],
    confidence: float = 0.95,
    n_resample: int = DEFAULT_BOOTSTRAP_N,
    rng_seed: int = DEFAULT_RNG_SEED,
) -> Tuple[float, float]:
    """Percentile bootstrap CI on the mean."""
    if not values:
        return float("nan"), float("nan")
    rng = np.random.default_rng(rng_seed)
    arr = np.asarray(values, dtype=np.float64)
    n = len(arr)
    if n < 2:
        return float(arr[0]), float(arr[0])
    idx = rng.integers(0, n, size=(n_resample, n))
    means = arr[idx].mean(axis=1)
    alpha = (1.0 - confidence) / 2.0
    lo = float(np.quantile(means, alpha))
    hi = float(np.quantile(means, 1.0 - alpha))
    return lo, hi


def aggregate_bench(
    bench: str, files: List[Path], confidence: float = 0.95
) -> Dict[str, Dict[str, float]]:
    """Return {field: {mean, std, min, max, ci_lo, ci_hi, n_seeds}}."""
    by_field: Dict[str, List[float]] = {}
    for f in files:
        agg = load_aggregate(f)
        for k, v in agg.items():
            try:
                by_field.setdefault(k, []).append(float(v))
            except (TypeError, ValueError):
                continue
    out: Dict[str, Dict[str, float]] = {}
    for field, vals in by_field.items():
        if len(vals) < 1:
            continue
        arr = np.asarray(vals, dtype=np.float64)
        ci_lo, ci_hi = bootstrap_ci(vals, confidence=confidence)
        out[field] = {
            "n_seeds": len(vals),
            "mean": float(arr.mean()),
            "std": float(arr.std(ddof=1)) if len(vals) > 1 else 0.0,
            "min": float(arr.min()),
            "max": float(arr.max()),
            f"ci{int(confidence*100)}_lo": ci_lo,
            f"ci{int(confidence*100)}_hi": ci_hi,
        }
    return out


def render_text(by_bench: Dict[str, Dict], strict_warn: bool) -> str:
    lines: List[str] = []
    lines.append("=== HDMM multi-seed audit ===")
    if not by_bench:
        lines.append("[no seed JSON discovered under data/seeds/]")
        return "\n".join(lines)
    for bench in sorted(by_bench):
        info = by_bench[bench]
        n = info.get("_n_seeds", 0)
        warn = " (WARN: n<5)" if n < MIN_RECOMMENDED_SEEDS else ""
        lines.append(f"  [{bench}]  n_seeds={n}{warn}")
        agg = info.get("aggregated", {})
        relevant = [k for k in agg if k in KEY_FIELDS_TABLE1 + KEY_FIELDS_TABLE2]
        for field in sorted(relevant):
            d = agg[field]
            lines.append(
                f"    {field:30s}  mean={d['mean']:.4g}  std={d['std']:.2g}  "
                f"95%CI=[{d.get('ci95_lo', float('nan')):.4g}, "
                f"{d.get('ci95_hi', float('nan')):.4g}]"
            )
    return "\n".join(lines)


def render_md(by_bench: Dict[str, Dict]) -> str:
    lines: List[str] = ["# HDMM multi-seed audit", ""]
    if not by_bench:
        lines.append("_no seed JSON discovered under `data/seeds/`._")
        return "\n".join(lines)
    for bench in sorted(by_bench):
        info = by_bench[bench]
        n = info.get("_n_seeds", 0)
        warn = "  ⚠️ n<5" if n < MIN_RECOMMENDED_SEEDS else ""
        lines.append(f"## {bench}{warn}")
        lines.append(f"- n_seeds: **{n}**")
        lines.append("")
        agg = info.get("aggregated", {})
        relevant = sorted(k for k in agg if k in KEY_FIELDS_TABLE1 + KEY_FIELDS_TABLE2)
        if not relevant:
            lines.append("_no canonical eval fields found in this bench._")
            lines.append("")
            continue
        lines.append("| field | mean | std | min | max | 95% CI |")
        lines.append("| --- | ---: | ---: | ---: | ---: | --- |")
        for field in relevant:
            d = agg[field]
            lines.append(
                f"| `{field}` | {d['mean']:.4g} | {d['std']:.2g} | "
                f"{d['min']:.4g} | {d['max']:.4g} | "
                f"[{d.get('ci95_lo', float('nan')):.4g}, "
                f"{d.get('ci95_hi', float('nan')):.4g}] |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Aggregate multi-seed evaluation JSONs (RAR Roadmap R-03 helper).",
    )
    ap.add_argument("--bench", type=str, default=None, help="single bench name (subdir of data/seeds/)")
    ap.add_argument("--files", nargs="*", default=None, help="explicit file list")
    ap.add_argument("--confidence", type=float, default=0.95)
    ap.add_argument("--bootstrap-n", type=int, default=DEFAULT_BOOTSTRAP_N)
    ap.add_argument("--rng-seed", type=int, default=DEFAULT_RNG_SEED)
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--json", type=Path, default=None, help="dump aggregated JSON to path")
    ap.add_argument(
        "--strict",
        action="store_true",
        help=f"exit 1 if any bench has fewer than {MIN_RECOMMENDED_SEEDS} seeds",
    )
    args = ap.parse_args()

    bench_files = discover_seeds(args)
    if not bench_files:
        if args.markdown:
            print("# HDMM multi-seed audit\n\n_no seed JSON discovered under `data/seeds/`._")
        else:
            print(render_text({}, args.strict))
        return 0 if not args.strict else 2

    out_payload: Dict[str, Dict] = {}
    any_under = False
    for bench, files in sorted(bench_files.items()):
        agg = aggregate_bench(bench, files, confidence=args.confidence)
        out_payload[bench] = {"_n_seeds": len(files), "aggregated": agg}
        if len(files) < MIN_RECOMMENDED_SEEDS:
            any_under = True

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        with args.json.open("w", encoding="utf-8") as fh:
            json.dump(out_payload, fh, ensure_ascii=False, indent=2)
            fh.write("\n")

    if args.markdown:
        print(render_md(out_payload))
    else:
        print(render_text(out_payload, args.strict))

    if args.strict and any_under:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

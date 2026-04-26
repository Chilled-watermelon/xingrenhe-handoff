#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_table_consistency.py
==========================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-2).

目标
----
对照 ``docs/plans/2026-04-16-main-text-tables-freeze.md`` 中冻结的
**Table 1**（public multi-hop trio）与 **Table 2**（memory family）数字，
比对仓库内对应 evaluation JSON 的 ``aggregate`` 字段；任何 ``|frozen - actual|
> tolerance`` 的差异立即红色飘红并 ``exit(1)``，使 CI / pre-commit 可挂钩。

冻结源（与 ``2026-04-16-main-text-tables-freeze.md`` 严格一致）
------------------------------------------------------------
- Table 1：``data/official_bench/{musique,2wikimultihopqa,hotpotqa}/eval_gamma1.0_sq0.6_n1000.remote.json``
- Table 2：
  - ``data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json``
  - ``data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json``
  - ``data/locomo_100k_report_ppr_fixed06.json``
  - ``data/locomo_100k_report_hipporag2proxy_fixed06.json``
  - ``data/lamp_qa_sc_100k_report_ppr_fixed06.json``
  - ``data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json``

CLI
---
::

    cd 任务一实验
    python experiments/audit/audit_table_consistency.py
    python experiments/audit/audit_table_consistency.py --tolerance 0.001
    python experiments/audit/audit_table_consistency.py --markdown   # 打印 GitHub-flavored 报告
    python experiments/audit/audit_table_consistency.py --no-color   # CI 友好
    python experiments/audit/audit_table_consistency.py --skip-efficiency   # 仅 frozen 数字，跳过 efficiency / ablation schema

退出码
------
- ``0``: 全部通过
- ``1``: 至少一行差异超阈
- ``2``: 必需的 JSON 缺失（rebuttal evidence 失败）

附加审计章节（v2，2026-04-18 加入）
----------------------------------
除冻结 Table 1 / Table 2 数字外，本脚本同时执行：

1. **EFFICIENCY_INVARIANTS**：``data/official_bench/efficiency_summary.json``
   - schema_version 必须 ≥ ``v0.1``
   - 每行 ``graph_avg_degree``（如果非 null）必须 ``> 2.0``（SOP 铁律四）
   - 每行 ``gamma`` 必须 ∈ {1.0, 8.0}（multi-hop trio 用 1.0；memory family LoCoMo / LaMP-QA 用 8.0；LongMemEval 用 1.0）
   - 每行 ``baseline_label`` 必须 ∈ {"PPR", "H2-proxy", "HDMM", "HippoRAG2 PPR", "HippoRAG2 proxy"}

2. **ABLATION_SCHEMA**（如 ``data/ablation/`` 下 ``*hdmm_ablation*.json`` 存在）：
   - ``aggregate.ablation_tag`` 必须 ∈ {"full", "wo_value", "wo_retention", "wo_graph", "wo_revision"}
   - ``aggregate.hdmm_mean_recall2`` / ``hdmm_mean_recall4`` 必须存在
   - ``metadata.gamma`` 必须 = 文件名中的 γ（如 ``gamma_1_*.json`` → γ=1.0）

设计原则
--------
- **Hardcoded frozen numbers**：本脚本将冻结表数字以代码常量内嵌；这是有意为之，
  因为冻结表本身就是审计的"权威"，任何后续 JSON 重跑都必须先与该常量比对。
- **Tolerance 默认 1e-3**：与 1 号在 role_prompts 与 master plan 中的容差口径一致
  （"任何差距超过 0.001 的数字直接飘红报错"）。
- **Per-field 报告**：每行 mismatch 都附 (frozen, actual, abs_diff)，方便定位。

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"

ANSI_RED = "\033[91m"
ANSI_GREEN = "\033[92m"
ANSI_YELLOW = "\033[93m"
ANSI_RESET = "\033[0m"


@dataclass(frozen=True)
class FrozenRow:
    """One row in the frozen Tables 1 / 2."""

    bench: str
    table: str
    json_path: Path
    fields: Dict[str, float]


TABLE1_FROZEN: List[FrozenRow] = [
    FrozenRow(
        bench="MuSiQue",
        table="Table 1",
        json_path=DATA_ROOT / "official_bench" / "musique" / "eval_gamma1.0_sq0.6_n1000.remote.json",
        fields={
            "ppr_recall2": 0.0715,
            "ppr_recall4": 0.1208,
            "ppr_recall5": 0.1484,
            "ppr_recall10": 0.2776,
            "proxy_recall2": 0.2307,
            "proxy_recall4": 0.3004,
            "proxy_recall5": 0.318,
            "proxy_recall10": 0.368,
            "hdmm_recall2": 0.3032,
            "hdmm_recall4": 0.3593,
            "hdmm_recall5": 0.3757,
            "hdmm_recall10": 0.4245,
            "delta_ppr_2": 0.2317,
            "delta_ppr_4": 0.2385,
            "delta_ppr_5": 0.2272,
            "delta_ppr_10": 0.1469,
            "delta_proxy_2": 0.0724,
            "delta_proxy_4": 0.0589,
            "delta_proxy_5": 0.0577,
            "delta_proxy_10": 0.0565,
        },
    ),
    FrozenRow(
        bench="2WikiMultihopQA",
        table="Table 1",
        json_path=DATA_ROOT / "official_bench" / "2wikimultihopqa" / "eval_gamma1.0_sq0.6_n1000.remote.json",
        fields={
            "ppr_recall2": 0.2245,
            "ppr_recall4": 0.3113,
            "ppr_recall5": 0.354,
            "ppr_recall10": 0.5315,
            "proxy_recall2": 0.4265,
            "proxy_recall4": 0.531,
            "proxy_recall5": 0.5543,
            "proxy_recall10": 0.616,
            "hdmm_recall2": 0.5128,
            "hdmm_recall4": 0.597,
            "hdmm_recall5": 0.618,
            "hdmm_recall10": 0.6623,
            "delta_ppr_2": 0.2883,
            "delta_ppr_4": 0.2857,
            "delta_ppr_5": 0.264,
            "delta_ppr_10": 0.1308,
            "delta_proxy_2": 0.0863,
            "delta_proxy_4": 0.066,
            "delta_proxy_5": 0.0637,
            "delta_proxy_10": 0.0463,
        },
    ),
    FrozenRow(
        bench="HotpotQA",
        table="Table 1",
        json_path=DATA_ROOT / "official_bench" / "hotpotqa" / "eval_gamma1.0_sq0.6_n1000.remote.json",
        fields={
            "ppr_recall2": 0.1915,
            "ppr_recall4": 0.3005,
            "ppr_recall5": 0.359,
            "ppr_recall10": 0.5485,
            "proxy_recall2": 0.3665,
            "proxy_recall4": 0.4755,
            "proxy_recall5": 0.5055,
            "proxy_recall10": 0.59,
            "hdmm_recall2": 0.58,
            "hdmm_recall4": 0.704,
            "hdmm_recall5": 0.74,
            "hdmm_recall10": 0.8055,
            "delta_ppr_2": 0.3885,
            "delta_ppr_4": 0.4035,
            "delta_ppr_5": 0.381,
            "delta_ppr_10": 0.257,
            "delta_proxy_2": 0.2135,
            "delta_proxy_4": 0.2285,
            "delta_proxy_5": 0.2345,
            "delta_proxy_10": 0.2155,
        },
    ),
]


TABLE2_FROZEN: List[FrozenRow] = [
    FrozenRow(
        bench="LongMemEval (postgt) — PPR baseline",
        table="Table 2",
        json_path=DATA_ROOT / "longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json",
        fields={
            "baseline_mean_recall2": 0.0860674603174603,
            "baseline_mean_recall4": 0.13523412698412698,
            "ppr_mean_recall2": 0.0860674603174603,
            "ppr_mean_recall4": 0.13523412698412698,
            "hdmm_mean_recall2": 0.23605158730158732,
            "hdmm_mean_recall4": 0.3062579365079365,
            "delta_r2": 0.149984126984127,
            "delta_r4": 0.1710238095238095,
        },
    ),
    FrozenRow(
        bench="LongMemEval (postgt) — H2-proxy baseline",
        table="Table 2",
        json_path=DATA_ROOT / "longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json",
        fields={
            "baseline_mean_recall2": 0.11291666666666667,
            "baseline_mean_recall4": 0.17530555555555555,
            "hdmm_mean_recall2": 0.23605158730158732,
            "hdmm_mean_recall4": 0.3062579365079365,
            "delta_r2": 0.12313492063492065,
            "delta_r4": 0.13095238095238093,
        },
    ),
    FrozenRow(
        bench="LoCoMo (100k extension) — PPR baseline",
        table="Table 2",
        json_path=DATA_ROOT / "locomo_100k_report_ppr_fixed06.json",
        fields={
            "baseline_mean_recall2": 0.06059523809523809,
            "baseline_mean_recall4": 0.07761904761904762,
            "hdmm_mean_recall2": 0.239004329004329,
            "hdmm_mean_recall4": 0.35967532467532465,
            "delta_r2": 0.1784090909090909,
            "delta_r4": 0.282056277056277,
        },
    ),
    FrozenRow(
        bench="LoCoMo (100k extension) — H2-proxy baseline",
        table="Table 2",
        json_path=DATA_ROOT / "locomo_100k_report_hipporag2proxy_fixed06.json",
        fields={
            "baseline_mean_recall2": 0.07952380952380952,
            "baseline_mean_recall4": 0.10488095238095237,
            "hdmm_mean_recall2": 0.239004329004329,
            "hdmm_mean_recall4": 0.35967532467532465,
            "delta_r2": 0.15948051948051947,
            "delta_r4": 0.2547943722943723,
        },
    ),
    FrozenRow(
        bench="LaMP-QA (sc_100k extension) — PPR baseline",
        table="Table 2",
        json_path=DATA_ROOT / "lamp_qa_sc_100k_report_ppr_fixed06.json",
        fields={
            "baseline_mean_recall2": 0.21176190476190476,
            "baseline_mean_recall4": 0.25211904761904763,
            "hdmm_mean_recall2": 0.32376190476190475,
            "hdmm_mean_recall4": 0.4842857142857143,
            "delta_r2": 0.11199999999999999,
            "delta_r4": 0.2321666666666667,
        },
    ),
    FrozenRow(
        bench="LaMP-QA (sc_100k extension) — H2-proxy baseline",
        table="Table 2",
        json_path=DATA_ROOT / "lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json",
        fields={
            "baseline_mean_recall2": 0.25035714285714283,
            "baseline_mean_recall4": 0.25702380952380954,
            "hdmm_mean_recall2": 0.32376190476190475,
            "hdmm_mean_recall4": 0.4842857142857143,
            "delta_r2": 0.07340476190476192,
            "delta_r4": 0.22726190476190478,
        },
    ),
]

ALL_FROZEN: List[FrozenRow] = TABLE1_FROZEN + TABLE2_FROZEN


def colorize(text: str, code: str, enable: bool) -> str:
    if not enable:
        return text
    return f"{code}{text}{ANSI_RESET}"


def load_aggregate(path: Path) -> Dict[str, float]:
    with path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)
    return data.get("aggregate", {})


def audit_row(
    row: FrozenRow,
    tol: float,
    color: bool,
) -> Tuple[bool, List[Tuple[str, float, float, float]]]:
    """Audit one frozen row; return (ok, mismatches=[(field, frozen, actual, abs_diff)])."""
    if not row.json_path.is_file():
        return False, [("__file_missing__", float("nan"), float("nan"), float("nan"))]

    actual = load_aggregate(row.json_path)
    mismatches: List[Tuple[str, float, float, float]] = []
    for field, frozen_val in row.fields.items():
        if field not in actual:
            mismatches.append((field, frozen_val, float("nan"), float("nan")))
            continue
        try:
            got = float(actual[field])
        except (TypeError, ValueError):
            mismatches.append((field, frozen_val, float("nan"), float("nan")))
            continue
        diff = abs(frozen_val - got)
        if diff > tol:
            mismatches.append((field, frozen_val, got, diff))
    return len(mismatches) == 0, mismatches


def render_text(report: List[Tuple[FrozenRow, bool, list]], color: bool) -> str:
    lines: List[str] = []
    n_pass = sum(1 for _, ok, _ in report if ok)
    n_fail = len(report) - n_pass
    header = f"=== HDMM Frozen-Table Audit  (rows={len(report)}, pass={n_pass}, fail={n_fail}) ==="
    lines.append(colorize(header, ANSI_GREEN if n_fail == 0 else ANSI_YELLOW, color))
    for row, ok, ms in report:
        tag = colorize("OK  ", ANSI_GREEN, color) if ok else colorize("FAIL", ANSI_RED, color)
        lines.append(f"  [{tag}] {row.table}  {row.bench}")
        lines.append(f"           json: {row.json_path}")
        if ok:
            continue
        for field, frozen, got, diff in ms:
            if field == "__file_missing__":
                lines.append(colorize("           >> FILE NOT FOUND", ANSI_RED, color))
                continue
            if got != got:
                lines.append(
                    colorize(
                        f"           >> {field:30s}  frozen={frozen:.6g}  actual=<missing>",
                        ANSI_RED,
                        color,
                    )
                )
                continue
            lines.append(
                colorize(
                    f"           >> {field:30s}  frozen={frozen:.6g}  actual={got:.6g}  |Δ|={diff:.6g}",
                    ANSI_RED,
                    color,
                )
            )
    return "\n".join(lines)


def render_markdown(report: List[Tuple[FrozenRow, bool, list]], tol: float) -> str:
    lines: List[str] = ["# HDMM Frozen-Table Audit Report", ""]
    n_pass = sum(1 for _, ok, _ in report if ok)
    n_fail = len(report) - n_pass
    lines.append(f"- rows: **{len(report)}**, pass: **{n_pass}**, fail: **{n_fail}**")
    lines.append(f"- tolerance: `{tol}`")
    lines.append("")
    lines.append("| Table | Bench | Status | json |")
    lines.append("| --- | --- | :---: | --- |")
    for row, ok, _ms in report:
        status = "OK" if ok else "FAIL"
        lines.append(f"| {row.table} | {row.bench} | **{status}** | `{row.json_path.name}` |")
    lines.append("")
    if n_fail:
        lines.append("## Mismatches")
        for row, ok, ms in report:
            if ok:
                continue
            lines.append(f"### {row.table} — {row.bench}")
            lines.append(f"- json: `{row.json_path}`")
            lines.append("")
            lines.append("| field | frozen | actual | |Δ| |")
            lines.append("| --- | ---: | ---: | ---: |")
            for field, frozen, got, diff in ms:
                if field == "__file_missing__":
                    lines.append("| — | — | (file missing) | — |")
                    continue
                if got != got:
                    lines.append(f"| `{field}` | {frozen:.6g} | (missing) | — |")
                    continue
                lines.append(f"| `{field}` | {frozen:.6g} | {got:.6g} | {diff:.6g} |")
            lines.append("")
    return "\n".join(lines)


EFFICIENCY_JSON = DATA_ROOT / "official_bench" / "efficiency_summary.json"
ABLATION_DIR = DATA_ROOT / "ablation"
SEEDS_DIR = DATA_ROOT / "seeds"

VALID_GAMMA = {1.0, 8.0}
VALID_BASELINE_LABEL = {"PPR", "H2-proxy", "HDMM", "HippoRAG2 PPR", "HippoRAG2 proxy"}
VALID_ABLATION_TAGS = {"full", "wo_value", "wo_retention", "wo_graph", "wo_revision"}

MIN_RECOMMENDED_SEEDS = 5


def audit_efficiency_invariants() -> List[Tuple[str, bool, str]]:
    """Audit efficiency_summary.json. Returns list of (rule, ok, detail)."""
    out: List[Tuple[str, bool, str]] = []
    if not EFFICIENCY_JSON.is_file():
        out.append(("efficiency_summary.json present", False, f"missing: {EFFICIENCY_JSON}"))
        return out
    try:
        data = json.loads(EFFICIENCY_JSON.read_text(encoding="utf-8"))
    except Exception as exc:
        out.append(("efficiency_summary.json parse", False, str(exc)))
        return out

    sv = str(data.get("schema_version", ""))
    if not sv.startswith("v0.") and not sv.startswith("v1.") and not sv.startswith("v2."):
        out.append(("schema_version >= v0.1", False, f"got '{sv}'"))
    else:
        out.append(("schema_version present", True, sv))

    rows = data.get("rows", [])
    out.append(("rows count > 0", len(rows) > 0, f"n={len(rows)}"))

    for i, row in enumerate(rows):
        bench = row.get("benchmark", f"row{i}")
        sysname = row.get("system", "?")
        prefix = f"row[{i}] {bench}/{sysname}"
        gamma = row.get("gamma")
        if gamma is not None and float(gamma) not in VALID_GAMMA:
            out.append(
                (f"{prefix} gamma in {sorted(VALID_GAMMA)}", False, f"got {gamma}")
            )
        avg_deg = row.get("graph_avg_degree")
        if avg_deg is not None:
            if float(avg_deg) <= 2.0:
                out.append(
                    (f"{prefix} graph_avg_degree > 2.0 (SOP 铁律四)", False, f"got {avg_deg}")
                )
        bl = row.get("baseline_label")
        if bl is not None and bl not in VALID_BASELINE_LABEL:
            out.append(
                (f"{prefix} baseline_label in {sorted(VALID_BASELINE_LABEL)}", False, f"got '{bl}'")
            )
    return out


def audit_ablation_schema() -> List[Tuple[str, bool, str]]:
    """Audit data/ablation/*hdmm_ablation*.json files. Returns list of (rule, ok, detail).

    Recurses one level: also checks ``data/ablation/sandbox/*hdmm_ablation*.json``.
    Each file contributes ≥ 1 status row (PASS or FAIL with reason).
    """
    out: List[Tuple[str, bool, str]] = []
    if not ABLATION_DIR.is_dir():
        out.append(("ablation dir present", True, f"absent (no ablation runs yet): {ABLATION_DIR}"))
        return out
    files = sorted(ABLATION_DIR.glob("*hdmm_ablation*.json")) + sorted(
        ABLATION_DIR.glob("**/*hdmm_ablation*.json")
    )
    files = sorted(set(files))
    files = [
        f
        for f in files
        if "summary" not in f.name and "aggregate" not in f.name
    ]
    out.append(("ablation files discovered (excl. *summary* / *aggregate*)", True, f"n={len(files)}"))

    found_tags: set = set()

    for f in files:
        prefix = f.name
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:
            out.append((f"{prefix}", False, f"parse error: {exc}"))
            continue
        agg = data.get("aggregate", {})
        meta = data.get("metadata", {})
        problems: List[str] = []

        tag = agg.get("ablation_tag") or meta.get("ablation_tag")
        if tag not in VALID_ABLATION_TAGS:
            problems.append(f"ablation_tag='{tag}' not in {sorted(VALID_ABLATION_TAGS)}")
        else:
            found_tags.add(tag)
        for key in ("hdmm_mean_recall2", "hdmm_mean_recall4"):
            if key not in agg:
                problems.append(f"missing aggregate.{key}")

        gamma_meta = meta.get("gamma")
        m = re.search(r"gamma_(\d+(?:\.\d+)?)_", f.name)
        if m and gamma_meta is not None:
            gamma_name = float(m.group(1))
            if abs(float(gamma_meta) - gamma_name) > 1e-6:
                problems.append(
                    f"gamma name={gamma_name} != metadata.gamma={gamma_meta}"
                )

        n_q = meta.get("n_questions") or meta.get("n_questions_evaluated")
        detail = f"tag='{tag}'  gamma={gamma_meta}  n={n_q}"
        if problems:
            out.append((prefix, False, "; ".join(problems)))
        else:
            out.append((prefix, True, detail))

    missing_tags = VALID_ABLATION_TAGS - found_tags
    if files:
        if missing_tags:
            out.append(
                (
                    "WARN: complete 5-tag set",
                    True,
                    f"in-progress; missing tags: {sorted(missing_tags)} "
                    f"(not a hard fail; W1-T4 may still be running)",
                )
            )
        else:
            out.append(
                ("complete 5-tag set", True, "all 5 ablation tags present")
            )
    return out


def audit_seeds_dir() -> List[Tuple[str, bool, str]]:
    """Audit data/seeds/{benchmark}/seed_*.json for multi-seed reporting (RR-06).

    Schema requirements (per RAR statistical significance proposal):
      - Each seed JSON contains a top-level ``aggregate`` block (same as eval JSON)
      - JSON file name pattern: ``seed_<seed_id>_<bench>.json`` or ``<bench>_seed<id>.json``
      - For any benchmark with ≥ 1 seed file present, RECOMMEND ≥ ``MIN_RECOMMENDED_SEEDS``
        seeds to support 95% bootstrap CI; warn (not fail) if below.

    Returns list of (rule, ok, detail). 数据缺失时返回提示，**不**视为 FAIL（seeds 是 P1 增强，不阻塞主线）。
    """
    out: List[Tuple[str, bool, str]] = []
    if not SEEDS_DIR.is_dir():
        out.append(
            (
                "WARN: data/seeds/ present (multi-seed for stat significance)",
                True,
                "absent — RAR Roadmap R-03 candidate; not a hard fail",
            )
        )
        return out
    by_bench: Dict[str, List[Path]] = {}
    for f in SEEDS_DIR.rglob("*.json"):
        if not f.is_file():
            continue
        m = re.match(r"^(?:seed_\d+_)?(?P<bench>[\w\.-]+?)(?:_seed\d+)?\.json$", f.name)
        bench = m.group("bench") if m else f.stem
        by_bench.setdefault(bench, []).append(f)

    if not by_bench:
        out.append(("seeds dir non-empty", False, "no seed JSON files"))
        return out

    out.append(("seeds dir present", True, f"{len(by_bench)} bench(es) covered"))
    for bench, files in sorted(by_bench.items()):
        n = len(files)
        if n < MIN_RECOMMENDED_SEEDS:
            out.append(
                (
                    f"WARN: {bench} n_seeds ≥ {MIN_RECOMMENDED_SEEDS}",
                    True,
                    f"n={n} < {MIN_RECOMMENDED_SEEDS} (review_v2 Tier C #16/#17 risk; not a hard fail)",
                )
            )
        else:
            out.append((f"{bench} n_seeds ≥ {MIN_RECOMMENDED_SEEDS}", True, f"n={n}"))
    return out


def render_extension(eff_rows: list, abl_rows: list, seed_rows: list, color: bool) -> str:
    lines: List[str] = ["", colorize("=== Extension Audits (efficiency / ablation / seeds) ===",
                                     ANSI_GREEN, color)]

    def section(title: str, rows: list) -> None:
        n_pass = sum(1 for _, ok, _ in rows if ok)
        n_fail = len(rows) - n_pass
        head = f"  [{title}]  rules={len(rows)} pass={n_pass} fail={n_fail}"
        lines.append(colorize(head, ANSI_GREEN if n_fail == 0 else ANSI_RED, color))
        for rule, ok, detail in rows:
            tag = colorize("OK  ", ANSI_GREEN, color) if ok else colorize("FAIL", ANSI_RED, color)
            lines.append(f"     {tag}  {rule}  ({detail})")

    section("efficiency_summary.json", eff_rows)
    section("data/ablation/", abl_rows)
    section("data/seeds/ (multi-seed RR-06)", seed_rows)
    return "\n".join(lines)


def render_extension_markdown(eff_rows: list, abl_rows: list, seed_rows: list) -> str:
    lines: List[str] = ["", "## Extension Audits"]
    for title, rows in (
        ("efficiency_summary.json", eff_rows),
        ("data/ablation/", abl_rows),
        ("data/seeds/ (multi-seed)", seed_rows),
    ):
        n_pass = sum(1 for _, ok, _ in rows if ok)
        n_fail = len(rows) - n_pass
        lines.append(f"### {title}")
        lines.append(f"- rules: **{len(rows)}**, pass: **{n_pass}**, fail: **{n_fail}**")
        lines.append("")
        lines.append("| rule | status | detail |")
        lines.append("| --- | :---: | --- |")
        for rule, ok, detail in rows:
            status = "OK" if ok else "FAIL"
            lines.append(f"| `{rule}` | **{status}** | {detail} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Audit frozen Tables 1/2 numbers against on-disk evaluation JSON.",
    )
    ap.add_argument("--tolerance", type=float, default=1e-3)
    ap.add_argument("--markdown", action="store_true", help="emit GitHub-flavored markdown")
    ap.add_argument("--no-color", action="store_true", help="disable ANSI colors (CI)")
    ap.add_argument(
        "--skip-efficiency",
        action="store_true",
        help="skip efficiency_summary.json + data/ablation/ schema audits",
    )
    args = ap.parse_args()

    color = not args.no_color and sys.stdout.isatty() and not args.markdown

    report: List[Tuple[FrozenRow, bool, list]] = []
    file_missing = False
    for row in ALL_FROZEN:
        ok, ms = audit_row(row, args.tolerance, color)
        if any(m[0] == "__file_missing__" for m in ms):
            file_missing = True
        report.append((row, ok, ms))

    if args.markdown:
        print(render_markdown(report, args.tolerance))
    else:
        print(render_text(report, color))

    eff_rows: list = []
    abl_rows: list = []
    seed_rows: list = []
    if not args.skip_efficiency:
        eff_rows = audit_efficiency_invariants()
        abl_rows = audit_ablation_schema()
        seed_rows = audit_seeds_dir()
        if args.markdown:
            print(render_extension_markdown(eff_rows, abl_rows, seed_rows))
        else:
            print(render_extension(eff_rows, abl_rows, seed_rows, color))

    n_fail = sum(1 for _, ok, _ in report if not ok)
    n_ext_fail = sum(
        1 for _, ok, _ in eff_rows + abl_rows + seed_rows if not ok
    )

    if file_missing:
        return 2
    if n_fail or n_ext_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

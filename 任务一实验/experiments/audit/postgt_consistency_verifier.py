#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
postgt_consistency_verifier.py
==============================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-3).

目标
----
验证 LongMemEval **postgt** 协议的"baseline-independence"与"协议元数据完整性"。

postgt 协议（来自 ``docs/plans/2026-04-15-longmemeval-postgt-protocol.md``）的核心
不变量：

1. **HDMM baseline-independence**：``ppr_postgt`` 与 ``proxy_postgt`` 两个 JSON
   的 ``aggregate.hdmm_mean_recall{2,4}`` 必须**逐值相等**（HDMM 是 system-side，
   postgt gold 收紧规则对 PPR / proxy / HDMM 同一映射）。
2. **per_question gt 一致性**：两个 postgt 文件中相同 ``question`` 的
   ``gt_particle_ids`` 必须**逐值相等**（postgt 是 baseline-independent 的 gold
   重映射）。
3. **协议元数据**：
   - ``metadata.gamma`` == 1.0
   - ``metadata.n_questions`` == 100
   - ``metadata.sq_source`` == "fixed"
   - aggregate 中 ``sq_mean`` 接近 0.6
4. **win/tie/loss 与 quant_summary 一致**：从 per_question 重算
   `(HDMM > / == / < baseline)` 三元组，与
   ``docs/plans/2026-04-15-memory-family-quant-summary.md`` §LongMemEval (postgt)
   中记录的数字对照（PPR：48/45/7；proxy：49/36/15）。

CLI
---
::

    cd 任务一实验
    python experiments/audit/postgt_consistency_verifier.py
    python experiments/audit/postgt_consistency_verifier.py --markdown
    python experiments/audit/postgt_consistency_verifier.py --tolerance 1e-6

退出码
------
- ``0``: 全部不变量满足
- ``1``: 至少一条不变量失败
- ``2``: 必需的 postgt JSON 缺失

设计原则
--------
- **不**承担 postgt **生成器**职责（postgt 收紧规则的具体算法定义于
  longmemeval-postgt-protocol.md，应由独立的 protocol-author 实现，本验证器只读）。
- **只读**两份 postgt JSON，做不变量校验。
- **可挂 CI / pre-commit**，与 `audit_table_consistency.py` 互补。

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = PROJECT_ROOT / "data"

PPR_POSTGT = DATA_ROOT / "longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json"
PROXY_POSTGT = DATA_ROOT / "longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json"

EXPECTED_GAMMA = 1.0
EXPECTED_N = 100
EXPECTED_SQ_SOURCE = "fixed"
EXPECTED_SQ_MEAN = 0.6
SQ_TOL = 1e-3

EXPECTED_WTL_PPR = {"R@2": (48, 45, 7), "R@4": (57, 33, 10)}
EXPECTED_WTL_PROXY = {"R@2": (49, 36, 15), "R@4": (52, 31, 17)}

ANSI_RED = "\033[91m"
ANSI_GREEN = "\033[92m"
ANSI_YELLOW = "\033[93m"
ANSI_RESET = "\033[0m"


def colorize(text: str, code: str, enable: bool) -> str:
    return f"{code}{text}{ANSI_RESET}" if enable else text


def load_json(path: Path) -> Dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def compute_wtl(rows: List[Dict], k: int, tol: float = 1e-12) -> Tuple[int, int, int]:
    """Return (win, tie, loss) where win = #(hdmm > baseline)."""
    win = tie = loss = 0
    for row in rows:
        try:
            hr = float(row[f"hdmm_recall{k}"])
            br = float(row[f"baseline_recall{k}"])
        except (KeyError, TypeError, ValueError):
            continue
        d = hr - br
        if d > tol:
            win += 1
        elif d < -tol:
            loss += 1
        else:
            tie += 1
    return win, tie, loss


def check_metadata(name: str, meta: Dict) -> List[Tuple[str, bool, str]]:
    out: List[Tuple[str, bool, str]] = []
    g = meta.get("gamma")
    out.append(
        (
            f"{name}.metadata.gamma == {EXPECTED_GAMMA}",
            float(g) == EXPECTED_GAMMA if g is not None else False,
            f"got {g}",
        )
    )
    n = meta.get("n_questions")
    out.append(
        (
            f"{name}.metadata.n_questions == {EXPECTED_N}",
            int(n) == EXPECTED_N if n is not None else False,
            f"got {n}",
        )
    )
    src = meta.get("sq_source")
    out.append(
        (
            f"{name}.metadata.sq_source == '{EXPECTED_SQ_SOURCE}'",
            src == EXPECTED_SQ_SOURCE,
            f"got '{src}'",
        )
    )
    return out


def check_sq_mean(name: str, agg: Dict) -> Tuple[str, bool, str]:
    sm = agg.get("sq_mean")
    if sm is None:
        return (f"{name}.aggregate.sq_mean ≈ {EXPECTED_SQ_MEAN}", False, "missing")
    diff = abs(float(sm) - EXPECTED_SQ_MEAN)
    return (
        f"{name}.aggregate.sq_mean ≈ {EXPECTED_SQ_MEAN} (tol={SQ_TOL})",
        diff < SQ_TOL,
        f"got {sm}, |Δ|={diff:.6g}",
    )


def check_hdmm_baseline_independence(
    ppr_agg: Dict, proxy_agg: Dict, tol: float
) -> List[Tuple[str, bool, str]]:
    out: List[Tuple[str, bool, str]] = []
    for k in ("hdmm_mean_recall2", "hdmm_mean_recall4"):
        a = ppr_agg.get(k)
        b = proxy_agg.get(k)
        if a is None or b is None:
            out.append((f"baseline-independence: {k}", False, f"ppr={a} proxy={b}"))
            continue
        diff = abs(float(a) - float(b))
        out.append(
            (
                f"baseline-independence: {k} (tol={tol})",
                diff < tol,
                f"ppr={a} proxy={b} |Δ|={diff:.6g}",
            )
        )
    return out


def check_per_question_gt(ppr_q: List[Dict], proxy_q: List[Dict]) -> Tuple[str, bool, str]:
    by_ppr = {row["question"]: row.get("gt_particle_ids", []) for row in ppr_q}
    by_proxy = {row["question"]: row.get("gt_particle_ids", []) for row in proxy_q}
    common = set(by_ppr) & set(by_proxy)
    n_total = len(common)
    if n_total == 0:
        return ("per_question gt_particle_ids ppr == proxy", False, "no common questions")
    mismatched = []
    for q in common:
        if list(by_ppr[q]) != list(by_proxy[q]):
            mismatched.append(q)
    return (
        "per_question gt_particle_ids ppr == proxy (postgt baseline-independent gold)",
        len(mismatched) == 0,
        f"{n_total - len(mismatched)}/{n_total} questions match"
        + (
            f"; first mismatch: '{mismatched[0][:60]}...'"
            if mismatched
            else ""
        ),
    )


def check_wtl_against_summary(
    name: str, rows: List[Dict], expected: Dict[str, Tuple[int, int, int]]
) -> List[Tuple[str, bool, str]]:
    out: List[Tuple[str, bool, str]] = []
    for k, (ew, et, el) in expected.items():
        kk = int(k.split("@")[1])
        w, t, l = compute_wtl(rows, kk)
        ok = (w, t, l) == (ew, et, el)
        out.append(
            (
                f"{name} win/tie/loss @ {k} matches quant_summary {ew}/{et}/{el}",
                ok,
                f"computed {w}/{t}/{l}",
            )
        )
    return out


def render(rows: List[Tuple[str, bool, str]], color: bool) -> str:
    n_pass = sum(1 for _, ok, _ in rows if ok)
    n_fail = len(rows) - n_pass
    head = (
        f"=== HDMM postgt Consistency Audit  "
        f"(rules={len(rows)}, pass={n_pass}, fail={n_fail}) ==="
    )
    out = [colorize(head, ANSI_GREEN if n_fail == 0 else ANSI_YELLOW, color)]
    for rule, ok, detail in rows:
        tag = colorize("OK  ", ANSI_GREEN, color) if ok else colorize("FAIL", ANSI_RED, color)
        out.append(f"  [{tag}] {rule}  ({detail})")
    return "\n".join(out)


def render_md(rows: List[Tuple[str, bool, str]]) -> str:
    n_pass = sum(1 for _, ok, _ in rows if ok)
    n_fail = len(rows) - n_pass
    out = [
        "# HDMM postgt Consistency Audit Report",
        "",
        f"- rules: **{len(rows)}**, pass: **{n_pass}**, fail: **{n_fail}**",
        "",
        "| rule | status | detail |",
        "| --- | :---: | --- |",
    ]
    for rule, ok, detail in rows:
        out.append(f"| `{rule}` | **{'OK' if ok else 'FAIL'}** | {detail} |")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Audit LongMemEval postgt baseline-independence + protocol metadata.",
    )
    ap.add_argument("--tolerance", type=float, default=1e-6)
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--no-color", action="store_true")
    args = ap.parse_args()
    color = not args.no_color and sys.stdout.isatty() and not args.markdown

    if not PPR_POSTGT.is_file() or not PROXY_POSTGT.is_file():
        msg = (
            f"[fatal] postgt JSON missing:\n"
            f"  ppr  : {PPR_POSTGT} (exists={PPR_POSTGT.is_file()})\n"
            f"  proxy: {PROXY_POSTGT} (exists={PROXY_POSTGT.is_file()})"
        )
        print(msg, file=sys.stderr)
        return 2

    ppr = load_json(PPR_POSTGT)
    proxy = load_json(PROXY_POSTGT)

    rows: List[Tuple[str, bool, str]] = []
    rows.extend(check_metadata("ppr", ppr.get("metadata", {})))
    rows.extend(check_metadata("proxy", proxy.get("metadata", {})))
    rows.append(check_sq_mean("ppr", ppr.get("aggregate", {})))
    rows.append(check_sq_mean("proxy", proxy.get("aggregate", {})))
    rows.extend(
        check_hdmm_baseline_independence(
            ppr.get("aggregate", {}), proxy.get("aggregate", {}), args.tolerance
        )
    )
    rows.append(
        check_per_question_gt(ppr.get("per_question", []), proxy.get("per_question", []))
    )
    rows.extend(check_wtl_against_summary("ppr", ppr.get("per_question", []), EXPECTED_WTL_PPR))
    rows.extend(
        check_wtl_against_summary("proxy", proxy.get("per_question", []), EXPECTED_WTL_PROXY)
    )

    if args.markdown:
        print(render_md(rows))
    else:
        print(render(rows, color))

    n_fail = sum(1 for _, ok, _ in rows if not ok)
    return 1 if n_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())

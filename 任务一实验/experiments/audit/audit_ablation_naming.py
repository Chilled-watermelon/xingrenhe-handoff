#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_ablation_naming.py
========================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-4).

目标
----
按 ``docs/coords/proposals/O-2_ablation_naming_mitigation.md`` §2.1 提议的命名约定
检查 ``data/ablation/**/*.json`` 是否符合：

::

    data/ablation/{bench}_{snapshot_tag}_gamma_{γ}_hdmm_ablation_{tag}.json

字段集：

- ``{bench}`` ∈ {longmemeval_s_100k, locomo_100k, lamp_qa_sc_100k,
                  2wikimultihopqa, musique, hotpotqa}
- ``{γ}`` ∈ {1, 1.0, 8, 8.0}
- ``{tag}`` ∈ {full, wo_value, wo_retention, wo_graph, wo_revision}

允许的可选 ``_n{N}`` 后缀（如 ``_n100`` 表示 n_questions=100）。
sandbox 子目录 (``data/ablation/sandbox/``) 内的命名不强制 (历史 sandbox 命名)。

CLI
---
::

    cd 任务一实验
    python experiments/audit/audit_ablation_naming.py
    python experiments/audit/audit_ablation_naming.py --markdown
    python experiments/audit/audit_ablation_naming.py --strict-sandbox  # 也检查 sandbox/

退出码
------
- ``0``: 全部命名符合 / sandbox 跳过
- ``1``: 至少一个文件命名不符合

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ABLATION_DIR = PROJECT_ROOT / "data" / "ablation"

ALLOWED_BENCHES = {
    "longmemeval_s_100k",
    "locomo_100k",
    "lamp_qa_sc_100k",
    "2wikimultihopqa",
    "musique",
    "hotpotqa",
}
ALLOWED_TAGS = {"full", "wo_value", "wo_retention", "wo_graph", "wo_revision"}

NAMING_RE = re.compile(
    r"^(?P<bench>[\w\.-]+?)_gamma_(?P<gamma>\d+(?:\.\d+)?)_hdmm_ablation_(?P<tag>\w+?)(?:_n(?P<n>\d+))?\.json$"
)

ANSI_RED = "\033[91m"
ANSI_GREEN = "\033[92m"
ANSI_RESET = "\033[0m"


def colorize(text: str, code: str, enable: bool) -> str:
    return f"{code}{text}{ANSI_RESET}" if enable else text


def check_file_name(name: str) -> Tuple[bool, str]:
    m = NAMING_RE.match(name)
    if not m:
        return False, "naming does not match `{bench}_gamma_{γ}_hdmm_ablation_{tag}[_n{N}].json`"
    bench = m.group("bench")
    if bench not in ALLOWED_BENCHES:
        return False, f"bench '{bench}' not in {sorted(ALLOWED_BENCHES)}"
    try:
        gamma = float(m.group("gamma"))
    except ValueError:
        return False, f"gamma '{m.group('gamma')}' not parseable as float"
    if gamma not in {1.0, 8.0}:
        return False, f"gamma={gamma} not in {{1.0, 8.0}}"
    tag = m.group("tag")
    if tag not in ALLOWED_TAGS:
        return False, f"tag '{tag}' not in {sorted(ALLOWED_TAGS)}"
    return True, f"bench={bench}  gamma={gamma}  tag={tag}  n={m.group('n') or '?'}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit data/ablation/*.json file naming.")
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--no-color", action="store_true")
    ap.add_argument(
        "--strict-sandbox",
        action="store_true",
        help="also enforce naming on data/ablation/sandbox/ (default skip)",
    )
    ap.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 on any naming failure (default: report but exit 0)",
    )
    args = ap.parse_args()
    color = not args.no_color and sys.stdout.isatty() and not args.markdown

    if not ABLATION_DIR.is_dir():
        print(f"[fatal] {ABLATION_DIR} not a directory; nothing to audit", file=sys.stderr)
        return 0

    files = list(ABLATION_DIR.glob("*.json"))
    if args.strict_sandbox:
        files += list(ABLATION_DIR.glob("**/*.json"))
    files = sorted(set(files))

    rows: List[Tuple[Path, bool, str]] = []
    for f in files:
        if not args.strict_sandbox and "sandbox" in f.parts:
            continue
        ok, detail = check_file_name(f.name)
        rows.append((f, ok, detail))

    n_pass = sum(1 for _, ok, _ in rows if ok)
    n_fail = len(rows) - n_pass

    if args.markdown:
        out = [
            "# HDMM ablation naming audit",
            "",
            f"- files audited: **{len(rows)}**, pass: **{n_pass}**, fail: **{n_fail}**",
            "- naming convention: `{bench}_gamma_{γ}_hdmm_ablation_{tag}[_n{N}].json`",
            "",
            "| file | status | detail |",
            "| --- | :---: | --- |",
        ]
        for f, ok, detail in rows:
            status = "OK" if ok else "FAIL"
            out.append(f"| `{f.relative_to(PROJECT_ROOT)}` | **{status}** | {detail} |")
        print("\n".join(out))
    else:
        head = (
            f"=== HDMM ablation naming audit  "
            f"(files={len(rows)}, pass={n_pass}, fail={n_fail}) ==="
        )
        print(colorize(head, ANSI_GREEN if n_fail == 0 else ANSI_RED, color))
        for f, ok, detail in rows:
            tag = colorize("OK  ", ANSI_GREEN, color) if ok else colorize("FAIL", ANSI_RED, color)
            print(f"  [{tag}] {f.name}  ({detail})")

    if args.strict and n_fail:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
format_verifier.py
==================

HDMM Lab — RAR Evidence Hardening Tool (#4-script-1).

目标
----
扫描 ``data/`` 下的"评测产物 JSON"，对 ``aggregate``/``per_question`` 子树中的
浮点指标统一格式化到 **3 位有效数字** (Python ``f"{x:.3g}"``)，原地覆盖；
其它字段（如 ``metadata.gamma``、字符串、id、整数）保持原值不变。

收录范围（白名单，避免误伤）
----------------------------
满足以下任意一条的 ``*.json`` 才会被处理：

1. 顶层 ``dict`` 含 ``"aggregate"`` 字段（评测产物的硬标志）；
2. 文件名匹配以下任一模式：

   - ``*_report_*.json`` （memory family driver 归档）
   - ``eval_gamma*_sq*_n*.json`` / ``eval_gamma*_sq*_n*.remote.json`` （official trio 评测）
   - ``*postgt*.json``                                        （LongMemEval 收紧 GT）
   - ``efficiency_summary.json`` / ``audit_*.json``           （效率与审计汇总）
   - ``*ablation*.json``                                       （ablation 产物）

显式排除（即使匹配上面规则也跳过）
-----------------------------------
- ``*.progress.jsonl`` / ``*_arena.txt`` / ``*_segments.jsonl`` （日志/语料）
- ``*_qa.json`` / ``*_snapshot.json`` / ``*_particles*.json`` /
  ``*_manifest.json`` / ``*_axis.json`` / ``*_segments.jsonl``  （原始数据）
- ``llm_cache_v3/*``                                          （LLM 缓存）
- ``benchmark_pool/*``                                         （原始 benchmark）
- ``figures/*``                                                （图像）

工作流程
--------
1. 递归扫描 ``--root`` 下所有 ``*.json``；
2. 应用白名单 + 黑名单过滤；
3. 解析 JSON，使用 ``transform_floats`` 在 ``aggregate``、``per_question``
   子树（以及任何嵌套 dict 中含 ``recall`` / ``delta`` / ``mean`` 关键字的
   numeric leaf）上执行 3 位有效数字转换；
4. 若有任何字段被修改：
   - 备份原文件至 ``<file>.fmt-bak``（首次备份，不覆盖已有 .fmt-bak）；
   - 原地写回（保持 ``ensure_ascii=False, indent=2``）。
5. 控制台输出：每个文件的修改字段数与备份路径。

CLI
---
::

    cd 任务一实验
    python experiments/audit/format_verifier.py
    python experiments/audit/format_verifier.py --dry-run        # 只报告，不写
    python experiments/audit/format_verifier.py --restore        # 从 .fmt-bak 还原
    python experiments/audit/format_verifier.py --root data/     # 自定义根
    python experiments/audit/format_verifier.py --root data/official_bench/

退出码
------
- ``0``: 一切正常或 dry-run 完成
- ``2``: --root 参数指向的路径不存在
- ``3``: --restore 模式下未发现任何 .fmt-bak

作者：HDMM 项目 4 号实验员（RAR 级证据大管家）
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from fnmatch import fnmatch
from pathlib import Path
from typing import Any, Iterable, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[2]

WHITELIST_NAMES: Tuple[str, ...] = (
    "*_report_*.json",
    "eval_gamma*_sq*_n*.json",
    "eval_gamma*_sq*_n*.remote.json",
    "*postgt*.json",
    "efficiency_summary.json",
    "audit_*.json",
    "*ablation*.json",
)

BLACKLIST_NAMES: Tuple[str, ...] = (
    "*.progress.jsonl",
    "*_arena.txt",
    "*_segments.jsonl",
    "*_qa.json",
    "*_snapshot.json",
    "*_snapshot.progress.jsonl",
    "*_particles.json",
    "*_particles_*.json",
    "*_particles_cache.json",
    "*_manifest.json",
    "*_segment.progress.jsonl",
    "*passage_ids.json",
    "*passage_texts.json",
    "*phrase_ids.json",
    "*phrase_texts.json",
    "*triple_meta.json",
    "*build_info.json",
    "*edges.json",
)

BLACKLIST_PARTS: Tuple[str, ...] = (
    "llm_cache_v3",
    "benchmark_pool",
    "figures",
    ".venv_eval",
    ".venv_mlx_pilot",
    "third_party",
)

PROTECTED_KEYS: Tuple[str, ...] = (
    "gamma",
    "delta_tau",
    "tau",
    "lambda_v",
    "v_max",
    "mu",
    "epsilon",
    "eps",
    "n_questions",
    "n_queries",
    "graph_nodes",
    "graph_edges",
    "graph_passages",
    "graph_phrases",
    "triple_count",
    "synonym_edges_added",
    "sq_above_08_count",
)

SIG_FIGS = 3


def to_three_sig_figs(value: float) -> float:
    """Round ``value`` to ``SIG_FIGS`` significant figures."""
    if value == 0:
        return 0.0
    s = f"{value:.{SIG_FIGS}g}"
    return float(s)


def is_protected_key(key: str) -> bool:
    return key in PROTECTED_KEYS


def transform_floats(obj: Any, _path: str = "") -> Tuple[Any, int]:
    """Recursively round all floats; respect protected keys.

    Returns (transformed_obj, n_changed).
    """
    n_changed = 0
    if isinstance(obj, dict):
        new = {}
        for k, v in obj.items():
            if is_protected_key(k):
                new[k] = v
                continue
            new_v, dn = transform_floats(v, f"{_path}.{k}")
            new[k] = new_v
            n_changed += dn
        return new, n_changed
    if isinstance(obj, list):
        new_list = []
        for i, item in enumerate(obj):
            new_item, dn = transform_floats(item, f"{_path}[{i}]")
            new_list.append(new_item)
            n_changed += dn
        return new_list, n_changed
    if isinstance(obj, bool):
        return obj, 0
    if isinstance(obj, float):
        rounded = to_three_sig_figs(obj)
        if rounded != obj:
            n_changed += 1
        return rounded, n_changed
    return obj, 0


def is_blacklisted(path: Path) -> bool:
    parts = set(path.parts)
    if any(bp in parts for bp in BLACKLIST_PARTS):
        return True
    name = path.name
    return any(fnmatch(name, pat) for pat in BLACKLIST_NAMES)


def is_whitelisted_by_name(path: Path) -> bool:
    name = path.name
    return any(fnmatch(name, pat) for pat in WHITELIST_NAMES)


def is_evaluation_json(path: Path) -> bool:
    """Return True iff ``path`` is an evaluation/aggregate JSON we should format."""
    if path.suffix != ".json":
        return False
    if is_blacklisted(path):
        return False
    if is_whitelisted_by_name(path):
        return True
    try:
        with path.open("r", encoding="utf-8") as fh:
            head = fh.read(4096)
    except OSError:
        return False
    return '"aggregate"' in head


def iter_candidate_files(root: Path) -> Iterable[Path]:
    for p in root.rglob("*.json"):
        if p.is_file():
            yield p


def restore_backups(root: Path) -> int:
    """Restore every ``*.fmt-bak`` file to its original name."""
    n = 0
    for bak in root.rglob("*.fmt-bak"):
        if not bak.is_file():
            continue
        target = bak.with_suffix("")
        if target.suffix != ".json":
            target = bak.parent / bak.name.replace(".fmt-bak", "")
        shutil.copy2(bak, target)
        bak.unlink()
        print(f"[restored] {target.relative_to(root)}  <- {bak.name}")
        n += 1
    return n


def process_file(path: Path, dry_run: bool, root: Path) -> Tuple[bool, int]:
    """Format one JSON file; return (changed, n_fields_changed)."""
    try:
        with path.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[skip-parse-error] {path.relative_to(root)}  ({exc})", file=sys.stderr)
        return False, 0

    new_data, n_changed = transform_floats(data)
    if n_changed == 0:
        return False, 0

    if dry_run:
        print(f"[dry-run] {path.relative_to(root)}  would format {n_changed} float(s)")
        return True, n_changed

    bak = path.with_suffix(path.suffix + ".fmt-bak")
    if not bak.exists():
        shutil.copy2(path, bak)

    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(new_data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    tmp.replace(path)

    print(
        f"[formatted] {path.relative_to(root)}  ({n_changed} float field(s)); "
        f"backup: {bak.name}"
    )
    return True, n_changed


def main() -> int:
    ap = argparse.ArgumentParser(
        description="HDMM RAR Evidence — round all evaluation JSON floats to 3 sig figs.",
    )
    ap.add_argument(
        "--root",
        type=Path,
        default=PROJECT_ROOT / "data",
        help="root directory to scan (default: <project>/data/)",
    )
    ap.add_argument("--dry-run", action="store_true", help="report only, do not write")
    ap.add_argument(
        "--restore",
        action="store_true",
        help="restore *.fmt-bak backups and exit",
    )
    args = ap.parse_args()

    root: Path = args.root.resolve()
    if not root.is_dir():
        print(f"[fatal] --root is not a directory: {root}", file=sys.stderr)
        return 2

    if args.restore:
        n = restore_backups(root)
        if n == 0:
            print(f"[restore] no .fmt-bak under {root}", file=sys.stderr)
            return 3
        print(f"[restore] {n} file(s) restored.")
        return 0

    n_seen = 0
    n_eligible = 0
    n_changed = 0
    n_fields = 0
    for path in sorted(iter_candidate_files(root)):
        n_seen += 1
        if not is_evaluation_json(path):
            continue
        n_eligible += 1
        changed, dn = process_file(path, args.dry_run, root)
        if changed:
            n_changed += 1
            n_fields += dn

    mode = "dry-run" if args.dry_run else "in-place"
    print()
    print("=" * 78)
    print(f" format_verifier.py — {mode} pass complete")
    print(f"   root            : {root}")
    print(f"   .json scanned   : {n_seen}")
    print(f"   eligible files  : {n_eligible}")
    print(f"   files changed   : {n_changed}")
    print(f"   float fields    : {n_fields}")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

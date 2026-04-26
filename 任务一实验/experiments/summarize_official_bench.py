#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
汇总 data/official_bench/{dataset}/ 下的评测 JSON（含 *.remote.json），
输出 Markdown 表或纯文本，便于粘进主表 / rebuttal。

默认每个数据集选「最新修改时间」的一个文件；若存在文件名含 remote 的候选，优先 remote。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCH_DIR = PROJECT_ROOT / "data" / "official_bench"
K_LIST = [2, 4, 5, 10]

EVAL_GLOB = "eval_gamma*_sq*_n*.json"


def normalize_suffix(suffix: str) -> str:
    suffix = (suffix or "").strip()
    if suffix and not suffix.startswith("_"):
        suffix = "_" + suffix
    return suffix


def pick_eval_file(ds_dir: Path, prefer_remote: bool, eval_suffix: str = "") -> Optional[Path]:
    cands = sorted(ds_dir.glob(EVAL_GLOB), key=lambda p: p.stat().st_mtime, reverse=True)
    suffix = normalize_suffix(eval_suffix)
    if suffix:
        cands = [p for p in cands if p.name.endswith(f"{suffix}.json")]
    if not cands:
        return None
    if prefer_remote:
        for p in cands:
            if "remote" in p.name:
                return p
    return cands[0]


def load_agg(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text())["aggregate"]


def load_build_info(ds_dir: Path) -> Dict[str, Any]:
    p = ds_dir / "build_info.json"
    if not p.is_file():
        return {}
    return json.loads(p.read_text())


def check_gate_deltas(agg: Dict[str, Any], ks: List[int]) -> List[str]:
    """若 HDMM 相对 PPR / H2-proxy 在任一 k 上非正，返回人类可读错误列表。"""
    bad: List[str] = []
    for k in ks:
        d1 = agg.get(f"delta_ppr_{k}")
        d2 = agg.get(f"delta_proxy_{k}")
        if d1 is None or d2 is None:
            bad.append(f"k={k}: missing delta keys")
            continue
        if d1 <= 0:
            bad.append(f"k={k}: delta_ppr={d1} (need >0)")
        if d2 <= 0:
            bad.append(f"k={k}: delta_proxy={d2} (need >0)")
    return bad


def row_cells(agg: Dict[str, Any], method: str) -> Tuple[str, str, str, str]:
    """method: ppr | proxy"""
    if method == "ppr":
        b2, b4 = agg["ppr_recall2"], agg["ppr_recall4"]
    else:
        b2, b4 = agg["proxy_recall2"], agg["proxy_recall4"]
    h2, h4 = agg["hdmm_recall2"], agg["hdmm_recall4"]
    return f"{b2:.4f}", f"{h2:.4f}", f"{b4:.4f}", f"{h4:.4f}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Summarize official_bench eval JSON files")
    ap.add_argument("--bench-dir", type=Path, default=BENCH_DIR)
    ap.add_argument(
        "--datasets",
        default="musique,hotpotqa,2wikimultihopqa",
        help="comma-separated; dirs must exist under bench-dir",
    )
    ap.add_argument("--markdown", action="store_true", help="print GitHub-flavored markdown")
    ap.add_argument("--no-prefer-remote", action="store_true")
    ap.add_argument(
        "--eval-suffix",
        default="",
        help="Only summarize/check eval files ending with this suffix, e.g. _bge_m3.",
    )
    ap.add_argument(
        "--require-embedder",
        default="",
        help="Fail gate checks unless aggregate embedder/artifact_embedder matches this string.",
    )
    ap.add_argument(
        "--gate-deltas",
        action="store_true",
        help="检查各数据集 Recall@k 上 HDMM 相对 PPR 与相对 H2-proxy 是否均为正；失败则 exit 1",
    )
    ap.add_argument(
        "--gate-ks",
        default="2,4,5,10",
        help="与 --gate-deltas 联用，逗号分隔的 k 列表",
    )
    args = ap.parse_args()

    root: Path = args.bench_dir
    prefer_remote = not args.no_prefer_remote
    dss = [x.strip() for x in args.datasets.split(",") if x.strip()]
    gate_ks = [int(x.strip()) for x in args.gate_ks.split(",") if x.strip()]
    eval_suffix = normalize_suffix(args.eval_suffix)

    if args.gate_deltas:
        any_eval = False
        for ds in dss:
            ds_dir = root / ds
            if not ds_dir.is_dir():
                continue
            path = pick_eval_file(ds_dir, prefer_remote, eval_suffix)
            if path is None:
                print(f"[gate-deltas] missing eval JSON for {ds}"
                      + (f" suffix={eval_suffix}" if eval_suffix else ""), file=sys.stderr)
                sys.exit(2)
            if args.require_embedder:
                agg = load_agg(path)
                emb = agg.get("artifact_embedder") or agg.get("embedder")
                if emb != args.require_embedder:
                    print(f"[gate-deltas] FAIL  {ds}  ({path.name})", file=sys.stderr)
                    print(f"  embedder={emb!r}; expected {args.require_embedder!r}", file=sys.stderr)
                    sys.exit(1)
            else:
                agg = load_agg(path)
            any_eval = True
            bad = check_gate_deltas(agg, gate_ks)
            if bad:
                print(f"[gate-deltas] FAIL  {ds}  ({path.name})", file=sys.stderr)
                for line in bad:
                    print(f"  {line}", file=sys.stderr)
                sys.exit(1)
        if not any_eval:
            print("[gate-deltas] no eval JSON found", file=sys.stderr)
            sys.exit(2)
        print("[gate-deltas] OK  datasets=" + ",".join(dss), file=sys.stderr)
        if not args.markdown:
            return

    rows: List[Tuple[str, str, str, str, str, str, str, str, str]] = []
    for ds in dss:
        ds_dir = root / ds
        if not ds_dir.is_dir():
            continue
        path = pick_eval_file(ds_dir, prefer_remote, eval_suffix)
        if path is None:
            continue
        agg = load_agg(path)
        emb = agg.get("embedder", "?")
        nq = agg.get("n_questions", "?")
        tag = "remote" if "remote" in path.name else path.name
        for method, label in (("ppr", "PPR vs HDMM"), ("proxy", "H2-proxy vs HDMM")):
            c = row_cells(agg, method)
            rows.append((ds, label, emb, str(nq), tag, *c))

    if not rows:
        print("No eval JSON found under", root)
        return

    if args.markdown:
        print("| Dataset | 对比 | embedder | N | 文件 | R@2 base | R@2 HDMM | R@4 base | R@4 HDMM |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for r in rows:
            print("| " + " | ".join(r) + " |")
        print()
        print("溯源（`aggregate` 或同目录 `build_info.json`）：")
        for ds in dss:
            ds_dir = root / ds
            path = pick_eval_file(ds_dir, prefer_remote, eval_suffix)
            if not path:
                continue
            agg = load_agg(path)
            bi = load_build_info(ds_dir)
            oi = agg.get("artifact_openie_source") or bi.get("openie_source", "—")
            ae = agg.get("artifact_embedder") or bi.get("embedder", "—")
            print(f"- **{ds}**：artifact embedder `{ae}`；OpenIE 来源：`{oi}`")
        print()
        print("R@5/R@10（按数据集，自读 JSON `aggregate`）：")
        for ds in dss:
            ds_dir = root / ds
            path = pick_eval_file(ds_dir, prefer_remote, eval_suffix)
            if not path:
                continue
            agg = load_agg(path)
            parts = []
            for k in (5, 10):
                parts.append(
                    f"@{k} PPR={agg[f'ppr_recall{k}']:.4f} H2={agg[f'proxy_recall{k}']:.4f} "
                    f"HDMM={agg[f'hdmm_recall{k}']:.4f}"
                )
            print(f"- **{ds}** (`{path.name}`): " + "；".join(parts))
        return

    for r in rows:
        print("\t".join(r))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把 memory-family 结果 JSON（LongMemEval / LoCoMo / LaMP-QA）压缩成论文可用摘要：

1. 单文件：headline recall + question-level win/tie/loss + n_supporting bucket
2. 双文件：按 question 对齐，对比协议变化（如 LongMemEval loose GT vs postgt）

输入 JSON 约定：
- 顶层含 metadata / aggregate / per_question
- per_question 至少含：
  question, n_supporting, baseline_recall2/4, hdmm_recall2/4
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple


def load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text())


def bucket_name(n_supporting: int) -> str:
    if n_supporting <= 1:
        return "1"
    if n_supporting == 2:
        return "2"
    if n_supporting == 3:
        return "3"
    return "4+"


def summarize_single(obj: Dict[str, Any]) -> Dict[str, Any]:
    meta = obj["metadata"]
    agg = obj["aggregate"]
    rows = obj["per_question"]
    out: Dict[str, Any] = {
        "baseline_label": meta.get("baseline_label", "baseline"),
        "n_questions": len(rows),
        "headline": {
            "baseline_r2": agg.get("baseline_mean_recall2"),
            "baseline_r4": agg.get("baseline_mean_recall4"),
            "hdmm_r2": agg.get("hdmm_mean_recall2"),
            "hdmm_r4": agg.get("hdmm_mean_recall4"),
            "delta_r2": agg.get("delta_r2"),
            "delta_r4": agg.get("delta_r4"),
        },
    }

    wins = {2: {"win": 0, "tie": 0, "loss": 0}, 4: {"win": 0, "tie": 0, "loss": 0}}
    by_bucket: Dict[str, Dict[int, Dict[str, int]]] = defaultdict(
        lambda: {2: {"win": 0, "tie": 0, "loss": 0}, 4: {"win": 0, "tie": 0, "loss": 0}}
    )
    improved: Dict[int, List[Tuple[float, str]]] = {2: [], 4: []}
    worsened: Dict[int, List[Tuple[float, str]]] = {2: [], 4: []}

    for row in rows:
        bkt = bucket_name(int(row.get("n_supporting", 0)))
        for k in (2, 4):
            base = float(row[f"baseline_recall{k}"])
            hdmm = float(row[f"hdmm_recall{k}"])
            delta = hdmm - base
            if delta > 1e-12:
                tag = "win"
                improved[k].append((delta, row["question"]))
            elif delta < -1e-12:
                tag = "loss"
                worsened[k].append((delta, row["question"]))
            else:
                tag = "tie"
            wins[k][tag] += 1
            by_bucket[bkt][k][tag] += 1

    for k in (2, 4):
        improved[k].sort(key=lambda x: x[0], reverse=True)
        worsened[k].sort(key=lambda x: x[0])

    out["win_tie_loss"] = wins
    out["by_support_bucket"] = by_bucket
    out["top_improved"] = {k: improved[k][:5] for k in (2, 4)}
    out["top_worsened"] = {k: worsened[k][:5] for k in (2, 4)}
    return out


def summarize_pair(a_obj: Dict[str, Any], b_obj: Dict[str, Any]) -> Dict[str, Any]:
    a = {row["question"]: row for row in a_obj["per_question"]}
    b = {row["question"]: row for row in b_obj["per_question"]}
    common = sorted(set(a) & set(b))

    shift = {
        2: {"more_positive": 0, "same": 0, "more_negative": 0},
        4: {"more_positive": 0, "same": 0, "more_negative": 0},
    }
    largest: Dict[int, List[Tuple[float, float, float, str]]] = {2: [], 4: []}

    for q in common:
        ra = a[q]
        rb = b[q]
        for k in (2, 4):
            da = float(ra[f"hdmm_recall{k}"]) - float(ra[f"baseline_recall{k}"])
            db = float(rb[f"hdmm_recall{k}"]) - float(rb[f"baseline_recall{k}"])
            gap = db - da
            if gap > 1e-12:
                shift[k]["more_positive"] += 1
            elif gap < -1e-12:
                shift[k]["more_negative"] += 1
            else:
                shift[k]["same"] += 1
            largest[k].append((gap, da, db, q))

    for k in (2, 4):
        largest[k].sort(key=lambda x: abs(x[0]), reverse=True)

    return {
        "n_common_questions": len(common),
        "delta_shift": shift,
        "largest_shift": {k: largest[k][:8] for k in (2, 4)},
    }


def print_single_md(path: Path, res: Dict[str, Any]) -> None:
    h = res["headline"]
    print(f"## {path.name}")
    print()
    print(
        f"`{res['baseline_label']}` vs `HDMM` on `{res['n_questions']}` questions: "
        f"R@2 `{h['baseline_r2']:.4f} -> {h['hdmm_r2']:.4f}` "
        f"(Δ `{h['delta_r2']:+.4f}`), "
        f"R@4 `{h['baseline_r4']:.4f} -> {h['hdmm_r4']:.4f}` "
        f"(Δ `{h['delta_r4']:+.4f}`)."
    )
    print()
    print("| k | win | tie | loss |")
    print("| --- | --- | --- | --- |")
    for k in (2, 4):
        row = res["win_tie_loss"][k]
        print(f"| R@{k} | {row['win']} | {row['tie']} | {row['loss']} |")
    print()
    print("| support bucket | R@2 win/tie/loss | R@4 win/tie/loss |")
    print("| --- | --- | --- |")
    for bkt in ("1", "2", "3", "4+"):
        row = res["by_support_bucket"].get(bkt)
        if not row:
            continue
        a = row[2]
        b = row[4]
        print(
            f"| {bkt} | {a['win']}/{a['tie']}/{a['loss']} | {b['win']}/{b['tie']}/{b['loss']} |"
        )
    print()
    print("Top improved at R@4:")
    for delta, q in res["top_improved"][4]:
        print(f"- `{delta:+.4f}` {q}")
    if res["top_worsened"][4]:
        print()
        print("Top worsened at R@4:")
        for delta, q in res["top_worsened"][4]:
            print(f"- `{delta:+.4f}` {q}")
    print()


def print_pair_md(a_path: Path, b_path: Path, res: Dict[str, Any], label_a: str, label_b: str) -> None:
    print(f"## Protocol Shift: {a_path.name} -> {b_path.name}")
    print()
    print(f"Common questions: `{res['n_common_questions']}`")
    print()
    print(f"Interpretation: compare question-level `(HDMM - baseline)` before/after protocol change.")
    print()
    print("| k | more positive in second | same | more negative in second |")
    print("| --- | --- | --- | --- |")
    for k in (2, 4):
        row = res["delta_shift"][k]
        print(f"| R@{k} | {row['more_positive']} | {row['same']} | {row['more_negative']} |")
    print()
    print(f"Largest absolute shifts ({label_a} -> {label_b}) at R@4:")
    for gap, da, db, q in res["largest_shift"][4]:
        print(f"- `Δshift={gap:+.4f}` (`{da:+.4f}` -> `{db:+.4f}`) {q}")
    print()


def main() -> None:
    ap = argparse.ArgumentParser(description="Analyze memory benchmark result JSONs")
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--compare-to", type=Path)
    ap.add_argument("--label-a", default="first")
    ap.add_argument("--label-b", default="second")
    args = ap.parse_args()

    obj = load_json(args.input)
    single = summarize_single(obj)
    print_single_md(args.input, single)

    if args.compare_to:
        obj2 = load_json(args.compare_to)
        pair = summarize_pair(obj, obj2)
        print_pair_md(args.input, args.compare_to, pair, args.label_a, args.label_b)


if __name__ == "__main__":
    main()

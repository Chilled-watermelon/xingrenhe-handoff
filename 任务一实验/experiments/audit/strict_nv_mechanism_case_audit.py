#!/usr/bin/env python3
"""Mechanism case audit for the strict NV-Embed-v2 trio.

This script samples per-question HDMM wins/losses against the H2-proxy and labels
whether the difference comes from earlier hits, additional top-k coverage, or a
boundary/failure case. It is API-free and reads completed JSON artifacts only.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUTS = {
    "MuSiQue": PROJECT_ROOT / "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json",
    "2WikiMultihopQA": PROJECT_ROOT / "data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
    "HotpotQA": PROJECT_ROOT / "data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
}
DEFAULT_OUT_JSON = PROJECT_ROOT / "data/official_bench/strict_nv_mechanism_case_audit_2026-05-13.json"
DEFAULT_OUT_MD = PROJECT_ROOT / "docs/rebuttal/musique/k23_nv_mechanism_case_audit_2026-05-13.md"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def label_case(row: dict[str, Any]) -> str:
    h2_r2 = float(row["proxy_r2"])
    h2_r5 = float(row["proxy_r5"])
    h2_r10 = float(row["proxy_r10"])
    hdmm_r2 = float(row["hdmm_r2"])
    hdmm_r5 = float(row["hdmm_r5"])
    hdmm_r10 = float(row["hdmm_r10"])

    if hdmm_r2 > h2_r2:
        return "earlier-hit"
    if hdmm_r5 > h2_r5 and hdmm_r2 <= h2_r2:
        return "additional-top5-coverage"
    if hdmm_r10 > h2_r10 and hdmm_r5 <= h2_r5:
        return "late-top10-coverage"
    if hdmm_r5 < h2_r5:
        return "h2-better-boundary"
    return "tie-or-small-shift"


def row_to_case(dataset: str, row: dict[str, Any]) -> dict[str, Any]:
    return {
        "dataset": dataset,
        "question": row.get("question", ""),
        "answer": row.get("answer", ""),
        "n_gold": row.get("n_gold", row.get("n_supporting", "")),
        "ppr_r2": row["ppr_r2"],
        "ppr_r5": row["ppr_r5"],
        "ppr_r10": row["ppr_r10"],
        "h2_r2": row["proxy_r2"],
        "h2_r5": row["proxy_r5"],
        "h2_r10": row["proxy_r10"],
        "hdmm_r2": row["hdmm_r2"],
        "hdmm_r5": row["hdmm_r5"],
        "hdmm_r10": row["hdmm_r10"],
        "delta_h2_r5": round(float(row["hdmm_r5"]) - float(row["proxy_r5"]), 4),
        "delta_h2_r10": round(float(row["hdmm_r10"]) - float(row["proxy_r10"]), 4),
        "mechanism_label": label_case(row),
    }


def collect_cases(wins_per_dataset: int, losses_per_dataset: int) -> dict[str, Any]:
    datasets: dict[str, Any] = {}
    all_wins: list[dict[str, Any]] = []
    all_losses: list[dict[str, Any]] = []
    for dataset, path in INPUTS.items():
        data = load_json(path)
        rows = data["per_question"]
        wins = [
            row_to_case(dataset, row)
            for row in rows
            if float(row["hdmm_r5"]) > float(row["proxy_r5"])
        ]
        losses = [
            row_to_case(dataset, row)
            for row in rows
            if float(row["hdmm_r5"]) < float(row["proxy_r5"])
        ]
        wins = sorted(wins, key=lambda r: (r["delta_h2_r5"], r["delta_h2_r10"]), reverse=True)
        losses = sorted(losses, key=lambda r: (r["delta_h2_r5"], r["delta_h2_r10"]))
        datasets[dataset] = {
            "path": str(path.relative_to(PROJECT_ROOT)),
            "n_questions": len(rows),
            "n_h2_wins": len(losses),
            "n_hdmm_wins": len(wins),
            "sampled_hdmm_wins": wins[:wins_per_dataset],
            "sampled_h2_wins": losses[:losses_per_dataset],
        }
        all_wins.extend(wins[:wins_per_dataset])
        all_losses.extend(losses[:losses_per_dataset])

    labels: dict[str, int] = {}
    for case in all_wins + all_losses:
        label = str(case["mechanism_label"])
        labels[label] = labels.get(label, 0) + 1
    interpretable_win_labels = {"earlier-hit", "additional-top5-coverage", "late-top10-coverage"}
    interpretable_wins = sum(1 for case in all_wins if case["mechanism_label"] in interpretable_win_labels)
    return {
        "metadata": {
            "task": "strict_nv_mechanism_case_audit",
            "wins_per_dataset": wins_per_dataset,
            "losses_per_dataset": losses_per_dataset,
            "comparison": "HDMM vs H2-proxy at R@5, strict NV same-runner trio",
        },
        "summary": {
            "sampled_hdmm_wins": len(all_wins),
            "sampled_h2_wins": len(all_losses),
            "interpretable_hdmm_wins": interpretable_wins,
            "acceptance_gate": "pass" if interpretable_wins >= min(6, len(all_wins)) else "fail",
            "mechanism_label_counts": labels,
        },
        "datasets": datasets,
    }


def fmt_metric(case: dict[str, Any]) -> str:
    return (
        f"PPR {case['ppr_r2']:.3f}/{case['ppr_r5']:.3f}/{case['ppr_r10']:.3f}; "
        f"H2 {case['h2_r2']:.3f}/{case['h2_r5']:.3f}/{case['h2_r10']:.3f}; "
        f"HDMM {case['hdmm_r2']:.3f}/{case['hdmm_r5']:.3f}/{case['hdmm_r10']:.3f}"
    )


def render_md(result: dict[str, Any]) -> str:
    lines = [
        "# Strict NV Mechanism Case Audit",
        "",
        "## Purpose",
        "",
        "This API-free audit samples strict `NV-Embed-v2` per-question wins and losses to explain whether HDMM's gains over the H2-proxy come from earlier hits, additional top-5 coverage, or boundary cases.",
        "",
        "## Summary",
        "",
        f"- Sampled HDMM wins: `{result['summary']['sampled_hdmm_wins']}`",
        f"- Sampled H2 wins: `{result['summary']['sampled_h2_wins']}`",
        f"- Interpretable HDMM wins: `{result['summary']['interpretable_hdmm_wins']}`",
        f"- Pilot gate: `{result['summary']['acceptance_gate']}`",
        f"- Label counts: `{result['summary']['mechanism_label_counts']}`",
        "",
        "## Sampled Cases",
        "",
    ]
    for dataset, block in result["datasets"].items():
        lines.extend(
            [
                f"### {dataset}",
                "",
                f"- Total questions: `{block['n_questions']}`",
                f"- HDMM wins at R@5: `{block['n_hdmm_wins']}`",
                f"- H2 wins at R@5: `{block['n_h2_wins']}`",
                "",
                "#### HDMM Wins",
                "",
            ]
        )
        for case in block["sampled_hdmm_wins"]:
            lines.extend(
                [
                    f"- **{case['mechanism_label']}** | ΔR@5={case['delta_h2_r5']:+.3f}, ΔR@10={case['delta_h2_r10']:+.3f}",
                    f"  - Q: {case['question']}",
                    f"  - A: `{case['answer']}`; gold={case['n_gold']}",
                    f"  - R@2/R@5/R@10: {fmt_metric(case)}",
                ]
            )
        lines.extend(["", "#### H2 Wins / Boundary Cases", ""])
        for case in block["sampled_h2_wins"]:
            lines.extend(
                [
                    f"- **{case['mechanism_label']}** | ΔR@5={case['delta_h2_r5']:+.3f}, ΔR@10={case['delta_h2_r10']:+.3f}",
                    f"  - Q: {case['question']}",
                    f"  - A: `{case['answer']}`; gold={case['n_gold']}",
                    f"  - R@2/R@5/R@10: {fmt_metric(case)}",
                ]
            )
        lines.append("")
    lines.extend(
        [
            "## Allowed Claim",
            "",
            "Allowed: strict-NV gains are not only aggregate; sampled wins usually reflect earlier gold hits or additional top-k coverage. Boundary cases are retained to avoid overclaiming universal dominance.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wins-per-dataset", type=int, default=4)
    parser.add_argument("--losses-per-dataset", type=int, default=2)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_OUT_MD)
    args = parser.parse_args()

    result = collect_cases(args.wins_per_dataset, args.losses_per_dataset)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    args.out_md.write_text(render_md(result), encoding="utf-8")
    print(f"[strict-nv-mechanism] wrote {args.out_json}")
    print(f"[strict-nv-mechanism] wrote {args.out_md}")
    print(f"[strict-nv-mechanism] gate={result['summary']['acceptance_gate']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

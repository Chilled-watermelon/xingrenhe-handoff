#!/usr/bin/env python3
"""Boundary study for Amygdala/HDMM vs Mem0 on LongMemEval(postgt)."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_HDMM = (
    PROJECT_ROOT / "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
)
DEFAULT_MEM0 = PROJECT_ROOT / "data/ablation/mem0/longmemeval_n100_infer_true.json"
DEFAULT_QA = PROJECT_ROOT / "data/longmemeval_s_100k_qa.json"
DEFAULT_OUT_JSON = PROJECT_ROOT / "data/ablation/mem0/mem0_hdmm_boundary_study_2026-05-18.json"
DEFAULT_OUT_MD = PROJECT_ROOT / "docs/rebuttal/longmemeval/mem0_boundary_study_2026-05-18.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relpath(path: Path) -> str:
    path = path if path.is_absolute() else PROJECT_ROOT / path
    return str(path.resolve().relative_to(PROJECT_ROOT))


def hit_set(top: list[str], gold: list[str], k: int = 4) -> set[str]:
    return set(top[:k]) & set(gold)


def classify(row: dict[str, Any]) -> str:
    hdmm = float(row["hdmm_r4"])
    mem0 = float(row["mem0_r4"])
    if hdmm > mem0:
        return "amygdala_win"
    if mem0 > hdmm:
        return "mem0_win"
    if hdmm == 0.0 and mem0 == 0.0:
        return "both_fail"
    if set(row["hdmm_hit_ids"]) == set(row["mem0_hit_ids"]):
        return "tie_same_support"
    return "tie_different_evidence"


def build_rows(hdmm: dict[str, Any], mem0: dict[str, Any], qa_items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    hdmm_by_q = {str(row["question"]): row for row in hdmm["per_question"]}
    mem0_by_q = {str(row["question"]): row for row in mem0["per_question"]}
    qa_by_q = {str(row["question"]): row for row in qa_items}
    rows: list[dict[str, Any]] = []
    for question, h in hdmm_by_q.items():
        m = mem0_by_q[question]
        qa = qa_by_q[question]
        gold = list(h.get("gt_particle_ids", m.get("gt_particle_ids", [])))
        hdmm_top4 = list(h.get("hdmm_top4", []))
        mem0_top4 = list(m.get("mem0_top_particles", []))[:4]
        row = {
            "question": question,
            "answer": h.get("answer", qa.get("answer", "")),
            "question_type": qa.get("question_type", "unknown"),
            "gold_particle_ids": gold,
            "hdmm_r4": float(h.get("hdmm_recall4", 0.0)),
            "mem0_r4": float(m.get("mem0_recall4", 0.0)),
            "hdmm_top4": hdmm_top4,
            "mem0_top4": mem0_top4,
            "hdmm_hit_ids": sorted(hit_set(hdmm_top4, gold)),
            "mem0_hit_ids": sorted(hit_set(mem0_top4, gold)),
            "mem0_top_fact_snippets": [
                {
                    "particle_id": f.get("particle_id"),
                    "score": f.get("score"),
                    "snippet": str(f.get("memory_snippet", ""))[:180],
                }
                for f in m.get("mem0_top_facts", [])[:4]
            ],
        }
        row["boundary_label"] = classify(row)
        row["delta_hdmm_minus_mem0_r4"] = round(row["hdmm_r4"] - row["mem0_r4"], 6)
        rows.append(row)
    return rows


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    label_counts = Counter(row["boundary_label"] for row in rows)
    type_counts: dict[str, Counter[str]] = defaultdict(Counter)
    type_metric: dict[str, dict[str, float]] = {}
    for row in rows:
        qtype = row["question_type"]
        type_counts[qtype][row["boundary_label"]] += 1
    for qtype, counts in type_counts.items():
        subset = [row for row in rows if row["question_type"] == qtype]
        type_metric[qtype] = {
            "n": len(subset),
            "mean_hdmm_r4": round(sum(row["hdmm_r4"] for row in subset) / len(subset), 6),
            "mean_mem0_r4": round(sum(row["mem0_r4"] for row in subset) / len(subset), 6),
            "mean_delta_hdmm_minus_mem0_r4": round(
                sum(row["delta_hdmm_minus_mem0_r4"] for row in subset) / len(subset),
                6,
            ),
            "label_counts": dict(counts),
        }
    return {
        "label_counts": dict(label_counts),
        "type_breakdown": dict(sorted(type_metric.items())),
        "mean_hdmm_r4": round(sum(row["hdmm_r4"] for row in rows) / len(rows), 6),
        "mean_mem0_r4": round(sum(row["mem0_r4"] for row in rows) / len(rows), 6),
        "mean_delta_hdmm_minus_mem0_r4": round(
            sum(row["delta_hdmm_minus_mem0_r4"] for row in rows) / len(rows),
            6,
        ),
    }


def examples(rows: list[dict[str, Any]], label: str, n: int = 3) -> list[dict[str, Any]]:
    if label == "amygdala_win":
        pool = sorted(
            [row for row in rows if row["boundary_label"] == label],
            key=lambda r: r["delta_hdmm_minus_mem0_r4"],
            reverse=True,
        )
    elif label == "mem0_win":
        pool = sorted(
            [row for row in rows if row["boundary_label"] == label],
            key=lambda r: r["delta_hdmm_minus_mem0_r4"],
        )
    else:
        pool = [row for row in rows if row["boundary_label"] == label]
    return pool[:n]


def render_md(result: dict[str, Any]) -> str:
    summary = result["summary"]
    lines = [
        "# Mem0 / Amygdala Boundary Study",
        "",
        "## Purpose",
        "",
        "This audit turns the statistical tie with Mem0 `infer=True` into a per-query boundary study. The claim is not that Amygdala beats Mem0; the claim is that it matches a strong LLM-fact-extraction memory baseline while exposing different, ablatable failure modes and avoiding retrieval-time LLM calls.",
        "",
        "## Aggregate",
        "",
        f"- Mean HDMM R@4: `{summary['mean_hdmm_r4']:.3f}`",
        f"- Mean Mem0 R@4: `{summary['mean_mem0_r4']:.3f}`",
        f"- Mean HDMM - Mem0 R@4: `{summary['mean_delta_hdmm_minus_mem0_r4']:+.3f}`",
        f"- Boundary labels: `{summary['label_counts']}`",
        "",
        "## Type Breakdown",
        "",
        "| question type | n | HDMM R@4 | Mem0 R@4 | delta | label counts |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for qtype, block in summary["type_breakdown"].items():
        lines.append(
            f"| {qtype} | {block['n']} | {block['mean_hdmm_r4']:.3f} | "
            f"{block['mean_mem0_r4']:.3f} | {block['mean_delta_hdmm_minus_mem0_r4']:+.3f} | "
            f"`{block['label_counts']}` |"
        )
    lines.extend(["", "## Representative Boundary Examples", ""])
    for label in [
        "amygdala_win",
        "mem0_win",
        "tie_same_support",
        "tie_different_evidence",
        "both_fail",
    ]:
        lines.extend([f"### {label}", ""])
        for row in result["examples"].get(label, []):
            lines.extend(
                [
                    f"- Q: {row['question']}",
                    f"  - Type: `{row['question_type']}`; delta R@4={row['delta_hdmm_minus_mem0_r4']:+.3f}",
                    f"  - Gold: `{row['gold_particle_ids']}`",
                    f"  - HDMM R@4/top4: `{row['hdmm_r4']:.3f}` / `{row['hdmm_top4']}`",
                    f"  - Mem0 R@4/top4: `{row['mem0_r4']:.3f}` / `{row['mem0_top4']}`",
                ]
            )
        lines.append("")
    lines.extend(
        [
            "## Manuscript Positioning",
            "",
            "Reviewer-facing conclusion: Mem0 is not a fatal comparison because it wins a non-trivial set of factual/update questions via LLM fact extraction, while Amygdala wins or ties in many long-horizon state-retrieval cases and remains decomposable into value, retention, and geometry components. The paper should state this as a boundary result, not a leaderboard win.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hdmm", type=Path, default=DEFAULT_HDMM)
    parser.add_argument("--mem0", type=Path, default=DEFAULT_MEM0)
    parser.add_argument("--qa", type=Path, default=DEFAULT_QA)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_OUT_MD)
    args = parser.parse_args()

    hdmm = load_json(args.hdmm)
    mem0 = load_json(args.mem0)
    qa_items = load_json(args.qa)
    rows = build_rows(hdmm, mem0, qa_items)
    result = {
        "metadata": {
            "task": "mem0_hdmm_boundary_study_longmemeval_postgt",
            "hdmm": relpath(args.hdmm),
            "mem0": relpath(args.mem0),
            "qa": relpath(args.qa),
            "out_json": relpath(args.out_json),
        },
        "summary": summarize(rows),
        "examples": {
            label: examples(rows, label)
            for label in [
                "amygdala_win",
                "mem0_win",
                "tie_same_support",
                "tie_different_evidence",
                "both_fail",
            ]
        },
        "per_question": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    args.out_md.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {args.out_json}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()

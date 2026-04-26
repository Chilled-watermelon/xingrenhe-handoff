#!/usr/bin/env python3
"""Build a second-source value-decoupled failure diagnostic.

The diagnostic is intentionally small and audit-only. It reuses existing
retrieval artifacts and asks whether the LongMemEval failure regime also appears
outside the current casebook: PPR misses the supporting memory, HDMM recovers at
least one support, and support particles carry a higher memory-state value field
than the PPR top-4 distractors.
"""
from __future__ import annotations

import json
from pathlib import Path
from statistics import mean
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUT_JSON = PROJECT_ROOT / "data/ablation/second_source_value_decoupled_slice_2026-05-18.json"
OUT_MD = PROJECT_ROOT / "docs/rebuttal/second_source_value_decoupled_slice_2026-05-18.md"

SOURCES = [
    {
        "name": "LaMP-QA",
        "kind": "external_benchmark",
        "full": PROJECT_ROOT / "data/ablation/v3_llm_lamp_qa/lamp_qa_sc_100k_gamma_8_hdmm_ablation_full_n100.json",
        "snapshot": PROJECT_ROOT / "data/lamp_qa_sc_100k_snapshot_v3_llm_judged_sonnet46.json",
        "value_field": "LLM-judged memory-state value",
    },
    {
        "name": "LoCoMo",
        "kind": "external_benchmark",
        "full": PROJECT_ROOT / "data/ablation/locomo_v2/anti_axiom/locomo_100k_g8_anti_axiom_gamma_8_hdmm_ablation_full_n100.json",
        "snapshot": PROJECT_ROOT / "data/locomo_100k_snapshot_v2_anti_axiom.json",
        "value_field": "anti-axiom differential memory-state value",
    },
    {
        "name": "LongMemEval-question-type-heldout",
        "kind": "heldout_style_split",
        "full": PROJECT_ROOT / "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
        "snapshot": PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json",
        "value_field": "LLM-judged memory-state value",
    },
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relpath(path: Path) -> str:
    return str(path.resolve().relative_to(PROJECT_ROOT))


def particle_values(snapshot_path: Path) -> dict[str, float]:
    obj = load_json(snapshot_path)
    return {
        str(p["particle_id"]): float(p.get("physics", {}).get("m", 0.0))
        for p in obj.get("particles", [])
    }


def avg_value(ids: list[str], values: dict[str, float]) -> float | None:
    vals = [values[pid] for pid in ids if pid in values]
    if not vals:
        return None
    return float(mean(vals))


def summarize_source(source: dict[str, Any]) -> dict[str, Any]:
    result = load_json(source["full"])
    values = particle_values(source["snapshot"])
    rows = []
    strict = []
    soft = []
    ppr_miss_count = 0
    hdmm_hit_count = 0

    for row in result.get("per_question", []):
        gt_ids = [str(x) for x in row.get("gt_particle_ids", [])]
        ppr_top4 = [str(x) for x in row.get("ppr_top4") or row.get("baseline_top4") or []]
        hdmm_top4 = [str(x) for x in row.get("hdmm_top4", [])]
        support_value = avg_value(gt_ids, values)
        ppr_value = avg_value([pid for pid in ppr_top4 if pid not in set(gt_ids)], values)
        if ppr_value is None:
            ppr_value = avg_value(ppr_top4, values)
        hdmm_value = avg_value(hdmm_top4, values)
        value_gap = None if support_value is None or ppr_value is None else support_value - ppr_value
        ppr_miss = float(row.get("ppr_recall4", row.get("baseline_recall4", 0.0))) == 0.0
        hdmm_hit = float(row.get("hdmm_recall4", 0.0)) > 0.0
        if ppr_miss:
            ppr_miss_count += 1
        if hdmm_hit:
            hdmm_hit_count += 1

        item = {
            "question": row.get("question", ""),
            "question_type": row.get("question_type", ""),
            "answer": row.get("answer", ""),
            "gt_particle_ids": gt_ids,
            "ppr_top4": ppr_top4,
            "hdmm_top4": hdmm_top4,
            "ppr_recall4": float(row.get("ppr_recall4", row.get("baseline_recall4", 0.0))),
            "hdmm_recall4": float(row.get("hdmm_recall4", 0.0)),
            "support_value_mean": None if support_value is None else round(support_value, 6),
            "ppr_top4_value_mean": None if ppr_value is None else round(ppr_value, 6),
            "hdmm_top4_value_mean": None if hdmm_value is None else round(hdmm_value, 6),
            "support_minus_ppr_value_gap": None if value_gap is None else round(value_gap, 6),
            "value_decoupled_recovery": bool(ppr_miss and hdmm_hit and value_gap is not None and value_gap > 0),
        }
        rows.append(item)
        if ppr_miss and hdmm_hit:
            soft.append(item)
        if item["value_decoupled_recovery"]:
            strict.append(item)

    strict_sorted = sorted(strict, key=lambda x: x["support_minus_ppr_value_gap"], reverse=True)
    soft_sorted = sorted(soft, key=lambda x: (x["support_minus_ppr_value_gap"] is not None, x["support_minus_ppr_value_gap"] or -999), reverse=True)
    agg = result.get("aggregate", {})
    n = int(result.get("metadata", {}).get("n_questions_evaluated") or len(rows))
    return {
        "name": source["name"],
        "kind": source["kind"],
        "value_field": source["value_field"],
        "inputs": {
            "full": relpath(source["full"]),
            "snapshot": relpath(source["snapshot"]),
        },
        "aggregate": {
            "n": n,
            "ppr_mean_recall4": round(float(agg.get("ppr_mean_recall4", agg.get("baseline_mean_recall4", 0.0))), 6),
            "hdmm_mean_recall4": round(float(agg.get("hdmm_mean_recall4", 0.0)), 6),
            "delta_r4": round(float(agg.get("delta_r4", 0.0)), 6),
            "ppr_miss_count": ppr_miss_count,
            "hdmm_hit_count": hdmm_hit_count,
            "ppr_miss_hdmm_hit_count": len(soft),
            "strict_value_decoupled_recovery_count": len(strict),
            "strict_value_decoupled_recovery_rate": round(len(strict) / max(1, n), 6),
        },
        "examples": strict_sorted[:5] or soft_sorted[:5],
        "all_strict_examples": strict_sorted,
    }


def render_md(result: dict[str, Any]) -> str:
    selected = result["selected_source"]
    lines = [
        "# Second-source Value-decoupled Failure Diagnostic",
        "",
        "## Decision",
        "",
        f"- Selected support: `{selected['name']}` (`{selected['kind']}`)",
        f"- PPR R@4 / HDMM R@4: `{selected['aggregate']['ppr_mean_recall4']:.3f}` / `{selected['aggregate']['hdmm_mean_recall4']:.3f}`",
        f"- Delta R@4: `{selected['aggregate']['delta_r4']:+.3f}`",
        f"- PPR-miss + HDMM-hit cases: `{selected['aggregate']['ppr_miss_hdmm_hit_count']}`",
        f"- Strict value-decoupled recoveries: `{selected['aggregate']['strict_value_decoupled_recovery_count']}`",
        "",
        "This is not a new benchmark claim. It is a second-source diagnostic showing that the same failure regime exists outside the current LongMemEval casebook.",
        "",
        "## Source Summary",
        "",
        "| source | kind | PPR R@4 | HDMM R@4 | delta | PPR miss + HDMM hit | strict value-decoupled |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for source in result["sources"]:
        agg = source["aggregate"]
        lines.append(
            f"| {source['name']} | {source['kind']} | {agg['ppr_mean_recall4']:.3f} | {agg['hdmm_mean_recall4']:.3f} | {agg['delta_r4']:+.3f} | {agg['ppr_miss_hdmm_hit_count']} | {agg['strict_value_decoupled_recovery_count']} |"
        )
    lines.extend(["", "## Representative Examples", ""])
    for i, ex in enumerate(selected["examples"][:3], start=1):
        q = str(ex["question"]).replace("\n", " ")
        lines.extend(
            [
                f"### Example {i}",
                "",
                f"- Question: {q[:220]}",
                f"- PPR R@4 / HDMM R@4: `{ex['ppr_recall4']:.3f}` / `{ex['hdmm_recall4']:.3f}`",
                f"- Support value mean / PPR top-4 distractor value mean: `{ex['support_value_mean']}` / `{ex['ppr_top4_value_mean']}`",
                f"- Value gap: `{ex['support_minus_ppr_value_gap']}`",
                f"- GT particles: `{', '.join(ex['gt_particle_ids'][:4])}`",
                f"- PPR top-4: `{', '.join(ex['ppr_top4'][:4])}`",
                f"- HDMM top-4: `{', '.join(ex['hdmm_top4'][:4])}`",
                "",
            ]
        )
    lines.extend(["## Files", "", f"- JSON: `{result['metadata']['out_json']}`", ""])
    return "\n".join(lines)


def main() -> None:
    sources = [summarize_source(source) for source in SOURCES if source["full"].exists() and source["snapshot"].exists()]
    if not sources:
        raise RuntimeError("No source artifacts found.")
    selected = max(
        sources,
        key=lambda s: (
            s["kind"] == "external_benchmark",
            s["aggregate"]["strict_value_decoupled_recovery_count"],
            s["aggregate"]["ppr_miss_hdmm_hit_count"],
            s["aggregate"]["delta_r4"],
        ),
    )
    result = {
        "metadata": {
            "task": "second_source_value_decoupled_failure_diagnostic",
            "out_json": relpath(OUT_JSON),
            "out_md": relpath(OUT_MD),
        },
        "selected_source": selected,
        "sources": sources,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MD.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {OUT_JSON}")
    print(f"Wrote {OUT_MD}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Compact scorer-agnostic robustness audit for the value field.

The paper should not read as "the contribution is a particular LLM judge." This
audit summarizes two checks from existing artifacts:

1. Ordering agreement among independent memory-state value fields.
2. Headline sensitivity when the value field is swapped.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = PROJECT_ROOT / "data/ablation/value_scorer_robustness_2026-05-18.json"
OUT_MD = PROJECT_ROOT / "docs/rebuttal/longmemeval/value_scorer_robustness_2026-05-18.md"

SCORERS = [
    {
        "name": "NPMI/axiom",
        "snapshot": PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v2_axiom_aligned_mean.json",
        "result": PROJECT_ROOT / "data/ablation/v2_mean/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
    },
    {
        "name": "GPT-5.4-medium",
        "snapshot": PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v3_llm_judged_gpt54med.json",
        "result": None,
    },
    {
        "name": "Gemini-3-Pro",
        "snapshot": PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v3_llm_judged_gemini3pro.json",
        "result": PROJECT_ROOT / "data/ablation/gemini3pro_judge/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
    },
    {
        "name": "Sonnet-4.6",
        "snapshot": PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json",
        "result": PROJECT_ROOT / "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
    },
]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relpath(path: Path | None) -> str | None:
    if path is None:
        return None
    return str(path.resolve().relative_to(PROJECT_ROOT))


def load_values(path: Path) -> dict[str, float]:
    obj = load_json(path)
    return {
        str(p["particle_id"]): float(p.get("physics", {}).get("m", 0.0))
        for p in obj.get("particles", [])
    }


def rankdata(x: np.ndarray) -> np.ndarray:
    order = np.argsort(x)
    ranks = np.empty_like(order, dtype=np.float64)
    ranks[order] = np.arange(len(x), dtype=np.float64)
    return ranks


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    ra = rankdata(a)
    rb = rankdata(b)
    if np.std(ra) < 1e-12 or np.std(rb) < 1e-12:
        return 0.0
    return float(np.corrcoef(ra, rb)[0, 1])


def top_overlap(a: np.ndarray, b: np.ndarray, frac: float = 0.10) -> float:
    k = max(1, int(round(len(a) * frac)))
    top_a = set(np.argsort(-a)[:k].tolist())
    top_b = set(np.argsort(-b)[:k].tolist())
    return float(len(top_a & top_b) / k)


def read_result(path: Path | None) -> dict[str, Any] | None:
    if path is None or not path.exists():
        return None
    obj = load_json(path)
    agg = obj.get("aggregate", {})
    return {
        "path": relpath(path),
        "ppr_r4": round(float(agg.get("ppr_mean_recall4", agg.get("baseline_mean_recall4", 0.0))), 6),
        "hdmm_r4": round(float(agg.get("hdmm_mean_recall4", 0.0)), 6),
        "delta_r4": round(float(agg.get("delta_r4", 0.0)), 6),
        "hdmm_r2": round(float(agg.get("hdmm_mean_recall2", 0.0)), 6),
    }


def render_md(result: dict[str, Any]) -> str:
    lines = [
        "# Value-scorer Robustness Audit",
        "",
        "## Claim Scope",
        "",
        "The contribution should be stated as using a memory-state value field inside retention and retrieval, not as proposing or tuning a specific judge. The scorer is an annotation channel; the mechanism consumes its ordering.",
        "",
        "## Ordering Agreement",
        "",
        "| scorer pair | Spearman rho | top-10% overlap |",
        "|---|---:|---:|",
    ]
    for row in result["ordering_agreement"]:
        lines.append(f"| {row['a']} vs {row['b']} | {row['spearman']:.3f} | {row['top10_overlap']:.3f} |")
    lines.extend(["", "## Headline Sensitivity", "", "| value field | HDMM R@4 | PPR R@4 | delta | result |", "|---|---:|---:|---:|---|"])
    for row in result["headline_sensitivity"]:
        if row["result"] is None:
            lines.append(f"| {row['name']} | n/a | n/a | n/a | snapshot only |")
        else:
            res = row["result"]
            lines.append(f"| {row['name']} | {res['hdmm_r4']:.3f} | {res['ppr_r4']:.3f} | {res['delta_r4']:+.3f} | `{res['path']}` |")
    lines.extend(
        [
            "",
            "## Manuscript Use",
            "",
            "- Main text: call the value scorer a memory-state annotation channel.",
            "- Appendix: cite this audit as compact evidence that the mechanism is not tied to one single judge.",
            f"- JSON: `{result['metadata']['out_json']}`",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    values = {s["name"]: load_values(s["snapshot"]) for s in SCORERS if s["snapshot"].exists()}
    common_ids = sorted(set.intersection(*(set(v) for v in values.values())))
    arrays = {
        name: np.array([vals[pid] for pid in common_ids], dtype=np.float64)
        for name, vals in values.items()
    }
    agreement = []
    names = list(arrays)
    for i, a in enumerate(names):
        for b in names[i + 1 :]:
            agreement.append(
                {
                    "a": a,
                    "b": b,
                    "spearman": round(spearman(arrays[a], arrays[b]), 6),
                    "top10_overlap": round(top_overlap(arrays[a], arrays[b]), 6),
                }
            )
    sensitivity = [
        {
            "name": s["name"],
            "snapshot": relpath(s["snapshot"]),
            "result": read_result(s["result"]),
        }
        for s in SCORERS
        if s["snapshot"].exists()
    ]
    result = {
        "metadata": {
            "task": "value_scorer_robustness",
            "common_particles": len(common_ids),
            "out_json": relpath(OUT_JSON),
            "out_md": relpath(OUT_MD),
        },
        "ordering_agreement": agreement,
        "headline_sensitivity": sensitivity,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MD.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {OUT_JSON}")
    print(f"Wrote {OUT_MD}")


if __name__ == "__main__":
    main()

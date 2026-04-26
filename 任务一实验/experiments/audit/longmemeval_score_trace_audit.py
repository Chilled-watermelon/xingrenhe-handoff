#!/usr/bin/env python3
"""Exact LongMemEval score-component traces for selected mechanism cases.

The audit intentionally traces the implemented LongMemEval v1 scoring path. In
that path, PPR mass is logged as a baseline graph signal, while the HDMM final
score is the post-revision Poincare distance used by `hdmm_rank_ablated`.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from experiments.run_hdmm_ablation_longmemeval import (  # noqa: E402
    AblationConfig,
    DEFAULT_GAMMA,
    DEFAULT_SQ,
    DEFAULT_TAU,
    compute_r_array,
    hdmm_distance,
)
from experiments.verify_musique_sandbox import (  # noqa: E402
    build_graph,
    find_gt_particles,
    sanitize_emb,
)


DEFAULT_CASEBOOK = (
    PROJECT_ROOT
    / "data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json"
)
DEFAULT_QA = PROJECT_ROOT / "data/longmemeval_s_100k_qa.json"
DEFAULT_SNAPSHOT = PROJECT_ROOT / "data/longmemeval_s_100k_snapshot.json"
DEFAULT_FULL_RESULT = (
    PROJECT_ROOT / "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
)
DEFAULT_OUT_JSON = (
    PROJECT_ROOT / "data/ablation/longmemeval_score_trace_casebook_2026-05-18.json"
)
DEFAULT_OUT_MD = (
    PROJECT_ROOT / "docs/rebuttal/longmemeval/score_margin_exact_trace_2026-05-18.md"
)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relpath(path: Path) -> str:
    path = path if path.is_absolute() else PROJECT_ROOT / path
    return str(path.resolve().relative_to(PROJECT_ROOT))


def r4(ids: list[str], gold: list[str]) -> float:
    if not gold:
        return 0.0
    return len(set(ids[:4]) & set(gold)) / len(set(gold))


def short(text: str, n: int = 140) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 3] + "..."


def trace_one_case(
    case: dict[str, Any],
    *,
    qa_by_question: dict[str, dict[str, Any]],
    full_by_question: dict[str, dict[str, Any]],
    particles: list[dict[str, Any]],
    graph: Any,
    embedder: SentenceTransformer,
    gamma: float,
    delta_tau: float,
    sq_fixed: float,
) -> dict[str, Any]:
    question = str(case["question"])
    qa = qa_by_question[question]
    full_row = full_by_question.get(question, {})
    support_texts = qa.get("supporting_paragraph_texts", [])
    gt_ids: list[str] = []
    for sup in support_texts:
        gt_ids.extend(find_gt_particles(particles, sup))
    gt_ids = list(dict.fromkeys(gt_ids))
    if not gt_ids:
        gt_ids = list(case.get("gold", []))

    ppr_ids = list(full_row.get("ppr_top4", case.get("ppr_top4", [])))
    hdmm_ids = list(full_row.get("hdmm_top4", case.get("amygdala_top4", [])))
    candidate_ids = list(dict.fromkeys(gt_ids + ppr_ids + hdmm_ids))
    candidate_texts = [str(graph.nodes[pid]["text"]) for pid in candidate_ids]
    candidate_particles = {
        str(p["particle_id"]): p
        for p in particles
        if str(p["particle_id"]) in set(candidate_ids)
    }

    q_emb = sanitize_emb(
        embedder.encode([question], normalize_embeddings=True, batch_size=64, show_progress_bar=False)
    )
    cand_emb = sanitize_emb(
        embedder.encode(
            candidate_texts,
            normalize_embeddings=True,
            batch_size=64,
            show_progress_bar=False,
        )
    )

    m = np.array(
        [float(candidate_particles[pid]["physics"]["m"]) for pid in candidate_ids],
        dtype=np.float64,
    )
    v = np.array(
        [float(candidate_particles[pid]["physics"]["v"]) for pid in candidate_ids],
        dtype=np.float64,
    )
    cfg = AblationConfig()
    cos = (q_emb @ cand_emb.T).reshape(-1)
    r_local = compute_r_array(m, v, gamma, delta_tau, cfg)
    d_local = hdmm_distance(q_emb, cand_emb, r_local, sq_fixed)

    component_rows: list[dict[str, Any]] = []
    for idx, pid in enumerate(candidate_ids):
        component_rows.append(
            {
                "particle_id": pid,
                "is_gold": pid in gt_ids,
                "dense_cosine_s_i": round(float(cos[idx]), 8),
                "ppr_mass_pi_i": None,
                "value_m_i": round(float(m[idx]), 8),
                "retention_v_i": round(float(v[idx]), 8),
                "r_pre_revision": round(float(r_local[idx]), 8),
                "r_post_revision": round(float(r_local[idx]), 8),
                "d_geom_pre_revision": round(float(d_local[idx]), 8),
                "final_score": round(float(d_local[idx]), 8),
                "hdmm_rank": hdmm_ids.index(pid) + 1 if pid in hdmm_ids else None,
                "ppr_rank": ppr_ids.index(pid) + 1 if pid in ppr_ids else None,
                "text_preview": short(candidate_texts[idx]),
            }
        )

    margins: list[dict[str, Any]] = []
    gold_rows = sorted(
        [r for r in component_rows if r["is_gold"]], key=lambda r: r["final_score"]
    )
    conf_rows = sorted(
        [r for r in component_rows if not r["is_gold"]], key=lambda r: r["final_score"]
    )
    for g, c in zip(gold_rows[:2], conf_rows[:2]):
        margins.append(
            {
                "support_id": g["particle_id"],
                "confounder_id": c["particle_id"],
                "support_final_score": g["final_score"],
                "confounder_final_score": c["final_score"],
                "positive_margin_conf_minus_support": round(
                    float(c["final_score"]) - float(g["final_score"]), 8
                ),
                "support_dense_cosine": g["dense_cosine_s_i"],
                "confounder_dense_cosine": c["dense_cosine_s_i"],
                "support_value_m": g["value_m_i"],
                "confounder_value_m": c["value_m_i"],
                "support_ppr_mass": g["ppr_mass_pi_i"],
                "confounder_ppr_mass": c["ppr_mass_pi_i"],
            }
        )

    return {
        "question": question,
        "answer": case.get("answer", qa.get("answer", "")),
        "question_type": case.get("question_type", qa.get("question_type", "")),
        "gold_particle_ids": gt_ids,
        "ppr_top4": ppr_ids,
        "hdmm_top4": hdmm_ids,
        "ppr_r4": r4(ppr_ids, gt_ids),
        "hdmm_r4": r4(hdmm_ids, gt_ids),
        "component_rows": component_rows,
        "support_vs_confounder_margins": margins,
    }


def render_md(result: dict[str, Any]) -> str:
    lines = [
        "# LongMemEval Exact Score Trace Audit",
        "",
        "## Purpose",
        "",
        "This audit instantiates exact score components for the casebook queries used in the mechanism narrative. It traces the implemented LongMemEval v1 path rather than reconstructing missing numbers.",
        "",
        "Important scope note: this is a candidate-level exact component trace for the gold / PPR-top4 / HDMM-top4 rows used in the casebook. `ppr_mass_pi_i` is left null because the current LongMemEval v1 HDMM implementation does not add PPR mass into `final_score`; global top-4 ranks are taken from the completed full-run artifact. This prevents the margin table from overstating what the code actually does.",
        "",
        "## Summary",
        "",
        f"- Cases traced: `{len(result['cases'])}`",
        f"- Support-vs-confounder margin rows: `{result['summary']['n_margin_rows']}`",
        f"- Positive support margins: `{result['summary']['n_positive_margins']}`",
        f"- Artifact JSON: `{result['metadata']['out_json']}`",
        "",
    ]
    for case in result["cases"]:
        lines.extend(
            [
                f"## {case['question']}",
                "",
                f"- Type: `{case['question_type']}`",
                f"- Gold: `{case['gold_particle_ids']}`",
                f"- PPR top4: `{case['ppr_top4']}`; R@4=`{case['ppr_r4']:.3f}`",
                f"- HDMM top4: `{case['hdmm_top4']}`; R@4=`{case['hdmm_r4']:.3f}`",
                "",
                "### Support-vs-Confounder Margins",
                "",
                "| support | confounder | score margin | support m | confounder m | support cos | confounder cos |",
                "|---|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in case["support_vs_confounder_margins"]:
            lines.append(
                "| {support_id} | {confounder_id} | {positive_margin_conf_minus_support:.6f} | "
                "{support_value_m:.3f} | {confounder_value_m:.3f} | "
                "{support_dense_cosine:.3f} | {confounder_dense_cosine:.3f} |".format(**row)
            )
        lines.extend(
            [
                "",
                "### Candidate Components",
                "",
                "| id | gold | HDMM top4 rank | PPR top4 rank | local score | m | v | r | cos |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for row in sorted(
            case["component_rows"],
            key=lambda r: (999 if r["hdmm_rank"] is None else r["hdmm_rank"], r["final_score"]),
        ):
            lines.append(
                "| {particle_id} | {is_gold} | {hdmm_rank} | {ppr_rank} | {final_score:.6f} | "
                "{value_m_i:.3f} | {retention_v_i:.3f} | "
                "{r_post_revision:.3f} | {dense_cosine_s_i:.3f} |".format(
                    **row
                )
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--casebook", type=Path, default=DEFAULT_CASEBOOK)
    parser.add_argument("--qa", type=Path, default=DEFAULT_QA)
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--full-result", type=Path, default=DEFAULT_FULL_RESULT)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_OUT_MD)
    parser.add_argument("--embedder", type=str, default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--gamma", type=float, default=DEFAULT_GAMMA)
    parser.add_argument("--delta-tau", type=float, default=DEFAULT_TAU)
    parser.add_argument("--sq-fixed", type=float, default=DEFAULT_SQ)
    args = parser.parse_args()

    casebook = load_json(args.casebook)
    qa_items = load_json(args.qa)
    full_result = load_json(args.full_result)
    qa_by_question = {str(row["question"]): row for row in qa_items}
    full_by_question = {str(row["question"]): row for row in full_result["per_question"]}

    graph, particles_raw, _phrase_text = build_graph(args.snapshot)
    particles = particles_raw

    embedder = SentenceTransformer(args.embedder)
    np.seterr(all="ignore")

    cases = [
        trace_one_case(
            case,
            qa_by_question=qa_by_question,
            full_by_question=full_by_question,
            particles=particles,
            graph=graph,
            embedder=embedder,
            gamma=args.gamma,
            delta_tau=args.delta_tau,
            sq_fixed=args.sq_fixed,
        )
        for case in casebook["casebook"]
    ]
    margin_rows = [row for case in cases for row in case["support_vs_confounder_margins"]]
    result = {
        "metadata": {
            "task": "longmemeval_exact_score_trace_casebook",
            "snapshot": relpath(args.snapshot),
            "qa": relpath(args.qa),
            "casebook": relpath(args.casebook),
            "full_result": relpath(args.full_result),
            "embedder": args.embedder,
            "gamma": args.gamma,
            "delta_tau": args.delta_tau,
            "sq_fixed": args.sq_fixed,
            "out_json": relpath(args.out_json),
            "scope_note": "Candidate-level exact formula trace. HDMM v1 final_score is local Poincare distance for the logged candidates; global top4 ranks come from the completed full-result artifact; ppr_mass_pi_i is null because HDMM v1 does not add PPR mass into final_score.",
        },
        "summary": {
            "n_cases": len(cases),
            "n_margin_rows": len(margin_rows),
            "n_positive_margins": sum(
                1 for row in margin_rows if row["positive_margin_conf_minus_support"] > 0
            ),
            "min_positive_margin": min(
                (row["positive_margin_conf_minus_support"] for row in margin_rows),
                default=math.nan,
            ),
        },
        "cases": cases,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    args.out_md.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {args.out_json}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()

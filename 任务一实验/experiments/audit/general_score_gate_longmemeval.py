#!/usr/bin/env python3
"""Gate whether the general retained-graph score can replace S_LME.

This is a lightweight audit, not a new headline runner. It evaluates a fixed,
pre-declared general score on LongMemEval(postgt):

    S_general = z(cos(q, i)) + z(PPR_i(q)) - z(d_geom(q, i))

and compares it against the existing S_LME headline artifact. If this gate fails,
the manuscript should keep only S_LME as the headline scoring rule and move the
general retained-graph formulation out of the main claim.
"""
from __future__ import annotations

import argparse
import json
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
    DEFAULT_SQ,
    DEFAULT_TAU,
    compute_r_array,
    hdmm_distance,
)
from experiments.verify_musique_sandbox import (  # noqa: E402
    build_graph,
    find_gt_particles,
    hipporag_ppr,
    recall_at_k,
    sanitize_emb,
)


DEFAULT_QA = PROJECT_ROOT / "data/longmemeval_s_100k_qa.json"
DEFAULT_SNAPSHOT = PROJECT_ROOT / "data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json"
DEFAULT_HEADLINE = PROJECT_ROOT / "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
DEFAULT_OUT_JSON = PROJECT_ROOT / "data/ablation/general_score_gate_longmemeval_2026-05-18.json"
DEFAULT_OUT_MD = PROJECT_ROOT / "docs/rebuttal/longmemeval/general_score_gate_2026-05-18.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relpath(path: Path) -> str:
    path = path if path.is_absolute() else PROJECT_ROOT / path
    return str(path.resolve().relative_to(PROJECT_ROOT))


def zscore(x: np.ndarray) -> np.ndarray:
    x = np.nan_to_num(x.astype(np.float64), nan=0.0, posinf=0.0, neginf=0.0)
    std = float(np.std(x))
    if std < 1e-12:
        return np.zeros_like(x)
    return (x - float(np.mean(x))) / std


def rank_general(
    *,
    passage_ids: list[str],
    q_emb: np.ndarray,
    pass_emb: np.ndarray,
    ppr_ranked: list[tuple[str, float]],
    m_arr: np.ndarray,
    v_arr: np.ndarray,
    cfg: AblationConfig,
    gamma: float,
    delta_tau: float,
    sq_fixed: float,
) -> list[tuple[str, float]]:
    cos = (q_emb @ pass_emb.T).reshape(-1)
    ppr_mass_by_id = {pid: float(score) for pid, score in ppr_ranked}
    ppr = np.array([ppr_mass_by_id.get(pid, 0.0) for pid in passage_ids], dtype=np.float64)

    if cfg.ablate_graph:
        score = zscore(cos) + zscore(ppr)
    else:
        r = compute_r_array(m_arr, v_arr, gamma, delta_tau, cfg)
        d_geom = hdmm_distance(q_emb, pass_emb, r, sq_fixed)
        score = zscore(cos) + zscore(ppr) - zscore(d_geom)

    order = np.argsort(-score)
    return [(passage_ids[int(i)], float(score[int(i)])) for i in order]


def evaluate_variant(
    cfg: AblationConfig,
    *,
    qa_items: list[dict[str, Any]],
    particles: list[dict[str, Any]],
    passage_ids: list[str],
    pass_emb: np.ndarray,
    phrase_ids: list[str],
    phrase_emb: np.ndarray,
    graph: Any,
    embedder: SentenceTransformer,
    gamma: float,
    delta_tau: float,
    sq_fixed: float,
) -> dict[str, Any]:
    m = np.array([float(p["physics"]["m"]) for p in particles], dtype=np.float64)
    v = np.array([float(p["physics"]["v"]) for p in particles], dtype=np.float64)
    rows: list[dict[str, Any]] = []
    sums = {"r2": 0.0, "r4": 0.0, "n": 0}

    for qa in qa_items:
        question = str(qa["question"])
        gt_ids: list[str] = []
        for support in qa.get("supporting_paragraph_texts", []):
            gt_ids.extend(find_gt_particles(particles, support))
        gt_ids = list(dict.fromkeys(gt_ids))
        if not gt_ids:
            continue

        q_emb = sanitize_emb(
            embedder.encode([question], normalize_embeddings=True, batch_size=64, show_progress_bar=False)
        )
        ppr_ranked = hipporag_ppr(graph, q_emb, phrase_emb, phrase_ids, passage_ids)
        ranked = rank_general(
            passage_ids=passage_ids,
            q_emb=q_emb,
            pass_emb=pass_emb,
            ppr_ranked=ppr_ranked,
            m_arr=m,
            v_arr=v,
            cfg=cfg,
            gamma=gamma,
            delta_tau=delta_tau,
            sq_fixed=sq_fixed,
        )
        ranked_ids = [pid for pid, _ in ranked]
        r2 = recall_at_k(ranked_ids, gt_ids, 2)
        r4 = recall_at_k(ranked_ids, gt_ids, 4)
        rows.append(
            {
                "question": question,
                "question_type": qa.get("question_type", ""),
                "gt_particle_ids": gt_ids,
                "general_top4": ranked_ids[:4],
                "general_recall2": round(float(r2), 6),
                "general_recall4": round(float(r4), 6),
                "ppr_top4": [pid for pid, _ in ppr_ranked[:4]],
            }
        )
        sums["r2"] += float(r2)
        sums["r4"] += float(r4)
        sums["n"] += 1

    n = max(1, sums["n"])
    return {
        "tag": cfg.tag(),
        "flags": {
            "ablate_value": cfg.ablate_value,
            "ablate_retention": cfg.ablate_retention,
            "ablate_graph": cfg.ablate_graph,
            "ablate_revision": cfg.ablate_revision,
        },
        "aggregate": {
            "n": sums["n"],
            "general_mean_recall2": round(sums["r2"] / n, 6),
            "general_mean_recall4": round(sums["r4"] / n, 6),
        },
        "per_question": rows,
    }


def render_md(result: dict[str, Any]) -> str:
    headline = result["headline_reference"]
    full = result["variants"]["full"]["aggregate"]
    delta = full["general_mean_recall4"] - headline["hdmm_mean_recall4"]
    decision = "promote_general_score" if delta >= -0.01 else "demote_general_formula"
    lines = [
        "# General Score Gate — LongMemEval",
        "",
        "## Decision",
        "",
        f"- Gate decision: `{decision}`",
        f"- General score R@2/R@4: `{full['general_mean_recall2']:.3f}` / `{full['general_mean_recall4']:.3f}`",
        f"- Current S_LME headline R@2/R@4: `{headline['hdmm_mean_recall2']:.3f}` / `{headline['hdmm_mean_recall4']:.3f}`",
        f"- R@4 delta general - S_LME: `{delta:+.3f}`",
        "",
        "Interpretation: if the general score is materially below S_LME, the main paper should not present the general retained-graph score as the headline implementation.",
        "",
        "## Variant Table",
        "",
        "| variant | R@2 | R@4 |",
        "|---|---:|---:|",
    ]
    for tag, block in result["variants"].items():
        agg = block["aggregate"]
        lines.append(f"| {tag} | {agg['general_mean_recall2']:.3f} | {agg['general_mean_recall4']:.3f} |")
    lines.extend(["", "## Source", "", f"- JSON: `{result['metadata']['out_json']}`", ""])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qa", type=Path, default=DEFAULT_QA)
    parser.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    parser.add_argument("--headline", type=Path, default=DEFAULT_HEADLINE)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_OUT_MD)
    parser.add_argument("--embedder", type=str, default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--n-questions", type=int, default=100)
    parser.add_argument("--gamma", type=float, default=8.0)
    parser.add_argument("--delta-tau", type=float, default=DEFAULT_TAU)
    parser.add_argument("--sq-fixed", type=float, default=DEFAULT_SQ)
    args = parser.parse_args()

    qa_items = load_json(args.qa)[: args.n_questions]
    headline = load_json(args.headline)
    graph, particles_raw, _ = build_graph(args.snapshot)
    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    phrase_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
    pid_to_particle = {str(p["particle_id"]): p for p in particles_raw}
    particles = [pid_to_particle[pid] for pid in passage_ids]
    passage_texts = [str(graph.nodes[pid]["text"]) for pid in passage_ids]
    phrase_texts = [str(graph.nodes[pid]["text"]) for pid in phrase_ids]

    embedder = SentenceTransformer(args.embedder)
    np.seterr(all="ignore")
    pass_emb = sanitize_emb(
        embedder.encode(passage_texts, normalize_embeddings=True, batch_size=256, show_progress_bar=False)
    )
    phrase_emb = sanitize_emb(
        embedder.encode(phrase_texts, normalize_embeddings=True, batch_size=256, show_progress_bar=False)
    )

    variants = [
        AblationConfig(),
        AblationConfig(ablate_value=True),
        AblationConfig(ablate_retention=True),
        AblationConfig(ablate_graph=True),
    ]
    variant_results = {
        cfg.tag(): evaluate_variant(
            cfg,
            qa_items=qa_items,
            particles=particles,
            passage_ids=passage_ids,
            pass_emb=pass_emb,
            phrase_ids=phrase_ids,
            phrase_emb=phrase_emb,
            graph=graph,
            embedder=embedder,
            gamma=args.gamma,
            delta_tau=args.delta_tau,
            sq_fixed=args.sq_fixed,
        )
        for cfg in variants
    }
    result = {
        "metadata": {
            "task": "general_score_gate_longmemeval",
            "score": "z(cos) + z(PPR_mass) - z(d_geom), fixed unit weights",
            "qa": relpath(args.qa),
            "snapshot": relpath(args.snapshot),
            "headline": relpath(args.headline),
            "out_json": relpath(args.out_json),
            "n_questions": args.n_questions,
            "embedder": args.embedder,
            "gamma": args.gamma,
            "delta_tau": args.delta_tau,
            "sq_fixed": args.sq_fixed,
        },
        "headline_reference": {
            "hdmm_mean_recall2": float(headline["aggregate"]["hdmm_mean_recall2"]),
            "hdmm_mean_recall4": float(headline["aggregate"]["hdmm_mean_recall4"]),
        },
        "variants": variant_results,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    args.out_md.write_text(render_md(result), encoding="utf-8")
    print(f"Wrote {args.out_json}")
    print(f"Wrote {args.out_md}")


if __name__ == "__main__":
    main()

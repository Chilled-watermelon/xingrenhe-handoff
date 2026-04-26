#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_hdmm_ablation_longmemeval.py
────────────────────────────────
LongMemEval (postgt) 上的 HDMM 4-mechanism ablation runner.

Paper alignment (paper/main.tex §3.2-3.5):
  • w/o value         (--ablate-value)     : m_i := 0; remove value-mass differentiation
  • w/o time-aware    (--ablate-retention) : r_i ≡ 1−ε; drift all nodes to boundary
  • flat retrieval    (--ablate-graph)     : HDMM 列退化为纯 cos 排序; baseline PPR/proxy 仍报
  • w/o revision      (--ablate-revision)  : 跳过推理期 cosine-conflict-triggered v boost

复用而不修改 frozen 脚本:
  experiments/verify_musique_sandbox.py 中的 build_graph / hipporag_ppr /
  hipporag2_proxy / find_gt_particles / sanitize_emb / recall_at_k

输入 (默认):
  data/longmemeval_s_100k_qa.json
  data/longmemeval_s_100k_snapshot.json

输出:
  data/ablation/longmemeval_s_100k_gamma_{γ}_hdmm_ablation_{tag}.json
  其中 tag ∈ { full, wo_value, wo_retention, wo_graph, wo_revision }
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# 复用 frozen baseline 函数 (READ-ONLY import)
from experiments.verify_musique_sandbox import (  # noqa: E402
    build_graph,
    hipporag_ppr,
    hipporag2_proxy,
    embed_triples_for_hipporag2,
    find_gt_particles,
    sanitize_emb,
    recall_at_k,
)

# v3 score (Path 3 method redesign)
from experiments.hdmm_score_v3 import (  # noqa: E402
    V3Hyperparams,
    hdmm_rank_v3_with_revision,
    DEFAULT_LAMBDA_V3,
)

from sentence_transformers import SentenceTransformer  # noqa: E402

DEFAULT_AXIOM = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)
DEFAULT_GAMMA = 1.0
DEFAULT_TAU = 500.0
DEFAULT_SQ = 0.6
DEFAULT_EPS = 1e-4
DEFAULT_EPS_S = 1e-5
# Revision threshold: 0.50 per escalation_002 §6.A (originally 0.85, never triggered).
# Lowered so revision actually fires; sandbox-validated in Option A Prong 1.
REVISION_TAU_CONFLICT = 0.50
REVISION_V_BOOST = 1.5         # 旧粒子 v 提升倍数 (clip ≤ 1.0)


# ══════════════════════════════════════════════════════════════════════════════
# Ablation config
# ══════════════════════════════════════════════════════════════════════════════

def add_ablation_args(p: argparse.ArgumentParser) -> None:
    g = p.add_argument_group("HDMM ablation flags (default = full HDMM)")
    g.add_argument("--ablate-value",     action="store_true",
                   help="w/o value: m_i := 0 (kills value-mass differentiation)")
    g.add_argument("--ablate-retention", action="store_true",
                   help="w/o time-aware retention: r_i := 1-eps (paper §3.3)")
    g.add_argument("--ablate-graph",     action="store_true",
                   help="flat retrieval: HDMM column reduces to dense cosine; "
                        "PPR/proxy baselines unchanged for context")
    g.add_argument("--ablate-revision",  action="store_true",
                   help="w/o revision: skip cosine-conflict-triggered v boost step")


@dataclass(frozen=True)
class AblationConfig:
    ablate_value:     bool = False
    ablate_retention: bool = False
    ablate_graph:     bool = False
    ablate_revision:  bool = False

    def tag(self) -> str:
        if not any(asdict(self).values()):
            return "full"
        flips = [k.removeprefix("ablate_") for k, v in asdict(self).items() if v]
        return "wo_" + "_".join(flips)


def cfg_from_args(args: argparse.Namespace) -> AblationConfig:
    return AblationConfig(
        ablate_value     = bool(args.ablate_value),
        ablate_retention = bool(args.ablate_retention),
        ablate_graph     = bool(args.ablate_graph),
        ablate_revision  = bool(args.ablate_revision),
    )


# ══════════════════════════════════════════════════════════════════════════════
# HDMM scoring with mechanism isolation
# ══════════════════════════════════════════════════════════════════════════════

def compute_r_array(
    m: np.ndarray, v: np.ndarray, gamma: float, delta_tau: float, cfg: AblationConfig,
    eps: float = DEFAULT_EPS,
) -> np.ndarray:
    """Apply value / retention ablations at the (m, v) -> r stage.

    Definitions:
      §3.2 w/o value          : m_i ≡ 0   (paper exact)
      §3.3 w/o time-aware ret : r_i ≡ 1   (escalation_002 §6.A "harder" form;
                                paper-soft form A_i≡1 produced no signal,
                                see Option A Prong 1)
    """
    m_eff = m.copy()
    if cfg.ablate_value:
        m_eff[:] = 0.0   # paper §3.2 exact definition

    if cfg.ablate_retention:
        # escalation_002 §6.A: r=1 (drift to boundary) cleanly removes the
        # retention contribution (rather than only flattening A).
        # We use 1 - eps to keep arccosh well-defined.
        r = np.full_like(v, 1.0 - 1e-6)
        return r

    A = np.maximum(eps, v - gamma * m_eff)
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
    return r


def hdmm_distance(
    q_emb: np.ndarray, pass_emb: np.ndarray, r: np.ndarray,
    s_q: float, eps_s: float = DEFAULT_EPS_S,
) -> np.ndarray:
    """Closed-form Poincaré arccosh distance, paper Eq.(3) form."""
    c = min(0.999, max(0.001, float(s_q)))
    r_q = 1.0 - c
    cos = (q_emb @ pass_emb.T).reshape(-1)
    sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
    den = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
    z = 1.0 + 2.0 * c * sq / np.clip(den, 1e-12, None)
    z = np.clip(z, 1.0 + 1e-12, None)
    return np.arccosh(z) / math.sqrt(c + eps_s)


def revision_step(
    top_idx: List[int], v: np.ndarray, r: np.ndarray, pass_emb: np.ndarray,
    tau_conflict: float = REVISION_TAU_CONFLICT,
    boost: float = REVISION_V_BOOST,
    r_new_reset: float | None = None,
    *,
    revision_impl: str = "cosine",
    nli_judge=None,                      # type: ignore[no-untyped-def]
    pass_pids: List[str] | None = None,
    pass_texts: List[str] | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Evidence-triggered revision (paper §3.5).

    Default (revision_impl="cosine", frozen v2, step-1 only — v1 conservative):
      - cosine(text_i, text_j) > tau_conflict triggers revision
      - v_old (older particle) := min(1.0, v_old * boost)
      - r_new is left unchanged (`r_new_reset=None`)
      - revision_impl tag stored in metadata = "cosine_conflict_v_boost_v1"

    NLI replacement (revision_impl="nli", OKR-2.5 candidate):
      - Pre-trained cross-encoder NLI judge replaces cosine threshold.
      - For each top-K pair (i, j), call nli_judge.is_contradiction(...)
        with particle ids + raw_texts; only fire revision if
        contradict_prob >= nli_judge.contradict_tau (default 0.5).
      - Same v_boost / r_new_reset semantics afterwards.

    Aggressive variant (r_new_reset is float — sensitivity only):
      - additionally r_new (newer particle) := r_new_reset (e.g. 0.10 / 0.50)
      - revision_impl tag stored in metadata = "cosine_conflict_full_v2"

    NOTE: "older = lower particle index" is an NLI-free proxy on snapshot
    ingestion order (evt_NNNN). NLI judge does NOT change pair ordering;
    only the trigger criterion.
    """
    v_rev = v.copy()
    r_rev = r.copy()
    K = len(top_idx)
    if K < 2:
        return v_rev, r_rev
    iu = np.triu_indices(K, k=1)

    if revision_impl == "nli":
        if nli_judge is None or pass_pids is None or pass_texts is None:
            raise ValueError("revision_impl='nli' requires nli_judge + pass_pids + pass_texts.")
        # Build batched NLI payload for top-K pairs
        pair_payload = []
        pair_meta = []  # (i_idx, j_idx, older_global, newer_global)
        for i, j in zip(iu[0].tolist(), iu[1].tolist()):
            gi, gj = top_idx[i], top_idx[j]
            older = min(gi, gj)
            newer = max(gi, gj)
            pair_payload.append((pass_pids[gi], pass_texts[gi],
                                 pass_pids[gj], pass_texts[gj]))
            pair_meta.append((i, j, older, newer))
        results = nli_judge.batch_is_contradiction(pair_payload)
        for (is_contr, _p), (_i, _j, older, newer) in zip(results, pair_meta):
            if not is_contr:
                continue
            v_rev[older] = min(1.0, v_rev[older] * boost)
            if r_new_reset is not None:
                r_rev[newer] = min(r_rev[newer], r_new_reset)
        return v_rev, r_rev

    # Default: cosine-conflict
    sub_emb = pass_emb[top_idx]
    sims = sub_emb @ sub_emb.T
    pairs = list(zip(iu[0].tolist(), iu[1].tolist(), sims[iu].tolist()))
    for i, j, s in pairs:
        if s > tau_conflict:
            older = min(top_idx[i], top_idx[j])
            newer = max(top_idx[i], top_idx[j])
            v_rev[older] = min(1.0, v_rev[older] * boost)
            if r_new_reset is not None:
                r_rev[newer] = min(r_rev[newer], r_new_reset)
    return v_rev, r_rev


def hdmm_rank_ablated(
    passage_ids: List[str],
    q_emb: np.ndarray,
    pass_emb: np.ndarray,
    m: np.ndarray,
    v: np.ndarray,
    cfg: AblationConfig,
    *,
    s_q: float,
    gamma: float,
    delta_tau: float,
    revision_topk: int = 8,
    score_version: str = "v1",
    lambda_v3: float = DEFAULT_LAMBDA_V3,
    r_new_reset: float | None = None,
    tau_conflict: float = REVISION_TAU_CONFLICT,
    revision_impl: str = "cosine",
    nli_judge=None,                    # type: ignore[no-untyped-def]
    pass_texts: List[str] | None = None,
    query_aware_alpha: float = 1.0,
) -> List[Tuple[str, float]]:
    """Run HDMM scoring with ablations applied per cfg.

    score_version:
      "v1": original Poincaré + r=sqrt((v−γm)·τ/(...)·τ+2)) (paper as-is)
      "v3": Path 3 redesign — r decoupled from m; m enters as multiplicative
            score boost m·max(0,cos(q,i)). See experiments/hdmm_score_v3.py.
    """
    if score_version == "v3":
        hp = V3Hyperparams(lambda_v3=lambda_v3, sq=s_q, delta_tau=delta_tau)
        return hdmm_rank_v3_with_revision(
            passage_ids, q_emb, pass_emb, m, v,
            ablate_value=cfg.ablate_value,
            ablate_retention=cfg.ablate_retention,
            ablate_graph=cfg.ablate_graph,
            ablate_revision=cfg.ablate_revision,
            hp=hp,
            revision_topk=revision_topk,
        )

    # Default: v1 (paper-as-is)
    if cfg.ablate_graph:
        cos = (q_emb @ pass_emb.T).reshape(-1)
        order = np.argsort(-cos)
        return [(passage_ids[i], float(-cos[i])) for i in order]

    # OKR-2.7 思路 B: query-aware m. m_q[i] = α·m[i] + (1-α)·max(0, cos(query, x_i))
    # When query_aware_alpha=1.0 (default), behavior is identical to vanilla.
    if query_aware_alpha < 1.0:
        cos_qx = np.clip((q_emb @ pass_emb.T).reshape(-1), 0.0, 1.0)
        m_eff = query_aware_alpha * m + (1.0 - query_aware_alpha) * cos_qx
        m_eff = np.clip(m_eff, 0.0, 1.0)
    else:
        m_eff = m

    r = compute_r_array(m_eff, v, gamma, delta_tau, cfg)
    d = hdmm_distance(q_emb, pass_emb, r, s_q)
    order = np.argsort(d)

    if not cfg.ablate_revision:
        top_idx = order[:revision_topk].tolist()
        v_rev, r_rev = revision_step(
            top_idx, v, r, pass_emb,
            tau_conflict=tau_conflict,
            r_new_reset=r_new_reset,
            revision_impl=revision_impl,
            nli_judge=nli_judge,
            pass_pids=passage_ids,
            pass_texts=pass_texts,
        )
        # Recompute r from revised v (step 1), then overwrite the explicit
        # newer-particle r reset (step 2) so the latter always wins.
        r2 = compute_r_array(m_eff, v_rev, gamma, delta_tau, cfg)
        for k_idx in range(len(r2)):
            if r_rev[k_idx] < r[k_idx]:
                r2[k_idx] = r_rev[k_idx]
        d2 = hdmm_distance(q_emb, pass_emb, r2, s_q)
        order = np.argsort(d2)
        d = d2

    return [(passage_ids[i], float(d[i])) for i in order]


# ══════════════════════════════════════════════════════════════════════════════
# Driver
# ══════════════════════════════════════════════════════════════════════════════

def run_one_variant(
    cfg: AblationConfig,
    *,
    qa_items: List[dict],
    particles: List[dict],
    ordered_particles: List[dict],
    passage_ids: List[str],
    phrase_ids: List[str],
    pass_emb: np.ndarray,
    phrase_emb: np.ndarray,
    triple_emb: np.ndarray,
    triple_meta: List[Tuple[str, str]],
    graph,
    embedder: SentenceTransformer,
    args: argparse.Namespace,
    pass_texts: List[str] | None = None,
    nli_judge=None,
) -> dict:
    """Run a single ablation variant; return result dict ready to JSON-dump."""
    n = len(qa_items)
    label = cfg.tag()
    print(f"\n{'='*78}\n  VARIANT: {label}    flags={asdict(cfg)}\n{'='*78}")

    m_arr = np.array([float(p["physics"]["m"]) for p in ordered_particles],
                     dtype=np.float64)
    v_arr = np.array([float(p["physics"]["v"]) for p in ordered_particles],
                     dtype=np.float64)

    base_label = ("HippoRAG2 proxy" if args.baseline_mode == "hipporag2_proxy"
                  else "HippoRAG2 PPR")

    per_q: List[dict] = []
    sums = {"baseline_r2": 0.0, "baseline_r4": 0.0,
            "hdmm_r2": 0.0, "hdmm_r4": 0.0, "n_ok": 0}
    t0 = time.time()

    for qi, qa in enumerate(qa_items):
        question = qa["question"]
        support_texts: List[str] = qa.get("supporting_paragraph_texts", [])

        gt_ids: List[str] = []
        for sup in support_texts:
            matched = find_gt_particles(particles, sup)
            gt_ids.extend(matched)
        gt_ids = list(dict.fromkeys(gt_ids))

        if not gt_ids:
            per_q.append({
                "question": question, "gt_particle_ids": [],
                "n_supporting": len(support_texts),
                "baseline_label": base_label,
                "baseline_recall2": 0.0, "baseline_recall4": 0.0,
                "ppr_recall2": 0.0, "ppr_recall4": 0.0,
                "hdmm_recall2": 0.0, "hdmm_recall4": 0.0,
                "s_q": args.sq_fixed, "skip_reason": "no_gt",
            })
            continue

        q_emb = sanitize_emb(embedder.encode(
            [question], normalize_embeddings=True,
            batch_size=64, show_progress_bar=False,
        ))

        # Baseline (PPR / proxy)
        if args.baseline_mode == "hipporag2_proxy":
            baseline_ranked = hipporag2_proxy(
                graph, q_emb, phrase_emb, phrase_ids, passage_ids,
                triple_emb, triple_meta,
            )
        else:
            baseline_ranked = hipporag_ppr(
                graph, q_emb, phrase_emb, phrase_ids, passage_ids,
            )
        baseline_ids = [pid for pid, _ in baseline_ranked]

        # HDMM (with ablation applied)
        hdmm_ranked = hdmm_rank_ablated(
            passage_ids, q_emb, pass_emb,
            m=m_arr, v=v_arr, cfg=cfg,
            s_q=args.sq_fixed, gamma=args.gamma, delta_tau=args.delta_tau,
            score_version=args.score_version,
            lambda_v3=args.lambda_v3,
            r_new_reset=args.revision_r_new_reset,
            tau_conflict=args.revision_tau_conflict,
            revision_impl=args.revision_impl,
            nli_judge=nli_judge,
            pass_texts=pass_texts,
            query_aware_alpha=args.query_aware_alpha,
        )
        hdmm_ids = [pid for pid, _ in hdmm_ranked]

        pr2 = recall_at_k(baseline_ids, gt_ids, k=2)
        pr4 = recall_at_k(baseline_ids, gt_ids, k=4)
        hr2 = recall_at_k(hdmm_ids, gt_ids, k=2)
        hr4 = recall_at_k(hdmm_ids, gt_ids, k=4)

        sums["baseline_r2"] += pr2
        sums["baseline_r4"] += pr4
        sums["hdmm_r2"] += hr2
        sums["hdmm_r4"] += hr4
        sums["n_ok"] += 1

        per_q.append({
            "question": question, "answer": qa.get("answer", ""),
            "n_supporting": len(support_texts),
            "gt_particle_ids": gt_ids,
            "s_q": args.sq_fixed,
            "baseline_label": base_label,
            "baseline_recall2": pr2, "baseline_recall4": pr4,
            "ppr_recall2": pr2, "ppr_recall4": pr4,
            "hdmm_recall2": hr2, "hdmm_recall4": hr4,
            "baseline_top4": baseline_ids[:4],
            "ppr_top4": baseline_ids[:4],
            "hdmm_top4": hdmm_ids[:4],
        })

        if (qi + 1) % 20 == 0 or qi == n - 1:
            elapsed = time.time() - t0
            print(f"  Q {qi+1:>3}/{n}  elapsed={elapsed:.1f}s  "
                  f"running mean: B@2={sums['baseline_r2']/max(1,sums['n_ok']):.3f}  "
                  f"H@2={sums['hdmm_r2']/max(1,sums['n_ok']):.3f}  "
                  f"H@4={sums['hdmm_r4']/max(1,sums['n_ok']):.3f}", flush=True)

    n_ok = max(1, sums["n_ok"])
    base_mr2 = sums["baseline_r2"] / n_ok
    base_mr4 = sums["baseline_r4"] / n_ok
    hdmm_mr2 = sums["hdmm_r2"] / n_ok
    hdmm_mr4 = sums["hdmm_r4"] / n_ok

    print(f"  -> {label}: HDMM R@2={hdmm_mr2:.4f} R@4={hdmm_mr4:.4f}  "
          f"(baseline R@2={base_mr2:.4f} R@4={base_mr4:.4f})  "
          f"Δ_R@2={hdmm_mr2-base_mr2:+.4f}  Δ_R@4={hdmm_mr4-base_mr4:+.4f}")

    if cfg.ablate_revision:
        revision_impl_tag = "disabled"
    elif args.revision_impl == "nli":
        revision_impl_tag = (
            "nli_full_v2" if args.revision_r_new_reset is not None
            else "nli_v_boost_v1"
        )
    else:
        revision_impl_tag = (
            "cosine_conflict_full_v2" if args.revision_r_new_reset is not None
            else "cosine_conflict_v_boost_v1"
        )

    return {
        "metadata": {
            "bench": args.bench,
            "ablation_tag": label,
            "ablation_flags": asdict(cfg),
            "revision_impl": revision_impl_tag,
            "revision_tau_conflict": args.revision_tau_conflict,
            "revision_v_boost": REVISION_V_BOOST,
            "revision_r_new_reset": args.revision_r_new_reset,
            "nli_model": (nli_judge.model_name if (nli_judge is not None and not cfg.ablate_revision) else None),
            "nli_contradict_tau": (nli_judge.contradict_tau if (nli_judge is not None and not cfg.ablate_revision) else None),
            "query_aware_alpha": float(args.query_aware_alpha),
            "score_version": args.score_version,
            "lambda_v3": args.lambda_v3 if args.score_version == "v3" else None,
            "gamma": args.gamma,
            "delta_tau": args.delta_tau,
            "axiom": args.axiom,
            "sq_source": "fixed",
            "sq_fixed": args.sq_fixed,
            "baseline_mode": args.baseline_mode,
            "baseline_label": base_label,
            "embedder": args.embedder,
            "n_questions": n,
            "n_questions_evaluated": sums["n_ok"],
            "graph_nodes": graph.number_of_nodes(),
            "graph_edges": graph.number_of_edges(),
            "graph_passages": len(passage_ids),
            "graph_phrases": len(phrase_ids),
            "particles": len(particles),
        },
        "aggregate": {
            "baseline_mean_recall2": base_mr2,
            "baseline_mean_recall4": base_mr4,
            "ppr_mean_recall2": base_mr2,
            "ppr_mean_recall4": base_mr4,
            "hdmm_mean_recall2": hdmm_mr2,
            "hdmm_mean_recall4": hdmm_mr4,
            "delta_r2": hdmm_mr2 - base_mr2,
            "delta_r4": hdmm_mr4 - base_mr4,
            "ablation_tag": label,
            "ablation_flags": asdict(cfg),
            "revision_impl": revision_impl_tag,
        },
        "per_question": per_q,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="HDMM 4-mechanism ablation on LongMemEval (postgt)."
    )
    parser.add_argument("--qa", type=str, default="data/longmemeval_s_100k_qa.json")
    parser.add_argument("--snapshot", type=str,
                        default="data/longmemeval_s_100k_snapshot.json")
    parser.add_argument(
        "--bench", type=str, default="longmemeval_s_100k",
        help="Bench name used in output filename + metadata.bench. RAR H-6 added 2026-04-18 to support LoCoMo / LaMP-QA via same runner.",
    )
    parser.add_argument("--n-questions", type=int, default=100,
                        help="Cap evaluated questions (sandbox: 50; full: 100).")
    parser.add_argument("--gamma", type=float, default=DEFAULT_GAMMA)
    parser.add_argument("--delta-tau", type=float, default=DEFAULT_TAU)
    parser.add_argument("--sq-fixed", type=float, default=DEFAULT_SQ)
    parser.add_argument("--axiom", type=str, default=DEFAULT_AXIOM)
    parser.add_argument("--baseline-mode", type=str,
                        choices=["ppr", "hipporag2_proxy"], default="ppr")
    parser.add_argument("--embedder", type=str,
                        default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--out-dir", type=str, default="data/ablation")
    parser.add_argument(
        "--variants", type=str, default="all",
        help="Comma list: full,wo_value,wo_retention,wo_graph,wo_revision; or 'all'",
    )
    parser.add_argument(
        "--score-version", choices=["v1", "v3"], default="v1",
        help="HDMM scoring version. v1=paper-as-is; v3=Path 3 redesign (m as multiplicative score boost, r decoupled from m).",
    )
    parser.add_argument(
        "--lambda-v3", type=float, default=DEFAULT_LAMBDA_V3,
        help="v3 only: value-boost strength. score = d_geom / (1 + lambda * m * max(0, cos(q,i)))",
    )
    parser.add_argument(
        "--revision-r-new-reset", type=float, default=None,
        help="If provided (e.g. 0.10 / 0.50), enable paper §3.5 step (2): r_new := this value for newer particle in conflict pair. Default None = step-1-only (frozen v2 behavior, conservative).",
    )
    parser.add_argument(
        "--revision-tau-conflict", type=float, default=REVISION_TAU_CONFLICT,
        help=f"Cosine-conflict threshold for revision_step (default={REVISION_TAU_CONFLICT}, frozen v2 from escalation_002 §6.A). T3.8 sweep candidate.",
    )
    parser.add_argument(
        "--revision-impl", choices=["cosine", "nli"], default="cosine",
        help="Revision trigger implementation. 'cosine' = paper-as-is cosine threshold; "
             "'nli' = pre-trained NLI cross-encoder (OKR-2.5 K12 closure).",
    )
    parser.add_argument(
        "--nli-model", type=str, default="cross-encoder/nli-deberta-v3-base",
        help="HF model id for NLI cross-encoder when --revision-impl=nli.",
    )
    parser.add_argument(
        "--nli-device", type=str, default="mps",
        help="torch device for NLI judge (mps | cuda | cpu).",
    )
    parser.add_argument(
        "--nli-cache", type=str,
        default="data/llm_cache_v3/nli_revision_v2_deberta_base.jsonl",
        help="JSONL cache file path for NLI pair lookups (relative to project root).",
    )
    parser.add_argument(
        "--nli-contradict-tau", type=float, default=0.5,
        help="contradict_prob >= tau triggers revision (default 0.5).",
    )
    parser.add_argument(
        "--nli-batch-size", type=int, default=32,
        help="batch size for cold NLI predict() calls.",
    )
    parser.add_argument(
        "--nli-max-chars", type=int, default=600,
        help="snippet truncation per side for NLI pairs.",
    )
    parser.add_argument(
        "--query-aware-alpha", type=float, default=1.0,
        help="OKR-2.7 思路 B query-aware m: m_eff[i] = α·m[i] + (1-α)·max(0, cos(query, x_i)). "
             "α=1 (default) preserves snapshot m unchanged. α<1 mixes in query-relevance signal "
             "while preventing answer leakage (only question text is embedded).",
    )
    add_ablation_args(parser)
    args = parser.parse_args()

    qa_path = PROJECT_ROOT / args.qa
    snap_path = PROJECT_ROOT / args.snapshot
    out_dir = PROJECT_ROOT / args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[Ablation] qa={qa_path.name}  snapshot={snap_path.name}  "
          f"N={args.n_questions}  γ={args.gamma}  τ={args.delta_tau}  "
          f"sq={args.sq_fixed}  baseline={args.baseline_mode}")

    qa_items = json.loads(qa_path.read_text(encoding="utf-8"))[: args.n_questions]
    print(f"[Ablation] Loaded {len(qa_items)} QA items")

    print("[Ablation] Building graph from snapshot ...")
    graph, particles, _phrase_text = build_graph(snap_path)
    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    phrase_ids  = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    phrase_texts  = [str(graph.nodes[n]["text"]) for n in phrase_ids]
    pid_to_p = {str(p["particle_id"]): p for p in particles}
    ordered_particles = [pid_to_p[pid] for pid in passage_ids if pid in pid_to_p]
    print(f"[Ablation] Graph: nodes={graph.number_of_nodes()}  "
          f"edges={graph.number_of_edges()}  passages={len(passage_ids)}  "
          f"phrases={len(phrase_ids)}")

    print("[Ablation] Loading embedder ...")
    embedder = SentenceTransformer(args.embedder)
    np.seterr(all="ignore")
    print("[Ablation] Encoding passages + phrases ...")
    pass_emb = sanitize_emb(embedder.encode(
        passage_texts, normalize_embeddings=True,
        batch_size=256, show_progress_bar=False,
    ))
    phrase_emb = (sanitize_emb(embedder.encode(
        phrase_texts, normalize_embeddings=True,
        batch_size=256, show_progress_bar=False,
    )) if phrase_texts else np.zeros((1, 384), dtype=np.float64))

    triple_emb = np.zeros((0, 384), dtype=np.float64)
    triple_meta: List[Tuple[str, str]] = []
    if args.baseline_mode == "hipporag2_proxy":
        print("[Ablation] Embedding triples for HippoRAG2 proxy ...")
        triple_emb, triple_meta = embed_triples_for_hipporag2(graph, embedder)

    # Init NLI judge (lazy-loads model on first call)
    nli_judge = None
    if args.revision_impl == "nli":
        from experiments.audit.nli_judge import NLIJudge  # lazy import
        nli_judge = NLIJudge(
            model_name=args.nli_model,
            device=args.nli_device,
            cache_path=str(PROJECT_ROOT / args.nli_cache),
            contradict_tau=args.nli_contradict_tau,
            max_chars=args.nli_max_chars,
            batch_size=args.nli_batch_size,
        )
        print(f"[Ablation] revision_impl=nli  model={args.nli_model}  "
              f"device={args.nli_device}  tau={args.nli_contradict_tau}  "
              f"cache={args.nli_cache}")

    # Pick variants to run
    if args.variants == "all":
        variants = [
            AblationConfig(),
            AblationConfig(ablate_value=True),
            AblationConfig(ablate_retention=True),
            AblationConfig(ablate_graph=True),
            AblationConfig(ablate_revision=True),
        ]
    else:
        # CLI single-variant: respect any of the --ablate-* flags
        variants = [cfg_from_args(args)]
        # If user passed --variants <comma list>, use that explicitly
        if args.variants and args.variants != "all":
            tag_to_cfg = {
                "full":         AblationConfig(),
                "wo_value":     AblationConfig(ablate_value=True),
                "wo_retention": AblationConfig(ablate_retention=True),
                "wo_graph":     AblationConfig(ablate_graph=True),
                "wo_revision":  AblationConfig(ablate_revision=True),
            }
            variants = []
            for tag in [t.strip() for t in args.variants.split(",") if t.strip()]:
                if tag not in tag_to_cfg:
                    raise SystemExit(f"Unknown variant tag: {tag}")
                variants.append(tag_to_cfg[tag])

    saved = []
    for cfg in variants:
        result = run_one_variant(
            cfg,
            qa_items=qa_items,
            particles=particles,
            ordered_particles=ordered_particles,
            passage_ids=passage_ids,
            phrase_ids=phrase_ids,
            pass_emb=pass_emb,
            phrase_emb=phrase_emb,
            triple_emb=triple_emb,
            triple_meta=triple_meta,
            graph=graph,
            embedder=embedder,
            args=args,
            pass_texts=passage_texts,
            nli_judge=nli_judge,
        )
        out_name = (
            f"{args.bench}_gamma_{args.gamma:g}_hdmm_ablation_"
            f"{cfg.tag()}_n{args.n_questions}.json"
        )
        out_path = out_dir / out_name
        out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2),
                            encoding="utf-8")
        print(f"[Ablation] Saved -> {out_path}")
        saved.append(str(out_path))

    if nli_judge is not None:
        nli_judge.flush()
        st = nli_judge.stats()
        print(f"[Ablation] NLI stats: cache={int(st['cache_size'])}  "
              f"hit={int(st['n_hits'])}  miss={int(st['n_miss'])}  "
              f"hit_rate={st['hit_rate']:.3f}  "
              f"calls={int(st['n_calls_total'])}")

    print("\n[Ablation] All variants complete. JSON paths:")
    for p in saved:
        print(f"  - {p}")


if __name__ == "__main__":
    main()

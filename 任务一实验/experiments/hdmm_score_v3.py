#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hdmm_score_v3.py
─────────────────
HDMM scoring v3 — Path 3 method redesign.

Motivation (from OPTION_A_OUTCOME §3.4):
  v1/v2 had `r = sqrt((v − γm)·τ / ((v − γm)·τ + 2))`. High m → r→0 →
  particles "frozen at origin" → distance to any query nearly identical →
  ranking hijacked → mechanism net-negative on LongMemEval.

v3 design principles:
  1. r is decoupled from m: `r_i = sqrt(v·τ / (v·τ + 2))`
     - retention now depends only on per-particle drift velocity v
     - removes the structural reverse interaction with geometry
  2. value m affects ranking only when query-particle is also relevant:
     `score_i = d_geom_i / (1 + λ·m_i·max(0, cos(q,i)))`
     - smaller score = better rank
     - high-m particles only boosted when cosine ≥ 0 (query-aligned)
     - high-m + irrelevant particles get NO boost → no hijacking
  3. Geometry kept (Poincaré arccosh) as base distance (preserves §3.4 derivation)
  4. Mechanism-by-mechanism ablation:
        ablate_value     : λ = 0      (no value boost; pure geometric ranking)
        ablate_retention : r ≡ 1−ε    (drift to boundary; d_geom degenerates)
        ablate_graph     : bypass Poincaré, use cosine; m-boost still applied
        ablate_revision  : skip cosine-conflict-triggered v boost step

Default λ = 1.0 (validated in sandbox; can be swept with --lambda-v3).

Compliance:
  • Paper §3.2 (m definition) unchanged
  • Paper §3.3 (r formula) modified — see Path 3 OUTCOME §math
  • Paper §3.4 (edge weight w'=w·(1−r)) extended in spirit by analogous
    multiplicative boost on score (rather than edge weight)
  • SOP 铁律五: λ is a single principled hyperparameter; γ=8.0 / ε / etc.
    unchanged for fairness with v1
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Tuple

import numpy as np


DEFAULT_LAMBDA_V3 = 1.0


@dataclass(frozen=True)
class V3Hyperparams:
    lambda_v3: float = DEFAULT_LAMBDA_V3   # value boost strength
    sq:        float = 0.6                 # query-side curvature parameter (same as v1)
    delta_tau: float = 500.0
    eps:       float = 1e-4
    eps_s:     float = 1e-5


def compute_r_v3(
    m: np.ndarray, v: np.ndarray, gamma_unused: float,
    delta_tau: float, ablate_value: bool, ablate_retention: bool,
    eps: float = 1e-4,
) -> np.ndarray:
    """v3 retention: r is m-independent.

    Notes:
      - gamma_unused kept in signature for runner-side compatibility, but v3
        does NOT use γ in r (that was the v1/v2 broken interaction).
      - ablate_value is a no-op here in v3 (value enters via score boost, not r)
        but accepted to keep ablation flag wiring uniform.
    """
    if ablate_retention:
        return np.full_like(v, 1.0 - 1e-6)   # drift to boundary
    A = np.maximum(eps, v)                    # m no longer enters
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
    return r


def hdmm_score_v3(
    passage_ids: List[str],
    q_emb: np.ndarray,                        # (1, d), L2-normalized
    pass_emb: np.ndarray,                     # (n, d), L2-normalized
    m: np.ndarray,                            # (n,), value masses (axiom-aligned)
    v: np.ndarray,                            # (n,), drift velocities
    *,
    ablate_value:     bool = False,
    ablate_retention: bool = False,
    ablate_graph:     bool = False,
    hp: V3Hyperparams = V3Hyperparams(),
) -> List[Tuple[str, float]]:
    """
    v3 scoring on a static memory store (no graph PPR; mirrors verify_musique_sandbox.hdmm_rank
    interface so the ablation runner can pass through to either v1 or v3).

    Returns list of (passage_id, score) sorted by ascending score (smaller is better).
    """
    cos = (q_emb @ pass_emb.T).reshape(-1)            # (n,)

    if ablate_graph:
        # flat retrieval: cosine ranking, with optional value boost
        m_eff = np.zeros_like(m) if ablate_value else m
        # boost term (only positive cos contributes)
        boost = 1.0 + hp.lambda_v3 * m_eff * np.maximum(0.0, cos)
        # smaller -cos*boost → better; use negative score so ascending sort works
        score = -cos * boost
        order = np.argsort(score)
        return [(passage_ids[i], float(score[i])) for i in order]

    # Geometry: Poincaré arccosh, but with v3 retention (r independent of m)
    r = compute_r_v3(m, v, gamma_unused=0.0,
                     delta_tau=hp.delta_tau,
                     ablate_value=ablate_value,
                     ablate_retention=ablate_retention,
                     eps=hp.eps)

    c = min(0.999, max(0.001, float(hp.sq)))
    r_q = 1.0 - c
    sq_arr = r_q * r_q + r * r - 2.0 * r_q * r * cos
    den = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
    z = np.clip(1.0 + 2.0 * c * sq_arr / np.clip(den, 1e-12, None),
                1.0 + 1e-12, None)
    d_geom = np.arccosh(z) / math.sqrt(c + hp.eps_s)

    # Value boost: shrink d_geom when (m_i, cos(q,i)) both positive
    if ablate_value:
        score = d_geom
    else:
        boost_denom = 1.0 + hp.lambda_v3 * m * np.maximum(0.0, cos)
        score = d_geom / boost_denom

    order = np.argsort(score)
    return [(passage_ids[i], float(score[i])) for i in order]


def revision_step_v3(
    top_idx: List[int], v: np.ndarray, pass_emb: np.ndarray,
    tau_conflict: float = 0.50,
    boost: float = 1.5,
) -> np.ndarray:
    """Same as v1 revision step (paper §3.5 hook)."""
    v_rev = v.copy()
    K = len(top_idx)
    if K < 2:
        return v_rev
    sub_emb = pass_emb[top_idx]
    sims = sub_emb @ sub_emb.T
    iu = np.triu_indices(K, k=1)
    pairs = list(zip(iu[0].tolist(), iu[1].tolist(), sims[iu].tolist()))
    for i, j, s in pairs:
        if s > tau_conflict:
            older = min(top_idx[i], top_idx[j])
            v_rev[older] = min(1.0, v_rev[older] * boost)
    return v_rev


def hdmm_rank_v3_with_revision(
    passage_ids: List[str],
    q_emb: np.ndarray,
    pass_emb: np.ndarray,
    m: np.ndarray,
    v: np.ndarray,
    *,
    ablate_value:     bool = False,
    ablate_retention: bool = False,
    ablate_graph:     bool = False,
    ablate_revision:  bool = False,
    hp: V3Hyperparams = V3Hyperparams(),
    revision_topk: int = 8,
) -> List[Tuple[str, float]]:
    """v3 scoring + optional cosine-conflict-triggered v revision step."""
    ranked = hdmm_score_v3(passage_ids, q_emb, pass_emb, m, v,
                           ablate_value=ablate_value,
                           ablate_retention=ablate_retention,
                           ablate_graph=ablate_graph,
                           hp=hp)
    if ablate_revision or ablate_graph:
        # ablate_graph already returns final cosine-based ranking; revision
        # has no graph context to reason about → also skip
        return ranked

    pid_to_idx = {pid: i for i, pid in enumerate(passage_ids)}
    top_idx = [pid_to_idx[pid] for pid, _ in ranked[:revision_topk]]
    v_rev = revision_step_v3(top_idx, v, pass_emb)
    return hdmm_score_v3(passage_ids, q_emb, pass_emb, m, v_rev,
                         ablate_value=ablate_value,
                         ablate_retention=ablate_retention,
                         ablate_graph=ablate_graph,
                         hp=hp)


__all__ = [
    "V3Hyperparams", "DEFAULT_LAMBDA_V3",
    "compute_r_v3", "hdmm_score_v3",
    "revision_step_v3", "hdmm_rank_v3_with_revision",
]

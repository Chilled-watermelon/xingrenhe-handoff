#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Micro-Universe Unified Test Suite
---------------------------------
Merged:
- Task 0
- Task 0.5
- Task 0.8
"""

from __future__ import annotations

import math
import sys
from typing import Dict, Tuple
from pathlib import Path

import torch

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.physics import (
    DEVICE,
    DTYPE,
    EPS_SMOOTH,
    am_gbf_distribution,
    build_sparse_fully_connected_graph,
    compute_physics,
)


def mock_causal_lm_logprob_sum(
    input_token_ids: torch.Tensor,
    target_token_ids: torch.Tensor,
    vocab_size: int = 256,
) -> torch.Tensor:
    """Mock Causal LM scoring API with token-id inputs only."""
    assert input_token_ids.ndim == 1
    assert target_token_ids.ndim == 1
    t = target_token_ids.shape[0]
    assert t <= input_token_ids.shape[0]

    clipped = torch.remainder(input_token_ids[:t], vocab_size).long()
    logits = torch.nn.functional.one_hot(clipped, num_classes=vocab_size).to(torch.float32) * 3.0
    log_probs = torch.log_softmax(logits, dim=-1)
    gather_index = torch.remainder(target_token_ids, vocab_size).long().unsqueeze(-1)
    return torch.gather(log_probs, dim=-1, index=gather_index).squeeze(-1).sum()


def run_task0_checks() -> Dict[str, torch.Tensor]:
    m = torch.tensor([0.01, 0.05, 0.95, 0.02, 0.01], dtype=DTYPE, device=DEVICE)
    v = torch.tensor([0.90, 0.10, 0.05, 0.80, 0.90], dtype=DTYPE, device=DEVICE)
    theta = torch.zeros((5, 5), dtype=DTYPE, device=DEVICE)

    assert m.shape == (5,) and v.shape == (5,) and theta.shape == (5, 5)

    A_sparse = build_sparse_fully_connected_graph(n=5)
    A, r, R = compute_physics(m=m, v=v)

    assert torch.all((r >= 0.0) & (r < 1.0))
    assert r[0] > 0.9
    assert r[2] < 0.1
    assert r[3] > 0.8
    assert R[2] > 10.0 * R[1]

    _, p_calm, T_calm = am_gbf_distribution(R=R, S_Q=0.05, A_sparse=A_sparse)
    _, p_aroused, T_aroused = am_gbf_distribution(R=R, S_Q=0.95, A_sparse=A_sparse)
    assert T_calm.is_sparse and T_aroused.is_sparse
    assert (torch.max(p_calm) - torch.min(p_calm)) < (torch.max(p_aroused) - torch.min(p_aroused))
    assert p_aroused[2] > 0.99

    demo = mock_causal_lm_logprob_sum(
        input_token_ids=torch.tensor([11, 22, 33, 44], dtype=torch.long, device=DEVICE),
        target_token_ids=torch.tensor([22, 33, 44], dtype=torch.long, device=DEVICE),
    )
    assert torch.isfinite(demo)

    return {"m": m, "v": v, "A": A, "r": r, "R": R, "p_calm": p_calm, "p_aroused": p_aroused}


def mock_get_logprobs(text_type: str) -> Dict[str, float]:
    if text_type == "axiom":
        return {"log_P_A": -5.0}
    if text_type == "hay":
        return {"log_P_X": -2.0, "log_P_A_given_X": -4.9}
    if text_type == "trauma":
        return {"log_P_X": -15.0, "log_P_A_given_X": -1.0}
    if text_type == "poison":
        return {"log_P_X": -30.0, "log_P_A_given_X": -4.0}
    raise ValueError(f"Unsupported text_type: {text_type}")


def calculate_physics_params(log_P_A: float, log_P_X: float, log_P_A_given_X: float) -> Tuple[float, float]:
    surprisal = -log_P_X
    v = 1.0 * math.exp(-0.1 * surprisal)
    pmi = log_P_A_given_X - log_P_A
    joint_entropy = -(log_P_A_given_X + log_P_X)
    raw_m = 1.0 if abs(joint_entropy) < 1e-12 else abs(pmi / joint_entropy)
    m = min(1.0, max(0.0, raw_m))
    return m, v


def run_task0_5_checks() -> Dict[str, Tuple[float, float]]:
    log_P_A = mock_get_logprobs("axiom")["log_P_A"]
    results: Dict[str, Tuple[float, float]] = {}
    for t in ("hay", "trauma", "poison"):
        d = mock_get_logprobs(t)
        results[t] = calculate_physics_params(log_P_A, d["log_P_X"], d["log_P_A_given_X"])

    m_hay, v_hay = results["hay"]
    m_trauma, v_trauma = results["trauma"]
    m_poison, _ = results["poison"]
    assert v_hay > 0.8 and m_hay < 0.05
    assert v_trauma < 0.3 and m_trauma > 0.2
    assert m_poison < m_trauma
    return results


def l2_normalize_rows(x: torch.Tensor) -> torch.Tensor:
    assert x.ndim == 2
    return x / torch.linalg.norm(x, dim=1, keepdim=True).clamp_min(1e-12)


def compute_hyperbolic_distance(
    c: torch.Tensor,
    r_Q: torch.Tensor,
    u_Q: torch.Tensor,
    r_i: torch.Tensor,
    u_i: torch.Tensor,
) -> torch.Tensor:
    assert c.ndim == 0 and r_Q.ndim == 0 and u_Q.ndim == 1
    assert r_i.ndim == 1 and u_i.ndim == 2
    assert u_i.shape[0] == r_i.shape[0] and u_i.shape[1] == u_Q.shape[0]

    cos_sim = torch.mv(u_i, u_Q)
    sq_norm = r_Q * r_Q + r_i * r_i - 2.0 * r_Q * r_i * cos_sim
    z = 1.0 + (2.0 * c * sq_norm) / ((1.0 - c * r_Q * r_Q) * (1.0 - c * r_i * r_i))
    z = torch.clamp(z, min=1.0 + 1e-12)
    return torch.arccosh(z) / torch.sqrt(c + EPS_SMOOTH)


def run_task0_8_checks(r: torch.Tensor) -> Dict[str, torch.Tensor]:
    u_raw = torch.tensor(
        [
            [1.0, 0.0, 0.0, 0.0, 0.0],  # E1
            [0.0, 1.0, 0.0, 0.0, 0.0],  # E2
            [0.0, 0.0, 1.0, 0.0, 0.0],  # E3
            [0.0, 0.0, 0.99, 0.14, 0.0],  # E4
            [0.0, 0.0, 0.0, 0.0, 1.0],  # E5
        ],
        dtype=DTYPE,
        device=DEVICE,
    )
    u_nodes = l2_normalize_rows(u_raw)

    # A
    d_A = compute_hyperbolic_distance(
        c=torch.tensor(0.01, dtype=DTYPE, device=DEVICE),
        r_Q=torch.tensor(0.99, dtype=DTYPE, device=DEVICE),
        u_Q=torch.tensor([0.0, 1.0, 0.0, 0.0, 0.0], dtype=DTYPE, device=DEVICE),
        r_i=r,
        u_i=u_nodes,
    )
    assert torch.argsort(d_A)[0].item() == 1

    # B
    u_q_b = torch.tensor([0.0, 0.0, 0.99, 0.14, 0.0], dtype=DTYPE, device=DEVICE)
    u_q_b = u_q_b / torch.linalg.norm(u_q_b)
    d_B = compute_hyperbolic_distance(
        c=torch.tensor(0.99, dtype=DTYPE, device=DEVICE),
        r_Q=torch.tensor(0.01, dtype=DTYPE, device=DEVICE),
        u_Q=u_q_b,
        r_i=r,
        u_i=u_nodes,
    )
    assert d_B[2] < d_B[3]
    assert torch.argsort(d_B)[0].item() == 2

    # C
    d_C = compute_hyperbolic_distance(
        c=torch.tensor(0.05, dtype=DTYPE, device=DEVICE),
        r_Q=torch.tensor(0.95, dtype=DTYPE, device=DEVICE),
        u_Q=torch.tensor([0.0, 0.0, 0.0, 0.0, 1.0], dtype=DTYPE, device=DEVICE),
        r_i=r,
        u_i=u_nodes,
    )
    d_c_min = torch.min(d_C)
    assert torch.argsort(d_C)[0].item() == 4
    assert d_c_min > 0.05

    return {"d_A": d_A, "d_B": d_B, "d_C": d_C, "d_c_min": d_c_min}


def main() -> None:
    t0 = run_task0_checks()
    print("Task 0 checks passed.")
    t05 = run_task0_5_checks()
    print("Task 0.5 checks passed.")
    print({k: {"m": v[0], "v": v[1]} for k, v in t05.items()})
    t08 = run_task0_8_checks(r=t0["r"])
    print("Task 0.8 checks passed.")
    print("Test C min distance =", t08["d_c_min"].item())
    print("All Micro-Universe Tests Passed! The Engine is Ready.")


if __name__ == "__main__":
    main()

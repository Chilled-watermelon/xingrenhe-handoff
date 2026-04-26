#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Core physics primitives for HDMM micro-universe.
"""

from __future__ import annotations

from typing import Tuple

import torch

DTYPE = torch.float64
DEVICE = torch.device("cpu")

GAMMA = 1.0
MU = 1.0
EPS = 1e-4
EPS_SMOOTH = 1e-5
EPS_TEMP = 1e-4
DELTA_TAU = 100.0


def build_sparse_fully_connected_graph(n: int) -> torch.Tensor:
    """Build sparse fully-connected adjacency A_ij=1."""
    row = torch.arange(n, device=DEVICE).repeat_interleave(n)
    col = torch.arange(n, device=DEVICE).repeat(n)
    indices = torch.stack([row, col], dim=0)
    values = torch.ones(n * n, dtype=DTYPE, device=DEVICE)
    return torch.sparse_coo_tensor(indices, values, size=(n, n)).coalesce()


def compute_physics(
    m: torch.Tensor,
    v: torch.Tensor,
    delta_tau: float = DELTA_TAU,
) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """
    Step-1 closed-form dynamics:
      A_i = max(eps, (v_i - gamma*m_i)/mu)
      r_i = sqrt((A_i*Δτ)/(A_i*Δτ + 2))
      R_i = gamma*m_i / (sqrt(A_i^2*Δτ^2 + 2*A_i*Δτ) + eps_smooth)
    """
    assert m.ndim == 1 and v.ndim == 1, "m,v must be 1D tensors"
    assert m.shape == v.shape, "m,v shape mismatch"

    A = torch.maximum(torch.tensor(EPS, dtype=DTYPE, device=DEVICE), (v - GAMMA * m) / MU)
    A_dt = A * delta_tau
    r = torch.sqrt(A_dt / (A_dt + 2.0))
    R = GAMMA * m / (torch.sqrt(A * A * (delta_tau ** 2) + 2.0 * A * delta_tau) + EPS_SMOOTH)

    assert A.shape == m.shape and r.shape == m.shape and R.shape == m.shape
    return A, r, R


def compute_beta(S_Q: float) -> torch.Tensor:
    """beta(S_Q) = S_Q / (1 - S_Q + eps_temp)."""
    s = torch.tensor(S_Q, dtype=DTYPE, device=DEVICE)
    return s / (torch.tensor(1.0, dtype=DTYPE, device=DEVICE) - s + EPS_TEMP)


def am_gbf_distribution(
    R: torch.Tensor,
    S_Q: float,
    A_sparse: torch.Tensor,
) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """
    Step-2 AM-GBF:
      E_j = exp(beta * (R_j - R_max))
      p_j = E_j / sum_k E_k
      T_ij = A_ij * p_j
    """
    assert R.ndim == 1, "R must be 1D tensor"
    beta = compute_beta(S_Q)
    R_max = torch.max(R)
    E = torch.exp(beta * (R - R_max))
    p = E / torch.sum(E)

    idx = A_sparse.indices()
    col = idx[1]
    values = A_sparse.values() * p[col]
    T_sparse = torch.sparse_coo_tensor(idx, values, size=A_sparse.shape).coalesce()

    row_sum = torch.sparse.sum(T_sparse, dim=1).to_dense()
    assert torch.allclose(row_sum, torch.ones_like(row_sum), atol=1e-6), "Row stochastic check failed"
    return beta, p, T_sparse

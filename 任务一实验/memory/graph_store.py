#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Graph storage for HDMM memory graph:
- scipy.sparse adjacency
- torch tensors for physical quantities (m, v, r, R, A)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

import scipy.sparse as sp
import torch


@dataclass
class GraphStore:
    """
    Unified in-memory graph container.
    """

    adjacency: sp.csr_matrix
    node_ids: List[str]
    node_types: List[str]  # "event" or "entity"
    event_texts: Dict[str, str]
    entity_names: Dict[str, str]
    relations: List[dict] = field(default_factory=list)

    # Physical tensors (all shape = (N,))
    m: torch.Tensor | None = None
    v: torch.Tensor | None = None
    A: torch.Tensor | None = None
    r: torch.Tensor | None = None
    R: torch.Tensor | None = None

    def attach_physics(
        self,
        m: torch.Tensor,
        v: torch.Tensor,
        A: torch.Tensor,
        r: torch.Tensor,
        R: torch.Tensor,
    ) -> None:
        n = len(self.node_ids)
        assert m.shape == (n,) and v.shape == (n,), "m/v must be 1D (N,)"
        assert A.shape == (n,) and r.shape == (n,) and R.shape == (n,), "A/r/R must be 1D (N,)"
        self.m = m
        self.v = v
        self.A = A
        self.r = r
        self.R = R


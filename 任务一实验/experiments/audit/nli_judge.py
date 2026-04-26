#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nli_judge.py
─────────────
Local NLI cross-encoder wrapper for HDMM revision step (paper §3.5).

Replaces the cosine-conflict trigger in `revision_step()` with a
principled NLI judge using a pre-trained cross-encoder. Cache-first:
all (pid_a, pid_b) -> contradiction probability lookups are persisted
to JSONL so reruns/sweeps are O(1).

OKR-2.5 (Phase 2.0, #3-EA): closes K12 + W4 by replacing the noisy
cosine-conflict surrogate with semantic NLI; enables the 4-keyword
mechanism claim under paired-bootstrap p<0.05 if the local NLI judge
fires often enough on episodic memory contradictions.

Usage
─────
  from experiments.audit.nli_judge import NLIJudge
  judge = NLIJudge(model_name="cross-encoder/nli-deberta-v3-base",
                   device="mps", cache_path="data/llm_cache_v3/nli_revision_v2_deberta_base.jsonl",
                   contradict_tau=0.5)
  is_contr, p_contr = judge.is_contradiction("evt_0001", text_a, "evt_0042", text_b)
  judge.flush()  # persist cache before exit
"""
from __future__ import annotations

import json
import os
import threading
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np


def _canonical_key(pid_a: str, pid_b: str) -> Tuple[str, str]:
    """Sort by particle id so cache key is order-independent."""
    return (pid_a, pid_b) if pid_a <= pid_b else (pid_b, pid_a)


class NLIJudge:
    """Pre-trained NLI cross-encoder judge with persistent cache.

    Threading-safe; lazy-loads the model on first call.

    Attributes:
        model_name: HF model id (e.g. cross-encoder/nli-deberta-v3-base).
        device: torch device str (e.g. "mps", "cuda", "cpu").
        cache_path: JSONL file holding (pid_a, pid_b, contradict_prob).
        contradict_tau: probability threshold above which we call
            two snippets contradictory (default 0.5).
        max_chars: snippet truncation per side (mirrors LLM-judge build).
        batch_size: model.predict batch size for cold pairs.
    """

    def __init__(
        self,
        *,
        model_name: str = "cross-encoder/nli-deberta-v3-base",
        device: str = "mps",
        cache_path: str = "data/llm_cache_v3/nli_revision_v2_deberta_base.jsonl",
        contradict_tau: float = 0.5,
        max_chars: int = 600,
        batch_size: int = 32,
    ) -> None:
        self.model_name = model_name
        self.device = device
        self.cache_path = Path(cache_path)
        self.contradict_tau = float(contradict_tau)
        self.max_chars = int(max_chars)
        self.batch_size = int(batch_size)

        self._model = None
        self._id2label: Dict[int, str] = {0: "contradiction", 1: "entailment", 2: "neutral"}
        self._contradiction_idx = 0  # canonical for nli-deberta-v3-*

        self._cache: Dict[Tuple[str, str], float] = {}
        self._dirty: List[Tuple[str, str, float]] = []
        self._lock = threading.Lock()
        self._n_hits = 0
        self._n_miss = 0
        self._n_calls_total = 0

        self._load_cache()

    # ── Cache I/O ───────────────────────────────────────────────────────
    def _load_cache(self) -> None:
        if not self.cache_path.exists():
            return
        with self.cache_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    o = json.loads(line)
                except json.JSONDecodeError:
                    continue
                key = (str(o["pid_a"]), str(o["pid_b"]))
                self._cache[key] = float(o["contradict_prob"])
        print(f"[nli_judge] loaded cache: {len(self._cache)} pairs from {self.cache_path}")

    def flush(self) -> None:
        """Append any new cache entries to disk (idempotent)."""
        if not self._dirty:
            return
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        with self.cache_path.open("a", encoding="utf-8") as f:
            for pid_a, pid_b, p in self._dirty:
                f.write(json.dumps({"pid_a": pid_a, "pid_b": pid_b,
                                    "contradict_prob": float(p)},
                                   ensure_ascii=False) + "\n")
        print(f"[nli_judge] appended {len(self._dirty)} new pairs to {self.cache_path}")
        self._dirty.clear()

    # ── Model lazy-load ─────────────────────────────────────────────────
    def _ensure_model(self) -> None:
        if self._model is not None:
            return
        from sentence_transformers import CrossEncoder  # local import

        t0 = time.time()
        self._model = CrossEncoder(self.model_name, device=self.device)
        cfg = getattr(self._model, "config", None) or self._model.model.config
        id2label = getattr(cfg, "id2label", None) or self._id2label
        if isinstance(id2label, dict):
            self._id2label = {int(k): str(v) for k, v in id2label.items()}
        for idx, lbl in self._id2label.items():
            if str(lbl).lower().startswith("contradict"):
                self._contradiction_idx = int(idx)
                break
        print(f"[nli_judge] loaded {self.model_name} on {self.device} "
              f"(load={time.time()-t0:.1f}s)  contradiction_idx={self._contradiction_idx}")

    # ── Single + batch predict ──────────────────────────────────────────
    def is_contradiction(
        self, pid_a: str, text_a: str, pid_b: str, text_b: str,
    ) -> Tuple[bool, float]:
        """Returns (is_contradiction, contradict_prob)."""
        if pid_a == pid_b:
            return (False, 0.0)
        key = _canonical_key(pid_a, pid_b)
        with self._lock:
            cached = self._cache.get(key)
        if cached is not None:
            self._n_hits += 1
            return (cached >= self.contradict_tau, cached)
        # Cold path
        self._ensure_model()
        ta = (text_a or "")[: self.max_chars]
        tb = (text_b or "")[: self.max_chars]
        # Order matches canonical key for cache stability
        if pid_a <= pid_b:
            pair = (ta, tb)
        else:
            pair = (tb, ta)
        scores = self._model.predict([pair], show_progress_bar=False,
                                     apply_softmax=True, batch_size=1)
        p_contr = float(scores[0][self._contradiction_idx])
        with self._lock:
            self._cache[key] = p_contr
            self._dirty.append((key[0], key[1], p_contr))
            self._n_miss += 1
            self._n_calls_total += 1
        return (p_contr >= self.contradict_tau, p_contr)

    def batch_is_contradiction(
        self,
        pairs: List[Tuple[str, str, str, str]],  # (pid_a, text_a, pid_b, text_b)
    ) -> List[Tuple[bool, float]]:
        """Same as is_contradiction but batched for the cold sub-list.

        Cached pairs are returned without model invocation.
        """
        results: List[Optional[Tuple[bool, float]]] = [None] * len(pairs)
        cold_idx: List[int] = []
        cold_payload: List[Tuple[str, str]] = []
        cold_keys: List[Tuple[str, str]] = []

        with self._lock:
            for i, (pa, ta, pb, tb) in enumerate(pairs):
                if pa == pb:
                    results[i] = (False, 0.0)
                    continue
                key = _canonical_key(pa, pb)
                cached = self._cache.get(key)
                if cached is not None:
                    self._n_hits += 1
                    results[i] = (cached >= self.contradict_tau, cached)
                else:
                    cold_idx.append(i)
                    cold_keys.append(key)
                    if pa <= pb:
                        cold_payload.append(((ta or "")[: self.max_chars],
                                              (tb or "")[: self.max_chars]))
                    else:
                        cold_payload.append(((tb or "")[: self.max_chars],
                                              (ta or "")[: self.max_chars]))
                    self._n_miss += 1

        if cold_payload:
            self._ensure_model()
            scores = self._model.predict(
                cold_payload, show_progress_bar=False,
                apply_softmax=True, batch_size=self.batch_size,
            )
            with self._lock:
                self._n_calls_total += len(cold_payload)
                for slot, key, sc in zip(cold_idx, cold_keys, scores):
                    p = float(sc[self._contradiction_idx])
                    self._cache[key] = p
                    self._dirty.append((key[0], key[1], p))
                    results[slot] = (p >= self.contradict_tau, p)

        return [r for r in results if r is not None]  # type: ignore

    # ── Stats ───────────────────────────────────────────────────────────
    def stats(self) -> Dict[str, float]:
        total = self._n_hits + self._n_miss
        return {
            "model": self.model_name,
            "device": self.device,
            "contradict_tau": self.contradict_tau,
            "cache_path": str(self.cache_path),
            "cache_size": float(len(self._cache)),
            "n_hits": float(self._n_hits),
            "n_miss": float(self._n_miss),
            "n_calls_total": float(self._n_calls_total),
            "hit_rate": float(self._n_hits) / max(1, total),
        }


__all__ = ["NLIJudge"]

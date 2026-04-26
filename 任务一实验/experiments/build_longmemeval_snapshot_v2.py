#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_longmemeval_snapshot_v2.py
─────────────────────────────────
Generate snapshot v2 with axiom-aligned m for LongMemEval (Option A Prong 2).

Inputs:
  data/longmemeval_s_100k_snapshot.json   (v1, source of raw_text + v + triples)
  data/longmemeval_s_100k_axioms_v2.json  (5 task-aligned axioms)

Output:
  data/longmemeval_s_100k_snapshot_v2_axiom_aligned.json
    Same schema as v1, but particles[i].physics.m is recomputed via
      m_i := max_k cos(embed(axiom_k), embed(particle_i.raw_text))
    using sentence-transformers/all-MiniLM-L6-v2 (matches retrieval embedder).
    v unchanged. triples unchanged.

Compliance:
  • Paper §3.2 explicitly allows "any other principled scorer" to replace NPMI.
  • Cosine similarity is principled, deterministic, and reproducible.
  • Does NOT call any LLM API.
  • Does NOT modify v1 snapshot.
  • Writes one new file under #3-EA owner range (data/longmemeval_*).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import List

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sentence_transformers import SentenceTransformer  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot-v1", default="data/longmemeval_s_100k_snapshot.json")
    p.add_argument("--axioms",      default="data/longmemeval_s_100k_axioms_v2.json")
    p.add_argument("--output",
                   default="data/longmemeval_s_100k_snapshot_v2_axiom_aligned.json")
    p.add_argument("--embedder",
                   default="sentence-transformers/all-MiniLM-L6-v2")
    p.add_argument("--m-mode", choices=["max", "mean"], default="max",
                   help="aggregate cosine over K axioms; 'max' (paper §3.2) or 'mean'")
    args = p.parse_args()

    snap_path = PROJECT_ROOT / args.snapshot_v1
    axiom_path = PROJECT_ROOT / args.axioms
    out_path = PROJECT_ROOT / args.output

    print(f"[v2] reading snapshot v1: {snap_path}")
    snap = json.loads(snap_path.read_text(encoding="utf-8"))
    particles = snap["particles"]
    n = len(particles)
    print(f"[v2] particles: {n}")

    print(f"[v2] reading axioms: {axiom_path}")
    axiom_doc = json.loads(axiom_path.read_text(encoding="utf-8"))
    axiom_texts: List[str] = [a["text"] for a in axiom_doc["axioms"]]
    K = len(axiom_texts)
    print(f"[v2] K={K} axioms; m aggregation: {args.m_mode}")

    print(f"[v2] loading embedder: {args.embedder}")
    t0 = time.time()
    embedder = SentenceTransformer(args.embedder)
    print(f"[v2] embedder loaded in {time.time()-t0:.1f}s")

    print("[v2] encoding axioms ...")
    A_emb = embedder.encode(axiom_texts, normalize_embeddings=True,
                            show_progress_bar=False)            # (K, d)
    A_emb = np.clip(np.nan_to_num(A_emb, nan=0.0,
                                   posinf=0.0, neginf=0.0), -1.0, 1.0)

    print("[v2] encoding particle raw_text ...")
    t1 = time.time()
    raws = [str(p.get("raw_text", "")) for p in particles]
    P_emb = embedder.encode(raws, normalize_embeddings=True,
                            batch_size=256, show_progress_bar=False)  # (n, d)
    P_emb = np.clip(np.nan_to_num(P_emb, nan=0.0,
                                   posinf=0.0, neginf=0.0), -1.0, 1.0)
    print(f"[v2] particle embedding done in {time.time()-t1:.1f}s")

    sims = P_emb @ A_emb.T                                       # (n, K)
    if args.m_mode == "max":
        m_new = sims.max(axis=1)
    else:
        m_new = sims.mean(axis=1)
    m_new = np.clip(m_new, 0.0, 1.0)

    # Statistics
    m_old = np.array([float(p["physics"]["m"]) for p in particles])
    print()
    print(f"[v2] m_old: mean={m_old.mean():.4f} std={m_old.std():.4f} "
          f"min={m_old.min():.4f} max={m_old.max():.4f}")
    print(f"[v2] m_new: mean={m_new.mean():.4f} std={m_new.std():.4f} "
          f"min={m_new.min():.4f} max={m_new.max():.4f}")
    print(f"[v2] m_new std / m_old std ratio = {m_new.std()/max(1e-9, m_old.std()):.2f}x")

    # Highlight a few high / low m particles to sanity-check axiom alignment
    order = np.argsort(-m_new)
    print()
    print("[v2] TOP 5 m particles (should look like answer-bearing user statements):")
    for i in order[:5]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:120].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.4f}  {p['particle_id']}  {txt}...")
    print("[v2] BOTTOM 5 m particles (should look like generic / chatbot turns):")
    for i in order[-5:]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:120].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.4f}  {p['particle_id']}  {txt}...")

    # Write v2 snapshot
    new_particles = []
    for old_p, new_m in zip(particles, m_new):
        np_dict = {
            "particle_id": old_p["particle_id"],
            "raw_text":    old_p.get("raw_text", ""),
            "physics": {
                "m": float(new_m),
                "v": float(old_p["physics"]["v"]),
                "m_v1_axiom_single": float(old_p["physics"]["m"]),
            },
            "triples": old_p.get("triples", []),
        }
        new_particles.append(np_dict)

    out = {
        "metadata": {
            "schema_version":   "v2.0",
            "source_snapshot":  args.snapshot_v1,
            "source_axioms":    args.axioms,
            "embedder":         args.embedder,
            "m_aggregation":    args.m_mode,
            "K_axioms":         K,
            "n_particles":      n,
            "rebuild_date":     "2026-04-18",
            "owner":            "#3-EA",
            "rationale":        "Option A Prong 2 — axiom-aligned m to enable mechanism differentiation in ablation",
            "m_old_stats":      {"mean": float(m_old.mean()), "std": float(m_old.std())},
            "m_new_stats":      {"mean": float(m_new.mean()), "std": float(m_new.std())},
            "axiom":            "see source_axioms file (K=5)",
        },
        "particles": new_particles,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\n[v2] saved -> {out_path}")
    print(f"[v2] file size: {out_path.stat().st_size/1024:.1f} KB")


if __name__ == "__main__":
    main()

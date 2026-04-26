#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_anti_axiom_snapshot.py
─────────────────────────────
Generate snapshot with anti-axiom-differential m for OKR-2.7 思路 A.

For each particle:
    m_pos[i] = max_a cos(embed(axiom_a),      embed(particle_i.raw_text))
    m_neg[i] = max_a cos(embed(anti_axiom_a), embed(particle_i.raw_text))
    m_i      = clip(m_pos[i] - m_neg[i], 0.0, 1.0)

Generic across LoCoMo / LongMemEval / LaMP-QA — works for any
(snapshot v1, axioms_v2, anti_axioms_v2) triple under the standard
schema (axioms key 'axioms', anti-axioms key 'anti_axioms').

Compliance:
  • Paper §3.2 explicitly allows "any other principled scorer" to replace NPMI.
  • Cosine similarity is principled, deterministic, and reproducible.
  • No LLM API calls; no leakage from test-set vocab (axioms + anti-axioms are L2/L3 abstractions).
  • Does NOT modify v1 snapshot.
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
    p.add_argument("--snapshot-v1", required=True)
    p.add_argument("--axioms",      required=True,
                   help="JSON with key 'axioms' (list of {id,text,...}).")
    p.add_argument("--anti-axioms", required=True,
                   help="JSON with key 'anti_axioms' (list of {id,text,...}).")
    p.add_argument("--output",      required=True)
    p.add_argument("--embedder",
                   default="sentence-transformers/all-MiniLM-L6-v2")
    args = p.parse_args()

    snap_path  = PROJECT_ROOT / args.snapshot_v1
    axiom_path = PROJECT_ROOT / args.axioms
    anti_path  = PROJECT_ROOT / args.anti_axioms
    out_path   = PROJECT_ROOT / args.output

    print(f"[anti-axiom] reading snapshot v1: {snap_path.name}")
    snap = json.loads(snap_path.read_text(encoding="utf-8"))
    particles = snap["particles"]
    n = len(particles)
    print(f"[anti-axiom] particles: {n}")

    axiom_doc = json.loads(axiom_path.read_text(encoding="utf-8"))
    anti_doc  = json.loads(anti_path.read_text(encoding="utf-8"))
    axiom_texts: List[str] = [a["text"] for a in axiom_doc["axioms"]]
    anti_texts:  List[str] = [a["text"] for a in anti_doc["anti_axioms"]]
    Kp = len(axiom_texts)
    Kn = len(anti_texts)
    print(f"[anti-axiom] K+={Kp} positive axioms; K-={Kn} anti-axioms")

    print(f"[anti-axiom] loading embedder: {args.embedder}")
    t0 = time.time()
    embedder = SentenceTransformer(args.embedder)
    print(f"[anti-axiom] embedder loaded in {time.time()-t0:.1f}s")

    A_emb  = embedder.encode(axiom_texts, normalize_embeddings=True,
                             show_progress_bar=False)
    AN_emb = embedder.encode(anti_texts,  normalize_embeddings=True,
                             show_progress_bar=False)
    A_emb  = np.clip(np.nan_to_num(A_emb,  nan=0.0, posinf=0.0, neginf=0.0), -1.0, 1.0)
    AN_emb = np.clip(np.nan_to_num(AN_emb, nan=0.0, posinf=0.0, neginf=0.0), -1.0, 1.0)

    print("[anti-axiom] encoding particle raw_text ...")
    t1 = time.time()
    raws = [str(p.get("raw_text", "")) for p in particles]
    P_emb = embedder.encode(raws, normalize_embeddings=True,
                             batch_size=256, show_progress_bar=False)
    P_emb = np.clip(np.nan_to_num(P_emb, nan=0.0, posinf=0.0, neginf=0.0), -1.0, 1.0)
    print(f"[anti-axiom] particle embedding done in {time.time()-t1:.1f}s")

    sims_pos = P_emb @ A_emb.T   # (n, Kp)
    sims_neg = P_emb @ AN_emb.T  # (n, Kn)
    m_pos = sims_pos.max(axis=1)
    m_neg = sims_neg.max(axis=1)
    m_diff = m_pos - m_neg
    m_new = np.clip(m_diff, 0.0, 1.0)

    m_old = np.array([float(p["physics"]["m"]) for p in particles])
    print()
    print(f"[anti-axiom] m_old:  mean={m_old.mean():.4f} std={m_old.std():.4f}")
    print(f"[anti-axiom] m_pos:  mean={m_pos.mean():.4f} std={m_pos.std():.4f}")
    print(f"[anti-axiom] m_neg:  mean={m_neg.mean():.4f} std={m_neg.std():.4f}")
    print(f"[anti-axiom] m_diff (pre-clip): mean={m_diff.mean():.4f} std={m_diff.std():.4f}  "
          f"<0_count={(m_diff < 0).sum()}/{n}")
    print(f"[anti-axiom] m_new (post-clip [0,1]): mean={m_new.mean():.4f} std={m_new.std():.4f} "
          f"min={m_new.min():.4f} max={m_new.max():.4f}")
    print(f"[anti-axiom] m_new std / m_old std = {m_new.std()/max(1e-9, m_old.std()):.2f}x")

    order = np.argsort(-m_new)
    print()
    print("[anti-axiom] TOP 5 m particles:")
    for i in order[:5]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:120].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.4f} (m+={m_pos[int(i)]:.3f} m-={m_neg[int(i)]:.3f})  "
              f"{p['particle_id']}  {txt}...")
    print("[anti-axiom] BOTTOM 5 m particles:")
    for i in order[-5:]:
        p = particles[int(i)]
        txt = str(p["raw_text"])[:120].replace("\n", " ")
        print(f"  m={m_new[int(i)]:.4f} (m+={m_pos[int(i)]:.3f} m-={m_neg[int(i)]:.3f})  "
              f"{p['particle_id']}  {txt}...")

    new_particles = []
    for old_p, new_m, mp, mn in zip(particles, m_new, m_pos, m_neg):
        new_particles.append({
            "particle_id": old_p["particle_id"],
            "raw_text":    old_p.get("raw_text", ""),
            "physics": {
                "m": float(new_m),
                "v": float(old_p["physics"]["v"]),
                "m_v1_axiom_single":     float(old_p["physics"]["m"]),
                "m_pos_max_axiom":       float(mp),
                "m_neg_max_anti_axiom":  float(mn),
            },
            "triples": old_p.get("triples", []),
        })

    out = {
        "metadata": {
            "schema_version":   "v2.0-anti-axiom",
            "source_snapshot":  args.snapshot_v1,
            "source_axioms":    args.axioms,
            "source_anti_axioms": args.anti_axioms,
            "embedder":         args.embedder,
            "m_aggregation":    "max(positive) - max(anti) clipped to [0,1]",
            "K_positive_axioms": Kp,
            "K_anti_axioms":     Kn,
            "n_particles":      n,
            "rebuild_date":     "2026-04-22",
            "owner":            "#3-EA",
            "rationale":        "OKR-2.7 思路 A — anti-axiom differential m for cross-bench breakthrough on LoCoMo / LaMP-QA",
            "m_old_stats":      {"mean": float(m_old.mean()), "std": float(m_old.std())},
            "m_pos_stats":      {"mean": float(m_pos.mean()), "std": float(m_pos.std())},
            "m_neg_stats":      {"mean": float(m_neg.mean()), "std": float(m_neg.std())},
            "m_new_stats":      {"mean": float(m_new.mean()), "std": float(m_new.std()),
                                  "min": float(m_new.min()), "max": float(m_new.max())},
        },
        "particles": new_particles,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"\n[anti-axiom] saved -> {out_path}")
    print(f"[anti-axiom] file size: {out_path.stat().st_size/1024:.1f} KB")


if __name__ == "__main__":
    main()

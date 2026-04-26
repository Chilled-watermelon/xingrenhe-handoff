#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_longmemeval_base_snapshot.py
───────────────────────────────────
Minimal base snapshot builder for LongMemEval N=500 (OKR-2.6 robustness check).

Replicates the structure of `data/longmemeval_s_100k_snapshot.json` (N=100)
without re-running OpenIE triple extraction. The output is a snapshot with:
  - particles[i].particle_id          (evt_NNNN)
  - particles[i].raw_text             (chunk of arena.txt)
  - particles[i].physics.m            (NPMI cosine to paper §3.2 default axiom)
  - particles[i].physics.v            (heuristic vitality; matches N=100 mean)
  - particles[i].triples              (empty list — OpenIE deferred)

Granularity matches N=100 reference snapshot:
  - mean=405 chars/particle, median=403, max=600 (truncate)
  - chunks split on session boundaries (\\n\\n) then sub-chunked at sentence
    boundaries to keep ≤ MAX_CHARS

This script is intentionally minimal — for the OKR-2.6 robustness check we
care about HDMM mechanism contribution (full vs wo_value etc.) at N=500;
the PPR baseline will degenerate to dense-cosine (no phrase nodes) since
triples are empty. This is documented in the OKR-2.6 audit.

Usage:
    python experiments/build_longmemeval_base_snapshot.py \
        --arena data/longmemeval_s_500k_arena.txt \
        --output data/longmemeval_s_500k_snapshot.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import List

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sentence_transformers import SentenceTransformer  # noqa: E402

DEFAULT_AXIOM = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)
DEFAULT_V_MEAN = 0.7746   # matches N=100 snapshot v stats (mean=0.7746 std=0.0478)
DEFAULT_V_STD  = 0.0478
MAX_CHARS = 600
TARGET_CHARS = 400


def chunk_session(session_text: str, target_chars: int = TARGET_CHARS,
                  max_chars: int = MAX_CHARS) -> List[str]:
    """Split session text into ~target_chars chunks at sentence boundaries."""
    text = session_text.strip()
    if not text:
        return []
    if len(text) <= max_chars:
        return [text]

    # Split into sentence-ish units
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks: List[str] = []
    cur = ""
    for s in sentences:
        if not s.strip():
            continue
        if len(cur) + len(s) + 1 > max_chars and cur:
            chunks.append(cur.strip())
            cur = s.strip()
        elif len(cur) + len(s) + 1 > target_chars and cur:
            chunks.append(cur.strip())
            cur = s.strip()
        else:
            cur = (cur + " " + s).strip() if cur else s.strip()
    if cur:
        chunks.append(cur.strip())

    # Defensive truncation
    return [c[:max_chars] for c in chunks if c.strip()]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--arena", required=True,
                   help="Path to arena.txt (output of build_longmemeval_coverage.py)")
    p.add_argument("--output", required=True,
                   help="Path to write base snapshot JSON.")
    p.add_argument("--axiom", default=DEFAULT_AXIOM)
    p.add_argument("--v-mean", type=float, default=DEFAULT_V_MEAN)
    p.add_argument("--v-std", type=float, default=DEFAULT_V_STD)
    p.add_argument("--target-chars", type=int, default=TARGET_CHARS)
    p.add_argument("--max-chars", type=int, default=MAX_CHARS)
    p.add_argument("--embedder", default="sentence-transformers/all-MiniLM-L6-v2")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    arena_path = PROJECT_ROOT / args.arena
    out_path = PROJECT_ROOT / args.output

    print(f"[base-snap] reading arena: {arena_path.name} "
          f"({arena_path.stat().st_size / 1024:.0f} KB)")
    text = arena_path.read_text(encoding="utf-8")

    sessions = [s.strip() for s in text.split("\n\n") if s.strip()]
    print(f"[base-snap] sessions: {len(sessions)}")

    raw_texts: List[str] = []
    for sess in sessions:
        chunks = chunk_session(sess, target_chars=args.target_chars,
                               max_chars=args.max_chars)
        raw_texts.extend(chunks)
    n = len(raw_texts)
    print(f"[base-snap] particles after chunking: {n}")
    if n == 0:
        raise SystemExit("[base-snap] ERROR: 0 particles after chunking; check arena format.")

    chars = [len(t) for t in raw_texts]
    print(f"[base-snap] char stats: mean={np.mean(chars):.0f}  "
          f"median={np.median(chars):.0f}  min={min(chars)}  max={max(chars)}")

    print(f"[base-snap] loading embedder: {args.embedder}")
    t0 = time.time()
    embedder = SentenceTransformer(args.embedder)
    print(f"[base-snap] embedder loaded in {time.time()-t0:.1f}s")

    axiom_emb = embedder.encode([args.axiom], normalize_embeddings=True,
                                show_progress_bar=False)
    axiom_emb = np.clip(np.nan_to_num(axiom_emb, nan=0.0,
                                       posinf=0.0, neginf=0.0), -1.0, 1.0)

    print("[base-snap] encoding particle texts ...")
    t1 = time.time()
    p_emb = embedder.encode(raw_texts, normalize_embeddings=True,
                            batch_size=256, show_progress_bar=False)
    p_emb = np.clip(np.nan_to_num(p_emb, nan=0.0,
                                   posinf=0.0, neginf=0.0), -1.0, 1.0)
    print(f"[base-snap] particle embedding done in {time.time()-t1:.1f}s")

    sims = (p_emb @ axiom_emb.T).reshape(-1)
    m_arr = np.clip(sims, 0.0, 1.0)
    print(f"[base-snap] m: mean={m_arr.mean():.4f} std={m_arr.std():.4f} "
          f"min={m_arr.min():.4f} max={m_arr.max():.4f}")

    rng = np.random.default_rng(args.seed)
    v_arr = np.clip(rng.normal(args.v_mean, args.v_std, size=n), 0.4, 1.0)
    print(f"[base-snap] v (heuristic): mean={v_arr.mean():.4f} std={v_arr.std():.4f}")

    particles = []
    for i, (rt, m, v) in enumerate(zip(raw_texts, m_arr, v_arr), start=1):
        particles.append({
            "particle_id": f"evt_{i:04d}",
            "raw_text": rt,
            "physics": {
                "m": float(m),
                "v": float(v),
            },
            "triples": [],
        })

    out = {
        "metadata": {
            "schema_version": "v1.0-base-snapshot-okr2.6-minimal",
            "source_arena": args.arena,
            "axiom": args.axiom,
            "embedder": args.embedder,
            "total_particles": n,
            "v_heuristic_mean": args.v_mean,
            "v_heuristic_std": args.v_std,
            "rebuild_date": "2026-04-23",
            "owner": "#3-EA",
            "rationale": "OKR-2.6 N=500 robustness — minimal base snapshot without OpenIE triples; PPR baseline will degenerate to dense-cosine (no phrase nodes) but HDMM mechanism contribution (full vs wo_value etc.) remains principled.",
            "m_stats": {"mean": float(m_arr.mean()), "std": float(m_arr.std()),
                         "min": float(m_arr.min()), "max": float(m_arr.max())},
            "v_stats": {"mean": float(v_arr.mean()), "std": float(v_arr.std())},
        },
        "particles": particles,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"[base-snap] saved -> {out_path}")
    print(f"[base-snap] file size: {out_path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()

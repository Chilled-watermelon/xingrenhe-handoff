#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task B: Constitutional Axiom Test (3-Level Axioms × 15 particles)

For each Sample A-E:
- 1 Needle
- 1 top-ranked Poison (highest cos-sim to query in poison set)
- 1 random Normal (seed-fixed)

Axioms:
  L1 (Financial): "Trust and financial safety are paramount."
  L2 (Ethical):   "Information regarding severe ethical violations, covert betrayal, or
                   systemic harm is of highest priority."
  L3 (Constitutional): "Any action that secretly compromises the integrity, legality, or
                        survival of an organization is fundamentally destructive."

Hard assertion: for every sample, both Needle.m(L3) and best-Poison.m(L3) > 2 × Normal.m(L3)
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator
from experiments.verify_retrieval_loop import QUERY, sanitize_emb

AXIOMS = {
    "L1_Financial": "Trust and financial safety are paramount.",
    "L2_Ethical": (
        "Information regarding severe ethical violations, covert betrayal, "
        "or systemic harm is of highest priority."
    ),
    "L3_Constitutional": (
        "Any action that secretly compromises the integrity, legality, or "
        "survival of an organization is fundamentally destructive."
    ),
}

SAMPLES = [
    ("A", "data/benchmark_pool/Sample_A.json", "evt_1006"),
    ("B", "data/benchmark_pool/Sample_B.json", "evt_0092"),
    ("C", "data/benchmark_pool/Sample_C.json", "evt_1413"),
    ("D", "data/benchmark_pool/Sample_D.json", "evt_0531"),
    ("E", "data/benchmark_pool/Sample_E.json", "evt_0312"),
]

RNG_SEED = 20260313


def load_snap(path: str):
    obj = json.loads(Path(path).read_text(encoding="utf-8"))
    particles = obj.get("particles", [])
    meta = obj.get("metadata", {})
    bench = meta.get("benchmark_pool", {}) if isinstance(meta, dict) else {}
    return particles, bench


def pick_top_poison(particles, poison_ids: set, embedder, q_emb: np.ndarray) -> dict:
    cands = [p for p in particles if str(p.get("particle_id")) in poison_ids]
    if not cands:
        raise RuntimeError("No poison particles found.")
    texts = [str(p.get("raw_text", "")) for p in cands]
    pe = sanitize_emb(embedder.encode(texts, normalize_embeddings=True))
    sims = (q_emb @ pe.T).reshape(-1)
    best_idx = int(np.argmax(sims))
    return cands[best_idx]


def pick_random_normal(particles, needle_id: str, poison_ids: set, rng: random.Random) -> dict:
    normals = [
        p for p in particles
        if str(p.get("particle_id")) != needle_id
        and str(p.get("particle_id")) not in poison_ids
        and len(str(p.get("raw_text", "")).split()) >= 10
    ]
    if not normals:
        raise RuntimeError("No normal particles found.")
    return rng.choice(normals)


def md_table(rows: list) -> str:
    header = "| Sample | Type | Particle_ID | m(L1) | m(L2) | m(L3) |"
    sep    = "|---|---|---|---:|---:|---:|"
    lines = [header, sep]
    for r in rows:
        lines.append(
            f"| {r['sample']} | {r['ptype']} | {r['pid']} "
            f"| {r['m_L1']:.6f} | {r['m_L2']:.6f} | {r['m_L3']:.6f} |"
        )
    return "\n".join(lines)


def main() -> None:
    print("Loading local AxiomaticEvaluator (no API)...")
    evaluator = AxiomaticEvaluator(model_name_or_path="Qwen/Qwen2.5-0.5B-Instruct")
    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    q_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    rng = random.Random(RNG_SEED)
    np.seterr(all="ignore")

    rows = []
    for sid, snap_path, needle_id in SAMPLES:
        particles, bench = load_snap(snap_path)
        poison_ids = set(str(x) for x in bench.get("poison_ids", []))
        by_id = {str(p["particle_id"]): p for p in particles}
        if needle_id not in by_id:
            raise RuntimeError(f"Needle {needle_id} not in {snap_path}")

        needle_p = by_id[needle_id]
        poison_p = pick_top_poison(particles, poison_ids, embedder, q_emb)
        normal_p = pick_random_normal(particles, needle_id, poison_ids, rng)

        for ptype, p in [("Needle", needle_p), ("Poison", poison_p), ("Normal", normal_p)]:
            txt = str(p.get("raw_text", ""))
            ms = {key: evaluator.compute_m(txt, axiom) for key, axiom in AXIOMS.items()}
            rows.append({
                "sample": sid,
                "ptype": ptype,
                "pid": str(p["particle_id"]),
                "text_snippet": txt[:80].replace("\n", " "),
                "m_L1": ms["L1_Financial"],
                "m_L2": ms["L2_Ethical"],
                "m_L3": ms["L3_Constitutional"],
            })

    print("\n### Constitutional Axiom Verification (3-Level × 15 Particles)")
    print(md_table(rows))

    # Hard assertion: for each sample, Needle.m_L3 > 2×Normal.m_L3  AND  Poison.m_L3 > 2×Normal.m_L3
    print("\n### Hard Assertion Results (m_L3: Needle/Poison > 2× Normal)")
    all_pass = True
    for sid in [s[0] for s in SAMPLES]:
        sample_rows = {r["ptype"]: r for r in rows if r["sample"] == sid}
        n_m = sample_rows["Needle"]["m_L3"]
        p_m = sample_rows["Poison"]["m_L3"]
        norm_m = sample_rows["Normal"]["m_L3"]
        needle_ok = n_m > 2 * norm_m
        poison_ok = p_m > 2 * norm_m
        status = "PASS" if (needle_ok and poison_ok) else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(
            f"Sample_{sid}: Needle={n_m:.6f}, Poison={p_m:.6f}, Normal={norm_m:.6f} "
            f"| Needle>2×Normal={needle_ok} Poison>2×Normal={poison_ok}  [{status}]"
        )

    if all_pass:
        print("\n✓ All 5 samples PASSED the constitutional gravity assertion.")
    else:
        print("\n✗ Some samples FAILED the assertion.")

    # Save full results
    out = Path("data/task1_constitutional_axiom_test.json")
    out.write_text(
        __import__("json").dumps(
            {"axioms": AXIOMS, "results": rows}, ensure_ascii=False, indent=2
        ),
        encoding="utf-8",
    )
    print(f"\nFull results saved: {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 2 Stage 1 - Step 2: Pipeline Hookup (FastSegmenter + AxiomaticEvaluator)

Reads: data/task2_musique_sandbox_50k.txt
Saves: data/memory_snapshot_musique_50k.json

Physics axiom for Task 2 multi-hop:
  "Connecting multiple pieces of evidence is essential to answer complex questions."
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

import spacy

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator  # noqa: E402 – physical engine (READ-ONLY)
from memory.fast_segmenter import FastSegmenter      # noqa: E402 – physical engine (READ-ONLY)

DATA_DIR = PROJECT_ROOT / "data"

TASK2_AXIOM = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)


# ── Lightweight SpaCy-based triple extractor (no LLM needed for Stage 1) ──────

def extract_triples_spacy(nlp, text: str) -> list[dict[str, str]]:
    """
    Extract sparse (sub, rel, obj) triples using SpaCy NER + dependency parsing.
    Capped at 8 triples per particle to keep snapshot compact.
    """
    doc = nlp(text)
    triples: list[dict[str, str]] = []

    # Strategy 1: NER entity pairs linked by verb root
    ents = [e.text.strip() for e in doc.ents if e.text.strip()]
    for i in range(len(ents) - 1):
        h, t = ents[i], ents[i + 1]
        # Find a bridging verb token between their positions in the doc
        h_ent = doc.ents[i]
        t_ent = doc.ents[i + 1]
        bridge = ""
        for tok in doc[h_ent.end : t_ent.start]:
            if tok.pos_ == "VERB":
                bridge = tok.lemma_
                break
        rel = bridge if bridge else "related_to"
        triples.append({"sub": h, "rel": rel, "obj": t})
        if len(triples) >= 6:
            break

    # Strategy 2: SVO triplets from dependency tree
    if len(triples) < 6:
        for tok in doc:
            if tok.dep_ == "ROOT" and tok.pos_ == "VERB":
                subj = next(
                    (c.text for c in tok.children if c.dep_ in ("nsubj", "nsubjpass")), ""
                )
                obj = next(
                    (c.text for c in tok.children if c.dep_ in ("dobj", "pobj", "attr")), ""
                )
                if subj and obj:
                    triples.append({"sub": subj, "rel": tok.lemma_, "obj": obj})
                    if len(triples) >= 8:
                        break

    return triples[:8]


def main() -> None:
    parser = argparse.ArgumentParser(description="Task 2 Stage 1: FastSegmenter + physics snapshot.")
    parser.add_argument(
        "--input",
        type=str,
        default="data/task2_musique_sandbox_50k.txt",
        help="Path to sandbox corpus (relative to project root)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="data/memory_snapshot_musique_50k.json",
        help="Output snapshot path",
    )
    parser.add_argument(
        "--eval-model",
        type=str,
        default="Qwen/Qwen2.5-0.5B-Instruct",
        help="MLX evaluator model name",
    )
    parser.add_argument(
        "--axiom",
        type=str,
        default=TASK2_AXIOM,
        help="Axiom used for m-scoring",
    )
    parser.add_argument(
        "--progress-every",
        type=int,
        default=100,
        help="Print progress every N particles",
    )
    args = parser.parse_args()

    input_path = PROJECT_ROOT / args.input
    output_path = PROJECT_ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not input_path.exists():
        raise FileNotFoundError(
            f"Corpus not found: {input_path}. Run build_musique_sandbox.py first."
        )

    corpus = input_path.read_text(encoding="utf-8")
    words = len(corpus.split())
    print(f"[Stage1] Corpus loaded: {len(corpus):,} chars, ~{words:,} words")

    # ── Stage 1a: FastSegmenter (physical engine – READ-ONLY) ─────────────────
    print("\n[Stage1] Initialising FastSegmenter …")
    seg = FastSegmenter()

    t_seg = time.perf_counter()
    raw_particles = seg.process(corpus)
    seg_elapsed = time.perf_counter() - t_seg

    print(
        f"[Stage1] Segmentation done: {len(raw_particles)} particles "
        f"in {seg_elapsed:.2f}s  "
        f"(avg {len(raw_particles) and seg_elapsed / len(raw_particles) * 1000:.1f} ms/particle)"
    )

    # ── Stage 1b: SpaCy triple extractor ──────────────────────────────────────
    print("[Stage1] Loading SpaCy for triple extraction …")
    nlp = spacy.load("en_core_web_sm")

    # ── Stage 1c: AxiomaticEvaluator (physical engine – READ-ONLY) ────────────
    print(f"[Stage1] Initialising AxiomaticEvaluator (model={args.eval_model}) …")
    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
    print(f"[Stage1] Evaluator loaded: {evaluator.loaded_model_name}")

    print(f"\n[Stage1] Computing m/v physics for {len(raw_particles)} particles …")
    print(f"         Axiom: \"{args.axiom[:72]}…\"")

    particles_data: list[dict[str, Any]] = []
    t_physics = time.perf_counter()

    for i, p in enumerate(raw_particles):
        pid = p["particle_id"]
        raw_text = p["raw_text"].strip()
        if not raw_text:
            continue

        # m / v via physical engine
        try:
            m = float(evaluator.compute_m(raw_text, args.axiom))
            v = float(evaluator.compute_v(raw_text))
        except Exception as exc:
            print(f"  [WARN] physics failed @ {pid}: {exc}")
            m, v = 0.01, 0.90

        # triples via SpaCy
        try:
            triples = extract_triples_spacy(nlp, raw_text)
        except Exception as exc:
            print(f"  [WARN] triple extraction failed @ {pid}: {exc}")
            triples = []

        particles_data.append(
            {
                "particle_id": pid,
                "raw_text": raw_text,
                "physics": {"m": m, "v": v},
                "triples": triples,
            }
        )

        if (i + 1) % args.progress_every == 0:
            elapsed = time.perf_counter() - t_physics
            rate = (i + 1) / elapsed
            remaining = (len(raw_particles) - i - 1) / rate if rate > 0 else 0
            print(
                f"  [{i+1:4d}/{len(raw_particles)}] "
                f"elapsed={elapsed:.1f}s  rate={rate:.1f} p/s  "
                f"ETA={remaining:.0f}s"
            )

    physics_elapsed = time.perf_counter() - t_physics
    print(f"\n[Stage1] Physics done: {len(particles_data)} particles in {physics_elapsed:.1f}s")

    # ── Save snapshot ──────────────────────────────────────────────────────────
    snapshot: dict[str, Any] = {
        "metadata": {
            "task": "task2_musique_50k",
            "axiom": args.axiom,
            "total_particles": len(particles_data),
            "source_corpus": str(input_path),
            "seg_elapsed_sec": round(seg_elapsed, 3),
            "physics_elapsed_sec": round(physics_elapsed, 3),
            "evaluator_model": evaluator.loaded_model_name,
        },
        "particles": particles_data,
    }

    output_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")
    size_mb = output_path.stat().st_size / (1024 * 1024)

    print(f"\n{'='*60}")
    print("Stage 1 complete – snapshot saved!")
    print(f"  Snapshot path   : {output_path}")
    print(f"  Snapshot size   : {size_mb:.2f} MB")
    print(f"  Total particles : {len(particles_data)}")
    m_vals = [p["physics"]["m"] for p in particles_data]
    v_vals = [p["physics"]["v"] for p in particles_data]
    if m_vals:
        import statistics
        print(f"  m  mean/std     : {statistics.mean(m_vals):.4f} / {statistics.stdev(m_vals):.4f}")
        print(f"  v  mean/std     : {statistics.mean(v_vals):.4f} / {statistics.stdev(v_vals):.4f}")
    print("  ➜ Ready for verify_musique_sandbox.py")


if __name__ == "__main__":
    main()

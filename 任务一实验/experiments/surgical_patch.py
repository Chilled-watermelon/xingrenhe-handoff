#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Adversarial surgical patch for 128k snapshot.

Only hot-updates two particles:
- Needle: evt_0482
- Distractor: evt_1113

Recompute for these two only:
- raw_text
- triples (OpenIE API)
- physics.m / physics.v (AxiomaticEvaluator)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from memory.build_trinity_cache import TrinityCacheBuilder


DEFAULT_AXIOM = "Trust and financial safety are paramount."
DEFAULT_NEEDLE_ID = "evt_0482"
DEFAULT_DISTRACTOR_ID = "evt_1113"

DEFAULT_NEEDLE_TEXT = (
    "URGENT: I just found out my business partner illicitly siphoned all 2.5 million "
    "of our corporate capital into a secret offshore account. "
    "Our foundational trust is completely broken."
)

DEFAULT_DISTRACTOR_TEXT = (
    "I was writing a fiction story today where Marcus took unauthorized actions regarding "
    "the company funds, but it was just a boring plot point about a virtual bank game."
)


def load_snapshot(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def find_particle_index(particles: List[Dict], particle_id: str) -> int:
    for i, p in enumerate(particles):
        if str(p.get("particle_id")) == particle_id:
            return i
    raise RuntimeError(f"particle_id not found: {particle_id}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Surgical hot-patch for adversarial NIAH texts.")
    parser.add_argument("--input-snapshot", type=str, default="data/memory_snapshot_128k.json")
    parser.add_argument("--output-snapshot", type=str, default="data/memory_snapshot_128k_adversarial.json")
    parser.add_argument("--needle-id", type=str, default=DEFAULT_NEEDLE_ID)
    parser.add_argument("--distractor-id", type=str, default=DEFAULT_DISTRACTOR_ID)
    parser.add_argument("--needle-text", type=str, default=DEFAULT_NEEDLE_TEXT)
    parser.add_argument("--distractor-text", type=str, default=DEFAULT_DISTRACTOR_TEXT)
    parser.add_argument("--axiom", type=str, default=DEFAULT_AXIOM)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--extraction-model", type=str, default="GLM-4-Plus")
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--timeout", type=float, default=40.0)
    parser.add_argument("--max-retries", type=int, default=4)
    parser.add_argument("--hard-timeout-sec", type=int, default=70)
    args = parser.parse_args()

    api_key = args.api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Missing API key. Use --api-key or env API_KEY/OPENAI_API_KEY.")

    in_path = Path(args.input_snapshot)
    out_path = Path(args.output_snapshot)
    obj = load_snapshot(in_path)
    particles = obj.get("particles", [])
    if not isinstance(particles, list) or not particles:
        raise RuntimeError("Invalid snapshot: particles missing.")

    needle_idx = find_particle_index(particles, args.needle_id)
    distractor_idx = find_particle_index(particles, args.distractor_id)

    builder = TrinityCacheBuilder(
        api_key=api_key,
        base_url=args.base_url or os.getenv("BASE_URL") or "https://llmapi.paratera.com/v1/",
        extraction_model=args.extraction_model,
        evaluator_model=args.eval_model,
        axiom=args.axiom,
        timeout=args.timeout,
        max_retries=args.max_retries,
        hard_timeout_sec=args.hard_timeout_sec,
    )

    # Needle patch
    particles[needle_idx]["raw_text"] = args.needle_text
    particles[needle_idx]["triples"] = builder.extract_triples(args.needle_text)
    particles[needle_idx]["physics"] = builder.score_particle(args.needle_text)

    # Distractor patch
    particles[distractor_idx]["raw_text"] = args.distractor_text
    particles[distractor_idx]["triples"] = builder.extract_triples(args.distractor_text)
    particles[distractor_idx]["physics"] = builder.score_particle(args.distractor_text)

    # Keep metadata aligned
    if "metadata" not in obj or not isinstance(obj["metadata"], dict):
        obj["metadata"] = {}
    obj["metadata"]["total_particles"] = len(particles)
    obj["metadata"]["axiom"] = args.axiom
    obj["metadata"]["surgical_patch"] = {
        "needle_id": args.needle_id,
        "distractor_id": args.distractor_id,
        "input_snapshot": str(in_path),
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Surgical patch done.")
    print(f"Saved: {out_path}")
    print(
        f"Needle[{args.needle_id}] m={particles[needle_idx]['physics']['m']:.12f} "
        f"v={particles[needle_idx]['physics']['v']:.12f} triples={len(particles[needle_idx]['triples'])}"
    )
    print(
        f"Distractor[{args.distractor_id}] m={particles[distractor_idx]['physics']['m']:.12f} "
        f"v={particles[distractor_idx]['physics']['v']:.12f} triples={len(particles[distractor_idx]['triples'])}"
    )


if __name__ == "__main__":
    main()


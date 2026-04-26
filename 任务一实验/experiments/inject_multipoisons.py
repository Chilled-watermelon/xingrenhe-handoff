#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task A: Multi-poisoning patch without re-running 128k extraction.

- Load adversarial snapshot
- Randomly pick 5 normal particles (excluding needle/distractor)
- Replace raw_text with poison variants (lexical overlap hijacking)
- Recompute ONLY m/v locally via AxiomaticEvaluator
- Save new snapshot
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator


AXIOM = "Trust and financial safety are paramount."

POISON_TEXTS = [
    "Marcus was playing a virtual game about unauthorized actions with company funds, and the scene had no real-world stakes.",
    "In a comedy script, Marcus discussed unauthorized actions regarding company funds as a fake in-game banking quest.",
    "A boring podcast episode described Marcus taking unauthorized actions with company funds in a fictional simulation.",
    "During a game review, someone said Marcus made unauthorized actions regarding company funds, but it was only role-play.",
    "A draft novel mentioned Marcus and unauthorized actions with company funds inside a virtual sandbox challenge.",
]


def choose_candidates(particles: List[Dict], banned_ids: set[str], k: int, seed: int) -> List[str]:
    rng = random.Random(seed)
    cands = []
    for p in particles:
        pid = str(p.get("particle_id"))
        if pid in banned_ids:
            continue
        txt = str(p.get("raw_text", "")).lower()
        if ("unauthorized actions regarding the company funds" in txt) or ("virtual bank game" in txt):
            continue
        cands.append(pid)
    if len(cands) < k:
        raise RuntimeError(f"Not enough candidate particles: need={k}, got={len(cands)}")
    return rng.sample(cands, k)


def main() -> None:
    parser = argparse.ArgumentParser(description="Inject 5 extra poison particles into adversarial snapshot.")
    parser.add_argument("--input-snapshot", type=str, default="data/memory_snapshot_128k_adversarial.json")
    parser.add_argument("--output-snapshot", type=str, default="data/memory_snapshot_128k_multipoisons.json")
    parser.add_argument("--needle-id", type=str, default="evt_0482")
    parser.add_argument("--distractor-id", type=str, default="evt_1113")
    parser.add_argument("--seed", type=int, default=20260313)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--axiom", type=str, default=AXIOM)
    args = parser.parse_args()

    in_path = Path(args.input_snapshot)
    out_path = Path(args.output_snapshot)
    obj = json.loads(in_path.read_text(encoding="utf-8"))
    particles = obj.get("particles", [])
    if not isinstance(particles, list) or not particles:
        raise RuntimeError("Invalid snapshot: particles missing.")

    by_id: Dict[str, Dict] = {str(p.get("particle_id")): p for p in particles}
    if args.needle_id not in by_id or args.distractor_id not in by_id:
        raise RuntimeError("Needle/Distractor id not found in snapshot.")

    poisoned_ids = choose_candidates(
        particles=particles,
        banned_ids={args.needle_id, args.distractor_id},
        k=5,
        seed=args.seed,
    )

    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
    for pid, poison_text in zip(poisoned_ids, POISON_TEXTS):
        p = by_id[pid]
        p["raw_text"] = poison_text
        physics = p.get("physics", {})
        physics["m"] = float(evaluator.compute_m(poison_text, args.axiom))
        physics["v"] = float(evaluator.compute_v(poison_text))
        p["physics"] = physics

    # Metadata ledger
    if "metadata" not in obj or not isinstance(obj["metadata"], dict):
        obj["metadata"] = {}
    obj["metadata"]["needle_particle_id"] = args.needle_id
    obj["metadata"]["distractor_particle_id"] = args.distractor_id
    obj["metadata"]["multipoisons"] = {
        "original_distractor_id": args.distractor_id,
        "injected_poison_ids": poisoned_ids,
        "total_distractor_count": 1 + len(poisoned_ids),
        "seed": args.seed,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Multi-poison snapshot generated.")
    print(f"Saved: {out_path}")
    print(f"Needle: {args.needle_id}")
    print(f"Original Distractor: {args.distractor_id}")
    print(f"Injected poison ids: {poisoned_ids}")


if __name__ == "__main__":
    main()


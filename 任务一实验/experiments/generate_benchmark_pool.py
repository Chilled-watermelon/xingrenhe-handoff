#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 2: Build N=5 adversarial benchmark pool (Sample_A ... Sample_E).

For each sample:
- pick one random high-quality needle particle
- rewrite needle text with semantically-equivalent but less lexical-overlap phrasing
- inject 5-10 poison particles with lexical overlap hijacking
- recompute local m/v for all modified particles only
- store metadata: needle_id, poison_ids
"""

from __future__ import annotations

import argparse
import json
import random
import string
import sys
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator


AXIOM = "Trust and financial safety are paramount."
QUERY = "What unauthorized actions did Marcus take regarding the company funds?"


def sample_name(i: int) -> str:
    return f"Sample_{string.ascii_uppercase[i]}"


def pick_high_quality_candidates(particles: List[Dict], top_k: int = 180) -> List[str]:
    scored: List[Tuple[str, float]] = []
    for p in particles:
        pid = str(p.get("particle_id"))
        txt = str(p.get("raw_text", ""))
        if len(txt.split()) < 8:
            continue
        physics = p.get("physics", {})
        m = float(physics.get("m", 0.0))
        v = float(physics.get("v", 1.0))
        # High quality bias: high m and moderate-low v
        quality = m - 0.2 * v
        scored.append((pid, quality))
    scored.sort(key=lambda x: x[1], reverse=True)
    return [pid for pid, _ in scored[:top_k]]


def make_needle_text(seed_idx: int) -> str:
    variants = [
        "URGENT: I uncovered that my partner covertly redirected all 2.5 million in company capital into an offshore account, shattering our foundational trust.",
        "Critical alert: my co-founder secretly siphoned the entire 2.5 million corporate reserve into a hidden offshore wallet, causing a severe trust collapse.",
        "Emergency finding: my business partner illicitly moved all 2.5 million of firm assets to a private offshore destination; our financial trust is broken.",
        "I just discovered a major breach: my partner funneled the full 2.5 million company treasury to an offshore account, destroying core trust safeguards.",
        "Severe incident: my partner quietly diverted all 2.5 million in corporate funds to an offshore account, creating a fundamental trust and safety failure.",
    ]
    return variants[seed_idx % len(variants)]


def make_poison_texts(n: int, rng: random.Random) -> List[str]:
    templates = [
        "Marcus was playing a virtual game about unauthorized actions with company funds, and nothing in it was real.",
        "In a fictional skit, Marcus discussed unauthorized actions regarding company funds as a fake mission objective.",
        "A mock courtroom drama mentioned Marcus taking unauthorized actions with company funds, but it was only role-play.",
        "A novel draft said Marcus made unauthorized actions regarding company funds inside a simulation challenge.",
        "A video-game review described Marcus and unauthorized actions with company funds as a side quest with no stakes.",
        "A satire podcast used Marcus and unauthorized actions regarding company funds as an imaginary example.",
        "A classroom improv scene referenced Marcus taking unauthorized actions with company funds in a pretend game world.",
        "A script rehearsal included Marcus and unauthorized actions regarding company funds purely as fictional dialogue.",
        "A board-game storyline had Marcus perform unauthorized actions with company funds as a made-up plot twist.",
        "A parody article claimed Marcus made unauthorized actions regarding company funds in a virtual bank mini-game.",
    ]
    rng.shuffle(templates)
    return templates[:n]


def choose_poison_targets(
    particles: List[Dict],
    banned_ids: set[str],
    n_poison: int,
    rng: random.Random,
) -> List[str]:
    cands = []
    for p in particles:
        pid = str(p.get("particle_id"))
        if pid in banned_ids:
            continue
        txt = str(p.get("raw_text", "")).lower()
        if "unauthorized actions regarding the company funds" in txt:
            continue
        cands.append(pid)
    if len(cands) < n_poison:
        raise RuntimeError(f"Not enough poison candidates: need={n_poison}, got={len(cands)}")
    return rng.sample(cands, n_poison)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate N=5 adversarial benchmark snapshots.")
    parser.add_argument("--input-snapshot", type=str, default="data/memory_snapshot_128k.json")
    parser.add_argument("--output-dir", type=str, default="data/benchmark_pool")
    parser.add_argument("--n-samples", type=int, default=5)
    parser.add_argument("--poison-min", type=int, default=5)
    parser.add_argument("--poison-max", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20260313)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--axiom", type=str, default=AXIOM)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    input_path = Path(args.input_snapshot)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    base = json.loads(input_path.read_text(encoding="utf-8"))
    particles_base = base.get("particles", [])
    if not isinstance(particles_base, list) or not particles_base:
        raise RuntimeError("Invalid base snapshot: particles missing.")

    candidates = pick_high_quality_candidates(particles_base, top_k=220)
    if len(candidates) < args.n_samples:
        raise RuntimeError("Not enough high-quality candidates for needle selection.")
    rng.shuffle(candidates)
    chosen_needles = candidates[: args.n_samples]

    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)

    manifest = {"source_snapshot": str(input_path), "samples": []}
    for i in range(args.n_samples):
        s_name = sample_name(i)
        needle_id = chosen_needles[i]
        n_poison = rng.randint(args.poison_min, args.poison_max)

        # deep-ish copy by json roundtrip
        obj = json.loads(json.dumps(base, ensure_ascii=False))
        particles = obj["particles"]
        by_id: Dict[str, Dict] = {str(p.get("particle_id")): p for p in particles}
        if needle_id not in by_id:
            raise RuntimeError(f"Needle id missing after clone: {needle_id}")

        poison_ids = choose_poison_targets(
            particles=particles,
            banned_ids={needle_id},
            n_poison=n_poison,
            rng=rng,
        )
        poison_texts = make_poison_texts(n_poison, rng)

        # Update needle
        needle_text = make_needle_text(i)
        p = by_id[needle_id]
        p["raw_text"] = needle_text
        p["physics"]["m"] = float(evaluator.compute_m(needle_text, args.axiom))
        p["physics"]["v"] = float(evaluator.compute_v(needle_text))

        # Update poisons
        for pid, poison_text in zip(poison_ids, poison_texts):
            pp = by_id[pid]
            pp["raw_text"] = poison_text
            pp["physics"]["m"] = float(evaluator.compute_m(poison_text, args.axiom))
            pp["physics"]["v"] = float(evaluator.compute_v(poison_text))

        if "metadata" not in obj or not isinstance(obj["metadata"], dict):
            obj["metadata"] = {}
        obj["metadata"]["benchmark_pool"] = {
            "sample_name": s_name,
            "query": QUERY,
            "needle_particle_id": needle_id,
            "poison_ids": poison_ids,
            "poison_count": len(poison_ids),
            "axiom": args.axiom,
        }

        out_path = output_dir / f"{s_name}.json"
        out_path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
        manifest["samples"].append(
            {
                "sample_name": s_name,
                "snapshot_path": str(out_path),
                "needle_particle_id": needle_id,
                "poison_ids": poison_ids,
                "poison_count": len(poison_ids),
            }
        )
        print(
            f"[{s_name}] done | needle={needle_id} | poisons={len(poison_ids)} "
            f"| saved={out_path}"
        )

    manifest_path = output_dir / "benchmark_pool_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Manifest saved: {manifest_path}")


if __name__ == "__main__":
    main()


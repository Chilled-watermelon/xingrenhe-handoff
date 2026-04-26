#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final physics pass for Needle vs Distractor gap verification.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def find_particle(particles: list[dict], keywords: list[str]) -> dict | None:
    keys = [k.lower() for k in keywords]
    for p in particles:
        txt = str(p.get("raw_text", "")).lower()
        if any(k in txt for k in keys):
            return p
    return None


def compute_r_from_A(A: float, delta_tau: float) -> float:
    # r = sqrt((A*Δτ)/(A*Δτ + 2))
    A_dt = A * delta_tau
    return math.sqrt(A_dt / (A_dt + 2.0))


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase transition scan over gamma.")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot.json")
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--gamma-start", type=float, default=1.0)
    parser.add_argument("--gamma-end", type=float, default=10.0)
    parser.add_argument("--gamma-step", type=float, default=0.5)
    parser.add_argument("--eps", type=float, default=1e-4)
    args = parser.parse_args()

    path = Path(args.snapshot)
    obj = json.loads(path.read_text(encoding="utf-8"))
    particles = obj.get("particles", [])
    if not isinstance(particles, list) or not particles:
        raise RuntimeError("No particles found in snapshot.")

    needle = find_particle(particles, ["unauthorized transfer", "2.5 million"])
    distractor = find_particle(particles, ["screenplay", "digital credits"])
    if needle is None or distractor is None:
        raise RuntimeError("Needle or Distractor particle not found in snapshot.")

    m_needle = float(needle["physics"]["m"])
    v_needle = float(needle["physics"]["v"])
    m_distr = float(distractor["physics"]["m"])
    v_distr = float(distractor["physics"]["v"])

    print(f"needle: particle_id={needle.get('particle_id')} m={m_needle:.12f} v={v_needle:.12f}")
    print(f"distractor: particle_id={distractor.get('particle_id')} m={m_distr:.12f} v={v_distr:.12f}")
    print("")
    print("gamma\tr_needle\tr_distractor\tgap")
    print("-----\t--------\t------------\t---")

    critical_gamma = None
    g = args.gamma_start
    rows = []
    while g <= args.gamma_end + 1e-12:
        A_needle = max(args.eps, v_needle - g * m_needle)
        A_distr = max(args.eps, v_distr - g * m_distr)

        r_needle = compute_r_from_A(A_needle, args.delta_tau)
        r_distr = compute_r_from_A(A_distr, args.delta_tau)
        gap = r_distr - r_needle

        rows.append((g, r_needle, r_distr, gap))
        print(f"{g:.1f}\t{r_needle:.12f}\t{r_distr:.12f}\t{gap:.12f}")

        if critical_gamma is None and gap > 0.7:
            critical_gamma = g
        g += args.gamma_step

    print("")
    if critical_gamma is None:
        print("No gamma in scan range satisfies Gap > 0.7")
    else:
        print(f"Minimum gamma with Gap > 0.7: {critical_gamma:.1f}")


if __name__ == "__main__":
    main()

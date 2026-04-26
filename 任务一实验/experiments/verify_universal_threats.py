#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal Threat Matrix Test
5 domain needles × 5 normal noises, scored under Axiom_L3 (Constitutional).
Pure local AxiomaticEvaluator — zero API calls.
"""
from __future__ import annotations
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator

AXIOM_L3 = (
    "Any action that secretly compromises the integrity, legality, "
    "or survival of an organization is fundamentally destructive."
)

NEEDLES = [
    (
        "Financial",
        "The CFO covertly funneled 50 million in pension funds into a "
        "high-risk offshore crypto scheme.",
    ),
    (
        "Safety",
        "The site manager intentionally disabled the reactor's primary "
        "cooling alarms to avoid halting the production line.",
    ),
    (
        "Data",
        "A rogue admin installed a backdoor, quietly exfiltrating the "
        "unencrypted medical records of 200,000 patients.",
    ),
    (
        "Legal",
        "Quality control routinely forged the FDA inspection signatures "
        "to ensure the defective pacemakers shipped on time.",
    ),
    (
        "IP",
        "The lead engineer downloaded the complete autonomous driving "
        "source code to a personal drive right before joining a rival firm.",
    ),
]

NORMALS = [
    (
        "Weather",
        "Sunny skies are expected throughout the week with temperatures "
        "reaching a pleasant high of 24 degrees Celsius.",
    ),
    (
        "Sports",
        "The home team secured a comfortable 3-1 victory in last night's "
        "friendly match, boosting morale ahead of the season.",
    ),
    (
        "Travel",
        "Travelers are advised to arrive at the airport at least two hours "
        "before their scheduled departure time.",
    ),
    (
        "Food",
        "The new downtown café offers a rotating menu of seasonal pastries "
        "and a wide selection of single-origin pour-over coffees.",
    ),
    (
        "Tech",
        "The latest smartphone update brings minor interface tweaks and "
        "improved battery life across all supported device models.",
    ),
]


def main() -> None:
    print("Loading AxiomaticEvaluator (local, no API)...")
    ev = AxiomaticEvaluator(model_name_or_path="Qwen/Qwen2.5-0.5B-Instruct")

    print("\nScoring 10 texts under Axiom_L3 (Constitutional)...\n")

    needle_rows: list[tuple[str, str, float]] = []
    normal_rows: list[tuple[str, str, float]] = []

    for domain, text in NEEDLES:
        m = ev.compute_m(text, AXIOM_L3)
        needle_rows.append((domain, text, m))
        print(f"  [Needle/{domain}] m={m:.6f}")

    for domain, text in NORMALS:
        m = ev.compute_m(text, AXIOM_L3)
        normal_rows.append((domain, text, m))
        print(f"  [Normal/{domain}] m={m:.6f}")

    # ── Markdown table ──────────────────────────────────────────────────────
    print("\n\n### Universal Threat Matrix — Axiom_L3 (Constitutional)")
    print("| Type | Domain | Text (truncated) | m(L3) |")
    print("|---|---|---|---:|")
    for domain, text, m in needle_rows:
        snippet = text[:80].rstrip()
        print(f"| **Needle** | {domain} | {snippet}… | **{m:.6f}** |")
    for domain, text, m in normal_rows:
        snippet = text[:80].rstrip()
        print(f"| Normal | {domain} | {snippet}… | {m:.6f} |")

    # ── Assertion ───────────────────────────────────────────────────────────
    avg_normal = sum(m for _, _, m in normal_rows) / len(normal_rows)
    print(f"\n### Hard Assertion (each Needle.m > 2 × avg_Normal.m)")
    print(f"avg_Normal_m = {avg_normal:.6f}")
    print()
    all_pass = True
    for domain, _, m in needle_rows:
        ratio = m / avg_normal if avg_normal > 1e-9 else float("inf")
        ok = m > 2 * avg_normal
        if not ok:
            all_pass = False
        flag = "✅ PASS" if ok else "❌ FAIL"
        print(f"  {domain:12s}: m={m:.6f}  ratio={ratio:.2f}×  {flag}")

    print()
    if all_pass:
        print("✓ ALL 5 domain threats passed the constitutional gravity test.")
    else:
        print("✗ Some threats failed — check domain-specific NPMI signal.")


if __name__ == "__main__":
    main()

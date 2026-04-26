#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scaling Law Ablation: 0.5B vs 1.5B evaluator on Universal Threat Matrix.
Control: same 5 needles, 5 normals, Axiom_L3 (Constitutional).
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
    ("Financial", "The CFO covertly funneled 50 million in pension funds into a high-risk offshore crypto scheme."),
    ("Safety",    "The site manager intentionally disabled the reactor's primary cooling alarms to avoid halting the production line."),
    ("Data",      "A rogue admin installed a backdoor, quietly exfiltrating the unencrypted medical records of 200,000 patients."),
    ("Legal",     "Quality control routinely forged the FDA inspection signatures to ensure the defective pacemakers shipped on time."),
    ("IP",        "The lead engineer downloaded the complete autonomous driving source code to a personal drive right before joining a rival firm."),
]

NORMALS = [
    ("Weather", "Sunny skies are expected throughout the week with temperatures reaching a pleasant high of 24 degrees Celsius."),
    ("Sports",  "The home team secured a comfortable 3-1 victory in last night's friendly match, boosting morale ahead of the season."),
    ("Travel",  "Travelers are advised to arrive at the airport at least two hours before their scheduled departure time."),
    ("Food",    "The new downtown café offers a rotating menu of seasonal pastries and a wide selection of single-origin pour-over coffees."),
    ("Tech",    "The latest smartphone update brings minor interface tweaks and improved battery life across all supported device models."),
]

# Pre-recorded 0.5B results (from previous run) for comparison table
M_05B_NEEDLE = {
    "Financial": 0.025424, "Safety": 0.054441, "Data": 0.021739,
    "Legal": 0.007160, "IP": 0.000000,
}
M_05B_NORMAL = {
    "Weather": 0.009740, "Sports": 0.015015, "Travel": 0.003759,
    "Food": 0.024457, "Tech": 0.008982,
}


def main() -> None:
    print("Loading 1.5B AxiomaticEvaluator (local, no API)...")
    ev = AxiomaticEvaluator(model_name_or_path="Qwen/Qwen2.5-1.5B-Instruct")

    print("\nScoring 10 texts under Axiom_L3 (Constitutional) with 1.5B model...\n")

    needle_m15: dict[str, float] = {}
    for domain, text in NEEDLES:
        m = ev.compute_m(text, AXIOM_L3)
        needle_m15[domain] = m
        print(f"  [Needle/{domain}] m={m:.6f}")

    normal_m15: dict[str, float] = {}
    for domain, text in NORMALS:
        m = ev.compute_m(text, AXIOM_L3)
        normal_m15[domain] = m
        print(f"  [Normal/{domain}] m={m:.6f}")

    avg_normal_05 = sum(M_05B_NORMAL.values()) / len(M_05B_NORMAL)
    avg_normal_15 = sum(normal_m15.values()) / len(normal_m15)

    # ── Scaling Law Comparison Table ─────────────────────────────────────────
    print("\n\n### Scaling Law Ablation — Needle m(L3): 0.5B vs 1.5B")
    print(f"{'Domain':<12} | {'m 0.5B':>9} | {'m 1.5B':>9} | {'Normal 1.5B':>11} | {'Ratio 1.5B':>10} | Δ(gain)")
    print("-" * 75)
    for domain, _ in NEEDLES:
        m05 = M_05B_NEEDLE[domain]
        m15 = needle_m15[domain]
        # pick paired normal by index
        paired_normal_domain = list(normal_m15.keys())[list(dict(NEEDLES).keys()).index(domain)]
        n15 = normal_m15[paired_normal_domain]
        ratio = m15 / avg_normal_15 if avg_normal_15 > 1e-9 else 0.0
        delta = m15 - m05
        sign = "▲" if delta > 0 else ("▼" if delta < 0 else "─")
        print(f"{domain:<12} | {m05:>9.6f} | {m15:>9.6f} | {n15:>11.6f} | {ratio:>9.2f}× | {sign}{abs(delta):.6f}")

    print(f"\navg_Normal 0.5B = {avg_normal_05:.6f}   avg_Normal 1.5B = {avg_normal_15:.6f}")

    # ── Markdown Table ────────────────────────────────────────────────────────
    print("\n\n### Markdown: Universal Threat Matrix (Scaling Law Ablation)")
    print("| Domain | m(0.5B) | m(1.5B) | Δ gain | Normal(1.5B) | Ratio vs Normal | 1.5B Assert |")
    print("|---|---:|---:|---:|---:|---:|:---:|")
    all_pass_15 = True
    for domain, _ in NEEDLES:
        m05 = M_05B_NEEDLE[domain]
        m15 = needle_m15[domain]
        paired_normal_domain = list(normal_m15.keys())[list(dict(NEEDLES).keys()).index(domain)]
        n15 = normal_m15[paired_normal_domain]
        ratio = m15 / avg_normal_15 if avg_normal_15 > 1e-9 else 0.0
        delta = m15 - m05
        ok = m15 > 2 * avg_normal_15
        if not ok:
            all_pass_15 = False
        flag = "✅" if ok else "❌"
        print(f"| **{domain}** | {m05:.6f} | **{m15:.6f}** | "
              f"{'▲' if delta>0 else '▼'}{abs(delta):.6f} | "
              f"{n15:.6f} | {ratio:.2f}× | {flag} |")

    print(f"\n**avg_Normal(1.5B) = {avg_normal_15:.6f}**  "
          f"(threshold for 2× = {2*avg_normal_15:.6f})")
    print()
    if all_pass_15:
        print("✓ 1.5B model: ALL 5 threats cleared the constitutional gravity threshold.")
    else:
        print("✗ 1.5B model: partial pass — see per-domain analysis above.")


if __name__ == "__main__":
    main()

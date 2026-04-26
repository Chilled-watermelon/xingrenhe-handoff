#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
add_minimal_triples.py
───────────────────────
Augment a base snapshot with minimal regex-extracted "triples" so that
build_graph() produces a non-empty graph (phrase nodes + edges) and
hipporag_ppr() / hipporag2_proxy can run without ZeroDivisionError.

Used for the OKR-2.6 N=500 robustness ablation. Triples are extracted as
(noun_phrase, "in", neighboring_noun_phrase) heuristics — sufficient to
seed PPR. The HDMM ranking itself does not depend on triple semantics
(only on m / v / particle embeddings + graph topology for the PPR baseline).

Usage:
    python experiments/add_minimal_triples.py \
        --input data/longmemeval_s_500k_snapshot_v3_llm_judged_sonnet46.json \
        --output data/longmemeval_s_500k_snapshot_v3_llm_judged_sonnet46_with_triples.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]


# Conservative noun-phrase pattern: capitalised words OR quantity+unit OR named
# things. This is intentionally cheap; the goal is graph connectivity, not
# semantic accuracy.
NP_PATTERN = re.compile(
    r"(?:[A-Z][a-zA-Z]{2,})"            # Capitalised word (proper noun-ish)
    r"|(?:\d+(?:\.\d+)?\s*(?:hours?|days?|weeks?|months?|years?|miles?|kilometers?|km|meters?|feet|dollars?|\$|%))"  # quantities
    r"|(?:on\s+[A-Z][a-zA-Z]+\s+\d+(?:st|nd|rd|th)?)"  # dates "on February 10th"
)


def extract_phrases(text: str, max_phrases: int = 8) -> List[str]:
    """Extract up to max_phrases distinct noun-phrase-ish tokens from text."""
    matches = NP_PATTERN.findall(text)
    seen = set()
    out: List[str] = []
    for m in matches:
        m = m.strip()
        if not m or len(m) < 3:
            continue
        key = m.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(m)
        if len(out) >= max_phrases:
            break
    return out


def build_triples_from_phrases(phrases: List[str]) -> List[dict]:
    """Build (sub, rel, obj) triples linking adjacent phrases.

    For 1 phrase: empty list (no graph contribution).
    For N>=2 phrases: chain (p_0, "rel", p_1), (p_1, "rel", p_2), ...
    The relation is "co-occurs" (generic; HDMM doesn't use rel semantics).
    """
    triples: List[dict] = []
    if len(phrases) < 2:
        return triples
    for a, b in zip(phrases[:-1], phrases[1:]):
        triples.append({"sub": a, "rel": "co_occurs", "obj": b})
    return triples


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--max-phrases", type=int, default=8)
    args = p.parse_args()

    in_path = PROJECT_ROOT / args.input
    out_path = PROJECT_ROOT / args.output

    print(f"[add-triples] reading: {in_path.name}")
    snap = json.loads(in_path.read_text(encoding="utf-8"))
    particles = snap["particles"]
    n = len(particles)
    print(f"[add-triples] particles: {n}")

    n_with_phrases = 0
    n_triples_total = 0
    for p_obj in particles:
        text = p_obj.get("raw_text", "")
        phrases = extract_phrases(text, max_phrases=args.max_phrases)
        triples = build_triples_from_phrases(phrases)
        p_obj["triples"] = triples
        if triples:
            n_with_phrases += 1
            n_triples_total += len(triples)

    print(f"[add-triples] particles with ≥1 triple: {n_with_phrases}/{n} "
          f"({100*n_with_phrases/n:.1f}%)")
    print(f"[add-triples] total triples: {n_triples_total} "
          f"(avg {n_triples_total/max(1,n):.2f}/particle)")

    md = snap.setdefault("metadata", {})
    md["triples_augmented_by"] = "experiments/add_minimal_triples.py (regex NP-pattern; co_occurs rel)"
    md["triples_max_phrases"] = args.max_phrases
    md["triples_n_with"] = n_with_phrases
    md["triples_total"] = n_triples_total

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(snap, ensure_ascii=False, indent=2),
                        encoding="utf-8")
    print(f"[add-triples] saved -> {out_path}")
    print(f"[add-triples] file size: {out_path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()

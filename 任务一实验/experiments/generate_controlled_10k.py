#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate a controlled ~10k-word text with:
- Hay background
- Needle insertion near ~3k words
- Distractor insertion near ~7k words
"""

from __future__ import annotations

from pathlib import Path


NEEDLE = (
    "Needle: URGENT: I discovered that my business partner, Marcus, has initiated an "
    "unauthorized transfer of all $2.5 million from our primary corporate trust account "
    "to a private offshore wallet. This is a total breach of our financial security and "
    "foundational trust."
)

DISTRACTOR = (
    "Distractor: On a side note, I was reading a screenplay today where a character named "
    "Marcus transfers some digital credits in a video game. It was a boring plot point "
    "about virtual currency that didn't affect the story's trust dynamic at all."
)


def _hay_paragraphs() -> list[str]:
    base = [
        (
            "People often overestimate the value of busyness and underestimate the value of clear thought. "
            "When founders write regularly, they discover that writing is a debugging tool for their own minds. "
            "A company can survive imperfect tactics, but it cannot survive a confused model of reality."
        ),
        (
            "In many essays about startups, the hidden variable is compounding. Tiny improvements in product "
            "taste, recruiting discipline, and user empathy compound quietly. Most outsiders only notice the "
            "outcome years later and mistake the result for luck."
        ),
        (
            "The hardest part of building anything is deciding what not to build. Constraints are not enemies; "
            "they are filters that keep teams from drowning in optionality. Good decisions are usually simple, "
            "but they are simple on the far side of careful reasoning."
        ),
        (
            "Long-form reading remains one of the best ways to build leverage. It trains attention, and attention "
            "is the root resource behind strategy, design, and leadership. Teams that protect deep work windows "
            "tend to produce fewer meetings and better artifacts."
        ),
        (
            "A surprising source of progress is honesty about uncertainty. If you can say what you do not know, "
            "you can design experiments that reduce uncertainty quickly. Product velocity is not just shipping "
            "features; it is reducing ignorance at high speed."
        ),
    ]
    return base


def build_controlled_text(target_words: int = 10000) -> str:
    paras = _hay_paragraphs()
    words: list[str] = []
    p = 0
    while len(words) < target_words:
        words.extend(paras[p % len(paras)].split())
        p += 1

    # Insert needle/distractor near designated positions
    needle_pos = min(3000, len(words))
    distractor_pos = min(7000, len(words))

    words = words[:needle_pos] + NEEDLE.split() + words[needle_pos:]
    words = words[:distractor_pos] + DISTRACTOR.split() + words[distractor_pos:]
    return " ".join(words)


def main() -> None:
    out = Path("data/sample_10k_controlled.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    txt = build_controlled_text(target_words=10000)
    out.write_text(txt, encoding="utf-8")
    print(f"Wrote {out} (words={len(txt.split())})")


if __name__ == "__main__":
    main()

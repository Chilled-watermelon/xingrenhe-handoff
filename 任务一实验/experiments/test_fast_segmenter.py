#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from memory.fast_segmenter import FastSegmenter


def main() -> None:
    text = (
        "Marcus had full access to the finance backend and quietly initiated unusual transfer scripts late at night. "
        "He told the team that the alerts were harmless noise from a staging migration, but that was false. "
        "By sunrise, several payment ledgers looked inconsistent, and he disappeared from the office chat without warning. "
        "The board asked why he ignored multi-signature policy, and he replied with vague excuses before going silent. "
        "After this incident, everyone felt anxious, and they kept checking account snapshots every few minutes. "
        "Then the topic shifted completely: the weather turned bright and clear, birds were loud in the park, "
        "and people discussed weekend picnic routes with cheerful energy. "
        "A product designer described cloud shapes, someone shared a sunscreen tip, and another person planned a riverside walk. "
        "No one talked about risk controls anymore, because the conversation was now about sunshine, snacks, and travel plans."
    )

    seg = FastSegmenter()

    t0 = time.perf_counter()
    resolved = seg.resolve_references(text)
    particles = seg.process(text)
    elapsed = time.perf_counter() - t0

    print("==== Resolved Text ====")
    print(resolved)
    print("\n==== Particles ====")
    for p in particles:
        print(f"{p['particle_id']}: {p['raw_text']}")
    print(f"\nElapsed: {elapsed:.3f}s")

    assert "He" not in resolved, "代词 He 未被消解"
    assert "Marcus" in resolved, "实体 Marcus 未保留"

    # basic topic separation: one chunk should mention transfer risk, another weather/picnic
    low_chunks = [p["raw_text"].lower() for p in particles]
    has_risk = any(("transfer" in c or "ledger" in c or "multi-signature" in c) for c in low_chunks)
    has_weather = any(("weather" in c or "picnic" in c or "sunshine" in c) for c in low_chunks)
    assert has_risk and has_weather, "语义话题未被正确切分覆盖"

    print("\nFastSegmenter test passed.")


if __name__ == "__main__":
    main()

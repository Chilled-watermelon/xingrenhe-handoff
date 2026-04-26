# Figure 4 Prompt V31 — Value Scorer Safety, Appendix Audit

## Purpose

Redraw Figure 4 as a compact appendix audit figure. The goal is not to make a
main-text overview. The goal is to preempt leakage concerns with a clean,
reviewer-readable schematic.

## English Prompt

You are a senior scientific figure designer for an EMNLP / ACL research paper.
Create a compact flat vector audit diagram explaining a no-leakage value
annotation pipeline for a long-term memory retriever.

The figure must look like an appendix audit schematic in a serious paper, not a
product feature graphic, not a security poster, and not a marketing infographic.

Paper context:
Amygdala uses a one-time value snapshot. The scorer sees only a bounded memory
snippet and memory-only metadata. It never sees the test question, answer, gold
support IDs, retrieved candidates, or metric feedback. The snapshot is reused by
all retrieval runs; there is no retrieval-time LLM call after the snapshot is
built.

Figure goal:
Make the allowed information path and blocked information path visually
unambiguous at small appendix size.

Required layout:
Two-column audit schematic on a white background.

Left column, blue/teal, compact header:
"Allowed"

Allowed path:
1. Small card: "memory snippet"
2. Small card: "memory-only metadata"
3. Arrow into small processor box: "one-time scorer"
4. Output card: "value snapshot m_i"
5. Arrow to final small box: "reused for retrieval"

Right column, muted red/gray, compact header:
"Blocked"

Blocked cards:
- "test question"
- "answer"
- "gold IDs"
- "retrieved candidates"
- "metric feedback"

Use thin red slashes or stop marks only on the blocked cards. Do not use large
warning icons that waste space.

Bottom micro-notes, tiny but readable:
"No query/gold/metric access"
"No retrieval-time LLM call"

Style requirements:
- White background, flat vector, paper-style schematic.
- Allowed side uses navy/teal; blocked side uses muted red/gray.
- Headers should be small, not oversized.
- Keep vertical whitespace tight.
- No lock-stock illustration, no shields, no face, no brain, no eye, no robot,
  no biological amygdala, no 3D art.
- Do not add fake numeric values except "m_i".
- No large bottom slogan.
- All labels must remain readable in an ACL/EMNLP appendix.

Hard constraints:
- Visible text under 22 words excluding the five blocked-input names.
- The two guarantee notes must be short micro-notes, not a sentence banner.
- The allowed path should visually dominate just slightly; blocked inputs should
  be clear but not dramatic.

Output:
One high-resolution scientific appendix figure, 16:9 or 4:3, crisp typography,
no watermark, no external title.

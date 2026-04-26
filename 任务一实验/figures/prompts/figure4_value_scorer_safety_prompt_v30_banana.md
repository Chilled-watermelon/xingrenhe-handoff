# Figure 4 Prompt — Value Scorer Safety / No-Leakage Audit

## Purpose

Optional figure if page budget allows. This is designed to preempt reviewer
concerns that the LLM value channel leaks query answers or benchmark labels.

## English Prompt

You are a senior scientific figure designer for an EMNLP / ACL research paper.
Create a clean flat vector diagram explaining a no-leakage value annotation
pipeline for a long-term memory retriever.

Paper context:
Amygdala uses a one-time memory-state value channel. Each value-scoring call sees
only a short memory snippet and must not see the test question, answer, gold IDs,
retrieved candidates, or metric feedback. The resulting value snapshot is reused
for all retrieval queries and ablations. No retrieval-time LLM call is made after
the snapshot is built.

Figure goal:
Make the audit constraint visually obvious: allowed inputs vs blocked inputs.

Layout:
Two-column pipeline.

Left column title: "Allowed"
- Memory snippet card, label "600-char memory snippet"
- Optional metadata card, label "memory-only metadata"
- Arrow into "one-time value scorer"
- Output card: "value snapshot m_i"
- Arrow into "retrieval runs reuse snapshot"

Right column title: "Blocked"
- Red blocked cards:
  "test question"
  "answer"
  "gold support IDs"
  "retrieved candidates"
  "metric feedback"
- Use red stop icons or red slashes, but do not cover text.

Bottom note:
"No query/gold/metric access during value annotation"
"No retrieval-time LLM call after snapshot"

Style requirements:
- Professional flat vector system diagram.
- White background, blue/teal allowed path, muted red blocked path.
- Minimal text, all labels readable at small paper size.
- No fake numeric values beyond "600-char memory snippet".
- No human face, brain, eye, biological amygdala, lock stock illustration, or 3D art.
- Looks like a scientific audit diagram, not an advertisement.

Output:
One high-resolution figure suitable for an ACL-style two-column paper. No
watermark.

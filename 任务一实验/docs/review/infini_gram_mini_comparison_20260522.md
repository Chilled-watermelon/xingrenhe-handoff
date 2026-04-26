# Infini-gram mini EMNLP 2025 Best Paper Comparison

Date: 2026-05-22

Reference PDF copied to:
`/Users/ginger/Desktop/Infini-gram_mini_EMNLP2025_Best_Paper.pdf`

Reference:
Xu et al., "Infini-gram mini: Exact n-gram Search at the Internet Scale with FM-Index", EMNLP 2025 Best Paper.

## What the best-paper reference does well

### 1. One-sentence contribution is extremely concrete

Infini-gram mini is not framed as a broad conceptual system. The paper repeatedly anchors the contribution in a concrete artifact:

- exact n-gram search at Internet scale;
- FM-index as the core technical mechanism;
- 0.44x corpus-size index;
- 18x indexing speedup;
- 3.2x indexing-memory reduction;
- 83TB indexed;
- benchmark contamination as the primary use case.

Implication for Amygdala:
The front matter should keep repeating one concrete claim: value-governed memory state changes retrieval reachability for long-term LLM agents. Avoid letting the paper read as a broad "memory agent framework" paper.

### 2. Figure strategy is disciplined

Main-paper figures and tables in the reference:

- Figure 1: system overview and scaling intuition.
- Figure 2: core data structure / mechanism explanation.
- Table 1: scale and construction evidence.
- Table 2: main application result.
- Figure 3: qualitative examples near the conclusion / limitations boundary.

Appendix carries the rest:

- Figure 4 onward: detailed operations, UI, examples, bulletin screenshots.
- Table 3 onward: shard details, latency, benchmark sources, full contamination details.

Implication for Amygdala:
Current layout is aligned with best-paper discipline:

- Main text: Figure 1 architecture, Figure 2 failure/mechanism, Table 1/2 results.
- Appendix: Figure 3 evidence boundary, Figure 4 no-leakage audit.

Do not move both Figure 3 and Figure 4 to the main text. If one figure is promoted, promote only a sharply simplified Figure 3.

### 3. Technical claims are tied to auditable units

Infini-gram mini turns every claim into an auditable unit:

- mechanism: FM-index;
- construction: shards and sampling;
- scale: corpora sizes and node-days;
- use case: benchmark contamination;
- limitation: exact-match only and slower document reconstruction.

Implication for Amygdala:
The strongest reviewer-facing framing is not "better agent memory" but:

- mechanism: value -> retention -> geodesic reachability;
- construction: one-time value state plus fixed retrieval rule;
- core benchmark: LongMemEval postgt;
- boundary: Mem0 overall tie, LoCoMo value-estimator failure case;
- limitation: estimator choice depends on annotation structure.

### 4. The abstract has no decorative claims

The reference abstract spends almost every sentence on a measurable fact or released artifact. It does not spend space on broad motivation after the opening sentence.

Implication for Amygdala:
The abstract should be checked for:

- one opening sentence only for motivation;
- immediate statement of the failure mode;
- concrete method ingredients;
- exact main result numbers;
- scoped boundaries, especially Mem0 and LoCoMo;
- no decorative agent-memory language.

## Current Amygdala figure decision

Keep current placement unless a new Figure 3 becomes clearly stronger:

- Figure 1: main text, required.
- Figure 2: main text, required.
- Figure 3: appendix by default; candidate for promotion only if simplified to a compact evidence-scope figure.
- Figure 4: appendix; keep as audit/support material.

## Round31 drawing priorities

Priority 1:
Redraw Figure 3 with the Infini-gram standard: no global title, no quote sentence, no poster-style prose, only auditable claim units.

Priority 2:
Redraw Figure 4 as a compact audit schematic: smaller `Allowed` / `Blocked`, less vertical whitespace, two hard guarantees as micro-notes.

Priority 3:
Optionally redraw Figure 1 with less dense state-field labeling and no bracket-like top guides.

Priority 4:
Optionally redraw Figure 2 only for typography and border thickness. Its concept is already stable.

## Acceptance criteria for the next generated figures

- Figure 3 can be read at single-column width.
- Figure 3 has no more than 24 visible words plus benchmark names.
- Figure 3 makes "core / diagnostics / boundary" obvious without paragraphs.
- Figure 4 has no more than 22 visible words plus blocked input names.
- Figure 4 looks like an appendix audit, not a product diagram.
- Figure 1 and Figure 2 remain visually secondary to the scientific claim, not decorative.

## Manuscript-level follow-up after new drawings

1. Insert new Figure 3/4 candidates only after visual QA in the rendered PDF.
2. Recount pages and confirm Conclusion remains within the main-text page budget.
3. If Figure 3 becomes excellent, consider promoting it to the main text and leaving Figure 4 in the appendix.
4. If Figure 3 remains dense, keep both Figure 3/4 in the appendix.

# Round 29 Fresh Reviewer Attack List

Date: 2026-05-21

Basis: current `paper/main.tex` after Round 28 plus `mock_round_28_2026_05_18_45_sprint_fresh_review.md`.

## A1. Narrow method may still read as a geodesic reranker

- Severity: high, but no longer fatal if handled clearly.
- Reviewer attack: after the general retained-graph score failed, the implemented method is `S_LME=-d_geom`. A skeptical reviewer can say this is a hand-engineered geodesic scoring function with value and retention folded into a radius, not a new memory architecture.
- Required answer: make the mechanism flow explicit: value is a memory-state annotation, retention converts value into availability, and the geodesic distance reads that availability. Do not re-promote the failed composite score.

## A2. LaMP-QA second-source evidence is useful but could look selective

- Severity: high for empirical support.
- Reviewer attack: the main text cites 36 PPR-miss/Amygdala-hit and 14 strict recoveries, but without slice-level distribution this could still look cherry-picked from one adapted benchmark.
- Required answer: add a small slice-level audit from existing artifacts: value-gap buckets, PPR-miss/Amygdala-hit counts, strict recovery counts, and representative question classes. Keep the claim diagnostic, not leaderboard.

## A3. Value field still has benchmark-fit risk

- Severity: medium-high.
- Reviewer attack: LongMemEval uses LLM value, LoCoMo uses NPMI because LLM value transfers badly, and LaMP-QA uses query-aware mixing. This can still look like benchmark-specific scorer engineering.
- Required answer: sharpen the decision rule: the contribution is not a universal scorer; it is the invariant interface from any pre-retrieval value field to retention/availability. State the scorer choice follows annotation structure and query target, not leaderboard outcome.

## A4. Main text still exposes too many defensive artifacts

- Severity: medium for clarity and elegance.
- Reviewer attack: multi-hop trio, PropRAG, MemoryOS, answerability, N=500, Mem0, LaMP-QA, and revision all appear in a short paper, making it feel like a rebuttal dossier.
- Required answer: reduce main-text visibility of non-spine evidence. The main spine should be: failure regime -> memory-state value channel -> retention-shaped availability -> LongMemEval mechanism block -> LaMP-QA diagnostic -> Mem0 boundary.

## A5. Figure 1 may lag the current method after the general-score demotion

- Severity: medium, potentially high if visual text contradicts method.
- Reviewer attack: if the figure still implies retained-graph composite scoring or a broad architecture, it undermines the single-track `S_LME` cleanup.
- Required answer: audit the image/caption for method consistency. If the figure is visually inconsistent, prepare a focused replacement prompt; otherwise preserve it to avoid new visual risk.

## A6. Mem0 boundary is credible but still not a dominant baseline story

- Severity: medium.
- Reviewer attack: a tie with Mem0 may be interpreted as "no win over the strongest memory baseline."
- Required answer: emphasize complementarity: Mem0 is a fact-extraction memory, Amygdala is an auditable state-retrieval mechanism. The paper's novelty is decomposability and failure-regime explanation, not leaderboard dominance.

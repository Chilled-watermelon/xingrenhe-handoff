# 2026-05-17 Six-Issue Scientist Resolution Plan

Purpose: respond to the six core attacks from
`reviews/mock_reviews/mock_round_19_2026_05_17_chief_ac_brutal_review.md` as a
scientist, not by weakening the paper, but by adding auditable evidence,
mechanism clarity, and sharper theory boundaries.

## 1. "Composite reranker" novelty attack

Scientific solution: show an actual mechanism trace, not just aggregate numbers.

Implemented evidence:

- Artifact: `data/ablation/longmemeval_mechanism_case_candidates_2026-05-17.json`
- Main case: "What size is my new Samsung TV?"
- PPR R@4: `0.0`
- Amygdala R@4: `1.0`
- Removing value / retention / graph each drops R@4 from `1.0` to `0.5`
- Gold memories: `evt_1233`, `evt_1469`

Acceptance metric:

- At least one PPR-miss / Amygdala-hit trace with real IDs and module drops.
- Reviewer can inspect the JSON artifact and verify top-4 lists.

## 2. LLM-judged value leakage risk

Scientific solution: prove the value scorer input is memory-only and query-blind.

Implemented evidence:

- Prompt template in `experiments/build_longmemeval_snapshot_v3_llm_judged.py`
  contains only generic instructions plus `SNIPPET`.
- Prompt hash: `456a4effc462`
- Appendix already states no test question, answer, gold support, or retrieval
  results are included.
- Main-text footnote now explicitly states the value call contains only the
  memory snippet, not question/answer/gold IDs/retrieved candidates.

Acceptance metric:

- Main text contains memory-only leakage-control statement.
- Prompt artifact can be inspected directly.

## 3. `postgt` protocol suspicion

Scientific solution: treat `postgt` as the reference protocol and `loose GT` as a
diagnostic precision-coverage setting, not a hidden failed result.

Implemented evidence:

- Introduction and Related Work already name `loose GT` before experiments.
- Appendix B gives loose-vs-postgt protocol delta.

Acceptance metric:

- `loose GT` appears in the main text before the experiment section.
- Appendix retains exact protocol explanation and numbers.

## 4. Mem0 statistical tie

Scientific solution: do not pretend to beat Mem0. Reframe the contribution as
mechanism decomposability, auditability, and no retrieval-time LLM calls.

Implemented evidence:

- Appendix table `tab:mem0-positioning` compares R@4, ingest cost,
  retrieval-time LLM cost, and mechanism ablations.
- Text explicitly says this is not a Mem0 defeat.

Acceptance metric:

- Table has at least R@4, cost, and ablation columns.
- Text says statistically tied / not a Mem0 defeat.

## 5. Revision null contribution

Scientific solution: keep revision as a future-state contradiction-maintenance
hook only; do not let it define the main contribution.

Implemented status:

- Main text already says revision is optional/provisional and not a headline
  ranking contributor.
- No new dynamic-update claim is added because no large cached contradiction
  benchmark is available.

Acceptance metric:

- Contribution and limitations keep provisional wording.
- No main table claim treats revision as a core performance driver.

## 6. Low absolute downstream EM/F1

Scientific solution: make the fixed-answer result a controlled transfer test,
not an end-to-end QA claim.

Implemented evidence:

- Main text now says absolute EM/F1 remains low.
- It keeps the improvement and insufficient-rate drop as scoped transfer
  evidence under fixed top-4 contexts and one answer model.

Acceptance metric:

- Main text reports EM/F1 and insufficient rate together.
- No generated-answer leaderboard claim appears.

## Current Expected Review Effect

These fixes are designed to move the harsh-review failure mode from:

> "interesting benchmark-tailored reranker"

to:

> "auditable value-governed memory mechanism with honest boundaries and concrete
> per-query evidence."

Remaining non-scientific task: final human portal checks.


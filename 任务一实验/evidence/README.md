# Evidence Directory

This directory is the submission-facing evidence layer. It should answer:
which claim is being made, where it appears in the paper, and which artifact
supports it.

## Key Files

| File / Directory | Purpose |
|---|---|
| `audits/traceability_round_1.md` | Claim-to-evidence map for the active manuscript. |
| `audits/current_state_blocker_map.md` | Reviewer-risk map for K23/K50/K52/K12/K13. |
| `audits/final_submission_qa.md` | Latest build, grep, bibliography, and residual-risk snapshot. |
| `citation_audit/citations_verified.md` | Citation verification notes. |
| `raw_results/` | Reserved for small copied raw artifacts if needed for final packaging. |
| `experiments/` | Submission-facing experiment summaries or lightweight wrappers. |

## Raw Artifact Policy

Large raw outputs remain in `../data/` to avoid duplication and broken scripts.
When a paper number depends on a raw output, enter the exact path in
`audits/traceability_round_1.md`.

## Current High-Risk Evidence Boundaries

- Strict NV-Embed-v2 same-runner retest is complete for MuSiQue, 2Wiki, and
  Hotpot; it closes the weak-embedder concern but is still framed as a
  same-runner stress test, not a published HippoRAG2 implementation clone.
- N=500 LongMemEval supports overall Amygdala-vs-PPR robustness, not replacement of
  the N=100 mechanism ablation table.
- PropRAG evidence is a boundary-setting multi-hop QA audit, not evidence that
  Amygdala dominates graph-RAG on MuSiQue.
- Fixed-generator answer transfer is positive at N=100 but scoped to frozen
  top-4 contexts and one answer model, not a generation leaderboard claim.

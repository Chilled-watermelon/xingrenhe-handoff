# Overnight 8h Acceptance Plan

Date: 2026-05-12
Target: EMNLP 2026, stable 4/5 and push toward 5/5.

## Current State

- V14 local manuscript package is compiled and QA-clean:
  - `paper/main.pdf`: 20 pages.
  - `paper/main_review.pdf`: 10 pages.
  - Critical LaTeX checks are clean for fatal errors, undefined citations,
    undefined references, overfull hboxes, and rerun-required warnings.
- Mock Round 10 estimates Overall 4.04/5: low accept but still fragile.
- The main remaining reviewer lever was strict HippoRAG2-stack fairness:
  `nvidia/NV-Embed-v2` + cached GPT-OpenIE same-runner results. This overnight
  run has now completed on MuSiQue, 2WikiMultihopQA, and HotpotQA, and all three
  pass `gate-deltas`.
- Heavy jobs must stay remote. No local embedding/model-heavy experiment should
  run on the Cursor workstation.

## Overnight Engineering Workflow

1. Remote full MuSiQue strict-NV run completed successfully and produced
   `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json`.
2. Remote watchdog is deployed at `scripts/overnight_nv_watchdog.sh`.
   It waits for:
   `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json`.
3. When the MuSiQue JSON appears, the watchdog runs:

```bash
experiments/summarize_official_bench.py \
  --gate-deltas \
  --datasets musique \
  --eval-suffix _NV-Embed-v2_full_musique \
  --require-embedder nvidia/NV-Embed-v2 \
  --no-prefer-remote
```

4. MuSiQue passed `gate-deltas`, so the watchdog launched strict-NV overnight
   rows for `2wikimultihopqa hotpotqa` using the same low-memory `auto-map`
   path. Both rows completed and passed gate checks.
5. If MuSiQue fails gate-deltas, do not launch the next rows. Treat it as a
   scientific boundary, update the manuscript claim boundary, and preserve all
   logs/artifacts for reviewer honesty.

## Overnight Reviewer Workflow

- Treat V14 as the currently reviewable package.
- Do not claim strict NV success until JSON exists and passes gate checks.
- Morning acceptance gate:
  - MuSiQue, 2Wiki, and Hotpot strict-NV rows all passed, so prepare V15 with a
    real strict-NV trio result row.
  - The failure branch is no longer active for this run, but keep the boundary
    rule for future retests.

## Overnight Scientist/Writing Workflow

- Keep the central theory unchanged:
  value-governed memory is supported by LongMemEval/postgt; public multi-hop
  tests retrieval fidelity rather than personal value scoring.
- Keep revision demoted:
  cosine sweep and NLI replacement both fail conventional significance, so
  revision is a provisional safety mechanism.
- Keep answerability scoped:
  the API-free audit supports answer-bearing context, not generated-answer F1/EM.
- Keep MemoryOS scoped:
  MemoryOS is an architecture-boundary result for atomic particle recall, not a
  general defeat of MemoryOS on conversational-memory tasks.

## Morning验收清单

- [x] Confirm MuSiQue strict-NV eval JSON exists or identify failure log.
- [x] Run/inspect gate-deltas for MuSiQue strict NV.
- [x] If passed, confirm whether `2wikimultihopqa` and `hotpotqa` strict-NV rows
  started under `_NV-Embed-v2_overnight`.
- [x] Sync completed remote JSON/logs back into local evidence paths.
- [x] Update `paper/main.tex`, Appendix Table 5, `reviewer_dashboard.md`,
  `traceability_round_1.md`, and `final_submission_qa.md`.
- [ ] Recompile `main.pdf` and `main_review.pdf`.
- [ ] Write Mock Round 11 with a strict reviewer score:
  - Stable 4+: MuSiQue passes and wording is clear.
  - Stronger 4 / possible 5: all three strict-NV rows pass plus no new claim
    overreach.
  - Boundary case: MuSiQue fails, but failure is documented and claim boundary
    is made explicit.

## Expected Morning Decision

- Best case: strict-NV MuSiQue, 2Wiki, and Hotpot all passed. V15 becomes a
  materially stronger 4+ package and should be re-scored in Mock Round 11.
- Middle case: no longer applicable after the completed strict-NV trio.
- Hard case: MuSiQue fails. V15 should not chase a hidden win; it should convert
  the result into a reviewer-facing boundary and keep the paper honest.

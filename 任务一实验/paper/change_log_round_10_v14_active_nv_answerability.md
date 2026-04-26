# Change Log Round 10: V14 Active-NV And Answerability Update

Date: 2026-05-12
Manuscript: `paper/main.tex`

## Changes

- Added an API-free LongMemEval answer-bearing context audit. HDMM top-4
  contexts contain the gold answer string in 0.290 of questions, compared with
  PPR 0.180 and H2-proxy 0.190. The manuscript frames this only as
  answerability support, not generated-answer F1/EM.
- Removed stale strict-NV blocker wording from the manuscript. The strict
  `NV-Embed-v2` retest is now described as an active low-memory
  multi-GPU/offload run, with no claim made until full JSONs are gate-checked.
- Updated Appendix Table `tab:evidence-boundary` so the strict-NV row says the
  engineering smoke passed and full MuSiQue is running, instead of calling it
  hardware-blocked.
- Updated current traceability, checklist, dashboard, attack-list, final-QA, and
  figure-prompt files to match the active-run state.
- Removed failed downstream answer-generation outputs that had been polluted by
  API quota failures and would have incorrectly implied zero answer quality.

## Verification

- `paper/main.tex` and `paper/main_review.tex` both recompiled successfully.
- Critical LaTeX log grep is clean for fatal errors, undefined citations,
  undefined references, overfull hboxes, and rerun-required warnings.
- Linter diagnostics are clean for edited manuscript and audit files.
- Strict NV full MuSiQue remote run is still active; latest observed phase is
  phrase embedding, with steady progress and no OOM in the log.

## Remaining Risk

- The strict `NV-Embed-v2` row is not yet a result. V14 should be recompiled
  again after the full MuSiQue run finishes and after any 2Wiki/Hotpot extension
  decision is made.

# Mock Review Round 4: RAR Evidence Hardening

Date: 2026-05-12
Manuscript: `paper/main.tex` / RAR-enhanced working package

## Summary Verdict

This round directly addresses the user's concern that the previous package had
too little experimental depth. The paper no longer relies on a single
LongMemEval aggregate and a mechanism table alone: it now adds RAR-style
evidence for stability across seeds, task-type coverage, and non-Recall ranking
metrics, with generated audit artifacts and traceability entries.

The evidence chain is meaningfully stronger, but the paper is not yet an
unquestionable accept. The strict HippoRAG2 `NV-Embed-v2` same-runner retest is
still absent, so Meaningful Comparison remains capped.

## Scores

| Criterion | Round 3 | Round 4 | Reason |
|---|---:|---:|---|
| Soundness | 3.3 | 3.55 | LongMemEval gains are now backed by multiseed, task split, MRR/nDCG, and postgt consistency audits rather than a single aggregate story. |
| Meaningful Comparison | 3.0 | 3.1 | More honest positioning and stronger Mem0/PropRAG boundary, but strict NV-Embed-v2 retest is still missing. |
| Reproducibility | 3.5 | 3.75 | New artifacts are script-generated: `longmemeval_multiseed_2026-05-12.md`, `longmemeval_ndcg_mrr_2026-05-12.md`, `longmemeval_5task_split_2026-05-12.md`. |
| Substance | 3.2 | 3.55 | Experiments now answer "is it stable?", "which task benefits?", and "is it recall-only?" |
| Overall | 3.2 | 3.45 | The package is now high-borderline / weak-accept-adjacent; final jump requires strict comparison or packaging excellence. |

## Findings Addressed In This Iteration

1. **Single-aggregate weakness reduced.** A 5-seed LongMemEval stability audit
   reports mean `delta_r4 = +0.224` with 95% CI `[+0.207,+0.237]`, making the
   gain harder to dismiss as a lucky sample.

2. **Recall-only critique reduced.** The main `gamma=8` setting now has MRR@4
   and nDCG@4 evidence: PPR `0.254/0.155` versus HDMM `0.617/0.411`; a
   Gemini-3-Pro judge replication remains close at `0.602/0.399`.

3. **Task coverage clarified.** The LongMemEval task split shows positive R@4
   deltas across the main buckets: knowledge-update, multi-session,
   single-session-user, single-session-preference, and temporal-reasoning. The
   tiny single-session-assistant bucket is correctly treated as diagnostic.

4. **Traceability strengthened.** `traceability_round_1.md`, the submission
   checklist, dashboard, and final QA snapshot now point to the new artifacts.

## Still-Open Reviewer Attacks

- **K23 remains the largest blocker.** The paper still lacks a strict local
  reproduction of the published HippoRAG2 `NV-Embed-v2` stack.
- **Page-limit packaging remains unresolved.** The paper compiles, but final
  EMNLP packaging still needs appendix/supplement separation.
- **Revision remains provisional.** The transparency is good, but the revision
  mechanism is not yet a strong positive contributor.

## Next Highest-ROI Iteration

The next real score increase should be either:

- strict `NV-Embed-v2` / GPT-OpenIE same-runner retest for K23, if hardware is
  available; or
- final EMNLP page-limit/supplement packaging plus one cold visual review to
  prevent strong experiments from being buried in an overlong appendix.

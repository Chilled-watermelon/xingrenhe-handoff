# Mock Review Round 5: Strict Consistency and K23 Execution

Date: 2026-05-12
Manuscript: `paper/main.tex`

## Summary Verdict

This round is a stricter cold-review pass over the RAR-enhanced manuscript. The
main new issue was not another missing LongMemEval analysis, but a Soundness
consistency defect: the method section described the revision trigger as a
lightweight NLI / prompted LLM judge, while the experiments and appendix report
the default as a cosine-conflict trigger and NLI as a diagnostic replacement.
That mismatch would look like a protocol error to a careful reviewer.

The second issue is K23: the paper is honest about the missing strict
HippoRAG2-stack reproduction, but honesty alone can still read as incomplete.
This round adds a command-level execution pack for the remaining bge-m3 and
NV-Embed-v2 stronger-embedder rows so the limitation is operational, not vague.

## Scores

| Criterion | Round 4 | Round 5 | Reason |
|---|---:|---:|---|
| Soundness | 3.55 | 3.65 | Method / experiment / appendix revision-trigger wording is now consistent. |
| Meaningful Comparison | 3.10 | 3.20 | K23 remains incomplete, but the strict retest is now specified with exact commands, expected files, and gates. |
| Reproducibility | 3.75 | 3.85 | Added `k23_strict_retest_execution_pack_2026-05-12.md` and traceability hooks. |
| Substance | 3.55 | 3.58 | No new result table, but the experimental package is cleaner and less internally attackable. |
| Overall | 3.45 | 3.52 | Crosses the weak-accept boundary in this mock, while still depending on page packaging and eventual strict retest for confidence. |

## Findings Addressed

1. **Revision detector protocol mismatch fixed.** The method section now states
   that the main experiments use the conservative cosine-conflict trigger
   (`tau_conflict=0.5`) and that the NLI cross-encoder is an appendix diagnostic.

2. **K23 limitation made executable.** `docs/rebuttal/musique/k23_strict_retest_execution_pack_2026-05-12.md`
   lists the current bge-m3 MuSiQue evidence, missing 2Wiki/Hotpot stronger
   rows, exact `run_all_bench.sh` commands, expected output paths, and acceptance
   gates.

3. **Traceability updated.** `traceability_round_1.md` now distinguishes
   completed bge-m3 MuSiQue evidence from incomplete trio-wide bge-m3 /
   NV-Embed-v2 rows.

## Still-Open Reviewer Attacks

- **Strict NV-Embed-v2 same-runner comparison is still missing.** The execution
  pack helps reproducibility but does not substitute for completed numbers.
- **The PDF is still 21 pages including appendix.** A final supplement split is
  required before submission packaging can be considered strong.
- **Revision is still provisional.** Wording is now consistent, but the module
  remains a future-work mechanism rather than a positive empirical contributor.

## Next Highest-ROI Step

Run the bge-m3 rows for `2WikiMultihopQA` and `HotpotQA` if local runtime is
acceptable; otherwise do the page-limit / supplement split so the stronger
evidence is visible within the review-page budget.

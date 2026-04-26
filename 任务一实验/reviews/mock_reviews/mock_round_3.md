# Mock Review Round 3

Date: 2026-05-12
Manuscript: `paper/main.tex` / `paper/main.pdf`

## Summary Verdict

This round improves the draft by fixing several high-trust internal consistency
issues rather than adding speculative claims. The biggest gains are in
Soundness and Reproducibility: Mem0 is now consistently described as
`infer=True` in the main table, the multi-hop block no longer attributes static
`m=0, v=1` gains to value governance, and the traceability audit no longer
lists an already-fixed bibliography risk.

## Scores

| Criterion | Before this round | After this round | Reason |
|---|---:|---:|---|
| Soundness | 3.0 | 3.3 | Removed contradictory Mem0 table note and fixed active/inactive mechanism wording. |
| Meaningful Comparison | 2.8 | 3.0 | Same-runner multi-hop framing is more precise; still limited by absent strict NV-Embed-v2 retest. |
| Reproducibility | 3.2 | 3.5 | Bibliography and traceability are cleaner; Mem0 protocol is now consistent across table/caption/appendix. |
| Substance | 3.1 | 3.2 | Claims are narrower but more credible. |
| Overall | 3.0 | 3.2 | The paper is closer to borderline-accept territory, but final page packaging and one strict comparison decision remain open. |

## Findings Addressed In This Iteration

1. **Mem0 contradiction fixed.** The memory-family caption previously said the
   Mem0 column was `infer=False` while the footnote and appendix described
   `infer=True`. This would have looked like a protocol error. The caption now
   matches the headline `infer=True` row and points vector-only to sensitivity.

2. **Multi-hop mechanism attribution narrowed.** The discussion previously
   called the static multi-hop gain an integration of a "value-aware retrieval
   score" even though `m=0, v=1` makes the value-governed path inactive. This
   now reads as geometry/dense scoring plus proxy-style seeding under the same
   runner.

3. **PropRAG limitation wording fixed.** The limitations section previously
   said `m=0, v=1` was "by-design active"; it now correctly says the
   value-governed path is inactive in that protocol.

4. **Traceability stale risk removed.** The audit still claimed the bibliography
   had `Anonymous` entries after they had been fixed. It now records the risk as
   closed.

## Still-Open Reviewer Attacks

- **K23 remains the main blocker.** The paper is honest about not reproducing
  the NV-Embed-v2 stack, but a reviewer can still demand a strict comparison.
- **Page-limit packaging is unresolved.** The current review PDF is 20 pages
  including appendix; final EMNLP packaging needs a supplement split.
- **K52 may still look tuned.** The annotation-availability rule is present,
  but a skeptical reviewer may still see query-aware LaMP-QA as bench-specific.

## Next Highest-ROI Iteration

The next real score jump is unlikely to come from more wording polish. It should
come from either (i) a strict NV-Embed-v2 / stronger-embedder retest if hardware
is available, or (ii) a final page-limit/supplement split plus one more cold
mock review focused only on K23 and K52.

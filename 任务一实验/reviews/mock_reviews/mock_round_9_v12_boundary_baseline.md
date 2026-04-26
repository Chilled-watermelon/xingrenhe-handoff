# Mock Review Round 9: V12 Boundary Baseline And Figure Strategy

Date: 2026-05-12
Manuscript: `paper/main.tex`

## Summary Verdict

V12 adds one useful score-improving piece without pretending it is a new
headline win: an already-run MemoryOS result is integrated as an appendix
architecture-boundary check, with a fresh paired-bootstrap audit against HDMM.
This strengthens the evidence chain because the paper now shows positive
results, ties, negative/boundary results, and hardware-blocked results in a
traceable way.

The result should not be moved into the main table. MemoryOS is designed around
hierarchical conversational memory, and the LongMemEval particle-ID protocol is
an atomic recall task where MemoryOS strips or summarizes away identifiers.
Framing it as a boundary check is scientifically safer and more persuasive than
claiming a generic win over MemoryOS.

## Incremental Evidence

- MemoryOS on LongMemEval(postgt, n=100): R@2/R@4 = 0.029/0.041.
- HDMM on the same snapshot and gold mapping: R@2/R@4 = 0.265/0.358.
- Paired bootstrap HDMM - MemoryOS: +0.236 R@2, 95% CI [+0.185,+0.288]; +0.317 R@4, 95% CI [+0.258,+0.378]; both p < 1e-4.
- Interpretation: architectural mismatch for MemoryOS on atomic particle recall, not a claim that MemoryOS is weak on its native conversational-memory setting.

## Scores

| Criterion | Round 8 | Round 9 | Reason |
|---|---:|---:|---|
| Soundness | 3.82 | 3.88 | Boundary framing is more honest and removes a stale "queued" statement. |
| Meaningful Comparison | 3.50 | 3.58 | Adds a second memory-system baseline boundary beyond Mem0, without unfair main-table promotion. |
| Reproducibility | 4.05 | 4.10 | New bootstrap artifact and traceability entry make MemoryOS auditable. |
| Substance | 3.78 | 3.86 | Evidence chain now includes positive, tied, negative, and blocked outcomes. |
| Overall | 3.86 | 3.94 | Very close to weak accept / low accept. Reliable 4+ still likely requires either strict NV-Embed-v2 hardware or final figure polish that makes the scoped claims instantly legible. |

## Next Score Lever

The highest-ROI next step is not another local experiment. It is to generate
Figure 5 from `figures/prompts/figure_prompt_package.md`: the evidence boundary
matrix. If that figure lands cleanly, it can plausibly move the reviewer from
"this is complicated and caveated" to "this is honest, complete, and
well-scoped."

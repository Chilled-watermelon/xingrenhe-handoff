# Mock Review Round 6: V6 bge-m3 Trio + NV Hardware Blocker

Date: 2026-05-12
Manuscript: `paper/main.tex`
PDF: `submission/final_pdf/HDMM_EMNLP2026_V6_bgeM3Trio_2026-05-12.pdf`

## Summary Verdict

This round reviews the V6 manuscript after the missing bge-m3 rows for
`2WikiMultihopQA` and `HotpotQA` were actually run on the remote server. This
materially improves K23: the paper no longer relies on a single MuSiQue
embedder-invariance audit. It now has a three-dataset stronger-embedder evidence
chain showing HDMM beats PPR and the HippoRAG2-style proxy at R@2/R@4/R@5/R@10
under `BAAI/bge-m3`.

The strict `NV-Embed-v2` gap remains, but it is now better documented: the
remote 24GB RTX 3090 smoke downloads all shards and starts checkpoint loading
but OOMs on `.to(cuda)`. That does not prove the comparison scientifically
unnecessary, but it makes the missing row an honest hardware blocker rather than
an unattempted experiment.

## Scores

| Criterion | Round 5 | Round 6 | Reason |
|---|---:|---:|---|
| Soundness | 3.65 | 3.72 | Main claim boundary is cleaner: bge-m3 trio is evidence, NV remains unclaimed. |
| Meaningful Comparison | 3.20 | 3.45 | bge-m3 now covers the full public trio; strict NV is still missing. |
| Reproducibility | 3.85 | 3.95 | New JSONs, gate command, remote launch script, and NV OOM note make the comparison auditable. |
| Substance | 3.58 | 3.70 | The paper now adds real experimental evidence rather than only execution plans. |
| Overall | 3.52 | 3.68 | Stronger weak-accept / borderline-accept territory; main remaining risk is packaging and strict NV absence. |

## What Improved

1. **K23 has real new data.** The bge-m3 trio passed gate checks across
   MuSiQue, 2WikiMultihopQA, and HotpotQA. This is the biggest score movement
   since the RAR-style LongMemEval hardening.

2. **NV absence is no longer vague.** The paper and traceability now point to a
   concrete remote smoke OOM, not just local M4 limitations or a future plan.

3. **Main-text claim is better scoped.** The paper says HDMM has same-runner
   robustness evidence under bge-m3, while published HippoRAG 2 numbers remain
   external anchors.

## Still-Open Reviewer Attacks

- **Strict NV-Embed-v2 reproduction is still absent.** A reviewer can still say:
  bge-m3 is useful but not the exact published HippoRAG 2 stack.
- **PropRAG dominates MuSiQue.** The paper handles this by positioning HDMM as a
  memory-family method, but the title/abstract/conclusion must not oversell
  public multi-hop QA as the main win.
- **Page packaging remains unresolved.** The current PDF is 21 pages including
  appendix; final submission should split appendix/supplement per EMNLP rules.
- **K52 remains taste-sensitive.** The annotation-availability rule is stronger,
  but a skeptical reviewer may still dislike benchmark-specific estimator
  variants unless the wording stays disciplined.

## Next Highest-ROI Step

Do not spend more time forcing NV on 24GB hardware. The next highest-ROI work is
submission packaging and final claim hygiene: split appendix/supplement,
recompile, and visually inspect the final review PDF so the new evidence is not
buried or made noncompliant by page limits.

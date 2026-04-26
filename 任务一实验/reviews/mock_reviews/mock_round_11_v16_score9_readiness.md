# Mock Round 11 — V16 Score-9 Readiness

Date: 2026-05-13

Reviewer stance: strict but non-hostile EMNLP reviewer after V16 updates. This review assumes the current manuscript includes strict-NV full-trio evidence, strong baseline boundary documentation, fixed-generator downstream answer transfer, mechanism-case audit, and command-level reproduction pack.

## Overall Score

Estimated overall: **4.62 / 5** on the ARR-style 5-point scale, approximately **8.8 / 10** internal score after thesis-compression edits.

Decision tendency: **accept / near-strong accept**, with the remaining gap to a clean 9/10 mostly in final polish, figure quality, and reviewer tolerance for scoped claims.

## Why The Score Improved

### Meaningful Comparison

Status: **strong**.

The previous strawman-baseline attack is now mostly closed. The paper no longer rests on MiniLM-only comparisons: bge-m3 trio, strict `NV-Embed-v2` trio, PropRAG boundary, Mem0 tie, and MemoryOS boundary are all documented. The strict-NV trio passes gate-deltas and secondary bootstrap in all 24 checked cells. The remaining risk is only scope wording: the manuscript must keep saying "same-runner strict embedder retest" rather than "we reproduce published HippoRAG2".

### Downstream Utility

Status: **materially stronger**.

The new fixed-generator N=100 answer audit addresses the key reviewer question "does retrieval help answers?" Under frozen top-4 contexts and sanitized scoring, HDMM improves EM/F1 over both PPR and H2-proxy and reduces insufficient answers. This is enough to support transfer, but not enough for a generation leaderboard claim. The manuscript handles this correctly if it keeps the result scoped.

### Mechanism

Status: **stronger after thesis compression**.

LongMemEval remains the main causal/mechanism block because value, retention, and geometry are active and ablated. The manuscript now repeats the same memorable thesis across abstract, introduction, and conclusion: value decides what survives, time decides what remains salient, and geometry decides what is reachable. The strict-NV mechanism case audit adds a qualitative explanation layer: sampled HDMM wins mostly come from earlier gold hits, with H2 boundary cases retained.

### Reproducibility

Status: **strong**.

The command-level strict-NV reproduction pack, local verifier scripts, table verifier, checksums, and traceability map make the result much easier to trust. This is now above the usual submission standard.

## Remaining Deductions

1. **The method/result split is still complex.** Multi-hop is geometry/retrieval-fidelity evidence; LongMemEval is value-governed mechanism evidence; answer audit is scoped transfer evidence. This is correct but cognitively heavy.
2. **Revision remains a negative component.** The paper handles this honestly, but a reviewer may still wonder why it appears in the framework unless it is consistently called a safety extension.
3. **Generated-answer audit is promising but scoped.** The result is positive, but it uses one answer model, top-4 contexts, and sanitized scoring. It should stay as support, not a headline claim.
4. **Final figure quality still matters.** The evidence is strong enough; a weak figure package could still lower perceived clarity.

## Attack Status After V16

| Attack | Status | Reason |
|---|---|---|
| K23 strawman baseline | largely closed | strict NV full trio + bge-m3 + external anchors + PropRAG boundary |
| K14 retrieval vs answer quality | largely closed | N=100 fixed-generator audit positive under sanitized scoring |
| K52 value estimator choice | mostly closed | annotation-availability rule and cross-family agreement are in appendix |
| K13 N=100 fragility | mostly closed | N=500 robustness + five-seed stability + task split |
| K12 revision null | bounded | honest demotion to provisional safety extension |
| Packaging/page risk | low | builds cleanly and review/full split exists |

## What Would Push To 9/10

No new heavy experiment is required for the next gain. The highest-return work is final presentation:

1. Keep the one-sentence thesis visible in the abstract, introduction, and conclusion.
2. Ensure every mention of revision says "provisional safety extension" or equivalent.
3. Use the evidence-boundary matrix as the canonical map from claim to artifact.
4. Make the final figures/captions explain the evidence chain without requiring readers to inspect every appendix.

## Final Readiness Verdict

Current package is **very close to 9/10**, around **8.8/10** internally. It is no longer missing a core experiment. The remaining path to 9 is final presentation quality: figure clarity, caption discipline, and one last cold read for scope drift.


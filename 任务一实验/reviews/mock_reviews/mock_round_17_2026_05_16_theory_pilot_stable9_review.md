# Mock Round 17 — Fresh Review After Theory-Prediction Pilot

Date: 2026-05-16

Reviewer stance: independent strict EMNLP reviewer, cold-started from the current
paper package. This review ignores all previous work history and scores only the
visible manuscript, Figure 1, appendix evidence, and current claim scope.

## Score

Estimated overall: **4.55--4.70 / 5**.

Internal 10-point interpretation: **8.9--9.1 / 10**.

Decision tendency: **Accept / near-strong accept boundary**.

## Why The Score Crosses The 9-Point Boundary

### 1. The method now has a visible architecture

Figure 1 materially improves first-pass comprehension. The paper no longer asks
the reviewer to infer the system from dense prose. It shows the retrieval failure
case, salience-gated memory architecture, and retrieval computation in one place.

### 2. The theory is now testable, not merely decorative

The design principle---expected contextual utility under temporal drift and graph
reachability---is now tied to falsifiable predictions. The paper does not merely
state that value/time/geometry are useful; it tests where the gain should
concentrate.

### 3. The strongest prediction is empirically supported

The cached LongMemEval theory-prediction audit shows that the gain concentrates
in value-decoupled PPR-miss cases: mean `Delta R@4 = +0.333` on the predicted
bucket (`n=60`) versus `+0.023` elsewhere. This directly supports the paper's
central failure-mode claim.

### 4. The paper does not overclaim mixed evidence

The temporal and graph-path probes are explicitly reported as mixed diagnostics,
not headline claims. This improves trust. A weaker paper would overstate all
probes; this version keeps the positive theory result and narrows the rest.

### 5. Comparison fairness is defensible

The paper keeps HippoRAG2 published cells as external anchors, uses same-runner
PPR/H2-proxy comparisons, includes strict NV stress tests, and reports PropRAG
and MemoryOS boundaries. This substantially reduces the "strawman baseline"
attack.

## Remaining Non-Fatal Risks

1. **Figure polish.** Figure 1 is useful and directionally good, but formula
   typography should be manually checked before final submission.

2. **Theory ceiling.** The paper is not a theorem-heavy theory paper. Its theory
   is best understood as a falsifiable mechanism framing backed by empirical
   audits.

3. **Portal logistics.** Final ARR/EMNLP submission settings, author reviewer
   registration, conflicts, and supplementary uploads still require human
   confirmation.

## Final Fresh-Reviewer Judgment

This is now a credible EMNLP submission package. The central novelty is not just
"another graph-RAG variant"; it is a value-conditioned memory-availability view
with a visible architecture, strong LongMemEval mechanism evidence, careful
baseline positioning, and an honest boundary matrix.

I would score this as a clear accept-leaning paper. It is not flawless, but the
remaining issues are polishing and submission-readiness risks rather than
scientific blockers.


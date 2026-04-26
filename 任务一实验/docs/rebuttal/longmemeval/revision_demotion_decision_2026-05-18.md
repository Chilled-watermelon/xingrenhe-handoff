# Revision Demotion Decision

## Decision

Do not promote evidence-triggered revision as a headline Amygdala mechanism in the current EMNLP submission.

The scientifically strongest version of the paper should present revision as a provisional safety hook for persistent contradiction state, not as a demonstrated ranking contributor.

## Evidence

- Headline `LongMemEval(postgt)` ablation already shows near-zero isolated contribution from revision.
- Cosine revision sweep across `tau_conflict in {0.30, 0.40, 0.50, 0.60, 0.70}` and reset variants finds only one marginal cell, `tau=0.30, r_new_reset=0.10`, with paired-bootstrap `p=0.066`, not below the conventional `p<0.05` threshold.
- NLI cross-encoder replacement is null in the current n=100 setting: v-boost-only `p=1.000`; step-2 reset variant `p=0.461`.
- The current benchmarks are retrieval benchmarks, not a dedicated dynamic-update benchmark where contradiction-state maintenance can be cleanly measured.

## Manuscript Action

- Keep the abstract and contributions framed around three persistent ingredients: value, retention, and geometry.
- Keep revision visually and rhetorically secondary: "provisional safety mechanism", "not a headline-ranking contributor".
- Do not add a new dynamic-update claim unless a 20--50 example update pilot is constructed and passes a dedicated corrected-support metric.

## Reviewer-Facing Claim

If challenged, the honest answer is:

> Revision is included because persistent memory systems need a place to maintain contradiction state, but the current paper does not claim that this hook explains the headline Recall@k gains. The demonstrated mechanism is value-governed retention and geometry-aware retrieval under value-decoupled PPR-miss regimes.

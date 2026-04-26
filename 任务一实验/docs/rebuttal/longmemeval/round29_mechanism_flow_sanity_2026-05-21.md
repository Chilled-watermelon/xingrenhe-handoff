# Round 29 Amygdala Mechanism-flow Sanity

## Decision

The cached LongMemEval traces support the current single-track story: value is not added as a final score feature. It first changes the retention radius, and the implemented headline score reads the resulting availability through the geodesic distance.

## Component Flow Summary

| candidate group | n | mean value m | mean retention r | mean geodesic distance | mean dense cosine |
|---|---:|---:|---:|---:|---:|
| gold supports | 8 | 0.869 | 0.156 | 0.774 | 0.368 |
| PPR top-4 confounders | 12 | 0.075 | 0.927 | 2.579 | 0.217 |
| high-value non-gold local candidates | 5 | 0.660 | 0.156 | 0.819 | 0.240 |

Interpretation: the PPR confounders can have non-trivial dense cosine, but their low value leaves retention near the boundary (`r≈0.927` on average) and produces high geodesic distances. Gold supports have high value, low retention radius (`r≈0.156`), and low geodesic distance. This is the reviewer-facing evidence that Amygdala is a memory-state availability mechanism rather than an additive composite reranker.

Source: `data/ablation/longmemeval_score_trace_casebook_2026-05-18.json`

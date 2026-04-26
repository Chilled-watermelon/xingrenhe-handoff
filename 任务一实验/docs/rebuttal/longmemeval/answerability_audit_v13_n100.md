# LongMemEval Answer-Bearing Context Audit

> API-free proxy for downstream answerability: whether the gold answer string appears in retrieved top-k snippets.

## Aggregate

| System | Answer-context rate | n |
|---|---:|---:|
| `ppr` | 0.180 | 100 |
| `proxy` | 0.190 | 100 |
| `hdmm` | 0.290 | 100 |

## HDMM Delta

- vs `ppr`: +0.110
- vs `proxy`: +0.100

## By Question Type

| Question type | PPR | H2-proxy | HDMM | n |
|---|---:|---:|---:|---:|
| `unknown` | 0.180 | 0.190 | 0.290 | 100 |

## Reading

- This is not an answer-generation metric; it only checks whether retrieved snippets expose the answer string.
- Positive HDMM deltas support downstream answerability; negative or tied deltas should be treated as a claim boundary.

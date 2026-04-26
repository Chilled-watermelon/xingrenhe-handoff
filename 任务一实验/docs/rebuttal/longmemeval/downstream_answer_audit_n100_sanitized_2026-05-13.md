# LongMemEval Downstream Answer Audit — Sanitized

> **Model**: `[L]gpt-5.4-medium`  
> **Question slice**: `100`  
> **Sanitizer**: `strip <think>...</think>; score last non-empty answer line`  
> **Predictions sanitized**: `154`

## Aggregate

| System | EM | F1 | INSUFFICIENT rate |
|---|---:|---:|---:|
| `ppr` | 0.030 | 0.060 | 0.770 |
| `proxy` | 0.060 | 0.093 | 0.730 |
| `hdmm` | 0.130 | 0.208 | 0.540 |

## HDMM Delta

- vs `ppr`: Δ EM = `+0.100`, Δ F1 = `+0.148`
- vs `proxy`: Δ EM = `+0.070`, Δ F1 = `+0.115`

## Reading

- This report is the preferred scoring view when raw generations contain `<think>` blocks.
- Raw generations remain in the JSON under `raw_prediction` for auditability.
- Promote only if sanitized results remain positive; otherwise report as a boundary.

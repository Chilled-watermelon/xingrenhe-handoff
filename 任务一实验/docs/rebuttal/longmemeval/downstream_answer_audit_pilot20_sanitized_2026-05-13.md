# LongMemEval Downstream Answer Audit — Sanitized

> **Model**: `[L]gpt-5.4-medium`  
> **Question slice**: `20`  
> **Sanitizer**: `strip <think>...</think>; score last non-empty answer line`  
> **Predictions sanitized**: `28`

## Aggregate

| System | EM | F1 | INSUFFICIENT rate |
|---|---:|---:|---:|
| `ppr` | 0.000 | 0.021 | 0.750 |
| `proxy` | 0.050 | 0.084 | 0.600 |
| `hdmm` | 0.100 | 0.210 | 0.400 |

## HDMM Delta

- vs `ppr`: Δ EM = `+0.100`, Δ F1 = `+0.189`
- vs `proxy`: Δ EM = `+0.050`, Δ F1 = `+0.126`

## Reading

- This report is the preferred scoring view when raw generations contain `<think>` blocks.
- Raw generations remain in the JSON under `raw_prediction` for auditability.
- Promote only if sanitized results remain positive; otherwise report as a boundary.

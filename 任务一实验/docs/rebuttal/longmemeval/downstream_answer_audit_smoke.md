# LongMemEval Downstream Answer Audit — v1

> **Model**: `[L]gpt-5.4-medium`  
> **Question slice**: `5`  
> **Purpose**: test whether HDMM's retrieval gains transfer to downstream answer quality under a fixed answer generator.

## Aggregate

| System | EM | F1 | INSUFFICIENT rate |
|---|---:|---:|---:|
| `ppr` | 0.000 | 0.000 | 1.000 |
| `proxy` | 0.000 | 0.000 | 1.000 |
| `hdmm` | 0.000 | 0.000 | 1.000 |

## HDMM Delta

- vs `ppr`: Δ EM = `+0.000`, Δ F1 = `+0.000`
- vs `proxy`: Δ EM = `+0.000`, Δ F1 = `+0.000`

## Reading

- `EM` is strict and will under-credit long-form preference answers.
- `F1` is the main downstream metric in this audit.
- `INSUFFICIENT rate` helps identify whether the retriever gives enough answer-bearing context to the same generator.

## By Question Type

| Question type | System | EM | F1 | n |
|---|---|---:|---:|---:|
| `knowledge-update` | `ppr` | 0.000 | 0.000 | 1 |
| `knowledge-update` | `proxy` | 0.000 | 0.000 | 1 |
| `knowledge-update` | `hdmm` | 0.000 | 0.000 | 1 |
| `multi-session` | `ppr` | 0.000 | 0.000 | 1 |
| `multi-session` | `proxy` | 0.000 | 0.000 | 1 |
| `multi-session` | `hdmm` | 0.000 | 0.000 | 1 |
| `single-session-preference` | `ppr` | 0.000 | 0.000 | 1 |
| `single-session-preference` | `proxy` | 0.000 | 0.000 | 1 |
| `single-session-preference` | `hdmm` | 0.000 | 0.000 | 1 |
| `single-session-user` | `ppr` | 0.000 | 0.000 | 2 |
| `single-session-user` | `proxy` | 0.000 | 0.000 | 2 |
| `single-session-user` | `hdmm` | 0.000 | 0.000 | 2 |

## Examples Where HDMM Helps Most vs PPR

- **Q**: For my daily commute, how much more expensive was the taxi ride compared to the train fare?
  - gold: `$6`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: How many sessions of the bereavement support group did I attend?
  - gold: `five`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: What type of action figure did I buy from a thrift store?
  - gold: `a blue Snaggletooth`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)

## Examples Where HDMM Hurts vs PPR

- **Q**: For my daily commute, how much more expensive was the taxi ride compared to the train fare?
  - gold: `$6`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: How many sessions of the bereavement support group did I attend?
  - gold: `five`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: What type of action figure did I buy from a thrift store?
  - gold: `a blue Snaggletooth`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)

## One-line Conclusion

Under the fixed answer model `[L]gpt-5.4-medium`, HDMM's retrieval gains do not cleanly translate into downstream answer gains: HDMM reaches EM=0.000, F1=0.000. This means the paper should not claim answer-level improvement from retrieval-only gains without qualification.


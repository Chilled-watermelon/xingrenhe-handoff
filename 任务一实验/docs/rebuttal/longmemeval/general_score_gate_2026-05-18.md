# General Score Gate — LongMemEval

## Decision

- Gate decision: `demote_general_formula`
- General score R@2/R@4: `0.114` / `0.168`
- Current S_LME headline R@2/R@4: `0.265` / `0.358`
- R@4 delta general - S_LME: `-0.190`

Interpretation: if the general score is materially below S_LME, the main paper should not present the general retained-graph score as the headline implementation.

## Variant Table

| variant | R@2 | R@4 |
|---|---:|---:|
| full | 0.114 | 0.168 |
| wo_value | 0.104 | 0.202 |
| wo_retention | 0.104 | 0.202 |
| wo_graph | 0.099 | 0.152 |

## Source

- JSON: `data/ablation/general_score_gate_longmemeval_2026-05-18.json`

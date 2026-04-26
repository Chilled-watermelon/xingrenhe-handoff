# Second-source Value-decoupled Failure Diagnostic

## Decision

- Selected support: `LaMP-QA` (`external_benchmark`)
- PPR R@4 / Amygdala R@4: `0.255` / `0.498`
- Delta R@4: `+0.243`
- PPR-miss + Amygdala-hit cases: `36`
- Strict value-decoupled recoveries: `14`

This is not a new benchmark claim. It is a second-source diagnostic showing that the same failure regime exists outside the current LongMemEval casebook.

## Source Summary

| source | kind | PPR R@4 | Amygdala R@4 | delta | PPR miss + Amygdala hit | strict value-decoupled |
|---|---|---:|---:|---:|---:|---:|
| LaMP-QA | external_benchmark | 0.255 | 0.498 | +0.243 | 36 | 14 |
| LoCoMo | external_benchmark | 0.078 | 0.076 | -0.001 | 14 | 13 |
| LongMemEval-question-type-heldout | heldout_style_split | 0.135 | 0.358 | +0.222 | 49 | 48 |

## Representative Examples

### Example 1

- Question: What to do if a police officer as oppressed you? Can you take revenge on him?
- PPR R@4 / Amygdala R@4: `0.000` / `0.500`
- Support value mean / PPR top-4 distractor value mean: `0.6` / `0.0`
- Value gap: `0.6`
- GT particles: `evt_0832, evt_0833`
- PPR top-4: `evt_0446, evt_0762, evt_0631, evt_0868`
- Amygdala top-4: `evt_0833, evt_0608, evt_0446, evt_0771`

### Example 2

- Question: Would an avel who visits the Kotel need to do an extra tearing?
- PPR R@4 / Amygdala R@4: `0.000` / `0.750`
- Support value mean / PPR top-4 distractor value mean: `0.4` / `0.0`
- Value gap: `0.4`
- GT particles: `evt_1063, evt_1064, evt_0194, evt_0232`
- PPR top-4: `evt_0041, evt_0040, evt_0292, evt_0950`
- Amygdala top-4: `evt_0194, evt_1064, evt_1042, evt_1063`

### Example 3

- Question: Does it take time for the brain to realize that you have eaten too much?
- PPR R@4 / Amygdala R@4: `0.000` / `0.500`
- Support value mean / PPR top-4 distractor value mean: `0.5` / `0.1`
- Value gap: `0.4`
- GT particles: `evt_0004, evt_0003`
- PPR top-4: `evt_0657, evt_0478, evt_0690, evt_0983`
- Amygdala top-4: `evt_0657, evt_0004, evt_0249, evt_0838`

## Files

- JSON: `data/ablation/second_source_value_decoupled_slice_2026-05-18.json`

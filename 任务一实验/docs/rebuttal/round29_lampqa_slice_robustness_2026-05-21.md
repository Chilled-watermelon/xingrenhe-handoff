# Round 29 LaMP-QA Slice Robustness Audit

## Decision

- Evaluated questions: `100`
- PPR R@4 / Amygdala R@4: `0.252` / `0.493`
- PPR-miss + Amygdala-hit: `36`
- Strict value-decoupled recoveries: `14`

This supports the use of LaMP-QA as a second-source diagnostic: the signal is slice-level, not only three hand-picked examples.

## Value-gap Buckets

| support minus PPR value gap | n | PPR R@4 | Amygdala R@4 | delta | PPR-miss + Amygdala-hit | strict |
|---|---:|---:|---:|---:|---:|---:|
| <=0 | 63 | 0.298 | 0.524 | +0.226 | 22 | 0 |
| (0,0.10] | 8 | 0.094 | 0.354 | +0.260 | 4 | 4 |
| (0.10,0.25] | 15 | 0.239 | 0.500 | +0.261 | 4 | 4 |
| >0.25 | 13 | 0.163 | 0.459 | +0.296 | 6 | 6 |
| missing | 1 | 0.000 | 0.000 | +0.000 | 0 | 0 |

## Question-prefix Spread

| prefix | n | delta R@4 | strict |
|---|---:|---:|---:|
| other | 22 | +0.313 | 2 |
| what | 16 | +0.276 | 1 |
| is | 14 | +0.220 | 2 |
| how | 13 | +0.154 | 2 |
| why | 7 | +0.264 | 1 |
| do | 6 | +0.167 | 0 |
| does | 5 | +0.200 | 1 |
| can | 5 | +0.250 | 1 |
| are | 5 | +0.150 | 1 |
| would | 3 | +0.417 | 1 |
| should | 2 | +0.042 | 1 |
| who | 1 | +0.000 | 0 |
| when | 1 | +0.500 | 1 |

## Representative Strict Examples

1. `what` gap `0.6`: What to do if a police officer as oppressed you? Can you take revenge on him?
2. `would` gap `0.4`: Would an avel who visits the Kotel need to do an extra tearing?
3. `does` gap `0.4`: Does it take time for the brain to realize that you have eaten too much?
4. `is` gap `0.375`: Is it unreasonable to expect students to read the lecture notes before attending the first class?

JSON: `data/ablation/round29_lampqa_slice_robustness_2026-05-21.json`

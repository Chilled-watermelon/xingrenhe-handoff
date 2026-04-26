# N=200 W1-like Fresh Sonnet Mechanism Ablation

Date: 2026-05-25

Purpose: run the cleanest available larger-than-100 LongMemEval mechanism
ablation after obtaining a valid LemonAPI key: W1-like target snapshot,
fresh same-boundary Sonnet value annotation, and the same five-variant ablation
panel used by the main paper.

## Fresh Value Annotation

Input snapshot:

- `data/longmemeval_s_200k_w1like_snapshot.json`
- 2519 particles
- 2163 / 2519 particles with at least one triple
- 8751 total triples

Fresh Sonnet-valued snapshot:

- `data/longmemeval_s_200k_w1like_snapshot_v3_llm_judged_sonnet46_fresh.json`
- model: `[L]claude-sonnet-4-6`
- prompt template: `longmemeval`
- prompt hash: `456a4effc462`
- particles: 2519
- successful LLM scores: 2514 / 2519
- `m` mean/std/min/median/max: 0.1811 / 0.2977 / 0.0 / 0.0 / 1.0

## Five-Variant Ablation

Artifacts:

- `data/ablation/v1_llm_n200_w1like_fresh/longmemeval_s_200k_w1like_fresh_gamma_8_hdmm_ablation_full_n200.json`
- `data/ablation/v1_llm_n200_w1like_fresh/longmemeval_s_200k_w1like_fresh_gamma_8_hdmm_ablation_wo_value_n200.json`
- `data/ablation/v1_llm_n200_w1like_fresh/longmemeval_s_200k_w1like_fresh_gamma_8_hdmm_ablation_wo_retention_n200.json`
- `data/ablation/v1_llm_n200_w1like_fresh/longmemeval_s_200k_w1like_fresh_gamma_8_hdmm_ablation_wo_graph_n200.json`
- `data/ablation/v1_llm_n200_w1like_fresh/longmemeval_s_200k_w1like_fresh_gamma_8_hdmm_ablation_wo_revision_n200.json`
- Bootstrap summary:
  `data/ablation/v1_llm_n200_w1like_fresh/bootstrap_ci_n200_w1like_fresh.md`

Full Amygdala remains strongly above PPR:

| Metric | Full | PPR | Delta | 95% CI | p_boot |
|---|---:|---:|---:|---|---:|
| R@2 | 0.3086 | 0.0771 | +0.2315 | [+0.1856, +0.2760] | <0.0001 |
| R@4 | 0.3867 | 0.1135 | +0.2731 | [+0.2244, +0.3199] | <0.0001 |

Mechanism attribution does not hold at this larger-N snapshot:

| Variant | Variant R@4 | Full R@4 | Variant - Full | 95% CI |
|---|---:|---:|---:|---|
| `wo_value` | 0.4111 | 0.3867 | +0.0244 | [-0.0021, +0.0539] |
| `wo_retention` | 0.4142 | 0.3867 | +0.0276 | [+0.0015, +0.0568] |
| `wo_graph` | 0.4142 | 0.3867 | +0.0276 | [+0.0015, +0.0568] |
| `wo_revision` | 0.3867 | 0.3867 | +0.0000 | [0.0000, 0.0000] |

## Decision

Do not integrate this experiment into the submitted manuscript or OpenReview.

The result cleanly strengthens the already-submitted larger-N overall-lift story,
but it would weaken the mechanism-ablation claim: removing value, retention, or
graph improves R@4 relative to the full v1 scoring rule on this W1-like N=200
snapshot. This confirms that the current conservative paper wording is the right
choice:

- `N=500` / larger-N supports overall Amygdala-vs-PPR lift;
- same-snapshot `n=100` remains the mechanism-ablation panel;
- larger-N mechanism attribution is not claimed.

Running N=300 with the same scoring rule is unlikely to rescue the mechanism
claim without changing the method or ablation definitions. A method revision
would be a new experimental branch, not a safe last-minute EMNLP submission edit.

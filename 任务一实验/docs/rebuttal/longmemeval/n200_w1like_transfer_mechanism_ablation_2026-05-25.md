# N=200 W1-like Transfer Mechanism Ablation

Date: 2026-05-25

Purpose: test whether a larger-than-100 LongMemEval mechanism ablation can be
promoted into the EMNLP submission. The experiment was run after the submitted
text-only score-lift pass, using a W1-like larger-N snapshot rather than the
coarse OKR-2.6 N=500 snapshot.

## Setup

- QA / arena:
  - `data/longmemeval_s_200k_w1like_qa.json`
  - `data/longmemeval_s_200k_w1like_arena.txt`
  - `data/longmemeval_s_200k_w1like_manifest.json`
- Base snapshot:
  - `data/longmemeval_s_200k_w1like_snapshot.json`
  - 2519 particles
  - mean / median chars: 368.3 / 380.0
  - 2163 / 2519 particles with at least one triple
  - 8751 total triples
- Value channel:
  - `data/longmemeval_s_200k_w1like_snapshot_v3_llm_transferred_sonnet46.json`
  - Source: existing frozen Sonnet snapshot
    `data/longmemeval_s_500k_snapshot_v3_llm_judged_sonnet46.json`
  - Transfer method: lexical-overlap nearest source particle
  - Fallback: 7 / 2519 particles (0.28%)
  - Mean / median overlap score: 0.856 / 0.852

The fresh same-boundary LLM judge run was attempted first but blocked by an
invalid lemonapi token in the current environment. The transfer snapshot is
therefore a useful diagnostic bridge, not clean enough to promote as the final
larger-N mechanism experiment.

## Results

Artifacts:

- `data/ablation/v1_llm_n200_w1like_transfer/longmemeval_s_200k_w1like_gamma_8_hdmm_ablation_full_n200.json`
- `data/ablation/v1_llm_n200_w1like_transfer/longmemeval_s_200k_w1like_gamma_8_hdmm_ablation_wo_value_n200.json`
- `data/ablation/v1_llm_n200_w1like_transfer/longmemeval_s_200k_w1like_gamma_8_hdmm_ablation_wo_retention_n200.json`
- `data/ablation/v1_llm_n200_w1like_transfer/longmemeval_s_200k_w1like_gamma_8_hdmm_ablation_wo_graph_n200.json`
- `data/ablation/v1_llm_n200_w1like_transfer/longmemeval_s_200k_w1like_gamma_8_hdmm_ablation_wo_revision_n200.json`
- Bootstrap summary:
  `data/ablation/v1_llm_n200_w1like_transfer/bootstrap_ci_n200_w1like_transfer.md`

Full Amygdala remains strongly above PPR:

| Metric | Full | PPR | Delta | 95% CI | p_boot |
|---|---:|---:|---:|---|---:|
| R@2 | 0.3109 | 0.0771 | +0.2338 | [+0.1874, +0.2785] | <0.0001 |
| R@4 | 0.3838 | 0.1135 | +0.2702 | [+0.2216, +0.3171] | <0.0001 |

However, the mechanism ablation direction fails:

| Variant | Variant R@4 | Full R@4 | Variant - Full | 95% CI |
|---|---:|---:|---:|---|
| `wo_value` | 0.4111 | 0.3838 | +0.0274 | [-0.0002, +0.0572] |
| `wo_retention` | 0.4142 | 0.3838 | +0.0305 | [+0.0027, +0.0613] |
| `wo_graph` | 0.4142 | 0.3838 | +0.0305 | [+0.0027, +0.0613] |
| `wo_revision` | 0.3838 | 0.3838 | +0.0000 | [0.0000, 0.0000] |

## Decision

Do not integrate this experiment into the EMNLP manuscript or OpenReview
metadata.

It strengthens the already-submitted statement that the overall Amygdala-vs-PPR
lift survives larger samples, but it does not solve the main reviewer concern
about mechanism attribution at larger N. Because the value signal is transferred
from a coarse source snapshot rather than freshly judged on the W1-like target
boundaries, the safest interpretation is:

- larger-N overall lift remains robust;
- larger-N same-boundary mechanism attribution remains unresolved;
- the submitted paper should keep the current conservative wording: N=500 /
  larger-N supports overall lift only, not the full mechanism panel.

## Next Clean Experiment

The only promotable next run is a fresh same-boundary LLM value annotation on
the W1-like N=200 or N=300 snapshot, followed by the same five-variant ablation.
That requires a valid lemonapi key or another endpoint that can serve the same
frozen LongMemEval value prompt.

# Memory Benchmark Freeze

## Purpose

Freeze the current usable memory-benchmark evidence beyond the public multi-hop trio.

This file answers one narrow question:

`Do LongMemEval, LoCoMo, and LaMP-QA now form a usable HDMM memory-evidence block?`

## Report Files

### LongMemEval

- `data/longmemeval_s_20q_gamma_0.5_ppr_fixed06.json`
- `data/longmemeval_s_20q_gamma_0.5_hipporag2proxy_fixed06.json`
- `data/longmemeval_s_20q_gamma_1_ppr_fixed06.json`

### LoCoMo

- `data/locomo_100k_report_ppr_fixed06.json`
- `data/locomo_100k_report_hipporag2proxy_fixed06.json`
- `data/locomo_100k_gamma_0.5_ppr_fixed06.json`
- `data/locomo_100k_gamma_0.5_hipporag2proxy_fixed06.json`
- `data/locomo_100k_gamma_1_ppr_fixed06.json`

### LaMP-QA

- `data/lamp_qa_sc_100k_report_ppr_fixed06.json`
- `data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json`
- `data/lamp_qa_sc_100k_gamma_0.5_ppr_fixed06.json`
- `data/lamp_qa_sc_100k_gamma_0.5_hipporag2proxy_fixed06.json`
- `data/lamp_qa_sc_100k_gamma_1_ppr_fixed06.json`

## Frozen Memory Table

| Benchmark | Baseline | Gamma | Base R@2 | Base R@4 | HDMM R@2 | HDMM R@4 | Delta R@2 | Delta R@4 | Label |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `LongMemEval` | `HippoRAG2 PPR` | `0.5` | `0.1500` | `0.2025` | `0.4166` | `0.4603` | `+0.2666` | `+0.2579` | `main-text memory candidate` |
| `LongMemEval` | `HippoRAG2 proxy` | `0.5` | `0.1917` | `0.2517` | `0.4166` | `0.4603` | `+0.2249` | `+0.2087` | `main-text memory candidate` |
| `LoCoMo` | `HippoRAG2 PPR` | `8.0` | `0.0606` | `0.0776` | `0.2390` | `0.3597` | `+0.1784` | `+0.2821` | `main-text memory candidate` |
| `LoCoMo` | `HippoRAG2 proxy` | `8.0` | `0.0795` | `0.1049` | `0.2390` | `0.3597` | `+0.1595` | `+0.2548` | `main-text memory candidate` |
| `LaMP-QA` | `HippoRAG2 PPR` | `0.5` | `0.2118` | `0.2521` | `0.4534` | `0.5049` | `+0.2416` | `+0.2528` | `strong extension / near main-text` |
| `LaMP-QA` | `HippoRAG2 proxy` | `0.5` | `0.2504` | `0.2570` | `0.4534` | `0.5049` | `+0.2030` | `+0.2479` | `strong extension / near main-text` |

## Robustness Notes

- `LongMemEval` is no longer a negative benchmark after fixing GT granularity; `gamma=0.5` and `gamma=1.0` give the same positive `PPR` result.
- `LoCoMo` remains strongly positive at the original `gamma=8.0`, and stays positive at `gamma=0.5` and `gamma=1.0` against `PPR`.
- `LaMP-QA` improves substantially when moved from `gamma=8.0` to `gamma=0.5`, and the `PPR` result stays unchanged at `gamma=1.0`.

## Stable Conclusions

### Stable conclusion 1

The paper no longer has only a multi-hop retrieval story.

We now have three additional memory-style benchmarks with positive HDMM gains.

### Stable conclusion 2

The gains are not limited to weak baselines.

For all three memory benchmarks, HDMM also remains above the stronger `HippoRAG2 proxy` comparator on the currently selected report.

### Stable conclusion 3

The parameter story is usable but should be stated carefully.

- `LongMemEval` prefers lower `gamma`
- `LaMP-QA` also benefits from lower `gamma`
- `LoCoMo` is robust across the checked range and does not require the same rescue

So the safe claim is `robust positive memory-benchmark evidence with benchmark-dependent best gamma`, not `one universal gamma is best everywhere`.

## Caveats

- `LongMemEval` currently uses the `s` split with `20` questions, so it is strong but still a pilot-scale memory benchmark.
- `LaMP-QA` remains an adapted retrieval benchmark rather than a canonical official retrieval track.
- The current memory closure is strong enough for paper shaping, but a final reviewer-proof version would still benefit from larger-scale reruns where compute is worth spending.

## Decision

The memory-benchmark expansion task is now materially unblocked.

Safe current claim:

`HDMM shows consistent positive gains on LongMemEval, LoCoMo, and LaMP-QA in addition to the frozen public multi-hop trio, with strong margins over both PPR and stronger HippoRAG2-style proxy baselines on the selected reports.`

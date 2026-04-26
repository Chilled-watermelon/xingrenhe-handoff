# Core Public Benchmark Freeze

## Purpose

Freeze the current public-benchmark evidence that is aligned with the locked HDMM story:

- `value-governed memory`
- `time-aware retention`
- `geometry-aware retrieval`
- `evidence-triggered revision`

This file only includes the currently usable multi-hop public evidence.

## Report Files

### MuSiQue

- `data/task2_musique_100k_claimfreeze_report_ppr.json`
- `data/task2_musique_100k_claimfreeze_report_hipporag2proxy.json`

### 2WikiMultihopQA

- `data/task2_2wiki_100k_coverage_report_ppr_fixed06_clean.json`
- `data/task2_2wiki_100k_coverage_report_hipporag2proxy_fixed06_clean.json`

### HotpotQA

- `data/task2_hotpot_100k_coverage_report_ppr_fixed06_clean.json`
- `data/task2_hotpot_100k_coverage_report_hipporag2proxy_fixed06_clean.json`

## Frozen Main Table

| Benchmark | Baseline | Base R@2 | Base R@4 | HDMM R@2 | HDMM R@4 | Delta R@2 | Delta R@4 | Label |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `MuSiQue` | `HippoRAG2 PPR` | `0.1944` | `0.2739` | `0.2792` | `0.3771` | `+0.0848` | `+0.1032` | `main-table candidate` |
| `MuSiQue` | `HippoRAG2 proxy` | `0.2587` | `0.3415` | `0.2792` | `0.3771` | `+0.0205` | `+0.0355` | `proxy / cautious use` |
| `2WikiMultihopQA` | `HippoRAG2 PPR` | `0.1997` | `0.2716` | `0.2889` | `0.3690` | `+0.0892` | `+0.0974` | `main-table candidate` |
| `2WikiMultihopQA` | `HippoRAG2 proxy` | `0.2582` | `0.3306` | `0.2889` | `0.3690` | `+0.0307` | `+0.0385` | `proxy / cautious use` |
| `HotpotQA` | `HippoRAG2 PPR` | `0.2992` | `0.4258` | `0.3917` | `0.5175` | `+0.0925` | `+0.0917` | `main-table candidate` |
| `HotpotQA` | `HippoRAG2 proxy` | `0.3517` | `0.4583` | `0.3917` | `0.5175` | `+0.0400` | `+0.0592` | `proxy / cautious use` |

## What Is Now Stable

### Stable conclusion 1

Across all three public multi-hop benchmarks, `HDMM` consistently beats `HippoRAG2 PPR`.

### Stable conclusion 2

Across all three public multi-hop benchmarks, `HDMM` also remains above the stronger `HippoRAG2 proxy`, although the gap becomes smaller.

### Stable conclusion 3

The relative pattern is exactly what we want for reviewer credibility:

- large gains over weak or flat baselines
- smaller but still positive gains over stronger graph baselines

This pattern is much more believable than a suspiciously huge gap over every baseline.

## What Is Still Missing

This file does **not** close the whole paper.

Missing benchmark families:

- `LongMemEval`
- `LoCoMo`
- `LaMP-QA`

Without them, the paper still reads strongest as a `multi-hop retrieval` paper, not yet a fully closed `long-term agent memory` paper.

## Safe Current Claim

`HDMM consistently improves retrieval over PPR-style and stronger HippoRAG2-style proxy baselines on three public multi-hop benchmarks.`

## Unsafe Current Claim

`HDMM has already fully closed the long-term memory benchmark story.`

## Decision

The core public multi-hop benchmark rerun can now be considered frozen enough to support:

- introduction writing
- title / abstract alignment
- next-stage expansion into memory benchmarks

The next bottleneck is no longer `MuSiQue / 2Wiki / Hotpot`.
It is `LongMemEval / LoCoMo / LaMP-QA`.

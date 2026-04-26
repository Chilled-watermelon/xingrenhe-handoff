# Baseline Faithful Reproduction Audit

## Purpose

This note decides which current results are safe for main-table usage, which must be labeled as `proxy`, and which should remain `pilot` or `appendix`.

## Bottom Line

- `HDMM` currently has real gains on `MuSiQue`, `2WikiMultihopQA`, and `HotpotQA`.
- These gains are **not yet enough** to support a claim like "fully beats official HippoRAG2 / PropRAG / MemoryOS" because the current strongest graph baseline is still a **`HippoRAG2 proxy`**, not a faithful official reproduction.
- Therefore:
  - `MuSiQue / 2Wiki / Hotpot` can be used as **current public evidence**.
  - Any direct claim against `HippoRAG2` must be phrased as **against our proxy implementation**, not official end-to-end reproduction.
  - Existing results are good enough for theory iteration and benchmark prioritization, but not yet for a "reviewer-proof final main table."

## Audit Labels

| Result family | Current label | Why |
| --- | --- | --- |
| `MuSiQue 50k pilot` | `pilot / strong signal` | Clear gains exist, but pilot note itself says the public evidence chain was incomplete at that time. |
| `Task2 100k coverage vs PPR` | `main-table candidate` | Public benchmark, 100 questions, stable positive deltas, but baseline is only `PPR`. |
| `Task2 100k coverage vs HippoRAG2 proxy` | `appendix or cautious main-table` | Stronger than PPR, but still explicitly proxy. |
| `2Wiki clean vs PPR` | `main-table candidate` | Clean run completed with stable gain. |
| `2Wiki clean vs HippoRAG2 proxy` | `appendix or cautious main-table` | Useful, but must be labeled `proxy`. |
| `Hotpot clean vs PPR` | `main-table candidate` | Clean run completed with strong positive deltas. |
| `Hotpot clean vs HippoRAG2 proxy` | `appendix or cautious main-table` | Good evidence, but still not official faithful HippoRAG2. |

## Current Numbers Worth Keeping

### MuSiQue public pilot

Source: `data/public_pilot/pilot_progress_2026-04-11.md`

- Best currently verified run: `musique_api_gpt51a.json`
- `PPR Recall@4 = 0.2233`
- `HDMM Recall@4 = 0.4917`
- `Delta Recall@4 = +0.2683`

Interpretation:

- This is the largest currently verified absolute gain.
- It is excellent as a directional signal.
- It is still not enough alone because the pilot note itself says the evidence chain was incomplete.

### Task2 100k coverage

Source: `data/task2_100k_coverage_report_fixed06.json`

- `PPR R@2 = 0.1944` -> `HDMM R@2 = 0.2792` (`+0.0848`)
- `PPR R@4 = 0.2739` -> `HDMM R@4 = 0.3771` (`+0.1032`)

Source: `data/task2_100k_coverage_report_hipporag2proxy_fixed06.json`

- `Proxy R@2 = 0.2587` -> `HDMM R@2 = 0.2792` (`+0.0205`)
- `Proxy R@4 = 0.3415` -> `HDMM R@4 = 0.3771` (`+0.0355`)

### 2Wiki clean

Source: `data/task2_2wiki_100k_coverage_report_ppr_fixed06_clean.json`

- `PPR R@2 = 0.1997` -> `HDMM R@2 = 0.2889` (`+0.0892`)
- `PPR R@4 = 0.2716` -> `HDMM R@4 = 0.3690` (`+0.0974`)

Source: `data/task2_2wiki_100k_coverage_report_hipporag2proxy_fixed06_clean.json`

- `Proxy R@2 = 0.2582` -> `HDMM R@2 = 0.2889` (`+0.0307`)
- `Proxy R@4 = 0.3306` -> `HDMM R@4 = 0.3690` (`+0.0385`)

### Hotpot clean

Source: `data/task2_hotpot_100k_coverage_report_ppr_fixed06_clean.json`

- `PPR R@2 = 0.2992` -> `HDMM R@2 = 0.3917` (`+0.0925`)
- `PPR R@4 = 0.4258` -> `HDMM R@4 = 0.5175` (`+0.0917`)

Source: `data/task2_hotpot_100k_coverage_report_hipporag2proxy_fixed06_clean.json`

- `Proxy R@2 = 0.3517` -> `HDMM R@2 = 0.3917` (`+0.0400`)
- `Proxy R@4 = 0.4583` -> `HDMM R@4 = 0.5175` (`+0.0592`)

## Why The Baseline Is Still Not Faithful

## 1. The evaluation script itself says `proxy`

In `experiments/verify_musique_sandbox.py`, the baseline branch is:

- `hipporag_ppr`
- or `hipporag2_proxy`

It does not call official HippoRAG2 code.

## 2. Recognition Memory is still missing

`experiments/calibrate_baselines.py` explicitly states:

- Query-to-triple matching: added
- Passage seed augmentation: added
- Synonym edges: added
- `Recognition Memory / LLM triple filter`: still missing

That missing module is already enough to prevent any honest "official faithful reproduction" claim.

## 3. Embedding setup is not aligned with strongest official settings

The calibration note also explains that official strong numbers rely on a much stronger embedding stack than the current lightweight setup. Therefore, even if our graph walk is upgraded, the full system is still not matched to the official strongest baseline recipe.

## 4. Current metrics are our retrieval arena metrics

The current reports are built from our own arena pipeline and our own GT-particle mapping logic. They are useful and internally consistent, but they are not automatically equal to the official benchmark's final reported QA protocol.

## What Can Be Said In The Paper Right Now

Safe wording:

- `HDMM consistently outperforms dense / PPR-style and HippoRAG2-proxy retrieval baselines on three public multi-hop retrieval settings.`
- `We additionally compare against a stronger HippoRAG2-style proxy with query-to-triple and passage-seed upgrades.`

Unsafe wording:

- `HDMM fully surpasses official HippoRAG2.`
- `We faithfully reproduce and beat official HippoRAG2 numbers.`

## Reviewer Attack Surface

The most likely attack is:

`Your strongest graph baseline is still a custom proxy, not the official implementation.`

If that is not fixed, a strong reviewer can downgrade even otherwise good gains from "solid improvement" to "promising but inconclusive."

## Required Next Step

Before final main-table claims:

1. Audit one by one whether each main baseline uses official code, official embedding, official split, and official metric.
2. Keep current `proxy` results, but demote them in wording and table labeling.
3. Treat `MuSiQue / 2Wiki / Hotpot` as a strong experimental foundation, not yet as the final irreproachable evidence chain.

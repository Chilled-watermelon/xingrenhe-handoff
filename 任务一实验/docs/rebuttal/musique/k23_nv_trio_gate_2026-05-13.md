# K23 Strict NV Trio Gate

Date: 2026-05-13

## Question

Does HDMM's same-runner advantage survive a strict `nvidia/NV-Embed-v2` retest on the full public multi-hop trio?

## Answer

Yes. MuSiQue, 2WikiMultihopQA, and HotpotQA all pass `gate-deltas`: HDMM beats both PPR and the H2-proxy at R@2/R@4/R@5/R@10.

## Protocol

- Datasets: `musique`, `2wikimultihopqa`, `hotpotqa`
- Questions: `1000` per dataset
- Embedder: `nvidia/NV-Embed-v2`
- OpenIE source: cached GPT-OpenIE from the HippoRAG2 official repo
- Gamma: `1.0`
- `sq`: `0.6`
- Device path: multi-GPU/CPU-offload `auto-map`
- MuSiQue eval suffix: `_NV-Embed-v2_full_musique`
- 2Wiki/Hotpot eval suffix: `_NV-Embed-v2_overnight`

## Result

| Dataset | PPR R@2/R@5/R@10 | H2-proxy R@2/R@5/R@10 | HDMM R@2/R@5/R@10 | Gate |
|---|---:|---:|---:|---|
| MuSiQue | 0.1095 / 0.2115 / 0.3707 | 0.3039 / 0.3944 / 0.4493 | 0.4108 / 0.5052 / 0.5607 | OK |
| 2WikiMultihopQA | 0.2725 / 0.4450 / 0.5948 | 0.5270 / 0.6830 / 0.7378 | 0.6280 / 0.7258 / 0.7645 | OK |
| HotpotQA | 0.2775 / 0.5145 / 0.7130 | 0.4770 / 0.6300 / 0.7165 | 0.8005 / 0.9270 / 0.9675 | OK |

## Artifacts

- `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json`
- `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json`
- `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json`
- `data/official_bench/logs/eval_musique_n1000_NV-Embed-v2_full_musique.log`
- `data/official_bench/logs/eval_2wikimultihopqa_n1000_NV-Embed-v2_overnight.log`
- `data/official_bench/logs/eval_hotpotqa_n1000_NV-Embed-v2_overnight.log`
- `data/official_bench/logs/overnight_nv_watchdog_20260512_230409.log`

## Allowed Claim

Allowed: under the same-runner strict `NV-Embed-v2` + cached GPT-OpenIE retest, HDMM retains positive gains over both PPR and H2-proxy on MuSiQue, 2WikiMultihopQA, and HotpotQA.

Still scoped: published HippoRAG2 paper cells remain external anchors because this is our same-runner evaluator, not the full original code path or every hyperparameter of the published system.


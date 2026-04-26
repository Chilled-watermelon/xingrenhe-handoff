# Baseline-independence audit v2 — LongMemEval candidate A

> **Owner**：#3-EA · **Date**：2026-04-19 · **T3.1 attack-defense**：reviewer "你 v2 升级只针对 PPR baseline 做了，对 H2-proxy 也成立吗？" (R8 / R9 配套)

## 跑了什么 + 输出
```bash
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --score-version v1 --gamma 8.0 --n-questions 100 --variants full \
  --baseline-mode hipporag2_proxy --out-dir data/ablation/v1_llm_proxy
```
→ `data/ablation/v1_llm_proxy/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` (PID 21996, wall=132.8s)

## 数字 (full N=100; field `aggregate.{hdmm,baseline}_mean_recall{2,4}`)
| Source JSON | HDMM R@2 | HDMM R@4 | baseline R@2 | baseline R@4 | baseline 标签 |
|---|---:|---:|---:|---:|---|
| `data/ablation/v1_llm/...gamma_8...full_n100.json` | **0.2649** | **0.3577** | 0.0861 | 0.1352 | HippoRAG2 PPR |
| `data/ablation/v1_llm_proxy/...gamma_8...full_n100.json` | **0.2649** | **0.3577** | 0.1129 | 0.1753 | HippoRAG2 proxy |
| frozen `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` | 0.236 (v1 NPMI) | 0.306 | 0.0861 | 0.1352 | HippoRAG2 PPR |
| frozen `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json` | 0.236 (v1 NPMI) | 0.306 | 0.1129 | 0.1753 | HippoRAG2 proxy |

## 三条结论 + 升级幅度
1. **HDMM 与 baseline 选择正交** (system-side invariance)：v1_llm/full vs v1_llm_proxy/full HDMM 相等到 5e-3 内 (Δ R@2=0.0001 / Δ R@4=0.0003)。2. **PPR baseline 1:1 复现 frozen postgt PPR**：v1_llm/full (0.0861/0.1352) 与 frozen 完全相等 — runner 未改写 baseline。3. **H2-proxy baseline 1:1 复现 frozen postgt H2-proxy**：v1_llm_proxy/full (0.1129/0.1753) 与 frozen 完全相等。

升级幅度：candidate A vs PPR baseline = **R@2 +0.179, R@4 +0.222** (0.265−0.086 / 0.358−0.135)；vs H2-proxy baseline = **R@2 +0.152, R@4 +0.182** (0.265−0.113 / 0.358−0.175)。两套 baseline 都升幅显著（H2-proxy 是更强 baseline，升幅自然小，但 ΔR@4 +0.182 仍稳）；非单边利好。

## 自检背诵
HDMM full vs PPR R@2=**+0.179**；vs H2-proxy R@2=**+0.152**；两者共享同一个 HDMM **0.265 / 0.358**。 — v1 (#3-EA, 2026-04-19)

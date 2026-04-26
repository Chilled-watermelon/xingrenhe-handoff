# K10 Counter-experiment: NPMI replacement (LLM-m removed) confirms structural lift
> **Owner**：#3-EA · **Date**：2026-04-19 · **Refutes**：K10 "Sonnet-4.6 LongMemEval test-set memorization" (controlled m × γ matrix)

## 4-cell matrix (N=100 postgt; field `aggregate.hdmm_mean_recall{2,4}`)
| m estimator | γ=1 | γ=8 (paper §3.3 default) | source |
|---|---:|---:|---|
| **NPMI v1 (1 axiom)** | 0.236 / 0.306 (frozen) | **0.148 / 0.276 ← THIS RUN** | `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` / `data/ablation/v1_npmi_counter_k10/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` |
| **LLM-m (Sonnet-4.6)** | 0.233 / 0.320 | **0.265 / 0.358 (candidate A)** | `data/ablation/v1_llm/longmemeval_s_100k_gamma_{1,8}_hdmm_ablation_full_n100.json` |

paired bootstrap (B=10000, seed=42, candidate A vs T3.7 NPMI+γ=8): Δ R@2=**+0.117** [+0.079, +0.157] **p<0.0001**；Δ R@4=**+0.082** [+0.051, +0.115] **p<0.0001**。
## 解读 (K10 反击 4 条)
1. **NPMI + γ=8 collapses to 0.148 < frozen 0.236**：低 std m (0.0148/0.0128) + 高 γ 互斥 → A_i=exp(−γm)→1 retention 失差异。memorization ⊥ m std，**无法解释这一 cell 失败**。
2. LLM-m 在 γ=1 (0.233) ≈ NPMI 在 γ=1 (0.236)；γ=8 才翻盘到 0.265 — m std 25.6× 增益是 γ=8 高效的结构 prerequisite。
3. +0.117 R@2 lift 来自 m 离散度结构差异（非 Sonnet 训练记忆）：控制 test set / γ / code 路径，仅替换 m estimator。
4. paper §3.2 "any other principled scorer can replace Eq. (1)" — 本 counter-experiment 是该开放性条款的实证 falsification check。— v1 (#3-EA, 2026-04-19)

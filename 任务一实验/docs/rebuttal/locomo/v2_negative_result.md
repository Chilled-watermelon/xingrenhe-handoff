# LoCoMo: Why Path 3a Does Not Generalize at γ=8 with LLM-judged m

> **Owner**：#3-EA  ·  **Date**：2026-04-19  ·  **Reviewer-attack ref**：R3 / R9 (`docs/plans/2026-04-19-risk-register-v2.md`)  
> **诚实声明**：candidate A (LongMemEval-style v1+LLM-m+γ=8) 在 LoCoMo 上**不复现 +5 pt R@4 增益**；主表 LoCoMo HDMM 行**保留 frozen v1 数字 0.239 / 0.360**（来源 `data/locomo_100k_report_ppr_fixed06.json`）。

## 数字现场（N=100, postgt 协议同 LongMemEval）

| Config | source JSON (`aggregate.hdmm_mean_recall{2,4}`) | R@2 | R@4 | Δ vs frozen |
|---|---|---:|---:|---|
| **frozen v1 (γ=1, NPMI m)** | `data/locomo_100k_report_ppr_fixed06.json` | **0.239** | **0.360** | — |
| Path 3a v1+LLM-m+γ=8 (LongMemEval-prompt) | `data/ablation/v1_llm_locomo/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` | 0.242 | 0.352 | +0.003 / −0.008 |
| Path 3a v1+LLM-m+γ=8 (LoCoMo-prompt) | `data/ablation/v1_llm_locomo_prompt/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` | 0.234 | 0.355 | −0.005 / −0.005 |
| **v1+LLM-m+γ=1 (LoCoMo-prompt) ← collapse** | `data/ablation/v1_llm_locomo_prompt_g1/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json` | **0.137** | **0.172** | **−0.102 / −0.188** |

## 根因（snapshot 物理量分布）

源 `data/locomo_100k_snapshot_v3_llm_judged_locomo_prompt.json` `metadata.m_new_stats`：m **mean=0.7014, std=0.2341**, m≥0.95 占 86/1641 (5.2%); m=0 仅 4 个粒子（vs LongMemEval m mean=0.174 std=0.328 m=0 占 73.9%）；v mean=0.7122 std=0.0303（v 几乎是常数 0.71）。
- γ=8 时 γm 大多 > 5 → A_i = exp(−γm) → 0 (saturate)；γ=1 时 v_dominant ≈ 0.71 主导 r，r 几无差异化
- LongMemEval m 高度二极化（74% m=0，3.4% m≥0.95）→ LLM judge 真"挑出" 50 个 user-stated facts；LoCoMo 是多说话人闲聊，绝大多数粒子 contains some speaker-specific content (m∈[0.5, 1])，LLM judge 失去区分价值

## 反击位置 + W2-W3 P1 探索方向

- 主文 §5 Limitations 段："value-mass calibration is benchmark-dependent; LongMemEval m is bimodal (user-vs-assistant asymmetry), LoCoMo m is unimodal-high (72% m≥0.5, bidirectional chat) → γm saturates"
- 主表 LoCoMo HDMM 行保留 frozen 0.239/0.360；双 baseline (PPR 0.0606/0.0776 + H2-proxy 0.0795/0.105) 1:1 复现 frozen JSON
- W2-W3 P1：(a) **mean-NPMI over 5 LoCoMo-aligned axioms** 替代 LLM judge，期望 m std ↑；(b) **bench-spec γ sweep** γ∈{0.1,0.5,1,2,4} 找 γm 不 saturate 也不被 v 主导的 sweet spot；(c) **R@4-only upgrade** 保 R@2 frozen，附录引 LLM-m+γ=8 R@4=0.352 作 supplementary

---

v1 (#3-EA, 2026-04-19)

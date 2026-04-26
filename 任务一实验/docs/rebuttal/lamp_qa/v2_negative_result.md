# LaMP-QA: Why LLM-judged m for Episodic Memory Does Not Transfer to Topical QA

> **Owner**：#3-EA  ·  **Date**：2026-04-19  ·  **Reviewer-attack ref**：R3 / R9 (`docs/plans/2026-04-19-risk-register-v2.md`)  
> **诚实声明**：candidate A (LongMemEval-style v1+LLM-m+γ=8) 在 LaMP-QA 上**不复现 +5 pt R@4 增益**；主表 LaMP-QA HDMM 行**保留 frozen v1 数字 0.324 / 0.484**（来源 `data/lamp_qa_sc_100k_report_ppr_fixed06.json`）。

## 数字现场（N=100, postgt 协议同 LongMemEval）

| Config | source JSON (`aggregate.hdmm_mean_recall{2,4}`) | R@2 | R@4 | Δ vs frozen |
|---|---|---:|---:|---|
| **frozen v1 (γ=1, NPMI m)** | `data/lamp_qa_sc_100k_report_ppr_fixed06.json` | **0.324** | **0.484** | — |
| Path 3a v1+LLM-m+γ=8 (LongMemEval-prompt — 跨 bench 错配) | `data/ablation/v1_llm_lampqa/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` | 0.160 | 0.189 | −0.164 / −0.295 |
| Path 3a v1+LLM-m+γ=8 (LaMP-QA-prompt — bench-spec) | `data/ablation/v1_llm_lampqa_prompt/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` | 0.444 | 0.490 | +0.120 / +0.006 |
| **v1+LLM-m+γ=1 (LaMP-QA-prompt) ← collapse** | `data/ablation/v1_llm_lampqa_prompt_g1/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json` | **0.171** | **0.201** | **−0.153 / −0.283** |

## 根因（任务结构错位 + snapshot m 分布）

源 `data/lamp_qa_sc_100k_snapshot_v3_llm_judged_lampqa_prompt.json` `metadata.m_new_stats`：LaMP-QA-prompt judge 后 m mean=0.532 std=0.273, m=0 仅 29/1229 (2.4%)；LongMemEval-prompt judge 在 LaMP-QA 上完全错位：m mean=0.162 std=0.306 m=0 占 904/1229 (73.6%) — 把合理 factual content 错误降权。
- LaMP-QA queries 是 **domain QA**（religion / finance / history / programming / lifestyle），与 "user-stated specific facts" **结构正交**；答案承载粒子是 "factual claims, technical specifics, doctrinal statements" 而非 "用户具体陈述"
- LongMemEval prompt 在 LaMP-QA 上判分接近 "instruction-followingness" 检测器而非 retrieval value 检测器（generic 内容被打高分；factual claim 被打低分）
- γ=1 + LaMP-QA-prompt 仍只 0.171/0.201：γ-m 协同也没救（v ≈ 0.685 std=0.043 几乎常数）

## 反击位置 + W2-W3 P1 探索方向

- 主文 §5 Limitations 段："the LLM-judged value scoring is calibrated for first-person episodic recall (LongMemEval); on LaMP-QA (domain factual QA: religion/finance/history), simpler value estimators or domain-specific prompts are required"
- 主表 LaMP-QA HDMM 行保留 frozen 0.324/0.484；双 baseline (PPR 0.212/0.252 + H2-proxy 0.250/0.257) 1:1 复现 frozen JSON
- W2-W3 P1：(a) **LaMP-QA-spec prompt + γ sweep** lampqa-prompt+γ=8 已 +0.006 R@4 over 0.484，试 γ∈{2,4,8} 看是否破 0.49；(b) **领域知识 m**：retrieval-aug LLM judge（"is this snippet a factual claim in this domain?"）替代 user-vs-assistant 模式判；(c) **LaMP-QA-only 5 ablation** 验 4 keyword 是否（用 bench-spec prompt）成立

---

v1 (#3-EA, 2026-04-19)

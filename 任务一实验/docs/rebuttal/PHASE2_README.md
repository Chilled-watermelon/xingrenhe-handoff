# `docs/rebuttal/` Phase 2.0 audit md 期望路径占位

> **创建**：2026-04-22 by #1-CS（pre-warm scaffold）  
> **目的**：标注每个 Phase 2.0 OKR 的期望 audit md 路径，便于 #3-EA / #4-EB 直接 ls 看清边界  
> **绑定**：`docs/decision_log.md` D-2026-04-21-16

| OKR | Owner | 期望 audit md 路径 | 期望行数 | 必备段 |
|---|---|---|---|---|
| OKR-2.1 | #4-EB | `longmemeval/mem0_infer_true_audit_2026-04-XX.md` | ≤ 30 | vector-only vs infer=True 对比表 / HDMM full vs Mem0 infer=True Δ / paired bootstrap p-value |
| OKR-2.2 | #4-EB | `longmemeval/memoryos_baseline_audit_2026-04-XX.md` | ≤ 30 | install method / version / per-Q recall / cost |
| OKR-2.3 | #4-EB | `longmemeval/proprag_baseline_audit_2026-04-XX.md` | ≤ 30 | repo commit / config / per-Q recall / 与 HippoRAG2 同源说明 |
| OKR-2.4 | #4-EB | `musique/nv_embed_fairness_audit_2026-04-XX.md` | ≤ 40 | MiniLM 数字 vs NV-Embed-v2 数字 / GPT-OpenIE config / K23 strawman 反击 |
| OKR-2.5 | #3-EA | `longmemeval/nli_revision_v2_audit.md` | ≤ 30 | vs cosine threshold 对比 / 5 ablation × bootstrap CI / §4.4 micro-edit 3 情景建议 |
| OKR-2.6 | #3-EA | `longmemeval/n500_robustness_audit.md` | ≤ 25 | N=100 vs N=500 数字对比 / bootstrap CI 是否 p<0.001 |
| OKR-2.7 | #3-EA | `locomo/v3_breakthrough_audit.md` | ≤ 40 | 4 思路尝试矩阵 / 哪个 work / 与 frozen v1 0.239/0.360 对比 / contingency 落地 |
| OKR-2.8 | #3-EA | `lamp_qa/v3_breakthrough_audit.md` | ≤ 30 | query-aware m 尝试 / 与 frozen v1 0.324/0.484 对比 |
| OKR-2.9 | #3-EA / #5-RR | `longmemeval/wilcoxon_audit.md` | ≤ 25 | Wilcoxon signed-rank 全主表 + ablation / vs paired bootstrap 对比 |
| OKR-2.10 | #3-EA | `longmemeval/llm_cross_family_audit.md` | ≤ 25 | Sonnet-4.6 / GPT-5.4 / Gemini-3-Pro 三 family m 分布 + Spearman pairwise |

## 已存在 (W1 落地，Phase 2.0 复用)

- `longmemeval/v2_upgrade_audit.md`（candidate A 完整 audit + §6 LLM robustness）
- `longmemeval/mem0_baseline_audit_2026-04-19.md`（W1 OKR-1 vector-only Mem0；Phase 2.0 OKR-2.1 audit 是它的扩展）
- `longmemeval/k12_revision_sweep_findings.md`（W1 OKR-2 sweep；Phase 2.0 OKR-2.5 升级路径）
- `longmemeval/gamma_sweep_audit.md`（W1 OKR-3 γ sensitivity）
- `longmemeval/cross_baseline_independence_audit.md` / `per_question_diagnostics_v2.md` / `protocol_delta_audit_2026-04-19.md` 等
- `locomo/v2_negative_result.md`（W1 LoCoMo 失败诊断；OKR-2.7 必读）
- `lamp_qa/v2_negative_result.md`（W1 LaMP-QA 失败诊断；OKR-2.8 必读）
- `musique/`（已存在多个 RAR / fairness 相关 md）

## 命名约定（强制）

- 日期后缀：`_audit_YYYY-MM-DD.md`（OKR done 当日）
- 复用 W1 命名：W1 已用 `_audit_2026-04-19.md` 后缀；Phase 2.0 续用 `_audit_2026-04-XX.md`
- W2 v2 升级（如 `nli_revision_v2_audit.md`）不带日期，因为是 W2 整体升级版

## #2a-PW 接收触发

Phase 2.0 audit md 写完 → 必须 coords §3.2 `type:okr-closed OKR-2.X` 握手 + cc #2a-PW + #5-RR。#2a-PW 按 cheatsheet_v2 抄数字到 main.tex。

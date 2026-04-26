# main.tex Phase 2.0 抄数字 cheatsheet v2 — 2026-04-22 by #1-CS

> **触发**：监控 `docs/coords/README.md §3.2` `type:okr-closed OKR-2.X` 握手 → #2a-PW 5 min 决策 + 5-60 min 抄完  
> **绑定**：`docs/decision_log.md` D-2026-04-21-16 + `docs/plans/2026-04-22-phase2-master-plan.md`  
> **v1 (W1 末) → v2 (Phase 2.0)**：v1 的目标 1/2/3/5/6 已 W1 done；v2 把 Phase 2.0 10 OKR 全新覆盖

## 总 Δ Overall ROI（路径假设全 OKR done）

| 已锁基线 | mock_v2 (post-OKR-1) = **3.10** |
|---|---|
| 路径 1 (Day 1-3 P0)：OKR-2.1 (+0.20) → 2.5 (+0.15) → 2.6 (+0.05) | → **3.50** = mock_v3 (4-24) target ≥ 3.30 ✅ |
| 路径 2 (Day 4-5)：+ OKR-2.2 (+0.10) → 2.3 (+0.10) → 2.4 (+0.15) | → **3.85** = mock_v4 (4-26) target ≥ 3.55 ✅ |
| 路径 3 (Day 6-8)：+ OKR-2.7 (+0.15) → 2.8 (+0.10) → 2.9 (+0.05) → 2.10 (+0.05) | → **4.20** = mock_v5/v6/v7 target ≥ 3.80 / 4.0 / stable ✅ |

> 任一 OKR 失败 → 累积线性下调；contingency 见 §11

---

## 待抄目标 1：OKR-2.1 Mem0 infer=True (Day 1-2，+0.20 Overall) ⭐⭐ 最大单点杠杆

- **数据源**：`data/ablation/mem0/longmemeval_n100_infer_true.json` `aggregate.mem0_mean_recall2/4`
- **audit**：`docs/rebuttal/longmemeval/mem0_infer_true_audit_2026-04-XX.md`
- **改动 main.tex**：
  - **方案 A 推荐**：替换 Table 2 现有 Mem0 列为 infer=True 数字 + Appendix E 双段对比（vector-only ≤8 行 + infer=True ≤15 行）
  - **方案 B**（如 infer=True < HDMM 但 > vector-only）：Table 2 加新行 (5 列，表宽风险)
- **决策依据**：读 audit md `aggregate` + `paired_bootstrap.p_value`
- **ETA**：30 min；save tag：`T-P2-OKR2.1-mem0-infer-true`

## 待抄目标 2：OKR-2.5 NLI revision (Day 1-2，+0.15 Overall) ⭐ 关 K12 + W4 HARD TRUTH

- **数据源**：`data/ablation/v1_llm_revision_v2/*` `aggregate.recall_at_k_mean[0]/[1]`
- **audit**：`docs/rebuttal/longmemeval/nli_revision_v2_audit.md` §3 三情景
- **3 情景决策树**：
  - **A** wo_revision Δ R@4 p<0.05 显著 → 升 main table v1.1 (60 min)：abstract S5 数字 0.265→新数 + Table 2 LongMemEval 行 + Table 4 wo_revision Δ 改 -0.012* + §4.4 narrative tail；save tag：`T-P2-OKR2.5-v1.1-nli-mainrow`
  - **B** 仅 R@2 lift 显著 → §A.5.7 加 1 句 (5 min)；save tag：`T-P2-OKR2.5-r2only`
  - **C** 两个都不显著 → §A.5.7 加 1 句 W3 NLI is real path (5 min)；save tag：`T-P2-OKR2.5-defer`
- **关闭攻击**：K12 + W4 HARD TRUTH

## 待抄目标 3：OKR-2.6 N=500 robustness (Day 2-3，+0.05 Overall)

- **数据源**：`data/ablation/v1_llm_n500/*` `aggregate.recall_at_k_mean`
- **audit**：`docs/rebuttal/longmemeval/n500_robustness_audit.md`
- **改动**：§4.4 footnote 加 "Robustness check at N=500 confirms +X.XXX R@2 lift (p<0.001 paired bootstrap)"；ETA 10 min
- **save tag**：`T-P2-OKR2.6-n500-footnote`
- **关闭攻击**：K13 + W1 partial

## 待抄目标 4：OKR-2.2 MemoryOS (Day 2，+0.10 Overall)

- **数据源**：`data/ablation/memoryos/longmemeval_n100.json` `aggregate.memoryos_mean_recall2/4`
- **audit**：`docs/rebuttal/longmemeval/memoryos_baseline_audit_2026-04-XX.md`
- **改动**：Table 2 LongMemEval 行加 MemoryOS 列（与 Mem0 并列）+ Appendix E 加 MemoryOS 段
- **风险**：表宽超出 page width → 改为 Table 2a (HDMM vs 经典) + Table 2b (HDMM vs SOTA memory)
- **ETA**：15 min；save tag：`T-P2-OKR2.2-memoryos`

## 待抄目标 5：OKR-2.3 PropRAG (Day 3，+0.10 Overall)

- **数据源**：`data/ablation/proprag/longmemeval_n100.json` `aggregate.proprag_mean_recall2/4`
- **audit**：`docs/rebuttal/longmemeval/proprag_baseline_audit_2026-04-XX.md`
- **改动**：同 OKR-2.2 模板加 PropRAG 列；ETA 15 min；save tag：`T-P2-OKR2.3-proprag`

## 待抄目标 6：OKR-2.4 NV-Embed-v2 fairness (Day 4-5，+0.15 Overall) ⭐ 关 W2 + K23 HARD TRUTH

- **数据源**：`data/official_bench/musique/eval_NV-Embed-v2_n1000.json` `aggregate.recall_at_k_mean`
- **audit**：`docs/rebuttal/musique/nv_embed_fairness_audit_2026-04-XX.md`
- **改动**：Appendix B.4 protocol delta 表加 1 行 "NV-Embed-v2 + GPT-OpenIE on MuSiQue (Phase 2.0 fairness audit)" + §experiments scope 加 1 行 cite
- **ETA**：20 min；save tag：`T-P2-OKR2.4-nv-embed-fairness`

## 待抄目标 7：OKR-2.7 LoCoMo cross-bench (Day 4-5，+0.15 Overall) ⭐⭐ 最关键攻坚

- **数据源**：`data/ablation/locomo_v2/*` + `docs/rebuttal/locomo/v3_breakthrough_audit.md`
- **3 情景决策树**：
  - **A** breakthrough 成功（HDMM full > baseline）→ Table 2 LoCoMo 行升级到新数字 + abstract S2 加 1 句 cross-bench 证据 + §3.5 LoCoMo m_estimator 段
  - **B** breakthrough 部分（HDMM ≈ baseline 或 mixed）→ §5 Limitations 加诚实承认段 + Appendix C 公开 4 思路尝试矩阵
  - **C** breakthrough 全失败 → §5 Limitations 加 "Episodic recall is HDMM's principal applicability domain" + 主稿 narrative 收紧
- **ETA**：30 min（A 情景）/ 15 min（B/C 情景）；save tag：`T-P2-OKR2.7-locomo-{success,partial,fail}`

## 待抄目标 8：OKR-2.8 LaMP-QA breakthrough (Day 6-7，+0.10 Overall)

- **数据源**：`data/ablation/lamp_qa_v2/*` + `docs/rebuttal/lamp_qa/v3_breakthrough_audit.md`
- **3 情景**：同 OKR-2.7 模板（A 升 Table 2 LaMP-QA 行 / B/C 加 Limitations）
- **ETA**：30 min / 15 min；save tag：`T-P2-OKR2.8-lampqa-{success,partial,fail}`

## 待抄目标 9：OKR-2.9 Wilcoxon signed-rank (Day 6-7，+0.05 Overall)

- **数据源**：`docs/rebuttal/longmemeval/wilcoxon_audit.md` § Wilcoxon
- **改动**：§4.4 footnote 加 "(also confirmed by Wilcoxon signed-rank, p<X.XX)"；ETA 10 min
- **save tag**：`T-P2-OKR2.9-wilcoxon`
- **关闭攻击**：K20 statistical rigor

## 待抄目标 10：OKR-2.10 LLM judge cross-family (Day 8，+0.05 Overall)

- **数据源**：`data/ablation/gemini3pro_judge/cross_family_spearman.json` + `docs/rebuttal/longmemeval/llm_cross_family_audit.md`
- **改动**：Appendix A.5.6 加 Gemini-3-Pro 行 + Spearman 三 family 表（Sonnet-4.6 / GPT-5.4 / Gemini-3-Pro pairwise）
- **ETA**：15 min；save tag：`T-P2-OKR2.10-gemini3pro-cross-family`
- **关闭攻击**：K10 二次反击补强

## 11. 总 contingency table（任一目标失败）

| 目标失败 | 补偿动作 | Δ Overall 损失 |
|---|---|---|
| OKR-2.1 HDMM < Mem0 infer=True | claim 缩水 narrative + hyperparameter sweep + Appendix E 公开 | -0.10 ~ -0.30 |
| OKR-2.7 LoCoMo 全失败 | claim 收紧 "Episodic recall is principal domain" + 不再 4-keyword 平等 | -0.10 |
| OKR-2.8 LaMP-QA 失败 | 同上 + Limitations 加诚实承认 | -0.05 |
| MemoryOS install ≥ 4h | defer 到 W3，Mem0 + PropRAG 凑 K25 | -0.05 |
| Mock v4 < 3.55 | 紧急加 P0g (Llama-3.1-8B 一行) OR 周末加班 | 看 page 用户 |

## 12. Phase 2.0 周一开盘检查脚本（5 min）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
echo "=== 10 个 Phase 2.0 数据源是否已落 ===" && \
for f in data/ablation/mem0/longmemeval_n100_infer_true.json \
         data/ablation/memoryos/longmemeval_n100.json \
         data/ablation/proprag/longmemeval_n100.json \
         data/official_bench/musique/eval_NV-Embed-v2_n1000.json \
         docs/rebuttal/longmemeval/nli_revision_v2_audit.md \
         docs/rebuttal/longmemeval/n500_robustness_audit.md \
         docs/rebuttal/locomo/v3_breakthrough_audit.md \
         docs/rebuttal/lamp_qa/v3_breakthrough_audit.md \
         docs/rebuttal/longmemeval/wilcoxon_audit.md \
         docs/rebuttal/longmemeval/llm_cross_family_audit.md; do
  [ -e "$f" ] && echo "✓ $f" || echo "❌ $f"
done && \
echo "=== Phase 2.0 抄数字优先级（按 Day-by-day）===" && \
echo "Day 1-3 P0: 1 OKR-2.1 → 2 OKR-2.5 → 3 OKR-2.6" && \
echo "Day 3-5 P0: 4 OKR-2.2 → 5 OKR-2.3 → 6 OKR-2.4" && \
echo "Day 6-8 P0: 7 OKR-2.7 → 8 OKR-2.8 → 9 OKR-2.9 → 10 OKR-2.10"
```

## 13. 版本

- v1 (2026-04-19 14:35 by #2a-PW)：W1 EOD；6 目标（W1 OKR-1/2/3/4/5 + W3 NV-Embed）
- **v2 (2026-04-22 09:45 by #1-CS)**：Phase 2.0 升级；10 目标（OKR-2.1-2.10）+ 全 ROI 路径 + 全 contingency；v1 W1 已 done 不再列

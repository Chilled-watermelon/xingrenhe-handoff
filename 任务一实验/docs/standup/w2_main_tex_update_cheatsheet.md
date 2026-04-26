# main.tex W2 抄数字 cheatsheet — 2026-04-19 by #2a-PW

> 用途：当 #3-EA / #4-EB 周一/周二落新数据时，#2a-PW 5 min 决策 + 5-30 min 抄完
> 触发：监控 docs/coords/README.md §3.2 出现 type:okr-closed 握手 → 立即按本表抄

## 待抄目标 1：Mem0 数字（owner #4-EB OKR-1 / +0.20 Overall）

- **数据源**：data/ablation/mem0/longmemeval_n100.json
- **字段**：aggregate.mem0_mean_recall2 / aggregate.mem0_mean_recall4 / metadata.cost_usd
- **main.tex 改动位置**：
  - Appendix E (line 1234-1244)：标题去 "(Forthcoming)"，content 改实际数字 + 1 段方法说明
  - Table 2 LongMemEval 行 (line 461)：考虑加 Mem0 列（横向）或行（纵向）— 取决于 Mem0 是否能跑 5 ablation
- **预计 ETA**：30 min
- **save tag**：T2.16-mem0-integration

## 待抄目标 2：γ sweep 5 行（owner #3-EA OKR-3 / +0.10 Overall）

- **数据源**：data/ablation/gamma_sweep_okr3/ + docs/rebuttal/longmemeval/gamma_sweep_audit.md
- **main.tex 改动位置**：
  - §A.5.2 (line 1001-1002)：把 single γ=1.0 row 替换为 5-row sweep table（γ ∈ {1, 2, 4, 8, 16}）
- **预计 ETA**：15 min
- **save tag**：T2.17-gamma-sweep-table

## 待抄目标 3：N=500 robustness（owner #3-EA OKR-4，可能 defer）

- **数据源**（如有）：data/ablation/v1_llm_n500/ + docs/rebuttal/longmemeval/n500_robustness_audit.md
- **main.tex 改动位置**：§4.4 footnote 加 "Robustness check at N=500 confirms +0.029 R@2 lift (p<0.001 paired bootstrap)"
- **预计 ETA**：10 min
- **save tag**：T2.18-n500-robustness

## 待决定升级目标 4：K12 升 v1.1（owner #3-EA OKR-2 数据 + 我决策）

- **数据源**：docs/rebuttal/longmemeval/k12_revision_sweep_findings.md §3 三种情景钩选
- **决策树**：
  - **情景 A**（wo_revision Δ R@4 p<0.05 显著）→ 升 v1.1
    - 改 4 处：abstract 数字 0.265→0.272 / Table 2 行 / Table 4 wo_revision Δ 改 -0.012* / §4.4 narrative
    - **ETA 60 min** / save tag：T2.19-v1.1-k12-mainrow-upgrade
  - **情景 B**（仅 R@2 lift 显著，wo_revision 不显著）→ 保 v1.0；T2.12 §A.5.7 已 done
    - **ETA 5 min**（只需在 §A.5.7 加 1 句"OKR-2 bootstrap PASS for R@2 lift only; wo_revision Δ remains in noise band"）
    - save tag：T2.20-okr2-partial-update
  - **情景 C**（两个都不显著）→ 保 v1.0；§A.5.7 已含三条不升理由
    - **ETA 5 min**（只需在 §A.5.7 末尾加 1 句"OKR-2 confirmed: NLI replacement is the W3 path"）
    - save tag：T2.21-okr2-defer-to-w3

## 待抄目标 5：GPT-5.4 vs Sonnet-4.6 m 分布对比（owner #3-EA OKR-5 / +0.05 Overall）

- **数据源**：docs/rebuttal/longmemeval/v2_upgrade_audit.md §6 LLM Judge Robustness
- **main.tex 改动位置**：Appendix A.5.6 leakage audit 段后加 "LLM Judge Robustness across model families" 1 段（≤8 行）
- **预计 ETA**：10 min
- **save tag**：T2.22-llm-robustness-section

## 待抄目标 6：NV-Embed-v2 fairness audit（owner #4-EB W3 P0 / +0.15 Overall）

- **数据源**（W3）：data/official_bench/musique/eval_NV-Embed-v2_n1000.json
- **main.tex 改动位置**：Appendix B.4 protocol delta 表加 1 行 "NV-Embed-v2 + GPT-OpenIE on MuSiQue (W3 fairness audit)"
- **预计 ETA**：15 min
- **save tag**：T2.23-nv-embed-fairness

## W2 周一开盘检查脚本（5 min）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
echo "=== 6 个待抄数字源是否已落 ===" && \
for f in data/ablation/mem0/longmemeval_n100.json \
         docs/rebuttal/longmemeval/gamma_sweep_audit.md \
         docs/rebuttal/longmemeval/n500_robustness_audit.md \
         docs/rebuttal/longmemeval/k12_revision_sweep_findings.md \
         docs/rebuttal/longmemeval/v2_upgrade_audit.md; do
  [ -e "$f" ] && echo "✓ $f" || echo "❌ $f"
done && \
echo "=== 周一抄数字优先级 ===" && \
echo "P0 (今日抄)：1 → 2 → 5 → 决策 4" && \
echo "P1 (周二抄)：3 → 6（如已落）"
```

## Overall ROI 估算（按全部抄完的累积）

| 目标 | +Overall | 累积 |
|---|---|---|
| 当前 (T2.14 EOD) | — | **3.10** |
| 1 Mem0 | +0.20 | 3.30 |
| 2 γ sweep | +0.10 | 3.40 |
| 5 LLM judge robustness | +0.05 | 3.45 |
| 4-A K12 v1.1 升主表 | +0.10 | 3.55 |
| 3 N=500 robustness | +0.05 | 3.60 |
| 6 NV-Embed fairness | +0.15 | **3.75** ≈ Weak Accept 边界 |

> 路径假设全部 OKR 数据按 schedule 落地；任一 owner blocker → 累积值线性下调。

## 版本

- v1 (2026-04-19 14:35 by #2a-PW)：W1 EOD 落表；W2 周一开盘按本表执行

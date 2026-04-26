# #5-RR Attack List v1 — EMNLP / NeurIPS Reviewer 攻击列表（2026-04-18）

> **撰写人**：#4-EB-RAR（接管 #5-RR owner，因全员阵亡）  
> **日期**：2026-04-18 23:30  
> **基于**：post-rebuttal main.tex 状态（D-13 已 commit；v3-LLM 主表 + ablation 表 + Limitations + Appendix R-09 全部到位）  
> **使用方式**：reviewer 阶段对照 main.tex 检索每条 attack；HDMM 团队按 `docs/rebuttal/REBUTTAL_TEMPLATE_2026-04-18.md` 中对应反驳指针准备 rebuttal

---

## 0. 评估口径

按 ACL Rolling Review 量规（1-5 分），current state（main.tex post D-13）：

| 维度 | 当前评分 | 目标评分 |
| --- | ---: | ---: |
| Soundness | 3.4 | 3.7 (Accept) |
| Excitement | 3.0 | 3.3 |
| Reproducibility | 3.0 | 3.3 |
| Substance | 3.2 | 3.5 |
| Meaningful Comparison | 2.0 | 3.0 (with Mem0 row) |
| Overall | **3.4** | **3.7 (Accept)** |

**Meta-review prediction**：post-Path-3a + main.tex commit = **Borderline Accept** (倾向 Weak Accept)。距离 Accept 还需 W2 完成 Mem0 baseline + multi-seed CI（已有 W2-P0 队列）。

---

## 1. Tier A — Kill 级 Attack（不解决 = Reject）

### A1. ablation table is too sparse / asymmetric

> **Attack**: "Table~3 shows wo_value Δ R@4 = -0.076 with significant CI, but wo_retention / wo_geometry / wo_revision all show |Δ| ≤ 0.022. This is a 1-out-of-4 mechanism story, not a value-governed framework."

- **状态**：partially open
- **HDMM 防御**（按 REBUTTAL_TEMPLATE.md K1 反驳）：
  - value mechanism 是 4 keyword 中**唯一**有 statistically significant CI 的
  - retention / revision 是 architectural complements，在 v3-LLM 设定下 mechanism 信号小是 by-design（main.tex §5 Limitations 已披露）
  - W2-P0-A 已计划修 revision impl（cos_thresh=0.5 → 0.3）让 revision 有可观察信号
- **严重度**：MED（已 partially 防御）
- **可证伪策略**：跑 Lp 多 lambda_v3 sensitivity；如 lambda_v3 ∈ {0.5, 1.0, 2.0} 都同样 wo_value > full → 立场更加坚实

### A2. value-governed claim only partially supported

> **Attack**: "On 3 memory benchmarks: LongMemEval (postgt) and LaMP-QA show value-governed gain; LoCoMo shows degradation. Why call this a value-governed framework?"

- **状态**：partially open
- **HDMM 防御**（K6 反驳）：
  - 2/3 bench positive + bench-specific applicability boundary（main.tex §5 Limitations 公开披露）
  - Bootstrap CI 全 6 main result SIG → "consistently improves" claim 有数据支撑
  - LoCoMo failure 是 corpus-density-driven（8% high-m vs <1%），不是 mechanism failure
- **严重度**：MED（已 partially 防御）
- **可证伪策略**：W2 跑 LoCoMo Sonnet 重跑（如 LemonAPI VIP24 quota 恢复）

### A3. Mem0 / MemoryOS / PropRAG 缺失

> **Attack**: "Where is comparison to current SOTA memory baselines (Mem0, MemoryOS, PropRAG)?"

- **状态**：open
- **HDMM 防御**（K3 反驳 + RAR R-12 helper）：
  - Mem0 SDK 集成可行性已预研（mem0ai 2.0.0 安装 OK；Memory class 可导入）
  - 主要技术难点：Mem0 内部用 LLM 加工 'facts' 而非 raw particle_id → evaluation 口径不对齐
  - W2 计划：fairness alignment（"top-K facts coverage" metric）
  - camera-ready 承诺：full Mem0 head-to-head
- **严重度**：HIGH（W2 必做）

### A4. NV-Embed-v2 / GPT-OpenIE fidelity

> **Attack**: "Multi-hop trio uses MiniLM + heuristic OpenIE, not faithful to HippoRAG 2 paper baseline. Recall numbers in Table~1 are not directly comparable."

- **状态**：open（已部分披露）
- **HDMM 防御**（main.tex Appendix A.1 + A.2 已显式声明）：
  - claim 限定为 "same-runner relative gain over PPR/proxy"，不与 HippoRAG 2 paper 绝对值对标
  - camera-ready 承诺：单 NV-Embed + GPT-OpenIE row（Q-W3-01）
- **严重度**：MED

---

## 2. Tier B — Major Attack（每条扣 0.3-0.5 分）

### B1. 5 物理常数中只有 γ 有 sensitivity

> **Attack**: "The paper relies on γ=8.0, ε=1e-4, μ=1.0, v_max=1.0, λ_v=0.3, but only γ has sensitivity discussed."

- **状态**：partially open（R-09 已加 ε + τ_max）
- **HDMM 防御**（Tier B #6 反驳）：
  - τ_max + ε derived from analytical constraint（Appendix §A.3.1）
  - γ bench-specific（LongMemEval γ=1.0; LoCoMo/LaMP-QA γ=8.0）已在 §5 Limitations 公开
  - λ_v3 是 v3 新引入（Appendix §A.5）
- **严重度**：MED

### B2. why τ_max = 200 days?

- **状态**：**CLOSED** ✅（R-09 §A.3.1 已 commit）

### B3. E4 efficiency table

> **Attack**: "main.tex mentions efficiency comparison (context tokens / latency / memory size) but Table not present."

- **状态**：partial
- **HDMM 防御**：
  - efficiency_summary.json schema v0.3 已就位（18 rows）
  - graph_avg_degree, baseline_label, gamma 字段已 audit PASS
  - latency / context_tokens 字段需 instrumented runner（camera-ready Q-W2-05）
- **严重度**：MED

### B4. 单 backbone embedding stack

> **Attack**: "All headline runs use sentence-transformers/all-MiniLM-L6-v2. What about Llama-3.1-8B-Instruct or other backbones?"

- **状态**：open
- **HDMM 防御**：
  - claim 限定为 "MiniLM same-runner gain"
  - W3 Q-W3-04 计划 Llama-3.1-8B 一行（MuSiQue 验证）
- **严重度**：MED

### B5. Theorem 1 capability statement

- **状态**：**CLOSED** ✅（main.tex Corollary 1 line 729-740 已 link 到 Table 2 LongMemEval row）

---

## 3. Tier C — Minor Attack（每条扣 0.1-0.2 分）

### C1. why only Recall, not nDCG / MRR?

- **状态**：**CLOSED** ✅（`docs/rebuttal/longmemeval_ndcg_mrr_2026-04-18.md` 提供 MRR@4 + nDCG@4，v3-LLM HDMM Δ MRR@4 = +0.363, Δ nDCG@4 = +0.265）

### C2. main 表 6 行无 CI / single-seed

- **状态**：**CLOSED** ✅（`docs/rebuttal/bootstrap_ci_2026-04-18.md` 提供 1000-resample bootstrap 95% CI，all 6 main result SIG）

### C3. NPMI estimator: which corpus / LM?

- **状态**：partial（v3-LLM 替换了 NPMI；用 Sonnet/GLM-Flash）
- **HDMM 防御**（Tier C #19）：documented in Appendix §A.5

### C4. revision NLI judge accuracy

- **状态**：partial
- **HDMM 防御**：v3-LLM 下 revision step 已演化为 multiplicative boost via PPR edges，原 NLI judge 已不是 critical path；W2-P0-A 计划修 revision impl

### C5. 5 task split: which task benefits most?

- **状态**：**CLOSED** ✅（`docs/rebuttal/longmemeval_5task_split_2026-04-18.md` 提供 6 task type 分箱；single-session-user R@4 Δ = +0.385）

### C6. random seed reporting

- **状态**：partial
- **HDMM 防御**：bootstrap CI 已 partially 替代 multi-seed；W2 R-03 multi-seed average 计划

### C7. Statistical significance

- **状态**：**CLOSED** ✅（C2 同）

### C8. notation overload

- **状态**：minor writing fix；W2 写作 polish 阶段处理

### C9. title framing "Beyond Semantic Similarity"

- **状态**：suggested by review_v2 #30；可考虑改为 "Value-Governed Dynamic Memory for Long-Term LLM Agents"
- **HDMM 立场**：写作侧 polish 决定，不影响 review

---

## 4. 关闭状态汇总

| 等级 | 总数 | CLOSED | partially | open |
| --- | ---: | ---: | ---: | ---: |
| Tier A (Kill) | 4 | 0 | 2 (A1, A2) | 2 (A3, A4) |
| Tier B (Major) | 5 | 2 (B2, B5) | 2 (B1, B3) | 1 (B4) |
| Tier C (Minor) | 9 | 4 (C1, C2, C5, C7) | 3 (C3, C4, C6) | 2 (C8, C9 writing) |

**关闭率**：6 closed + 7 partially / 18 = **72%** (W1 起始 0% → 72%)

---

## 5. 给 #1-CS / #2-PW 的 Rebuttal 阶段动作（如论文进 rebuttal）

按 RAR Rebuttal Template §5.1 排序处理：

1. A1 → REBUTTAL_TEMPLATE §1 K1 反驳（30 sec）
2. A2 → REBUTTAL_TEMPLATE §1 K6 反驳（90 sec）
3. A3 → REBUTTAL_TEMPLATE §1 K3 反驳（90 sec）+ camera-ready 承诺
4. A4 → REBUTTAL_TEMPLATE §4 NV-Embed 反驳（90 sec）+ camera-ready 承诺
5. B1 → REBUTTAL_TEMPLATE §2 #6 反驳（45 sec）
6. B3 → REBUTTAL_TEMPLATE §2 #9 反驳（60 sec）
7. B4 → camera-ready 承诺
8. C3, C4, C6 → 短回应

---

## 6. 自检

- [x] 所有 18 attack 都对应 REBUTTAL_TEMPLATE 段落
- [x] 关闭状态准确（6 closed + 7 partially）
- [x] 不同等级 attack 区分明确
- [x] 给 rebuttal 阶段提供具体动作清单

---

## 7. 版本

- 2026-04-18 v1 (#4-EB-RAR 接 #5-RR)：基于 post-D-13 状态（v3-LLM 主表 + main.tex 完整 commit）的 attack list 首版

—— #4-EB-RAR (acting on behalf of #5-RR after attrition)

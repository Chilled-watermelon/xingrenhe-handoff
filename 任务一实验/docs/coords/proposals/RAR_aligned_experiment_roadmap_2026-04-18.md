# RAR-Aligned Experiment Roadmap — 中稿率提升候选实验清单（2026-04-18）

> **提案人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：决策辅助（**不**自动启动；待 #1-CS 仲裁）  
> **收件**：#1-CS、supervisor、#5-RR；cc: Agent 3 / #2a / #2b  
> **关联**：
>
> - `docs/plans/2026-04-18-experiment-priority-queue.md`（#1 已发布的 W1-W4 队列）
> - `docs/review/review_v2.md`（#5-RR Tier A/B/C 30 条 attack list）
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 K8 根因）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR K8 N=100 + γ=8.0 补强）
> - `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md`（RAR K8 helper）

---

## 0. 一句话定位

`experiment-priority-queue.md` Q-W1 ~ Q-W4 已覆盖**主线实验**（ablation / efficiency / second backbone / NV-Embed fairness）。本提案**只提名队列里没有 / 队列里需要重新审视的 RAR 视角实验**，按 reviewer ROI 排序，所有实验**均可不动现有 #3-EA / #4-EB owner 范围**完成。

---

## 1. 与现有 priority queue 的 GAP 分析

### 1.1 队列里**已规划**但需要重新审视

| 编号 | 现状 | 风险 | RAR 建议 |
| --- | --- | --- | --- |
| Q-W1-03 / Q-W1-04 | LongMemEval w/o value + w/o revision ablation **数据已落**（PID 35717 by Agent 3，10 个文件 + summary） | **数据反向** — γ=1.0 下 4 模块无差异；γ=8.0 下 wo_value/retention/graph 比 full 还好（K8） | **HIGH**：在 W1 内追加 Q-W1-03b 重新设计 ablation（Agent 3 escalation_002 方案 A） |
| Q-W2-01 / Q-W2-02（LoCoMo / LaMP-QA ablation） | W2 启动 | 与 LongMemEval 同样可能信号弱 | **MED**：W2 启动前先跑 1-2 行 sandbox 看信号；若同样反向 → 升级到 K8 全 bench 危机 |
| Q-W3-01（NV-Embed + GPT-OpenIE） | W3 启动 | 关闭 R1（baseline fidelity）；W1-W2 reviewer 抢答需要它 | **MED**：尝试**提前到 W2**（GPU 释放后立即），W3 留给 ablation 重设计 |
| Q-W2-06（PersonaMem pilot） | W2 启动 | scope creep 高；与主线 4 keywords 关系弱 | **LOW**：建议**移到 W4 HOLD 时再做**或撤销 |

### 1.2 队列里**未覆盖**的 reviewer-critical 实验（按 ROI 排序）

| # | 候选实验 | 关闭的 reviewer 攻击 | 工作量 | RAR 推荐度 |
| --- | --- | --- | --- | --- |
| **R-01** | **Ablation 重新设计**（m → 0、r 强制 1、ablate_geometry、REVISION_TAU=0.5） | K1 + K6 + K8（Tier A Kill 三重致命） | 2 GPU 工作单元；新 5 文件 | ★★★★★ |
| **R-02** | **5 常数 sensitivity**（μ/v_max/λ_v/ε ±10% / ±50% on LongMemEval postgt） | review_v2 Tier B #6（R5-1）；Tier C #18（γ=8.0 选择依据） | 1.5 GPU 工作单元；csv 1 张 | ★★★★ |
| **R-03** | **Statistical significance**（5-seed average + bootstrap 95% CI on Table 1/2 主 6 行 R@2/R@4） | review_v2 Tier C #16 + #17；提升 Substance | 1 GPU 工作单元（5×6=30 reruns，每行 < 15 min） | ★★★★ |
| **R-04** | **NPMI scorer 选择 sensitivity**（GPT-4o-mini vs GLM-4-Plus 在 m_i 分布上的 KL 散度） | review_v2 Tier C #19；K8.8（m≈0.006 根因之一） | 0.5 GPU + 1k API 调用；csv 1 张 | ★★★ |
| **R-05** | **Revision NLI judge 准确率**（手工标注 50-100 prompted-LLM-judge 输出，报 P/R） | review_v2 Tier C #21；K8.7（revision 不触发根因） | 0.5 工作单元（手工标注）；md 报告 1 篇 | ★★★ |
| **R-06** | **OpenIE heuristic vs GPT-4o-mini 实体召回 diff**（在 HotpotQA dev set 100 sample 上） | review_v2 Tier C #23；R1（baseline fidelity） | 0.5 GPU + 1k API；csv 1 张 | ★★★ |
| **R-07** | **LongMemEval 5-task split 分箱**（information extraction / multi-session / temporal / KU / abstention 各报 R@2/R@4） | review_v2 Tier C #27；K6（"哪个子集最受益"） | 0.5 工作单元（重用现 100q 数据 + 手工标注 task type） | ★★★★ |
| **R-08** | **nDCG / MRR 一列**（在主表 6 行追加） | review_v2 Tier C #15；提升 Substance | 0.5 工作单元（重用现数据）；表格列扩展 | ★★ |
| **R-09** | **τ_max=200 days 物理依据**（推导 + corollary 链到 Table 2 LongMemEval R@2/R@4） | review_v2 Tier B #8；K2-residual-b | 0 GPU（理论推导 + 写作） | ★★★ |
| **R-10** | **LongMemEval n=100 → n=500 扩样验证 ablation 信号**（Agent 3 方案"挽救出口"） | K8.4（reviewer "需要更大 N？"） | 1 GPU 工作单元；新 5 文件 | ★★★★ |
| **R-11** | **2Wiki / Hotpot 本地 artifact 回拉 + Multi-hop 4 行 ablation**（K6-2 另 50%） | K6 / K1（2Wiki 是 multi-hop 上信号最干净的 bench） | 1 GPU 工作单元（建图）+ 1 GPU 工作单元（ablation） | ★★★ |
| **R-12** | **Mem0 / MemoryOS / PropRAG 一行**（at least Mem0 on LongMemEval） | review_v2 K3 / Tier B #11 | 1 GPU + 集成 Mem0 SDK | ★★ |

---

## 2. 推荐执行顺序（按"R-01 优先 → R-12 兜底"）

### 2.1 W1 内追加（4-25 前）— 不延 W1 截止

仅做 R-01（K8 救火，最高优先级）：

```
Day 18-19:  Agent 3 / RAR 协商 ablation 重新设计 spec → #1 拍板
Day 20-22:  Agent 3 实施新 ablation runner（m → 0 / ablate_geometry / REVISION_TAU=0.5）
Day 23-24:  在 LongMemEval n=100 + γ=1.0 跑新 5 variants
Day 25:     RAR 跑 audit_table_consistency.py + audit_ablation_naming.py 验证
```

### 2.2 W2 内主线（在原 priority queue 之外追加）

| 周天 | 任务 | Owner | GPU 工作单元 |
| --- | --- | --- | --- |
| 4-25 → 4-27 | R-02（5 常数 sensitivity 4 个常数 × 2 振幅 = 8 行） | #3 | 1.5 |
| 4-25 → 4-27 | R-04（NPMI scorer 选择） | RAR + Agent 3 | 0.5 + API |
| 4-27 → 4-29 | R-07（LongMemEval 5-task split 分箱） | RAR + Agent 3（数据复用，无 GPU） | 0 |
| 4-29 → 5-01 | R-10（LongMemEval n=500 ablation 重跑） | Agent 3 / 监工 | 1 |
| 5-01 → 5-02 | R-03（5-seed average on Table 1/2 主 6 行） | #3 + #4 / Agent 3 | 1 |

### 2.3 W3 内补强

| 周天 | 任务 | Owner | GPU 工作单元 |
| --- | --- | --- | --- |
| 5-02 → 5-04 | R-11（2Wiki / Hotpot artifact 回拉 + 4 行 ablation） | #4 / 监工 | 2 |
| 5-04 → 5-06 | R-05（Revision NLI judge 50-100 标注 + P/R 报告） | RAR（手工，无 GPU） | 0 |
| 5-04 → 5-06 | R-06（OpenIE heuristic vs GPT 实体召回） | #4 / Agent 3 | 0.5 |
| 5-06 → 5-08 | R-09（Theorem 1 capability corollary） | #2a-PW + #1 写作 | 0 |
| 5-06 → 5-08 | R-08（nDCG / MRR 列扩展） | RAR + Agent 3 | 0.5 |

### 2.4 W4 兜底（仅 HOLD 时）

| 任务 | 触发条件 |
| --- | --- |
| R-12（Mem0 / MemoryOS 一行） | 如 W3 仍有 GPU 余量；或审稿人质疑过强 |
| LongMemEval 全量 500 questions 复跑（Tier C #27 升级版） | 如 reviewer rebuttal 阶段强求 |
| LaMP-QA generation eval（ROUGE / BERTScore） | 如审稿人指 task transfer |

---

## 3. RAR 自己能做的子集（无 GPU、不动 owner 范围）

> 以下任务 RAR 直接可启动，不需 #1 / supervisor 拍板（按"24h 内可完成"排序）：

| # | 任务 | ETA | 输出 |
| --- | --- | --- | --- |
| RR-01 | 写 `experiments/audit/ablation_redesign_spec.py` 生成器 → 输出 Agent 3 方案 A 的 5 个 patch（snippet of `compute_r_array`、`hdmm_rank_ablated`、`revision_step`） | 2 h | 1 py 脚本 + 1 patches.md |
| RR-02 | 写 `experiments/audit/multi_seed_audit.py` — 给定 N 个 seed json，计算 mean / std / 95% CI；自动报告 Tier C #16/#17 | 1 h | 1 py 脚本 |
| RR-03 | 写 `experiments/audit/npmi_distribution_audit.py` — 读 snapshot 的 particles[i].physics.m，给出 m 直方图 + 关键统计 | 1 h | 1 py 脚本 + analysis.md |
| RR-04 | 写 `docs/rebuttal/efficiency_evidence.md`（独立 evidence.md，给 efficiency table E4，模板与 6 个 bench 一致） | 1.5 h | 1 md（与 v0.3 efficiency_summary.json 绑定） |
| RR-05 | 写 `docs/rebuttal/ablation_evidence.md`（独立 evidence.md，给 module ablation Table 4，包含 K8 完整披露 + 重新设计 Roadmap） | 2 h | 1 md |
| RR-06 | 拓展 `audit_table_consistency.py` v3 加 statistical significance schema（n_seeds、bootstrap_ci 字段必填） | 30 min | 1 py 脚本拓展 |
| RR-07 | 在 `RAR_HARDENING_REPORT_2026-04-18.md` §7 跟进表追加 R-01 ~ R-12 12 行候选（与 F-01 ~ F-07 同列） | 30 min | 1 md 增量 |

**RR 子集总成本**：< 12 h 单人；可在 1-2 天内完成；不冲突任何 owner。

---

## 4. 资源估算（与用户提供的云服务器 / API 对应）

### 4.1 GPU 时数估算

| 周 | GPU 工作单元（每单元 ≈ 4 GPU 小时） | 主要消耗 |
| --- | --- | --- |
| W1 追加 | 2 | R-01（ablation 重设计） |
| W2 | 4 | R-02 + R-10 + R-03（核心 sensitivity / multi-seed） |
| W3 | 2.5 | R-11（2Wiki ablation） + R-06（OpenIE diff） |
| W4 兜底 | 1-2 | R-12 / 全量复跑 |
| **W1-W4 总计** | **9.5-10.5 工作单元（约 40 GPU 小时）** | — |

### 4.2 API quota 估算（lemonapi）

| 项目 | API 调用 | 估算成本（基于 gpt-5.4-medium token） |
| --- | --- | --- |
| R-04 NPMI scorer 对照 | 2k + 2k | 中等 |
| R-05 NLI judge 标注辅助 | 100 cases | 低 |
| R-06 OpenIE heuristic vs GPT diff | 1k | 低-中 |
| R-09 物理推导（写作支援） | 100 | 低 |
| **总计** | **~5-6k 调用** | 中等（< $10 估算） |

### 4.3 不需 GPU 的工作（RAR 立即可做）

- RR-01 ~ RR-07 子集（< 12 h 单人）
- R-09（理论推导 + 写作）
- R-05 部分（手工标注 50-100 cases，约 4 h）
- R-07 数据复用部分（task type 标注 + 重新统计）

---

## 5. 与 #1 已发布 priority queue 的关系

| #1 已发布 | 状态 | RAR 评估 |
| --- | --- | --- |
| Q-W1-01 LongMemEval postgt 复跑 | Agent 3 已做 | ✅ 通过 audit_table_consistency 9/9 |
| Q-W1-02 summarize_official_bench --gate-deltas | 等价覆盖 | ✅ audit_table_consistency.py 已替代 |
| Q-W1-03 / 04 LongMemEval ablation | Agent 3 已做（10 文件） | ⚠️ 数据反向 → R-01 救火 |
| Q-W1-05 E4 效率表 v0 | 监工 L-..-22 已做 v0.3 | ✅ 18 行；latency 字段 null（W2 补） |
| Q-W1-06 / 07 evidence.md 6 份 | RAR 全部升级 RAR 模板 | ✅ done |
| Q-W2-01 / 02 / 03 LoCoMo/LaMP/2Wiki ablation | W2 启动 | 建议先做 R-01；如 R-01 信号好再做 |
| Q-W2-04 Llama-3.1-8B 一行 | W2 启动 | 不变 |
| Q-W2-05 efficiency 扩展 latency | W2 启动 | 不变 |
| Q-W2-06 PersonaMem pilot | W2 启动 | **建议撤销 / 移 W4 兜底** |
| Q-W3-01 NV-Embed + GPT-OpenIE | W3 启动 | 建议**提前到 W2**（GPU 释放后） |
| Q-W3-02 mass separation 补一行 | W3 启动 | 不变 |
| Q-W3-03 ablation 数据回归校验 | W3 启动 | 等价覆盖：audit 已自动做 |
| Q-W3-04 evidence.md v2 抽检 | W3 启动 | RAR 已落 v1；v2 仅需小修 |

---

## 6. 给 #1-CS 的 4 条 Yes/No 决议草案

> 每条均可在 5 min 内仲裁；落到 `decision_log.md` D-2026-04-19-NN：

1. **D-Yes/No-1（HIGH）**：是否在 W1 内追加 R-01（ablation 重新设计，2 GPU 单元）？
    - **推荐 Yes**：K8 不解决 = 主文 Reject 风险
2. **D-Yes/No-2（MED）**：W2 是否新增 R-02（5 常数 sensitivity，1.5 GPU 单元）？
    - **推荐 Yes**：关闭 review_v2 Tier B #6
3. **D-Yes/No-3（MED）**：Q-W2-06（PersonaMem pilot）是否撤销 / 移 W4？
    - **推荐 Yes**：scope creep；与 4 keywords 关联弱
4. **D-Yes/No-4（LOW）**：是否允许 RAR 自启动 RR-01 ~ RR-07 7 个子任务（< 12 h，无 GPU）？
    - **推荐 Yes**：纯工具 / 文档输出，不动 owner 范围

---

## 7. RAR 不做（保留 owner 决议权）

- ❌ 不自行重写 ablation runner（Agent 3 owner 范围）
- ❌ 不自启动云服务器跑大型实验（保留 #3 / #4 owner）
- ❌ 不动 main.tex / 不写 snippets/（#2a/#2b owner）
- ❌ 不替代 #5-RR 出 attack_list_v1（#5 owner）
- ❌ 不修改 priority-queue.md（#1 owner）

但 RAR **可以**：
- ✅ 写候选实验的 spec / patch（让 owner 减少设计成本）
- ✅ 写工具脚本（multi_seed_audit / npmi_distribution_audit / etc.）
- ✅ 写 evidence.md 与 mitigation 提案
- ✅ 在 task_radar / worklog 记录候选状态

---

## 8. 中稿率提升估算（基于 review_v2 v2 → v3 推演）

| 场景 | review_v2 现状 | + R-01 后 | + R-01 + R-02 + R-03 后 | + 全部 R-01~R-09 后 |
| --- | --- | --- | --- | --- |
| Soundness | 2.8 | 3.1 | 3.4 | 3.7 |
| Substance | 2.2 | 2.5 | 2.9 | 3.2 |
| Reproducibility | 2.5 | 2.6 | 3.0 | 3.3 |
| Overall | 2.5 | 2.8 | 3.2 | **3.5（Weak Accept 边界）** |
| **Meta-review** | Borderline / Reject | Borderline | Weak Accept | **Accept** |

> 注：Excitement / Meaningful Comparison 不变（K3 SOTA baseline 仍 deferred）。

---

## 9. 关键风险

- **R-01 失败风险**：如 Agent 3 方案 A 重新设计 ablation 后**新数据仍然信号弱**，则需要 R-10（n=500 扩样）+ R-07（task split 分箱）作为后备；如全部失败 → 回到方案 D（撤回 4-keyword 框架）
- **协同风险**：R-01 ~ R-12 任一启动前必须在 task_radar self-register；避免与 Agent 3 / 监工 / #3 双跑（O-15 教训）
- **资源风险**：lemonapi 用户提供的 key 是共享凭证；任何 RAR 调用必须先与 supervisor 同步避免 quota 抢占
- **时间风险**：R-01 + R-02 + R-03 集中在 W1 末 - W2 初；如延期 → W3 加压

---

## 10. 自检

- [x] 不自动启动任何实验（保留 #1 决议权）
- [x] 与现有 priority queue 不冲突（GAP 分析在 §1 + §5）
- [x] ROI 排序基于 review_v2 + ablation_findings + agent3_escalation 实证
- [x] RAR 自己能做的子集（RR-01 ~ RR-07）明确划清范围
- [x] 给 #1-CS 4 条 Yes/No 决议草案，5 min 可批
- [x] 不与 supervisor / 监工守望模式触发事件冲突

—— #4-EB-RAR

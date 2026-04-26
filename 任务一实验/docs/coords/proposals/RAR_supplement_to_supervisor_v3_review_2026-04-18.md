# RAR 对 Supervisor Shadow Review v3 的补强备忘录（2026-04-18）

> **撰写人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：cross-审稿独立证据交叉验证；**不**重复 supervisor v3 的发现，**只**做 RAR 视角的延伸  
> **关联**：
>
> - `docs/supervisor/review/review_v3_supervisor_shadow.md`（supervisor 18:30 落地）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR 17:55 落地）
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 17:00 落地）
> - `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md`（RAR 18:00 落地，给 #5-RR 的 attack 素材）

---

## 0. 一句话定位

Supervisor v3 shadow review 已**完全独立**地验证了 Agent 3 escalation_002 + RAR ablation_findings 的 K8 finding。本备忘录**不重复**这两项，**只**列 RAR 视角下 supervisor v3 未覆盖的 3 项延伸观察 + 1 项交叉验证总结。

---

## 1. 三方独立证据交叉验证表（极高 confidence 信号）

> **三方均独立工作**：Agent 3 用 N=50 sandbox + 根因 grep；RAR 用 N=100 全量 + γ=8.0 sensitivity + npmi distribution；Supervisor 用 main.tex grep + escalation 文档对账。**三者独立得出同一结论**：

| 维度 | Agent 3 escalation_002 | RAR ablation_findings | Supervisor v3-shadow | 一致结论 |
| --- | --- | --- | --- | --- |
| K8 主张 | 4-keyword 区分度极低（N=50） | γ=1.0 N=100 全量 |Δ| < 0.002；γ=8.0 wo_value 净升 +0.088 | §4.4 lines 484-485 与 ablation 数据**正面矛盾** | ✅ 三方一致 |
| K8 根因 | m≈0.006 + triples=[] + revision_tau=0.85 几乎不触发 | npmi_distribution_audit 三 bench HIGH no_op_risk + 25.7% triples=[] | A2 实现-定义不一致：m≡0 vs m≡mean | ✅ 三方一致 |
| 修复方向 | 方案 A：硬剥离 ablation | R-01 5 patch（A1: m=0）+ Path 3 (Agent 3 自启动) | 改实现按 Agent 3 方案 A | ✅ 三方一致 |
| reviewer 攻击点 | Tier A Kill | K8 attack helper 8 维度 | A1+A2 EXTREMELY HIGH | ✅ 三方一致（K1+K6+K8 三重） |

**Confidence assessment**：3 个独立审计源（不同样本规模、不同分析角度、不同审稿身份）全部得出同一结论 → K8 是**真问题**，不是审计偏差。**任何主文 commit Table 4 ablation 数字必须先关闭 K8**。

---

## 2. RAR 视角下 supervisor v3 **未覆盖**的 3 项延伸观察

### 观察 D-1：γ=8.0 LongMemEval 是负向 sensitivity（supervisor v3 §2.1 数据列出但未独立分析）

**supervisor v3 列出**：γ=8.0 wo_value R@2=0.236 比 full R@2=0.148 高 +0.088。

**RAR 延伸观察**：γ=8.0 在 **LoCoMo / LaMP-QA 上是 SOP 圣常数**（baseline_purity_audit_v1.md §4 + frozen Table 2 一致），但**在 LongMemEval 上变成负向**。这意味着：

- γ 是 **bench-specific 选择**（与现 SOP 铁律五的"圣常数"narrative 冲突）
- 主文若要诚实，附录 §B 必须显式说明 γ=1.0 选 LongMemEval 的依据（而非套用 LoCoMo / LaMP-QA 的 γ=8.0）
- 否则 reviewer 攻击点 K8.2：**implicit P-hacking**（每个 bench 选最优 γ）

**RAR 推荐**：在 D-2026-04-18-09 D.6 决议中**追加要求附录 §B 公开 γ bench-specific 选择**，否则即便 K8 关闭（Path 3 / R-01 patch 成功），γ=8.0 LongMemEval 数据仍是 reviewer 攻击点。

### 观察 D-2：3 个 memory bench 的 K8 是**系统性问题**（supervisor v3 仅评 LongMemEval）

**supervisor v3 §2.1** 仅评 LongMemEval（"the only main-text benchmark where the value-governed mechanism is *active*"）。

**RAR 延伸观察**（来自 `npmi_distribution_audit.py` 输出）：

| bench | n_particles | m_max | soul (m>0.5) | triples=[] % | ablate_value no_op_risk |
| --- | ---: | ---: | ---: | ---: | :---: |
| longmemeval | 1477 | 0.089 | **0** | 25.7% | **HIGH** |
| locomo | 1641 | 0.055 | **0** | 3.7% | **HIGH** |
| lamp_qa | 1229 | 0.096 | **0** | 13.7% | **HIGH** |

**结论**：**3 个 memory bench 全部是 K8 同型根因**。如果在 LoCoMo / LaMP-QA 上跑 ablation（priority queue Q-W2-01 / Q-W2-02），会得到**同样反向数据**。

**reviewer 攻击点扩展**：从"LongMemEval 一个 bench 上 ablation 失败"扩展到"整个 memory family 上 ablation 失败"。

**RAR 推荐**：Q-W2-01 / Q-W2-02 启动**前**，必须先在 LoCoMo / LaMP-QA 上跑 1-2 行 sandbox（5-10 questions）确认 ablation 信号是否反向。如同样反向 → K6（"主张闭环只挂 1 bench"）扩展到 K6+（"3 个 memory bench 都不能挂"）。

### 观察 D-3：supervisor v3 §3 v2.5 stale 修正与 RAR 工作的关系

**supervisor v3 §3** 指出 v2.5 漏读了 main.tex 中已经闭环的 3 处（abstract / intro / contribution）。

**RAR 延伸观察**：本 RAR 在写 6 份 evidence.md 时，已经按 frozen 表数字 + Protocol Delta 模板对每行 main.tex 数字做 1:1 audit；但 RAR **不检查** abstract / intro / contribution 的 narrative 闭环（因为 RAR 的范围是数据层，不是 narrative 层）。

**协同建议**：

- 如 supervisor v3 提议 #2 修 §4.4 lines 484-485，RAR 立即在 audit_table_consistency.py v3 中加一个 `narrative_consistency_check` 子任务（match `largest when ... active` 与 ablation summary 数字）
- 这个 check 可作为 RAR v4 的拓展（暂未实现）

**RAR 推荐**：建议 #5-RR 在 W2 attack_list_v2 中加入"narrative-data 一致性检查"作为常规守门项，不让单方面的 narrative 写作再触发 A1 / A2 类的矛盾。

---

## 3. 一项交叉验证总结：A1 + A2 闭环动作清单

> 三方独立审计已达成共识。以下是**关闭 A1 + A2** 的**最小动作清单**：

| 动作 | owner | 工作量 | 截止 |
| --- | --- | --- | --- |
| 1. #1-CS 立 D-2026-04-18-09 D.6=A（Path 3 或 R-01 patch） | #1-CS | 5 min | 4-19 EOD |
| 2a. **如 D.6=A→Path 3**：等 Agent 3 22:40 完成；RAR 按 `path3_audit_helper_2026-04-18.md` 走 6 个 check | Agent 3 + RAR | 1 night | 4-19 早上 |
| 2b. **如 D.6=A→R-01 patch**：Agent 3 应用 RAR 5 patch；跑新 ablation；RAR 验证 | Agent 3 + RAR | 1 night | 4-19 早上 |
| 3. **如 Path 3 / R-01 任一成功**：Agent 3 / RAR 联合更新 ablation_summary 数字；#2 改 main.tex §4.4 lines 484-485 narrative + §3.2 line 260-261 实现描述 | Agent 3 + RAR + #2 | 30 min | 4-19 中午 |
| 4. **如 Path 3 / R-01 都失败**：触发 D.6=C（ablation 退附录 + narrative 重写），#2 改 §4.4 → "ablation signal weak; module separability is a known limitation under current scorer/snapshot" | #2 + #1-CS | 1 h | 4-19 EOD |
| 5. RAR 写 v4-shadow（自动触发）等待 supervisor v4-shadow review | supervisor | 30 min | 4-19 EOD + 1 day |

---

## 4. RAR 不做（保留 owner 决议权）

- ❌ 不动 main.tex / 不写 review_v3 / 不替 #5-RR 出 attack_list
- ❌ 不发起新 ablation 实验（Path 3 是 Agent 3 owner；R-01 patch apply 是 Agent 3 owner）
- ❌ 不替 #1-CS 决议（D-2026-04-18-09 是 #1 owner）
- ❌ 不替监工 shadow review（supervisor 是 review_v3 owner）

但 RAR **可以**：

- ✅ 跑 audit + npmi 在 Path 3 / R-01 完成后立即验证（已在 `path3_audit_helper_2026-04-18.md` §1-2 列示）
- ✅ 写 v4-shadow review 的 RAR 视角增补（如本备忘录）
- ✅ 在 `RAR_HARDENING_REPORT_2026-04-18.md` § 7 加 D-1 / D-2 / D-3 三项延伸观察
- ✅ 在 D-2026-04-18-09_decision_template.md D.6 添加 RAR 推荐"+ 附录承认 γ bench-specific"细则

---

## 5. 三方协同总结（W1 启动日复盘）

| 角色 | W1-启动日核心产出 | 与其他 agent 协同程度 |
| --- | --- | --- |
| Agent 3 | escalation_001 / 002 / Path 3 in-progress | ✅ 与 RAR + supervisor 三角对齐 |
| supervisor | worklog L-..-01 ~ L-..-26 / shadow review v3 | ✅ 主导协同；写打包请求 D-2026-04-18-09 |
| RAR (本会话) | 7 audit 脚本 / 8 evidence.md / 9 提案 / 8 协同闭环 | ✅ 与 Agent 3 + supervisor 独立验证一致 |
| #5-RR | review_v1 / v2 / v2.5 | ⚠️ v2.5 闭环偏差被 supervisor 独立审稿 catch |
| #2a-PW | main.tex emergency-merge 5 处 | ⚠️ §4.4 lines 484-485 与 ablation 数据矛盾未自检（A-15 风险实证） |
| #2b-PW | staging 4 节 + writers_coords | ⚠️ 戴帽子代写 v2.5 触发 A-15 |
| #1-CS | master plan / standup / agents_alignment | ⏳ 等出 D-2026-04-18-09（关键阻塞） |

**唯一未入位的角色**：#1-CS。一旦 #1 出决议，整个 W1 协同链路自动驱动，本 W1 截止前可达成 K8 关闭 + main.tex Table 4 实数化 + #5 attack_list 包含 K8 + supervisor v4-shadow 二审通过。

---

## 6. 自检

- [x] 不重复 supervisor v3 的 A1 / A2 finding（仅做 RAR 延伸 D-1 / D-2 / D-3）
- [x] 不动 main.tex / 不替 #5-RR 写 attack
- [x] 与 Agent 3 escalation_002 + RAR ablation_findings + supervisor v3 三方对齐
- [x] 给 #1-CS / Agent 3 / #2-PW 明确的 follow-up 清单
- [x] RAR 自身行动选项明确分类

—— #4-EB-RAR

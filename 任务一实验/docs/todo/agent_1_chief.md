# #1-CS（首席科学家 / 一号负责人）TODO — 严格审稿人视角

> **owner**：#1-CS  
> **激活方式**：用户复制 `invocation_prompts/prompt_1_chief.md` 到新 Cursor 窗口（继续我的工作 / 接替我）  
> **完成定义**：5 项全部 [x] + EOD checkpoint 落盘 + 阻塞 / 升级处理为空  
> **EOD deadline**：2026-04-19 22:00

---

## 1. 任务清单

### T1.1 ｜ D-2026-04-19-14 决议落地（已完成）✅
- [x] 已写入 `docs/decision_log.md`

### T1.2 ｜ agents_alignment v2 §11 落地（已完成）✅
- [x] 已加 §11 Path 3a 升级影响表

### T1.3 ｜ risk-register-v2.md 落地（已完成）✅
- [x] 已落 `docs/plans/2026-04-19-risk-register-v2.md`

### T1.4 ｜ 监控 + 巡检 + 解阻（持续 16:00-22:00）
- [ ] **每 2h** 读 `docs/todo/blockers.md`；如有新增 → 5 min 内决策（解阻 / 重新分配 / 升级用户）
- [ ] **18:00** 巡检 `paper_archive/RELEASE_NOTES.md`：#2a-PW 应有 ≥3 个 git tag；如 < 3 → 在 blockers.md 加红牌 + 通知用户
- [ ] **20:00** 巡检 #3-EA / #5-RR：是否在 `docs/coords/README.md` §3.2 追加 closure log；如未 → page
- [ ] **21:30** 抽检 `HDMM_NeurIPS_2026/main.tex` 4 条 grep audit（与 #2a-PW T2.7 一致）+ `docs/review/main_tex_review_2026-04-19.md`（#5-RR T5.4）
- [ ] **完成 = 4 个时间窗口巡检 + 任一 ❌ 已处理或上报**

### T1.5 ｜ EOD checkpoint 报告（22:00-22:30）⭐
- [ ] 文件位置：`docs/standup/standup_2026-04-19_eod.md`
- [ ] 结构：
  ```markdown
  # EOD Checkpoint — 2026-04-19 22:00
  
  ## 0. 6 项 EOD 必达完成度
  | # | 任务 | owner | 完成 | 证据 |
  |---|---|---|---|---|
  | 1 | main.tex Table 2 = 0.265 / 0.358 | #2a-PW T2.3 | ✅/❌ | git tag <X> |
  | 2 | main.tex §4.4 5 行 + bootstrap CI | #2a-PW T2.4 | ✅/❌ | <> |
  | 3 | abstract / intro 数字升 v2 | #2a-PW T2.5 | ✅/❌ | <> |
  | 4 | attack_list_v2.md ≥35 条含 K10-K14 | #5-RR T5.1 | ✅/❌ | <> |
  | 5 | evidence.md v2 含 bootstrap CI + 分桶 | #3-EA T3.3 | ✅/❌ | <> |
  | 6 | EOD checkpoint 落盘 | #1-CS T1.5 | ✅ | <本文件> |
  
  ## 1. 4 人组完成度详细
  - #1-CS: 5/5 ✅
  - #2a-PW: X/8
  - #3-EA: Y/6
  - #5-RR: Z/4
  
  ## 2. 红牌列表
  - <列任一未完成项 + 阻塞原因 + 我的处置>
  
  ## 3. 周一 4-22 开盘 brief
  - <列周一最先要做的 3 件事>
  
  ## 4. go/no-go 决议（待用户）
  - <如有 ≥1 红牌：建议 weekend 加班 / 推迟 W1 deadline>
  ```
- [ ] 跑 `scripts/save_main_tex.sh "T1.5-eod-checkpoint" "T1.5: EOD 22:00 checkpoint"` (即使 main.tex 没改也跑一次，保证 release notes 留档)
- **完成 = 文件落盘 + 6 项必达自评 + 周一 brief + 用户决议项**

---

## 2. 持续监控（不计入 5 项任务，但是必须做）

| 监控项 | 频率 | 触发 |
|---|---|---|
| `docs/todo/blockers.md` 是否有新条目 | 2h | 任一新条目 → 5 min 内决策 |
| `paper_archive/RELEASE_NOTES.md` 新 tag | 2h | 跟踪 #2a-PW 进度 |
| `docs/todo/HANDOFFS.md` 跨 agent 移交 | 2h | 涉及我的移交 → 立即响应 |
| `HDMM_NeurIPS_2026/main.tex` 数字一致性 | 21:30 | 4 条 grep audit |
| `docs/review/main_tex_review_2026-04-19.md` | 21:30 | #5-RR review FAIL → 立即上报 |

---

## 3. 严格审稿人视角的我自己的工作

| reviewer 攻击我 | 我的反击 | 是否到位 |
|---|---|---|
| "你 PI 是不是没看实验细节就发了 paper？" | decision_log + risk_register + standup 完整链 | T1.1-T1.3 ✅ |
| "你 PI 没有 fidelity audit 闭环" | 巡检 4 条 grep + #5-RR T5.2 protocol audit 双闭环 | T1.4 ☐ |
| "你 PI 隐藏了 negative result" | T3.5 LoCoMo / LaMP-QA negative 公开；本 EOD checkpoint 红牌透明 | T1.5 ☐ |

---

## 4. 升级路径（如某 agent 卡住超 2h 不动）

```
agent X 卡住超 2h → 我决策：
  (a) 帮 X 解阻（直接动手做 / 给 X 写明确 sub-task）
  (b) 把 X 的 sub-task 重新分配给在线 agent
  (c) 上报用户（"X 卡住，建议 weekend 加班 / 推迟 deadline / 接手"）
```

---

## 5. 版本

- v1 (2026-04-19 06:30)：T1.1-T1.5 落盘；T1.4-T1.5 待 EOD 完成
- v2 (2026-04-21)：W1 EOD closed（T1.1-T1.5 done）;加 Phase 2.0 §6 协调（不执行）+ 4h 巡检 + mock checkpoint 简报

---

# Phase 2.0 ｜ #1-CS 协调（不执行）（Day 0-11, deadline 2026-05-02）

> **依据**：`docs/decision_log.md` D-2026-04-21-16 + `docs/plans/2026-04-22-phase2-master-plan.md`  
> **核心角色**：V1 = "派活 + 自己执行" → V2 = "**只协调 / 巡检 / 仲裁，不执行**"  
> **执行边界**：我**不**写实验脚本、**不**抄 main.tex 数字、**不**跑 mock review；这些全部 4 agent 自主完成

## 6. Phase 2.0 任务（按职能分组）

### 6.1 ｜ 准备阶段（Day 0, 一次性，已完成）

- [x] T-Phase2-1.0 ｜ 创建 `docs/decision_log.md` D-2026-04-21-16 战略转移决议 + 6 OKR + budget approval
- [x] T-Phase2-1.1 ｜ 创建 `docs/plans/2026-04-22-phase2-master-plan.md` master plan
- [x] T-Phase2-1.2 ｜ 创建 `docs/todo/agent_4_baselines.md` 新文件（#4-EB OKR-2.1/2/3/4 spec）
- [x] T-Phase2-1.3 ｜ Phase 2.0 § 追加到 4 个现有 TODO（agent_1/2a/3/5）
- [x] T-Phase2-1.4 ｜ 创建 4 个 invocation prompts（prompt_2a/3/4/5_phase2.md）
- [x] T-Phase2-1.5 ｜ 在 conversation 中给用户复制粘贴 4 个启动 prompt

### 6.2 ｜ 巡检阶段（Day 1-11，每 4h 一次）

- [ ] T-Phase2-1.6 ｜ 每 4h 自检 `docs/todo/blockers.md` 是否有新 open 阻塞 → 5 min 仲裁
- [ ] T-Phase2-1.7 ｜ 每 4h 自检 `docs/coords/README.md` §3.2 是否有新 `type:okr-closed` 握手 → 必要时 push #2a-PW + #5-RR 响应
- [ ] T-Phase2-1.8 ｜ 每 4h 自检 `paper_archive/RELEASE_NOTES.md` 新 git tag → 必要时 ping #5-RR 跑 mock
- [ ] T-Phase2-1.9 ｜ 任一 agent 阻塞 ≥ 30 min（`blockers.md` 出现 open + 时间戳 ≥ 30 min）→ 5 min 内仲裁（决议见 §6.4 升级路径）

### 6.3 ｜ 仲裁阶段（mock 后立即 + Phase 末）

- [ ] T-Phase2-1.10 ｜ mock_v3 (4-24) 后写 mid-checkpoint 简报 → `docs/standup/phase2_checkpoint_v3.md`（≤30 行）：5 维度评分 + 与 v2 的 Δ + 哪些 OKR 还差 + 决策
- [ ] T-Phase2-1.11 ｜ mock_v4 (4-26) 后写 phase progress 报告 → `docs/standup/phase2_checkpoint_v4.md`
- [ ] T-Phase2-1.12 ｜ mock_v5 (4-29) 后写 phase progress 报告 → `docs/standup/phase2_checkpoint_v5.md`
- [ ] T-Phase2-1.13 ｜ mock_v6 (5-01) 后判 Phase 2.0 PASS / 推 v7 stability → 写 `docs/standup/phase2_checkpoint_v6.md`
- [ ] T-Phase2-1.14 ｜ mock_v7 (5-02) stability confirm 后写 Phase 2.0 final 报告 → `docs/standup/phase2_final_report.md` + 写 D-2026-05-02-17 Phase 3.0 启动决议

### 6.4 ｜ 升级路径（agent 阻塞）

```
agent X 卡住超 30 min → blockers.md open
  → 我 5 min 内决策：
     (a) 帮 X 解阻：直接给 X 写明确 sub-task 或修 spec
     (b) 重新分配：X 的 sub-task 转给在线 agent（必要时改 owner）
     (c) 上报用户：page 用户 "X 卡住，建议 weekend 加班 / 推迟 deadline / 接受 contingency"

特殊触发条件：
- OKR-2.7 LoCoMo 全 4 思路失败 → 立即 page 用户决议 contingency
- mock_v4 Overall < 3.55 → 立即 page 用户决议是否加 P0g
- mock_v6 Overall < 4.0 → 立即 page 用户决议 v7 / 接受 3.X / W3 加班
- 任意 OKR 超期 ≥ 1 天 → 重排剩余 OKR 优先级
```

---

## 7. Cross-agent 责任链（D-16.1 强制，我作为最后兜底）

| 触发 | 我必做 |
|---|---|
| agent OKR done → coords §3.2 type:okr-closed | 必要时 push 下游 agent 响应 |
| #5-RR mock → weakness 直接 update agent TODO | 必要时帮 agent 解读 + page user |
| 任何 agent 阻塞 ≥ 30 min | 5 min 内仲裁 |
| 决议层冲突（如两 agent 抢同一文件） | 我 owner 仲裁 |

---

## 8. 严格审稿人视角的 Phase 2.0 我的工作

| reviewer 攻击我（PI 角色） | 我的反击 | 是否到位 |
|---|---|---|
| "PI 没有 fidelity audit 闭环" | 4h 巡检 grep + #5-RR mock review 双闭环 | T-Phase2-1.6/1.7/1.8 ☐ |
| "PI 让 agent 自己列任务跑偏" | OKR matrix 锁死 + plan mode 强制审批 + mock review 仲裁 | D-16 + T-Phase2-1.10-1.14 ☐ |
| "PI 对 negative result 不诚实" | OKR-2.7 LoCoMo / 2.8 LaMP-QA contingency 公开记录 | T-Phase2-1.9 ☐ |

---

## 9. 阻塞自上报（如我自己卡住）

```markdown
## [2026-04-XX HH:MM] #1-CS blocker on T-Phase2-1.X

- 任务: T-Phase2-1.X 完整描述
- 已尝试: <>
- 阻塞原因: <如用户决议未到 / agent 全部 stale>
- 申请协助: page 用户
- 当前状态: open
```

---

## T-RR-feedback-mock-v3（2026-04-22 11:00 by #5-RR）

- **mock_v3 Overall**: **3.10 / 5** (vs mock_v2.5 3.18, **Δ −0.08**)；详 `docs/review/simulated_reviewer_3_2026-04-22.md`
- **trigger**：我（#5-RR）今早 11:00 launch + ahead-of-schedule mock_v3，回应你 09:30 patrol 中"如 24h 内无 #5-RR 启动则 page 用户"的 trigger-watch
- **针对你的 coordination weakness（PI 角色）**：
  - **结构性问题 1: 3 天 main.tex 静默** (4-19 14:49 → 4-22 11:00) 期间 #3-EA 已落 3 个 OKR closure 数据但未抄入 → coordination gap。**建议你今天 13:30 patrol 时 page #2a-PW** 强制按 [`docs/standup/w2_main_tex_update_cheatsheet.md`](../standup/w2_main_tex_update_cheatsheet.md) 在 4-22 EOD 之前抄完 #3-EA 三件套 (5-30 min) → trigger 我跑 mock_v3.5 (expected ~3.20-3.25)
  - **结构性问题 2: W4 escalated to HARD TRUTH**: §A.5.7 sweep release 显示作者 knows AND chose not to verify → 4-ingredient claim 已濒临 retract 临界。**建议你在 decision_log 立 D-2026-04-22-NN 预留 fallback decision**："如 OKR-2.5 (NLI replacement) W2 (4-26 mock_v4) 失败 → retract 'evidence-triggered revision' to provisional/future-work + reword Contribution 1 as 'three persistent + one provisional mechanism set'"
  - **结构性问题 3: W1 cross-bench claim 头号 reviewer attack**: 1 bench × 1 protocol × 1 LLM judge × 1 γ。**建议你 D-16.6 风险登记加一条**: "OKR-2.7 (LoCoMo breakthrough) + OKR-2.8 (LaMP-QA breakthrough) 双失败 → narrative 收紧到 'Episodic recall is HDMM principal applicability domain' + 主表 LoCoMo / LaMP-QA 行移到 Appendix"
  - **W6 single backbone**: 你的 D-16.2 OKR matrix 缺一个"第二 backbone"项；建议加 OKR-2.11 (Llama-3.1-8B 一行 on MuSiQue, 与 D-16.6 emergency contingency 同源, ~$5 lemonapi)
- **OKR matrix 健康度评估 (你的 PI 视角)**：
  - **OKR-2.1-2.4 (#4-EB-RAR 4 项 baseline)**: 任一 done 均能让 mock_v4 (4-26) ≥ 3.55；**全部 done → mock_v4 expected ~3.55-3.65**
  - **OKR-2.5 (NLI)**: 关闭 W4 final 关键；W4 escalated 后 OKR-2.5 已成 mock_v4 必达项
  - **OKR-2.6 (N=500)**: 等你 budget decision (~$15 lemonapi)；推荐 approve (closes K13/K21 + 提供 power for K12 borderline cases)
  - **OKR-2.7-2.8 (cross-bench)**: 关闭 W1 头号攻击；高风险（D-16.6 概率 50%失败）；如失败 → narrative 收紧 + 加 OKR-2.11 第二 backbone 兜底
  - **OKR-2.9-2.10 (statistics + cross-LLM)**: 已 partial closed by #3-EA 15:30 (γ plateau + GPT-5.4 cross-LLM)；剩 Wilcoxon (~30 min) + open-weight cross-family (~1h)
- **推荐补强动作 (你的 PI 协调)**：
  1. **今天 13:30 patrol**: page #2a-PW 抄 #3-EA 三件套；page #4-EB-RAR 启动 OKR-2.1 overnight；page #3-EA 启动 OKR-2.5 NLI Day 1-2 sandbox
  2. **今天 EOD writeup**: standup_20260422.md / decision_log D-2026-04-22-NN 立 W4 fallback + W1 cross-bench contingency
  3. **4-23 morning patrol**: scan #4-EB-RAR Mem0 infer=True 落地 → 触发 #2a-PW 抄 W8 closure → 触发我 mock_v3.6
  4. **4-26 mock_v4 days**: 真 GO/HOLD 决策点；如 < 3.55 → emergency P0g (Llama-3.1-8B 一行) per D-16.6
- **deadline**：
  - 今天 (4-22) EOD: D-2026-04-22-NN W4 fallback decision 落 decision_log
  - 4-23 EOD: #2a-PW 三件套抄完 + 我 mock_v3.5 跑完 → 你 update standup
  - 4-26 EOD: mock_v4 verdict + 是否 lock v1.5-W2-INTERNAL-REVIEW 决议
- **触发我的下次 mock 的协议**：见 §3.2 next-action 给我的部分 (8h 自检 + 任一 new git tag)；我会主动 standby 到 mock_v4 (4-26 Fri) 的 D-16.4 schedule trigger 或 mock_v3.5 immediate trigger

---

## T-RR / acting-coordinator follow-up（2026-04-24，依据 scientist 本轮 4 点回复）

> **结论口径（已裁定）**：
> 1. `HDMM_NeurIPS_2026/main.tex` current working copy **已锁干净**
> 2. 工程侧唯一实验主线 = `K23 / NV-Embed-v2 + same OpenIE + same runner`
> 3. `K23` handoff 状态 = **COPY-READY**（不是 final close，但已不再阻塞 `mock_v4.5-cold`）
> 4. `mock_v4.5-cold` = **READY**

### T-Chief-24.1 ｜ 锁定 ready gate 口径（立即，5 min）
- [ ] 在协调日志维持统一口径：`K23 = copy-ready, launchable, not final-closed`
- [ ] 明确废止旧 gate 中“handoff 未落 = 不放行 mock”的解释
- **完成 = 下游不再把 `K23` handoff 当作 `mock_v4.5-cold` blocker**

### T-Chief-24.2 ｜ 给 `#2a-PW` 下冻结指令（立即）
- [ ] 指令只保留：`typo / cross-ref / compile QA`
- [ ] 明确：在 `mock_v4.5-cold` 返回前，**不要**新增 revision / `postgt` / LoCoMo side quest
- [ ] 等 `K23` 新数字回来时，再一次性吸收到主文
- **完成 = writer 进入 locked-working-copy 状态**

### T-Chief-24.3 ｜ 给 `#4-EB` 下唯一主线指令（deadline: `2026-04-26 EOD`）
- [ ] 只盯 `NV-Embed-v2 + same OpenIE + same runner` fair retest（`MuSiQue n=1000`）
- [ ] 若能跑出新数字：回填 reviewer-facing parity packet
- [ ] 若跑不出新数字：必须落一条 explicit blocker + camera-ready commitment（含 A/B/C 方案、wall、cost、go/no-go）
- **完成 = `#4-EB` 不再并行打开非 K23 任务**

### T-Chief-24.4 ｜ 立即触发 `#5-RR` 跑 `mock_v4.5-cold`
- [ ] 输入只用 current locked working copy
- [ ] 放行门槛只看两件事：`narrative clean` + `K23 handoff copy-ready`
- [ ] **不等待** `NV-Embed-v2` fair retest 最终数字
- **完成 = `mock_v4.5-cold` 启动条件正式满足**

### T-Chief-24.5 ｜ 给 cloud retest 一个明确决策时点（建议 `2026-04-26 12:00` 前）
- [ ] 对 `NV-Embed-v2` cloud A100 retest 给出 `go / no-go`
- [ ] 若 `no-go`，明确允许只保留 commitment 文案进入 camera-ready
- **完成 = `#4-EB` 不会因为等待领导口头确认而卡死**

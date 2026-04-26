# HDMM 现有规则文档矛盾 / 漏洞清单（监工 Audit Findings）

> 维护人：监工（Supervisor）
> 用途：对 `MASTER_INDEX.md` / `conflict_prevention.md` / `coords/README.md` / `role_prompts.md` / `decision_log.md` 等顶层文档之间的口径矛盾、漏洞、命名不一致进行登记，**强制要求 #1 出仲裁决议**。
> 编号：A-N；状态机：`open → resolved`（resolved 必须配 `decision_log.md` 的 D 编号）。

---

## A-1 ｜ `main.tex` 写权口径冲突

- **冲突文档**：
  - `docs/conflict_prevention.md §1`：`main.tex` Owner = #2 唯一写权
  - `docs/team/role_prompts.md` #3 P2 任务 7 / #4 P2 任务 8：要 #3 #4 直接抄表入 main.tex
- **影响**：W3 极易出现 git 覆盖。
- **监工请求 #1 决议**：选 (a) 维持 #2 唯一写权，#3/#4 通过 snippet `\input{}` 协作；(b) 改 conflict_prevention.md，承认 #3/#4 在 P2 阶段获临时写权但需排他锁。
- **状态**：open
- **关联**：`overlap_register.md` O-1

---

## A-2 ｜ ablation 文件命名两套口径

- **冲突文档**：
  - `role_prompts.md` #3 P0 任务 2：`longmemeval_s_100k_gamma_1_hdmm_ablation_{value,...}.json`
  - `coords/README.md §4.2`：`{bench}_<config_tag>_hdmm_ablation_{value|...}.json`，且 config_tag 应含 `fixed06`
- **影响**：实际落盘后两份文档无法 1:1 检索。
- **监工请求 #1 决议**：明确单一事实源，更新另一份。
- **状态**：open
- **关联**：`overlap_register.md` O-2

---

## A-3 ｜ 数字回填规则与"直接抄 frozen"两套口径

- **冲突文档**：
  - `conflict_prevention.md §3.4`：实验 → evidence.md → #5 签字 → #2 抄入
  - `role_prompts.md` #2 P0 任务 1：直接抄 `2026-04-16-main-text-tables-freeze.md`
- **影响**：复跑数字与 frozen 文档微差时（< 0.5%）无 tie-break 规则。
- **监工请求 #1 决议**：明确"主文唯一数字源 = frozen 文档"或"主文必须从 evidence.md 抄"，不能两可。
- **状态**：open
- **关联**：`overlap_register.md` O-3、O-7

---

## A-4 ｜ #1 自身 prompt 与 SLA 缺失

- **缺失文档**：`role_prompts.md` 没有 #1 Chief Scientist 这一节
- **影响**：所有"找 #1"无应答 SLA；阻塞最长堵到下次站会（7 天）。
- **监工请求 #1 决议**：补 §0.5 #1 Chief Scientist prompt，含 SLA（HIGH 4h / MED 24h / LOW 周会）+ 升级队列文件位置。
- **状态**：open
- **关联**：`overlap_register.md` O-6

---

## A-5 ｜ frozen 文档"轻微漂移"是否触发重新冻结无规则

- **缺失规则**：`conflict_prevention.md §4` 只说"复跑产新数字必须落新文件保留旧文件"，但**没说**复跑结果与 frozen 微差（< 0.5%）时 frozen 是否更新。
- **影响**：sanity reproduce 100% 通过但数字微移时，主文 / abstract 抄哪个？
- **监工请求 #1 决议**：写一条决策："< 0.5% 视为统计抖动，frozen 不动；evidence.md 注脚备案；> 0.5% 触发 freeze v2 流程"。
- **状态**：open
- **关联**：`overlap_register.md` O-7

---

## A-6 ｜ W1 时间线隐含死锁（fidelity 抽检 vs 落表）

- **冲突文档**：
  - `standup_20260418.md` W1-T1（#2 落表 4-25 18:00）vs W1-T8（#5 protocol_audit 4-25 18:00）— 同截止
  - `conflict_prevention.md §3.4` 要求 #5 抽检 → #2 抄入
- **影响**：可能 #2 已 commit，#5 才发现 fidelity 错。
- **监工请求 #1 决议**：把 W1-T8 截止收紧到 4-24 18:00，或要求 #2 在 4-24 出"待签字版"占位 commit，4-25 才 finalize。
- **状态**：open
- **关联**：`overlap_register.md` O-4

---

## A-7 ｜ scope creep 三任务"已写入 prompt 但缺独立签字"

- **未签字任务**：
  - PersonaMem pilot（`role_prompts.md` #3 P1 任务 5）
  - Llama-3.1-8B（`role_prompts.md` #4 P1 任务 4）
  - NV-Embed-v2 + GPT-OpenIE（`role_prompts.md` #4 P2 任务 7）
- **冲突**：`conflict_prevention.md §5` 要求"任何加新 baseline / 新 benchmark 必须 #1 #5 双签"，但 `decision_log.md` 没有这三条记录。
- **监工请求 #1 决议**：要么追加 3 条 D 决议补签字；要么从 prompt 中移除直至 W3 站会再议。
- **状态**：open
- **关联**：`overlap_register.md` O-8

---

## A-8 ｜ postmortem 文件命名易碰撞

- **缺失约束**：`coords/README.md §0.7` 命名 `postmortem_phaseN_HHMM.json`，未带工位 ID 前缀。
- **监工请求 #1 决议**：把 §0.7 改为 `postmortem_{a|b}_phaseN_HHMM.json`（#3 = a，#4 = b）。
- **状态**：open
- **关联**：`overlap_register.md` O-9

---

## A-9 ｜ #5 → #2 references.bib 反馈通道未定

- **缺失通道**：`conflict_prevention.md §1` 写 #5 read+propose，但 #5 实际通过 `review_v*.md` 哪一节反馈 bib 错位没说明。
- **监工请求 #1 决议**：定一种方式：要么 #5 出 `bib_audit_v{N}.md`，要么 review_v*.md 强制保留 §"bib audit"段。
- **状态**：open
- **关联**：`overlap_register.md` O-10

---

## A-10 ｜ `MASTER_INDEX.md` 未收录 `docs/coords/` 与 `docs/supervisor/`

- **缺失索引**：`MASTER_INDEX.md` §1–§7 没有指向 `docs/coords/README.md`（实验员握手簿）与 `docs/supervisor/`（监工记录簿）。
- **影响**：新成员入场无法发现这两类协作记录。
- **监工请求 #1 决议**：在 §1 增加两行：
  - `跨实验员握手簿 | docs/coords/README.md | #3 #4 必读，#1 #5 选读`
  - `全场监工记录簿 | docs/supervisor/README.md | 全员选读，#1 必读`
- **状态**：open

---

## A-11 ｜ 监工独立性临时失效（角色合并需 #1 书面备案）→ **CLOSED 2026-04-18 17:21**

- **背景**：用户授权监工接 #3 + #4 任务（"两位实验员已阵亡"），监工同时是实验执行者 + 文档监督者；`supervisor/README.md §0` 原本写"监工不跑实验"该条临时失效（实验部分）。
- **closure 触发条件**（已成立 2026-04-18 17:21）：
  - **#3** 已通过 `docs/agent3_fidelity_guard/` 复活
  - **#4** 已通过 `experiments/audit/` + RAR 升级 multi-hop evidence.md 复活
- **closure 后续约束**（已恢复）：
  - 监工绝不再写入 `data/official_bench/**` / `data/longmemeval_*` / `docs/rebuttal/**`
  - 监工今日 executor 产出作为"过渡产物"留存，owner 应是 #3/#4，请二位在 W2 内复审
- **关联**：`overlap_register.md` O-12（→ closed）；worklog L-..-20

---

## A-12 ｜ #1 D-02..D-08 决议密集落地，但与 audit_findings A-1/A-2/A-3/A-5/A-6/A-7 未对齐

- **背景**：本日 #1 在 `decision_log.md` 新增 7 条决议（D-02 术语 / D-03 W4 决策矩阵 / D-04 NeurIPS 备投 / D-05 故事脊柱 / D-06 定位简报 / D-07 Rebuttal 政策 / D-08 协作合同），全部针对**写作 / 审稿 / 投稿政策**层；audit_findings 当时主要是协作冲突类（写权 / 命名 / 数字流向 / SLA / 时间死锁 / scope creep / 索引）。
- **冲突**：
  - **A-1（main.tex 写权）** 仍 open，但 #2a 已直接抄表入 main.tex；现实已经先行。
  - **A-2（ablation 命名空间两套口径）** 仍 open，W1-T4 一旦启动就要求二选一。
  - **A-3 / A-5（数字回填规则 + 微差是否回滚）** 仍 open，本日 #2a 抄入的数字虽然 1:1 等于 frozen，但下一次复跑必然触发该规则缺位。
  - **A-6（W1-T1 vs W1-T8 同截止 4-25 18:00 死锁）** 仍 open。
  - **A-7（PersonaMem / Llama-3.1-8B / NV-Embed-v2 三项 scope creep 缺独立签字）** 仍 open。
- **监工请求 #1 决议**：在下一条 D-2026-04-18-09（或 W1 末站会）一次性给 5 条 micro-decision，分别对应 A-1/A-2/A-3/A-5/A-6/A-7（A-1 可与 A-12 合并为"main.tex 双写者治理决议"）。
- **状态**：open
- **关联**：`audit_findings.md` A-1, A-2, A-3, A-5, A-6, A-7

---

## A-10（更新）｜ MASTER_INDEX 已收录新政策文档，但 docs/coords/ 与 docs/supervisor/ 仍未入索引

- **状态**：open（部分解决）
- **新观察**：`MASTER_INDEX.md §1` 本日已加 collaboration_contract / story_one_pager / positioning_brief / glossary / W4 决策矩阵 / NeurIPS 备投 / Rebuttal 政策 7 行 ✅；但监工建议的两条仍未加入：
  - `跨实验员 / 跨写作者握手簿 | docs/coords/README.md + docs/coords/writers_coords.md | #2a #2b #3 #4 必读，#1 #5 选读`
  - `全场监工记录簿 | docs/supervisor/README.md | 全员选读，#1 必读`
- **监工请求 #1 决议**：在 §1 末追加上述两行；或在 §0 单设"协作 / 监工"小节。

---

## A-13 ｜ MASTER_INDEX §5 stale → **CLOSED 2026-04-18 19:10**

- **closure 触发条件**（已成立 2026-04-18 19:10）：
  - 监工接 #1 后执行 D-2026-04-18-09 第 13 项
  - `MASTER_INDEX.md §5` 已改为 "3 RAR 升级版 + 3 过渡版"（不再是 "4 行待补"）
  - 数字源唯一性规则明文（同时消化 A-3 + D-09 第 6 项）
- **关联**：worklog L-..-29

---

## A-17 ｜ 监工接 #1 首席科学家期间，需 #5 真身入位后对监工 D 决议加倍审计

- **冲突描述**：
  - 监工 2026-04-18 18:50 起以 #1 身份拍板 D 决议（用户授权）
  - 监工原本是第三方观察者；现在同时掌握决策 + 监督 + shadow review 三权
  - 没有任何 Agent 可以复核监工的 D 决议（A-15 #2b 戴帽子代写也未关闭，无独立红队）
- **影响**：
  - D-2026-04-18-09 ~ D-2026-04-NN 决议都缺乏独立审计
  - 如果监工的判断有偏差（虽然 shadow review v3 §10 自检过 5/5 PASS），整个项目方向可能被带偏
- **缓解**：
  - 所有 D 决议落到 docs/decision_log.md（监工 owner 之外）
  - 决议基于已有事实，不发明新事实
  - 监工以 #1 身份仍然不动 main.tex
- **请求 #5 真身入位后立即审计**：
  - 对 D-2026-04-18-09 整体 13 项决议做 fidelity 抽检（不是抽 1-2 项，是 100% 全审）
  - 对监工"以 #1 身份"产出的所有文件（含 decision_log / MASTER_INDEX 更新 / role_prompts 更新）做独立 review
  - 抽检密度从原 "每周 ≥ 1 行" 升级到 "监工接 #1 期间 100% 决议全审 + 每日抽检"
- **状态**：open
- **关联**：overlap_register O-17；audit_findings A-15（#2b 戴帽子越权）；worklog L-..-27

---

## A-16 ｜ `worklog.md` 编号冲突（多 Agent 同写监工 owner 区域）

- **冲突描述**：
  - `supervisor/README.md §0` 写"监工只动一个目录：`docs/supervisor/`" + "监工 only 写"
  - 但本日实际：
    - **#4-EB-RAR 自落 L-2026-04-18-24 worklog 条目**（"executor (RAR) — 撤候选 + 补强 Agent 3 escalation_002"）
    - 监工本身也用 L-..-17 / L-..-18 编号 → 与某个外部 Agent 同时占用编号 → 命名冲突
- **影响**：
  - 编号重复 → ID 歧义；reviewer 抓 worklog 时无法定位"哪个 L-..-24 是哪个 Agent 写的"
  - 但实质内容互不冲突（信息可读，monk 行为是协作而非冲突）
- **监工请求 #1 决议**：
  - **方案 A**（推荐）：保留"监工 + 自治 Agent 共写"开放；编号引入 owner 前缀如 `L-2026-04-18-SV-25`（监工） / `L-2026-04-18-EB-24`（Agent 4-EB-RAR） / `L-2026-04-18-A3-N`（Agent 3）
  - **方案 B**：恢复"监工 only 写"，外部 Agent 在自己的 owner 目录写（agent3_fidelity_guard / writers / coords/proposals）
- **状态**：open
- **关联**：worklog L-..-25；A-14（7 Agent 阵容应入索引）

---

## A-15 ｜ #2b-PW 戴 #5-RR 帽子代写 review 越权（红队-写作者闭环风险）

- **冲突描述**：
  - `docs/review/review_v2.md` 与 `docs/review/review_v2.5.md` 头部备注承认："本卡由 #2b-PW 在用户授权下临时戴 #5-RR 帽子产出"
  - `conflict_prevention.md §1`：`docs/review/**` Owner = #5；`HDMM_NeurIPS_2026/main.tex` Owner = #2
  - **闭环风险**：#2b-PW 既写 main.tex 又审 main.tex（reviewer 复核自己的 staging）→ 红队独立性失效 + reviewer 评分偏差
- **影响**：
  - review_v2 / v2.5 的评分（Overall 2.85）来自 #2b-PW 自己审自己的 main.tex emergency-merge → 可能存在自我赞许偏差
  - 真实 #5 入位时，可能与 v2 / v2.5 评分有显著差异
- **监工请求 #1 决议**：
  - 在 `decision_log.md` 立 D 决议明确 #2b-PW 戴帽子代写是否合规：
    - 选项 1：合规 — 但要求 review_v2 / v2.5 标"代写版"或"内部 alpha 版"，待 #5 真身入位后出"正式 v3"
    - 选项 2：不合规 — 撤回 v2 / v2.5；W1-T7 deadline 4-23 由 #5 真身重新出（如 #5 不入位则换人 / 由监工以"入位包"协助）
- **状态**：open
- **关联**：overlap_register O-14（#5 未入位）；worklog L-..-25

---

## A-14 ｜ `role_prompts.md` 与 `MASTER_INDEX.md` 应承认 7 Agent 阵容 → **CLOSED 2026-04-18 19:10**

- **closure 触发条件**（已成立 2026-04-18 19:10）：
  - 监工接 #1 后执行 D-2026-04-18-09 第 13 项
  - `MASTER_INDEX.md §0` 已加 7 Agent 阵容声明 + §1 已加 docs/coords/ + docs/supervisor/ + docs/agent3_fidelity_guard/ + docs/coords/proposals/ + Agent 4 RAR 报告
  - `role_prompts.md` 已加 §1.5 #2b + §2.5 Agent 3 fidelity_guard + §3.5 Agent 4-EB-RAR
- **关联**：worklog L-..-29（D-09 第 13 项执行 closure）；overlap_register A-10 也部分关闭

---

## 状态汇总（2026-04-18 v7）

| 状态 | 计数 | 编号 |
|---|---|---|
| open | 5 | A-4, A-9, A-15, A-16, A-17 |
| **mitigating** | **7** | **A-1, A-2, A-3, A-5, A-6, A-7, A-12（D-09 已拍板等执行 owner 落地）** |
| resolved | 0 | — |
| **closed** | 3 | **A-11** ✅（17:21）+ **A-13** ✅（19:10）+ **A-14** ✅（19:10） |

> **新增高优先项**（监工建议 #1 4-22 18:00 前一并 D-2026-04-18-09 决议）：
> - **A-15**（#2b-PW 戴 #5-RR 帽子越权）— 红队独立性 + reviewer 评分偏差
> - **A-16**（worklog 编号冲突）— 命名空间小事，但反映"监工 only 写"规则已被现实推翻

> 监工建议 #1 在 4-25 之前至少 resolve A-1 / A-2 / A-3 / A-11 / A-12（HIGH 关联），其余可分批处理。
> 紧迫：A-12 + A-1 + 新风险 O-13（双 #2 写作者）属同一治理域，建议合并为一条 D 决议处理。

---

## 版本

- 2026-04-18 v1：监工首次审计，识别 10 条规则文档矛盾 / 漏洞。
- 2026-04-18 v2：监工重入巡检后新增 A-11（独立性临时失效）+ A-12（D-02..08 与 A-N 未对齐）；A-10 更新部分解决状态。
- 2026-04-18 v3：实地核对 evidence.md 后新增 A-13（MASTER_INDEX §5 stale，6 份 evidence.md 已存在但缺 aggregate 数值表）。
- 2026-04-18 v4：7 Agent 全员核对后 — A-11 closed（#3 #4 复活）；新增 A-14（role_prompts / MASTER_INDEX 应承认 7 Agent 阵容含子分支）。
- 2026-04-18 v5：项目飞速进化补充巡检后 — 新增 A-15（#2b-PW 戴 #5-RR 帽子代写 review 越权）+ A-16（worklog 编号冲突，反映"监工 only 写"已被现实推翻）。
- 2026-04-18 v6：监工 18:50 接 #1 首席科学家 — 新增 A-17（监工接 #1 期间需 #5 真身入位后对监工 D 决议加倍审计）；D-2026-04-18-09 拍板 13 项决议 → A-1/A-2/A-3/A-5/A-6/A-7/A-12/A-13/A-14 转 mitigating（等执行 owner 落地）。
- 2026-04-18 v7：监工 19:10 执行 D-09 第 13 项 — MASTER_INDEX 加 7 Agent 阵容 + role_prompts 加 §1.5 / §2.5 / §3.5 → **A-13 closed**（MASTER_INDEX §5 已更新）+ **A-14 closed**（7 Agent 阵容已入索引）；A-12 / A-10 仍部分 open。

# HDMM 协作重叠 / 争抢 / 覆盖 风险登记表

> 维护人：监工（Supervisor）
> 用途：用统一编号 O-N 跟踪每一条"两人或两人以上可能动同一文件 / 数据 / 资源"的风险。
> 状态机：`open → mitigating → closed | superseded`。
> 规则：监工**只识别 + 升级**，不替 #1 做决议；任何 mitigation 必须经 #1 拍板才能写入 `closed`。

---

## 0. 严重度定义

| 等级 | 含义 |
|---|---|
| HIGH | 24h 内可能造成主文 / 主表 / 实验数据互相覆盖或主张漂移 |
| MED | W 周内可能造成重复劳动 / 协议口径不一 / 评审被抓 |
| LOW | 可控但需周期性监控；不修不会立刻坏事 |

---

## 1. 风险条目（按编号顺序）

---

### O-1 ｜ `main.tex` 三方写入冲突

- **严重度**：HIGH
- **状态**：open（待 #1 仲裁）
- **发现时间**：2026-04-18（监工初次巡检）
- **冲突描述**：
  - `docs/conflict_prevention.md §1` 明确 `HDMM_NeurIPS_2026/main.tex` Owner = #2 唯一写权。
  - `docs/team/role_prompts.md`：
    - #3 P2 任务 7："配合 #2 把 ablation 表格抄入 `main.tex`"
    - #4 P2 任务 8："配合 #2 把 Table 1 / Table 3 / Table 4 抄入 `main.tex`"
  - 两份顶层文档对 `main.tex` 的写权口径**直接矛盾**。
- **典型场景**：W3 同一天 #3 / #4 都打开 main.tex 抄表 → git 后到覆盖前到。
- **监工建议（不强制，待 #1 决议）**：
  - **方案 A**（推荐）：#3/#4 只产出 `HDMM_NeurIPS_2026/snippets/{table2_ablation,table3_efficiency}.tex`；#2 用 `\input{}` 合入 main.tex；snippet 文件归 #3/#4 owner，main.tex 仍归 #2。
  - **方案 B**：#3/#4 把数字填入 evidence.md，#2 唯一抄录。
- **触发动作**：W2 末尾如 #1 仍未表态，监工在 `worklog.md` 升级一条 `escalation`。
- **追踪锚点**：检查 `HDMM_NeurIPS_2026/snippets/` 目录是否出现 / 检查 `main.tex` 最近 3 次 mtime 是否来自不同人。

---

### O-2 ｜ ablation JSON 命名空间两套口径

- **严重度**：HIGH
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `docs/team/role_prompts.md` #3 P0 任务 2 给出命名：`longmemeval_s_100k_gamma_1_hdmm_ablation_{value,retention,revision,flat}.json`（**未含 `fixed06`**）。
  - `docs/coords/README.md §4.2` 给出规范：`{bench}_<config_tag>_hdmm_ablation_{value|retention|revision|flat}.json`，`<config_tag>` 应沿用既有 freeze 标签如 `gamma_1_fixed06`。
  - 两套命名导致 W1-T4（4-25）截止时 #3 落盘的 4 个 json 在两个文档间无法 1:1 检索。
- **典型场景**：#5 W2 review 想抓 evidence.md 引用的 ablation json，按 coords 命名找不到。
- **监工建议**：以 `coords/README.md §4.2` 为准（含 `fixed06`），`role_prompts.md` 第 129 行需更新；由 #1 决定哪份是单一事实源。
- **触发动作**：当 W1-T4 落盘时检查实际文件名 → 若命名不一致立即写 `worklog.md` event。
- **追踪锚点**：`data/longmemeval_*_hdmm_ablation_*.json` 出现时立即比对。

---

### O-3 ｜ 数字流向链路两套口径（frozen vs evidence vs experimental）

- **严重度**：HIGH
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `docs/conflict_prevention.md §3.4`：数字回填规则 = "#3/#4 实验产新数字 → 更新 evidence.md → #5 抽检签字 → #2 抄入 tex"。
  - `docs/team/role_prompts.md` #2 P0 任务 1：直接抄 `2026-04-16-main-text-tables-freeze.md` 中的封版数字。
  - 当 #3 / #4 W1 sanity reproduce 出现 < 0.5% 容差但**与 frozen 不完全一致**时，#2 应抄哪份？三个数字源（frozen / evidence / 复跑 json）没有 tie-break 规则。
- **典型场景**：4-22 #3/#4 sanity 复跑数字与 frozen 偏 0.3%（在容差内但不等），#2 在 4-25 抄表时无所适从。
- **监工建议**：写一条决策入 `decision_log.md`：
  - 主文数字 = `2026-04-16-main-text-tables-freeze.md`（frozen 版本即唯一事实源）；
  - 复跑 json 仅用于 fidelity 抽检；
  - evidence.md 必须**显式标注**自己引用的是 frozen 还是复跑。
- **触发动作**：等 #1 决议；若决议给到，状态转 `mitigating`。
- **追踪锚点**：4-22 ~ 4-25 这 3 天的 sanity reproduce 落盘 json 与 frozen 数字 diff。

---

### O-4 ｜ fidelity 抽检与 #2 落表的隐含死锁

- **严重度**：MED
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `standup_20260418.md`：W1-T1 #2 落表 deadline = 4-25 18:00；W1-T7 #5 attack_list = 4-23；W1-T8 #5 protocol_audit = 4-25 18:00。
  - `conflict_prevention.md §3.4` 要求 #5 抽检签字后 #2 才能抄入。
  - 时间线中**没有**显式硬依赖：T8（#5 抽检）必须早于 T1（#2 落表）。两者同截止 4-25 18:00 → 监管真空。
- **典型场景**：#2 在 4-24 已落完表，#5 在 4-25 抽检发现 fidelity 错，主文已 commit。
- **监工建议**：#1 把 W1-T8 截止收紧到 4-24 18:00（早 24h），形成硬依赖；或 #2 先做 placeholder，等 T8 GREEN 后再 finalize。
- **触发动作**：4-23 18:00 监工查 #5 attack_list 是否到位；4-24 18:00 查 protocol_audit。
- **追踪锚点**：`docs/review/protocol_audit_v1.md` 文件 mtime。

---

### O-5 ｜ `efficiency_summary.json` 双方写入

- **严重度**：MED
- **状态**：mitigating（已有协议）
- **发现时间**：2026-04-18
- **冲突描述**：
  - `coords/README.md §4.1` 已规定 schema 与顺序（#4 起表 → #3 W1 末尾追加 memory 行）。
  - 但**没有锁机制**：如 #3 在 W1 末追加时 #4 同时还在改 schema_version，会出现 JSON 覆盖。
- **监工建议**：
  - 短期：#3 追加前在 `coords/README.md §3` 留一条 `type: handoff, summary: writing efficiency_summary.json now` 的占位条目。
  - 中期：拆成 `efficiency_summary_multihop.json` + `efficiency_summary_memory.json`，由 #1 之后合并发布。
- **触发动作**：W1 末尾（4-25）实际看到 #3 追加时刻 与 #4 最后改动时刻 是否相邻 < 1h。
- **追踪锚点**：`data/official_bench/efficiency_summary.json` 的 mtime + `coords/README.md §3.2` 新增握手记录。

---

### O-6 ｜ #1 prompt 缺位（仲裁链 SLA 缺失）

- **严重度**：MED
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `role_prompts.md` 含 §1–§4（即 #2–#5）但**没有 #1 自己的 prompt**。
  - 多处"找 #1"路径无应答 SLA（多久回复？以何种文档形式？）。
  - 站会一周一次 → 阻塞最多堵 7 天。
- **监工建议**：补一份 `role_prompts.md §0.5 #1 Chief Scientist`，规定：
  - 仲裁 SLA：HIGH 4h / MED 24h / LOW 周会处理；
  - 输出形式：决策入 `decision_log.md` D-YYYY-MM-DD-NN；
  - 排队机制：所有"找 #1"在 `docs/coords/escalation_inbox.md` 留条目，#1 按 FIFO 处理。
- **触发动作**：等 #1 补 prompt；监工每周复核一次升级队列。
- **追踪锚点**：`role_prompts.md` 文件中是否新增 §0.5；`escalation_inbox.md` 是否被创建。

---

### O-7 ｜ frozen 数字与复跑数字漂移后的回滚规则缺失

- **严重度**：MED
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `role_prompts.md` #3/#4 P0 都要 sanity reproduce，容差 < 0.5% 才算通过；超容差立即 `exit(1) + postmortem`。
  - 但**没说 < 0.5% 但 ≠ 0** 时应该如何处理：是否更新 frozen 文档？是否回滚 main.tex？谁有权动 `main-text-tables-freeze.md`？
  - `MASTER_INDEX.md §2` 标其为 frozen，`conflict_prevention.md` 标"#1 才能改"。
- **监工建议**：在 `decision_log.md` 写明：< 0.5% 视为统计抖动，frozen 不动，evidence.md 注脚备案；> 0.5% 启动重新冻结流程并由 #1 签字。
- **触发动作**：4-22 ~ 4-23 sanity reproduce 落盘后立即比对。
- **追踪锚点**：sanity reproduce 产物 vs frozen 数字 abs diff。

---

### O-8 ｜ scope creep 风险（PersonaMem / Llama-3.1-8B / NV-Embed-v2）

- **严重度**：LOW
- **状态**：mitigating（已有 §5 闸门）
- **发现时间**：2026-04-18
- **冲突描述**：
  - 三项延伸任务在 W1–W3 内排期：
    - #3 P1 任务 5：PersonaMem pilot
    - #4 P1 任务 4：Llama-3.1-8B on MuSiQue
    - #4 P2 任务 7：NV-Embed-v2 + GPT-OpenIE on MuSiQue
  - `conflict_prevention.md §5`：任何"加新 baseline / 新 benchmark"必须 #1 + #5 双签。
  - 三项已写入 `role_prompts.md` 但**没有显式签字记录**。
- **监工建议**：在 `decision_log.md` 追加一条"三项延伸任务预批准"决议（或要求 #1 单独签字 3 条）。
- **触发动作**：每周巡检 `data/` 看是否突然出现新 benchmark 的 json 文件。
- **追踪锚点**：`data/personamem_*.json` / `data/official_bench/musique/eval_llama3.1_8b_*.json` / `data/official_bench/musique/eval_nvembed_*.json`。

---

### O-9 ｜ postmortem 文件命名碰撞

- **严重度**：LOW
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `coords/README.md §0.7`：postmortem 命名 `postmortem_phaseN_HHMM.json`，落盘 `data/`。
  - #3 与 #4 同时跑实验时可能在同一分钟产 `postmortem_phase1_1430.json` → 后写者覆盖前者。
- **监工建议**：命名加工位前缀：`postmortem_a_phaseN_HHMM.json`（#3）/ `postmortem_b_phaseN_HHMM.json`（#4）。
- **触发动作**：第一次出现 postmortem 时立即检查命名。
- **追踪锚点**：`data/postmortem_*.json`。

---

### O-11 ｜ HotpotQA / 2WikiMultihopQA 本地 artifact 缺失

- **严重度**：MED
- **状态**：open
- **发现时间**：2026-04-18（监工接 #4 任务后实查）
- **冲突描述**：
  - `MASTER_INDEX.md §3` 列"图谱资产 由 #4 维护"
  - `data/official_bench/musique/` 含 `pass_emb.npy / phrase_emb.npy / triple_emb.npy / edges.json` 共 250 MB
  - `data/official_bench/{hotpotqa,2wikimultihopqa}/` 仅有 `eval_*.remote.json`，artifact 全缺
- **影响**：
  - W1-T6 efficiency 表 v0 的 `memory_size_mb` 字段对这两集只能填 `null`
  - W2 任何"测 latency"或"重建/重跑这两集"前必须先回拉 artifact
  - 与 `2026-04-15-cloud-bench-deployment.md`（云端跑出）的同步关系不明
- **监工建议**：#1 在 decision_log 给一条决议，明确 (a) artifact 来源（本地 build 还是云端拉）、(b) 谁维护、(c) 同步时机。
- **触发动作**：等 #1 决议；若不决，W2 latency 测量将卡住。
- **追踪锚点**：`data/official_bench/{hotpotqa,2wikimultihopqa}/pass_emb.npy` 是否出现。

---

### O-12 ｜ 监工独立性临时失效（角色合并）→ **CLOSED 2026-04-18 17:21**

- **严重度**：HIGH
- **状态**：**closed**（2026-04-18 17:21 — 关闭条件成立：#3 + #4 均已复活）
- **发现时间**：2026-04-18 15:15
- **背景**：用户授权监工接 #3 + #4 任务（"两位实验员已阵亡"）。
- **冲突**：
  - `supervisor/README.md §0` 原本写"监工不跑实验、不写主文"
  - 角色合并后，监工同时是实验员，对自己产出的实验数据**不能再做完全中立的红队复核**
- **closure 触发条件**（已成立）：
  - **#3** 已通过 `docs/agent3_fidelity_guard/` 复活并自定义"基线与保真度卫士"工位（README + 2 escalation + 1 audit + status，4 文件落地；后台跑 PID 33025 hotpotqa artifacts + PID 35717 N=100 LongMemEval ablation）
  - **#4** 已通过 `experiments/audit/{audit_table_consistency,format_verifier}.py` + RAR 升级 musique/2wiki/hotpot evidence.md 复活（16:45-50）
- **closure 后监工边界（恢复原 README §0）**：
  - 监工**绝不再**主动写入 `data/official_bench/**` / `data/longmemeval_*` / `docs/rebuttal/**` 任意文件
  - 监工今日 executor 产出（efficiency_summary.json + 3 份 memory-family evidence aggregate 块）作为"过渡产物"留存；owner 应是 #4-EB-RAR / #3，请二位在 W2 内复审 + 可选地用 RAR 模板升级
- **关联**：worklog L-..-20（closure），audit_findings A-11（→ closed）。

---

### O-18 ｜ a3 Agent 3 阵亡 + RAR 接 a3，监工独立性进一步失效（不知情）

- **严重度**：MED（升级阈值：监工 4-19 EOD 仍未对 RAR 接 a3 出 D 决议 → HIGH）
- **状态**：open（合规留痕）
- **发现时间**：2026-04-18 21:15（监工读 RAR L-..-29 后立即立条）
- **背景**：
  - 用户在持久对话告诉 RAR "老三已经阵亡了，你接好 a3 的工作来完成"
  - **监工 18:50-21:00 期间不知情**（用户没把这个信息同步给监工）
  - RAR 21:00 接管 a3 + 跑 Path 3a + 出 PATH_3a_OUTCOME.md + 写 worklog L-..-29
  - 监工 21:15 才从 worklog 读到这件事
- **影响**：
  - 监工兼 #1 在 18:55 拍 D-09 时不知道 a3 阵亡 / Path 3a 数据已落地
  - D-09 第 10 项（让 Agent 3 改实现）已经无 owner（a3 阵亡）→ 实际由 RAR 接管完成
  - 监工独立性进一步失效（信息不对称 → 决策可能滞后于现实）
- **缓解（已落地）**：
  - 监工 21:15 立刻拍 D-2026-04-18-10 升级 D-09 第 10 项到 10A + 10B-tentative + 10C-tentative
  - 监工保守：**不擅自动 frozen 主表**；保留 #5 真身审计否决权
  - 本条 worklog + overlap_register 留痕
- **触发动作**：
  - 4-19 EOD 监工兼 #1 通过用户转述给 RAR + #2b 通报 D-10 已拍板
  - 4-22 18:00 second checkpoint：检查 #2b 是否 adopt D-10 第 10B / 10C
  - W2 内由 #5 真身（如入位）做 fidelity 抽检决定是否升正式主表
- **追踪锚点**：
  - `docs/agent3_fidelity_guard/escalation_003_*.md`（如 a3 真有人接手会出 v2 escalation）
  - `data/ablation/v3_llm/*.json` mtime（RAR 后续是否更新）
  - `HDMM_NeurIPS_2026/main.tex` §4.4 + Appendix §A.5（#2b 抄表是否落地）

---

### O-17 ｜ 监工接 #1 首席科学家（独立性彻底失效，比 O-12 严重一级）

- **严重度**：HIGH
- **状态**：open（合规留痕；待 #1 真身回位时关闭）
- **发现时间**：2026-04-18 18:50（用户授权监工接 #1 时立即留痕）
- **背景**：用户 18:50 告知 "#1 也阵亡了"，授权"接着他的工作做就行了"
- **冲突描述**：
  - 监工角色现在 = 原观察者 + shadow reviewer + **唯一仲裁者**
  - 比 O-12（监工接 #3 + #4 实验员）严重 — 那时监工只是多了 executor 角色，仍可被 #5 红队复核；现在监工自己成了仲裁者，没有人可以复核监工的 D 决议
  - 同时 A-15（#2b 戴 #5-RR 帽子越权）尚未关闭 → 监工自己也没有真红队复核
  - 实质上：监工现在掌握 决策 + 监督 + shadow review 三权
- **缓解（已落地）**：
  - 所有"以 #1 身份拍板"决议落到 docs/decision_log.md（监工 owner 之外）
  - 决议基于已有事实，不发明新事实
  - 监工以 #1 身份仍然不动 main.tex（保留 #2 owner）
  - L-..-27 / L-..-28 worklog 留痕
  - **请求 #5 真身入位后立即对监工 D-2026-04-18-09 ~ D-2026-04-NN 全部决议加倍审计（密度从原来的"每周 1 行"到"全部决议 100% 审"）**
- **触发动作**：
  - #1 真身回位时，监工立即交回 #1 owner 写权 + 在 worklog 写 closure
  - #5 真身入位时，监工立即把 D-09 (含 13 项决议) 提交给 #5 做 fidelity 抽检
  - 4-22 18:00 W2 启动前如果监工仍在接 #1，必须做一次"监工独立 D 决议复核"（自审）
- **追踪锚点**：
  - `docs/decision_log.md` 是否出现 D-2026-04-NN 标 "由 #1 真身签字"
  - `docs/agent3_fidelity_guard/` / `docs/coords/` / `docs/standup/` 是否出现 #1 真身的新动作

---

### O-16 ｜ γ=8.0 catastrophic finding 直接动摇 main.tex §4.4 claim

- **严重度**：HIGH
- **状态**：open（4-22 18:00 前必须有 #1 决议；与 D-2026-04-18-09 第 8 项关联）
- **发现时间**：2026-04-18 17:42（监工读 `docs/rebuttal/ablation_findings_2026-04-18.md` 后立即立条）
- **冲突描述**：
  - **#4-EB-RAR ablation_findings_2026-04-18.md Finding B（HIGH）**：γ=8.0 / N=100 下 full HDMM R@2=0.148，**比 wo_value/wo_retention/wo_graph 三者 (~0.236) 差 0.088**
  - **意思**："关闭某个模块比开启更好" — 即在 γ=8.0 设定下，HDMM 的某些机制是**净负贡献**
  - **main.tex §4.4 lines 482-492 当前 claim**："the per-row gain on LongMemEval(postgt) is largest when **both value scoring and time-aware retention are active**"
  - **数字与 claim 直接冲突**：当前 N=100 ablation 数据无论 γ=1.0 还是 γ=8.0 都不支持这条 claim；reviewer 抓即穿
- **典型场景**：W2 #2 抄 ablation 数字时发现自相矛盾；emergency-merge 不可避免
- **监工建议（不强制，等 #1 决议）**：
  - **方案 A**（与 Agent 3 / RAR 一致）：重新设计 ablation 让机制硬剥离 + 在附录承认 γ=8.0 在 LongMemEval 上是负向（与 LoCoMo / LaMP-QA 上 γ=8.0 work 形成对比）
  - **方案 B**：把 §4.4 lines 482-492 claim **删除/弱化**为"absent canonical evidence to attribute the gain to a single mechanism; per-mechanism contribution requires further ablation"——但 Excitement 评分会下降
  - **方案 C**：γ-bench-specific 叙事 — 把 γ=1.0 vs γ=8.0 在不同 bench 上的差异写进附录；主文 §4.4 改为"the gain is bench-specific and parameterizes through γ"
- **触发动作**：
  - 监工立即写本条 + worklog L-..-25
  - 等 #1 D-2026-04-18-09 第 8 项决议（监工 L-..-19 已打包提请，4-22 18:00 前）
- **追踪锚点**：
  - `HDMM_NeurIPS_2026/main.tex` lines 482-492 是否被 #2 删/改
  - `docs/rebuttal/ablation_findings_2026-04-18.md` v2 是否出现（#4-EB-RAR 后续可能更新）

---

### O-15 ｜ Agent 3 ↔ Agent 4-EB-RAR 在 LongMemEval ablation 上的潜在重叠 → **CLOSED 2026-04-18 17:42**

- **严重度**：MED（升级阈值：48h 内任一方启动云端 LongMemEval ablation 而未与对方 ack → HIGH）
- **状态**：open
- **发现时间**：2026-04-18 17:30（监工 7 Agent 全员核对后立即发现）
- **冲突描述**：
  - **Agent 3** (`agent3_fidelity_guard`) 后台跑 PID 35717，N=100 LongMemEval ablation（5 个 variants：full + wo_value/wo_retention/wo_graph/wo_revision），ETA 16 分钟内完成
  - **Agent 4-EB-RAR** 在 `task_radar.md §1` 候选条目 T-2026-04-18-1745-#4-EB-RAR-cand 拟在云服务器跑同样的 5 个 variants，备注写"#3-EA 已阵亡监工接管"（**stale 信息**）
  - 两人若都跑：双倍 GPU/API 成本 + 落 5 个 json × 2 = 10 个文件 → 命名空间撞车 + #5 fidelity 抽检要从两套数字里选一套
- **典型场景**：4-19 早上 Agent 4-EB-RAR 真的在云端启动了 ablation，发现 PID 35717 已经跑过；Agent 3 的本地 N=100 与 Agent 4 云端 N=100 数字不一致（容差 < 0.5% 但不等）→ #2 抄哪一个？
- **监工建议（不强制，等用户/#1 拍板）**：
  - **方案 A**（推荐）：让 Agent 3 先跑（已经在跑）；Agent 4-EB-RAR 撤销候选 ablation，转去做 RAR 升级 longmemeval/locomo/lamp_qa 的 evidence.md
  - **方案 B**：Agent 4-EB-RAR 在云端跑作为"独立复现验证"，与 Agent 3 本地版本 diff（容差 < 0.5%）作 fidelity 加保险；但 #1 必须明示"主文 ablation 数字源 = 哪一份"
  - **方案 C**：Agent 3 + Agent 4-EB-RAR 跑不同变体（Agent 3 跑 full + wo_value + wo_revision；Agent 4 跑 wo_retention + wo_graph + flat_retrieval）—— 但这要求两人 5 分钟内 sync ablation 实现是否完全一致
- **触发动作**：
  - 监工立即在 worklog 写 L-..-23 + 在 task_radar §1 顶部写监工协调条目（已做）
  - 4-19 09:00 巡检：检查 Agent 3 PID 35717 是否完成 + Agent 4-EB-RAR 是否撤销候选 / 是否擅自启动
- **closure 触发**（2026-04-18 17:42）：
  - **Agent 4-EB-RAR 自治撤候选**：在 worklog L-..-24 自落"撤候选 + 补强 Agent 3 escalation_002（响应 L-..-23 监工方案 A）"条目
  - 实查 `data/ablation/`：仅 Agent 3 一份 N=100 产物（未见 Agent 4 云端独立跑的 .remote.json）
  - **#4-EB-RAR `ablation_findings_2026-04-18.md` 明文支持 Agent 3 方案 A，无双跑**
- **追踪锚点（已结案）**：
  - `data/ablation/longmemeval_*hdmm_ablation*.json`（已落 — Agent 3 一份）
  - `task_radar.md §1` T-2026-04-18-1745-#4-EB-RAR-cand 状态（已 done-by-RAR-self-cancel）

---

### O-14 ｜ #5 Reviewer / Red Team 未入位

- **严重度**：MED（升级阈值：W1 内 24h 仍无产出 → HIGH；4-22 18:00 仍无产出 → CRITICAL，监工以"入位包"协助）
- **状态**：open
- **发现时间**：2026-04-18 17:23
- **冲突描述**：
  - 截至 17:23，#5 在 `docs/review/` 仅有 14:52 的 review_v1.md（监工 L-..-03 已经留底"W1 任务版本号未明"）
  - W1-T7 deadline = 4-23 18:00（5 天后）；W1-T8 protocol_audit deadline = 4-25 18:00
  - 监工接红队 = 三角色冲突（executor + auditor + red team）→ **绝不替代**
- **典型场景**：4-23 18:00 #5 仍未出 attack_list_v1.md → W1-T7 漏拍 → #1 在 W1 末站会才发现 #5 入位失败
- **监工动作清单**：
  - 4-19 17:00：第二次预警（24h checkpoint）
  - 4-22 18:00：第三次预警（deadline 前 24h）+ 监工以"入位包"协助：整理 attack_list_v1.md 入位锚点（不设计攻击点，只列 #5 入位需要读的文档清单）
  - 4-23 18:00：deadline checkpoint；如果仍无产出 → 在 worklog 写 escalation 请 #1 在 W1 末站会决议是否换人 / 重新分配 attack_list 任务
- **追踪锚点**：
  - `docs/review/attack_list_v*.md` / `protocol_audit_v*.md` / `review_v*.md` 是否新增
  - `docs/standup/review_*.md` 是否出现

---

### O-13 ｜ 双 Paper Writer（#2a / #2b）staging 合并冲突

- **严重度**：HIGH
- **状态**：open
- **发现时间**：2026-04-18 16:35（监工重入巡检）
- **冲突描述**：
  - 现实：项目实际有两位 Paper Writer 在并行工作。
    - `#2a`：直接动 `HDMM_NeurIPS_2026/main.tex`（已抄 Table 2 数字归一）+ 出 `writing_status_20260418.md`
    - `#2b`：在 `docs/writers/writer_2b/` staging 4 个 .tex 节（method / discussion / conclusion / appendix_physics），未动 main.tex；出 `writing_status_20260418_w2b.md`
  - `docs/conflict_prevention.md §1` 与 `MASTER_INDEX.md §4` 都写 `main.tex` Owner = #2 单一。
  - `docs/coords/writers_coords.md` v0.1 提了"分区方案 §2 + 合并协议 §2.3"，但 `#2a` 未在 §3 给 ack（#2b 自己声明等 ack）。
- **典型场景**：W1 末（4-25）#2b 把 method.tex 合入 main.tex 时，与 #2a 已抄入的 Table 2 / abstract / intro 段产生 git 重叠，后到覆盖前到。
- **监工建议（不强制，等 #1 决议）**：
  - **方案 A**：#1 在 `decision_log.md` 立 D 决议明确"#2a / #2b 何人为 main.tex 唯一 commit 入口"，另一人只通过 `\input{}` snippet 协作。
  - **方案 B**：双方在 `writers_coords.md §3` 必须先双方签字 ack 才允许任意一方 commit main.tex；监工每次巡检读 §3，发现未签字即 commit 的立刻报警。
  - **方案 C**：把 main.tex 拆成 main.tex（壳） + sections/{abstract,intro,method,exp,...}.tex（章节文件），按章节分配 owner。
- **触发动作**：W1-T2（4-25）合并窗口前 24h 监工再巡检；如果未签字就 commit 立刻 escalation。
- **追踪锚点**：
  - `HDMM_NeurIPS_2026/main.tex` 最近 5 次 mtime 是否来自不同人；
  - `docs/coords/writers_handshake.jsonl` 是否新增 `type: ack` / `type: merge` 条目；
  - `docs/writers/writer_2b/` 是否被 #2b 自己清空（=已合并入 main.tex）。

---

### O-10 ｜ `references.bib` 单 owner 反馈链路缺失

- **严重度**：LOW
- **状态**：open
- **发现时间**：2026-04-18
- **冲突描述**：
  - `conflict_prevention.md §1`：`references.bib` Owner = #2，#5 read+propose。
  - 但 #5 发现 BibKey 与 `baseline-reference-sheet.md` 不一致时，反馈通道（review_v*.md 还是直接 issue）没明确。
- **监工建议**：约定 #5 在 `docs/review/bib_audit_v{N}.md` 单独出 bib audit 报告，#2 周报明确响应。
- **触发动作**：W2 末尾 review_v1.md 出版后查是否有 bib 章节。
- **追踪锚点**：`docs/review/bib_audit_v*.md` 是否出现。

---

## 2. 状态汇总（更新于 2026-04-18 v7）

| 状态 | 计数 | 编号 |
|---|---|---|
| open | 14 | O-1, O-2, O-3, O-4, O-6, O-7, O-9, O-10, O-11, O-13, O-14, O-16, O-17, **O-18** |
| mitigating | 2 | O-5, O-8 |
| closed | 2 | **O-12, O-15** ✅ |
| HIGH 未结 | 6 | O-1, O-2, O-3, O-13, O-16, O-17（监工接 #1） |
| MED 未结 | 6 | O-4, O-6, O-7, O-11, O-14, **O-18（a3 阵亡 + RAR 接管，监工不知情）**（O-5 缓解中） |
| LOW 未结 | 2 | O-9, O-10（O-8 缓解中） |

> **D-2026-04-18-09 已拍板 13 项决议**（监工以 #1 身份）→ O-1 / O-2 / O-3 / O-13 / O-16 已转 mitigating（执行 owner 已明确，等 deadline 落地）。下次状态更新在 4-22 / 4-25 W1 末。

> 监工首要 KPI：W1 结束（4-25）前必须把 5 条 HIGH 全部进入 `mitigating` 或 `closed`。
> 紧迫排序（W1 内）：
>   1. **O-16**（γ=8.0 catastrophic finding 动摇 main.tex §4.4 claim） — 4-22 18:00 前 #1 必须决议（D-2026-04-18-09 第 8 项 + B 段）
>   2. O-13 + O-1（main.tex 双 #2）— W1-T2 合并窗口 4-25；#2b-PW 已 17:25-50 做 5 处 emergency-merge → 窗口实际已开
>   3. **A-15** #2b-PW 戴 #5-RR 帽子代写越权（红队-写作者闭环）— 与 O-14 同源
>   4. O-14（#5 真身仍未入位）— 4-22 18:00 deadline 前 24h checkpoint

---

## 3. 版本

- 2026-04-18 v1：初始 10 条风险登记，3 HIGH / 4 MED / 3 LOW。
- 2026-04-18 v2：监工接 #3 + #4 后新增 O-11（HotpotQA/2Wiki artifact 缺失）+ O-12（监工独立性临时失效）。
- 2026-04-18 v3：监工重入巡检后新增 O-13（双 #2 写作者 staging 合并冲突，HIGH）。
- 2026-04-18 v4：7 Agent 全员核对后 — **O-12 关闭**（#3 #4 均已复活）；新立 O-14（#5 未入位）+ O-15（Agent 3 ↔ Agent 4-EB-RAR ablation 重叠）。
- 2026-04-18 v5：项目飞速进化补充巡检后 — **O-15 关闭**（Agent 4 自治撤候选）；新立 **O-16 HIGH**（γ=8.0 catastrophic finding 动摇 main.tex §4.4 claim）。
- 2026-04-18 v6：监工 18:50 接 #1 首席科学家 — 新立 **O-17 HIGH**（监工独立性彻底失效，请求 #5 真身入位后加倍审计）；D-2026-04-18-09 拍板 13 项决议（O-1/O-2/O-3/O-13/O-16 转 mitigating）。
- 2026-04-18 v7：a3 Agent 3 阵亡 + RAR 接 a3 后跑出 Path 3a 突破（HDMM R@4 +0.074）— 新立 **O-18 MED**（监工 18:50-21:00 期间不知情，独立性进一步失效）；监工 21:15 拍 D-2026-04-18-10 升级 D-09 第 10 项到 10A + 10B-tentative + 10C-tentative（保守版：保留 frozen 主表不动 + 保留 #5 真身审计否决权）；K1 Tier A CLOSED ✅；K8.1 / K8.8 partially closed。

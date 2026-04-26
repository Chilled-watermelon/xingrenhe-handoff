# 7-Agent 协同对账卡（Agents Alignment）— 2026-04-18

> 维护人：#1 首席科学家
> 触发：W1 启动后并行 Agent 数从规划 5 人扩到实际 7 人；本卡用于把 master plan / writers_coordination_v1 / coords/README / handshake.jsonl / review_v2 / disease-narrative-v0 六份文档"对齐到一张表"，避免重复劳动与互相覆盖。
> 上位档：本卡居于 `2026-04-18-chief-scientist-master-plan.md` 之下，与各冻结文档不冲突。

---

## 1. Agent 角色统一映射表（按本周生效命名）

| 统一编号 | 别名 / 历史称谓 | 工位职责（本周） | Owner 文件 / 目录（核心） |
|---|---|---|---|
| **#1-CS** | 首席科学家（"#1 首席"） | 战略 / claim 守门 / 跨角色协调 | `docs/plans/2026-04-18-chief-scientist-master-plan.md`、本卡、`docs/standup/`、`docs/coords/agents_alignment_*.md`、`docs/MASTER_INDEX.md` |
| **#2a-PW** | Paper Writer 1 号 / "#1 Paper Writer" / "#2a Writer-1"（writers_coordination_v1.md §1） | 主文 abstract / intro / related / method / discussion / conclusion / limitations / appendix:physics / appendix:axioms 主写 | main.tex 上述节段；新增 `references.bib` 时 append-only 并登记 |
| **#2b-PW** | Paper Writer 2 号 / "#2b Writer-2"（staging owner） | 主文 experiments / appendix:protocol-delta / `references.bib` 主写 / `figures/` 主写 | `HDMM_NeurIPS_2026/figures/`、experiments 节、protocol-delta 附录、`docs/writers/writer_2b/` staging |
| **#3-EA** | Experimenter A / Memory Family / "1 号实验员" | LongMemEval / LoCoMo / LaMP-QA 全链路 + memory family ablation + 3 个 evidence.md | `data/longmemeval_*` / `data/locomo_*` / `data/lamp_qa_*` / `docs/rebuttal/{longmemeval,locomo,lamp_qa}/` |
| **#4-EB** | Experimenter B / Multi-hop & Efficiency / "2 号实验员" | MuSiQue / 2Wiki / Hotpot + E4 效率表 + 第二 backbone + 3 个 evidence.md | `data/official_bench/**` / `data/local_knowledge_graph_128k*` / `docs/rebuttal/{musique,2wikimultihopqa,hotpotqa}/` |
| **#5-RR** | Reviewer / Red Team | 模拟 EMNLP / NeurIPS reviewer + fidelity 抽检 + attack list + protocol audit | `docs/review/`（已含 `review_v1.md`、`review_v2.md`） |

> **历史命名冲突说明**：master plan §3 / role_prompts.md / conflict_prevention.md 中的 "#2 Paper Writer" 在 writers_coordination_v1.md 之后已被拆分为 **#2a-PW** 与 **#2b-PW**。本卡之后所有派发统一用 **#2a-PW / #2b-PW** 两个编号；不再使用模糊的 "#2 PW"。
> **#1 命名冲突说明**：master plan 里 "#1" 默认指首席科学家；writers_coordination_v1.md 里 "#1" 指 Paper Writer 1 号。本卡用 **#1-CS** vs **#2a-PW** 显式区分，避免在指令里再出现 "#1" 单字符。

---

## 2. 当前进行中 / 已完成事项盘点（截至 2026-04-18 16:40）

### 2.1 main.tex（最重要的文件）

- **已完成（#2a-PW）**：abstract（5 句版）/ intro（gap → claim → 4 keywords）/ related work / method（工程语言 5 子节）/ discussion / conclusion / appendix:physics / appendix:axioms / references.bib 增量
- **进行中（无人）**：§4.4 ablation 表是 placeholder；行 64-69 陈旧 TODO 注释；行 139-142 残留 "Poincaré-disk" 字眼
- **未启动（#2b-PW staging 已写但未合）**：method / discussion / conclusion / appendix_physics 的更厚实版本在 `docs/writers/writer_2b/`，partial-merge 未发生（merge_log.md 空白）

### 2.2 实验侧

- **已完成**：6 个 bench 主表数字（封版于 `2026-04-16-main-text-tables-freeze.md`）、ablation sandbox 框架（`data/ablation/sandbox/...full_n50.json`）
- **未启动**：4 行 ablation × 2 bench、dense-only baseline、E4 效率表 v0、E7 第二 backbone、`question_type` join 脚本、5 常数 sensitivity（除 γ 外）

### 2.3 review / rebuttal 侧

- **已完成（#5-RR）**：review_v1.md（attack list 30 条）、review_v2.md（K1–K7 + Tier A/B/C 30 条 + ROI 补救清单 11 条）
- **未启动**：rebuttal 6 个 evidence.md（仅 README 占位）

---

## 3. disease-narrative-v0 ↔ review_v2 对账（避免重复劳动）

| disease-narrative-v0 §X | review_v2 §X | 关系 | 谁负责（统一编号） | 备注 |
|---|---|---|---|---|
| §2 病理段（value-decoupled retrieval 命名） | — | **新增（disease 独有）** | #2a-PW（abstract/intro 改写） | 命名是 reviewer-friendly 增强，**与 K6 不冲突，可同一段融合** |
| §3 病灶可视化图（按 question_type 分箱） | — | **新增（disease 独有）** | #3-EA（LongMemEval 端）/ #4-EB（multi-hop 端）出图源 → #2b-PW 选用 | 图直接闭环 K6 主张证据 |
| §4 ablation 4 行 × 2 bench | §4 ROI #7（4 行 module ablation）| **重叠** | #3-EA（LongMemEval 4 行）/ #4-EB（2Wiki 4 行）| 以 review_v2 ROI #7 为认领锚点；disease §4 不重新认领，仅作命名规范补充 |
| §5 R8（病理诊断缺失） | K6 / Tier A #1 | **互补**：R8 是叙事侧、K6 是实验闭环侧 | #2a-PW 改 abstract/intro（R8）+ #2b-PW partial-merge 时改 discussion §"两机制分解"段（K6）| 两条**必须同时做**才能关闭风险 |
| §5 R9（窄 backbone） | Tier B #10 / #11 / #12 | **重叠** | #4-EB（E7 一行）/ rebuttal 阶段补 Mem0 | 以 review_v2 为锚 |
| disease §6 派任 "#2 Paper Writer" | — | **角色编号错误** | 见本卡 §1，统一改为 #2a-PW / #2b-PW | 已在 disease-narrative v1 中修正 |

---

## 4. K6 统一行动框（最高优先级）

> K6 是 reviewer 一刀致命问题；R8 是 reviewer 第一段就走神问题。**K6 优先于 R8**，但二者动作可在同一周内并行。

### K6 必做动作（按 review_v2 §4 ROI 排序，本卡补充派单）

| # | 动作 | review_v2 ROI 行号 | 派给 | 工作量 | 截止 |
|---|---|---|---|---|---|
| K6-1 | Discussion 行 480-487 重写为"两机制分解"段（multi-hop 上 m=0,v=1 显式声明，gain 来源是 retrieval score × proxy seeding；LongMemEval(postgt) 是 value/retention 的唯一真证据） | §4 #3 | **#2a-PW**（discussion 是 #2a 的节） | 30 min | 4-22 18:00 |
| K6-2 | 4 行 module ablation × 2 bench（LongMemEval + 2Wiki） | §4 #7 + disease §4 | **#3-EA**（LongMem 4 行）+ **#4-EB**（2Wiki 4 行）| 1-2 GPU 工作单元 | 4-25 18:00 |
| K6-3 | 病灶可视化图：LongMemEval × question_type 分箱 + multi-hop × n_supporting 分箱 | disease §3 | **#3-EA + #4-EB** 出 csv，**#2b-PW** 选用进 figures/ | 0.5 工作单元 | 4-25 18:00 |
| K6-4 | partial-merge：把 #2b-PW staging 的 method §3.5 + discussion 5 段 Limitations + appendix §A.3-A.5 合入 main.tex；其中 discussion 段中的"Scope of comparison"段落可作 K6-1 的素材 | §4 #6 + §K7 | **#2b-PW**（合并）+ **#2a-PW**（确认 abstract/intro 不冲突） | 2 h | 4-22 18:00 |

### R8 必做动作（叙事增强）

| # | 动作 | 派给 | 工作量 | 截止 |
|---|---|---|---|---|
| R8-1 | abstract sentence 1 + intro 第 1 段插入 "value-decoupled retrieval" 命名段（按 disease v1 §2.3 改写指令）| **#2a-PW** | 30 min | 4-22 18:00 |
| R8-2 | contribution list 第 1 条改为 "we identify and name *value-decoupled retrieval*" | **#2a-PW** | 5 min | 4-22 18:00 |

---

## 5. review_v2 ROI #1 / #2 / #4 / #5 派单（low-hanging fruits）

> 这 4 项 review_v2 §4 已经认列，本卡只是确认派给谁、什么时候。

| # | 动作 | review_v2 ROI 行号 | 派给 | 工作量 | 截止 |
|---|---|---|---|---|---|
| LH-1 | 删 main.tex 行 64-69 陈旧 `% TODO_WRITER_2A:` 注释 | §4 #1 | **#2a-PW** | 5 min | 立即 |
| LH-2 | 删 main.tex 行 139-142 "Poincaré-disk" 字眼 | §4 #2 | **#2a-PW** | 5 min | 立即 |
| LH-3 | Appendix B.2 后插 B.3 论证 postgt 公平性（4 个 sub-bullet） | §4 #4 | **#2b-PW**（appendix 是 #2b 的节）| 1 h | 4-25 18:00 |
| LH-4 | Appendix A 末尾加 1 段 Theorem-1 capability corollary 链到 Table 2 LongMemEval(postgt) 一行 | §4 #5 | **#2b-PW**（appendix:physics 是 #2b 的节）| 30 min | 4-25 18:00 |

---

## 6. 本周不准触碰表（防止互相覆盖）

| 文件 / 区块 | 不准触碰人 | 原因 |
|---|---|---|
| main.tex abstract / intro / related / method / discussion / conclusion | 除 **#2a-PW** 之外全员 | 节级所有权（writers_coordination_v1.md §1）|
| main.tex experiments / appendix:protocol-delta / appendix:physics / appendix:axioms / references.bib | 除 **#2b-PW** 之外全员 | 节级所有权 |
| `data/official_bench/**` | 除 **#4-EB** 之外全员 | conflict_prevention.md §1 |
| `data/longmemeval_* / locomo_* / lamp_qa_*` | 除 **#3-EA** 之外全员 | conflict_prevention.md §1 |
| `docs/review/**` | 除 **#5-RR** 之外全员 | conflict_prevention.md §1 |
| `docs/plans/*frozen* / *freeze*` | 除 **#1-CS** 之外全员 | 冻结文档 |
| `HDMM_EXPERIMENTAL_SOP.md` | 除 **#1-CS** 之外全员 | 冻结文档 |

---

## 7. 沟通协议（本周强制）

1. **跨节修改 main.tex**：必须在 `docs/coords/writers_handshake.jsonl` 追加一条 `type: claim`，等待 24h 内 owner 回 `type: sync` 或 `type: warn`，否则不得动手。
2. **跨实验员数据写入**：必须在 `docs/coords/README.md` §3 追加一条握手日志（含 `from / to / type / artifact / next-action`）。
3. **K6 / R8 状态变化**：每完成一项即在本卡 §4 / §5 表中改行末状态（添加 `done @ YYYY-MM-DD HH:MM by #X`），便于 #1-CS 追踪。
4. **新增主文模块 / 新增 baseline / 新增 benchmark**：必须经 #1-CS 书面批准（本卡或下一份 standup）。
5. **物理符号（双曲、应力、灵魂节点、杏仁核）入主文**：禁止；只能在 appendix:physics 出现。

---

## 8. 升级路径

冲突如不能在 24h 内通过握手日志或本卡解决：

1. 双方在 handshake.jsonl 互发 `type: warn`
2. 在下一次 standup 中作为议题（4-25 站会前 mid-week sync）
3. 由 #1-CS 仲裁并书面记入下一份 standup checklist
4. 若涉及节级所有权变更，writers_coordination 出 v2 / 本卡出 v1

---

## 9. 验证清单（每位 Agent 阅毕请回执）

每位 Agent 阅完本卡后，请在 `docs/coords/writers_handshake.jsonl`（写作侧）或 `docs/coords/README.md` §3.2（实验员侧）追加一条 `type: ack`，时间戳为本卡阅完时刻，section 写 `agents_alignment_2026-04-18`，summary 写 "已阅悉 7-Agent 协同对账卡 v0，本周任务认领无异议"（如有异议则改为 `type: warn` + 异议说明）。

---

## 11. Path 3a 升级影响表（v2 增量，2026-04-19 06:30 by #1-CS）

> 用户 2026-04-19 06:00 授权 #3-EA 接 #1-CS。本节记录"Path 3a candidate A 升级"对所有 frozen / staging / evidence / attack 文档的影响，便于全员一眼看清"哪些文档已升级、哪些待合并、哪些已失效"。

### 11.1 已升级（落地，不需要再动）

| 文档 | 状态 | owner |
| --- | --- | --- |
| `docs/plans/2026-04-16-main-text-tables-freeze.md` v2 entry | LongMemEval HDMM 行 0.236/0.306 → 0.265/0.358 + 新增 `fn_longmem_llm_judged_m_v2` 脚注键 | #1-CS（已签）|
| `docs/rebuttal/longmemeval/evidence.md` | v2 frozen 表 + 4 行 ablation + protocol delta B.6 / B.7 + 复现命令 A0/A1/A2 | #3-EA（已签）|
| `docs/writers/path_3a_handoff/{README, 02_, 04_, 05_, 06_, 07_}.md/.tex` | 5 段 staging 等 #2 partial-merge | #3-EA → #2a/#2b |
| `data/ablation/PATH_3a_OUTCOME.md` | 完整 Path 3a 报告 + 三档决议 | #3-EA |
| `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` | LLM-judged m snapshot 落地 + prompt_hash 元数据 | #3-EA |
| `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_*_n100.json` × 5 | candidate A 数据，主表 + ablation 唯一来源 | #3-EA |
| `data/ablation/longmemeval_bootstrap_ci_v2.md` | paired bootstrap 95% CI 表（HDMM full vs PPR/H2-proxy/4 ablations）| #3-EA |
| `docs/decision_log.md` D-2026-04-19-14 | 强制对齐 candidate A，推翻 D-13.1/D-13.2 | #1-CS（已签）|

### 11.2 待合并 / 待改（今日 4-19 EOD 之前）

| 文档 / 区块 | 当前状态 | 目标状态 | owner | deadline |
| --- | --- | --- | --- | --- |
| `HDMM_NeurIPS_2026/main.tex` Table 2 第 437 行 | v3-LLM `0.241 / 0.380` | candidate A `0.265 / 0.358` | #2a-PW | 4-19 EOD |
| `HDMM_NeurIPS_2026/main.tex` §4.4 第 503-507 行 | v3-LLM 4 行 | candidate A 5 行 + bootstrap CI 脚注 | #2a-PW | 4-19 EOD |
| `HDMM_NeurIPS_2026/main.tex` abstract 第 88-89 行 | `0.236` | `0.265` | #2a-PW | 4-19 EOD |
| `HDMM_NeurIPS_2026/main.tex` intro 第 150-152 行 | `0.236 / 0.135 / 0.175 / 0.306` | `0.265 / 0.135 / 0.175 / 0.358` | #2a-PW | 4-19 EOD |
| `HDMM_NeurIPS_2026/main.tex` Appendix C / §A.5 | v3-LLM narrative + LLM judge prompt | candidate A narrative + same LLM judge prompt + sensitivity 段（v3+γ=1 vs v1+γ=8）| #2b-PW | 4-19 EOD |
| `docs/review/attack_list_v2.md` | 不存在 | 35 条 + K10–K14 五条 Path 3a 专项 | #5-RR | 4-19 EOD |
| `docs/review/protocol_audit_v2.md` | 不存在 | SOP 6 铁律逐条 + Path 3a 链路逐条 | #5-RR | 4-19 EOD |
| `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md` | 不存在 | 各 ~15 行诚实 negative 声明 | #3-EA | 4-19 EOD |
| `docs/rebuttal/longmemeval/v2_upgrade_audit.md` | 不存在 | bootstrap CI + leakage audit + cost + 逐题 diff 抽检 | #3-EA | 4-19 EOD |

### 11.3 已失效（今日及今后不要再引用）

| 文档 / 数字 | 失效原因 | 替代品 |
| --- | --- | --- |
| `data/ablation/longmemeval_s_100k_gamma_1_*_postgt.json` 中 `hdmm_mean_recall*` 字段 | v1 NPMI m + γ=1，已被 candidate A 替代 | `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` |
| `data/ablation/v3_llm/` 中所有 5 文件作为主表来源 | candidate B (v3+γ=1+LLM-m)，仅 value 立住，被推翻 | candidate A v1_llm/ 文件；v3_llm/ 仅作 sensitivity / appendix |
| D-13.1 / D-13.2 | 与用户授权 candidate A 矛盾 | D-2026-04-19-14 |
| `docs/standup/standup_20260418.md` 中 W1-T4 的"Agent 3 / RAR 已 done" 表述 | 实际 done 后被 D-13 commit 错误数字 | 见 §11.2 待 #2a-PW 修复 |

### 11.4 下游连锁（W2 内回溯审计）

| 待 W2 审计 | owner |
| --- | --- |
| `experiments/audit/audit_table_consistency.py` 重新跑一次 + 加 candidate A 5 文件入 ABLATION_SCHEMA 检查 | #4-EB-RAR W2 P0 |
| `docs/coords/proposals/O-2_ablation_naming_mitigation.md` 是否需要更新（命名空间已稳定）| #4-EB-RAR W2 P1 |
| `docs/standup/writing_status_20260418*` 的 §"Path 3a 影响"段落 | #2a-PW / #2b-PW W2 周一 |

---

## 10. 版本

- v0（2026-04-18 17:30 by #1-CS）：首版 7-Agent 角色统一映射表 + disease-narrative-v0 ↔ review_v2 对账 + K6/R8 统一行动框 + 本周不准触碰表 + 沟通协议 + 升级路径。
- v1（2026-04-19 06:30 by #1-CS new）：新增 §11 Path 3a 升级影响表（接管前 #1 的 v3-LLM 与 candidate A 冲突一次性消化）；其余 §1-§10 不变。

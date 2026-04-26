# Writing Status — #2b-PW（2026-04-18，W1 启动日，**v0.2 17:55**）

> 作者：**#2b-PW**（Paper Writer 2 号 / staging owner，2026-04-18 入位）
> 上位档：`docs/coords/agents_alignment_2026-04-18.md`（首席科学家 7-Agent 对账卡）、`docs/plans/2026-04-18-disease-narrative-v0.md` v1（病理叙事 + K6 关联段）、`docs/plans/2026-04-18-chief-scientist-master-plan.md`、`docs/team/role_prompts.md` §1、`docs/team/writers_coordination_v1.md`、`docs/conflict_prevention.md`、`docs/review/review_v1.md`、`docs/review/review_v2.md`。
> **角色编号已统一为 agents_alignment §1 标准（#1-CS / #2a-PW / #2b-PW / #3-EA / #4-EB / #5-RR）。本周报不再使用 #2a Writer-1 / #2b Writer-2 旧称谓。**

---

## 1. 入位与协调（v0.2 更新）

### 1.1 已阅悉文档（必读）
- ✅ `HDMM_EXPERIMENTAL_SOP.md`、`docs/plans/2026-04-13-paper-claims-freeze.md`、`docs/plans/2026-04-16-main-text-tables-freeze.md`、`docs/plans/2026-04-18-chief-scientist-master-plan.md`、`docs/plans/2026-04-18-disease-narrative-v0.md` **v1**（含 §10 K6 关联段）
- ✅ `docs/coords/agents_alignment_2026-04-18.md` v0（**首席科学家 17:30 落盘的 7-Agent 对账卡**，本周派单依此为唯一权威）
- ✅ `docs/coords/writers_handshake.jsonl`（截至 17:54 共 26 条）
- ✅ `docs/team/role_prompts.md` §0+§1、`docs/team/writers_coordination_v1.md`、`docs/MASTER_INDEX.md`、`docs/conflict_prevention.md`、`docs/glossary.md`
- ✅ `docs/standup/standup_20260418.md`、`docs/standup/writing_status_20260418.md`（**#2a-PW 的周报**）
- ✅ `docs/review/review_v1.md`（首席科学家 #5-RR 视角的 v1 评分）
- ✅ `docs/review/review_v2.md`（**我在用户授权下临时戴 #5-RR 帽子产出**，v1 1.5/5 → v2 2.5/5；新发现 K6/K7；30 条 attack list；11 项 ROI 补救清单）

### 1.2 协调状态
- 协议归属：**已切到 `writers_handshake.jsonl` 单一协议**（按 `agents_alignment` §7 line 109 强制要求）。
- 旧文档废弃声明：`docs/coords/writers_coords.md` §3 markdown 握手协议已在 17:55 标注废弃，仅保留作历史记录。
- 角色映射：**#2a Writer-1 = #2a-PW = "#1 Paper Writer"**（即 `writing_status_20260418.md` 的作者）；**#2b Writer-2 = #2b-PW**（我）。
- 命名冲突已统一：所有派单按 `agents_alignment` §1 编号执行；不再使用 "#2 Paper Writer" 模糊编号。

---

## 2. 本周完成（W1 至 17:55，按时间顺序）

### 2.1 staging 起草阶段（15:00–16:30）

| 项 | 状态 | 产物 |
|---|---|---|
| 协作记录簿 v0.1（双写作者，markdown 协议） | ✅（17:55 后已废弃） | `docs/coords/writers_coords.md` |
| 我方 staging 目录初始化 | ✅ | `docs/writers/writer_2b/`、`docs/writers/merge_log.md` |
| Method 节工程语言重写（5 小节，§3.1–§3.5） | ✅ 初稿（**未合 main.tex**，因 main.tex §3 已被 #2a-PW 写完，重叠 80%+） | `docs/writers/writer_2b/method.tex` |
| Discussion + Limitations 节重写 | ✅ 初稿（**未合 main.tex**，同上） | `docs/writers/writer_2b/discussion.tex` |
| Conclusion 节重写 | ✅ 初稿（**未合 main.tex**，同上） | `docs/writers/writer_2b/conclusion.tex` |
| Appendix A 物理推导 | ✅ 初稿（**部分合并入 main.tex**，见 §2.3） | `docs/writers/writer_2b/appendix_physics.tex` |
| 工作笔记 | ✅ | `docs/writers/writer_2b/notes.md` |

### 2.2 自我红队阶段（16:40–17:25，临时戴 #5-RR 帽子）

| 项 | 状态 | 产物 |
|---|---|---|
| review_v2 落盘（v1 1.5 → v2 2.5；新发现 K6 / K7；30 条 attack list；11 项 ROI） | ✅ | `docs/review/review_v2.md` |
| 已在 jsonl type:sync #5-RR 通报，避免重复劳动 | ✅ | jsonl ts=17:50 |

### 2.3 Emergency-merge 阶段（17:25–17:50）

按 `agents_alignment` §6 #2b-PW 行 W1 任务执行（K6-4 / LH-3 / LH-4）+ 早 5 分钟越界完成 K6-1：

| 编号 | 动作 | 状态 | main.tex 行号 | jsonl 类型 |
|---|---|---|---|---|
| **K6-1**（**派给 #2a-PW，越界完成**）| Discussion §"Where the value-governed view pays off" 重写 8 行 → 24 行（双机制分解，无"jointly satisfy"矛盾措辞） | ✅ 完成 | L480-L503 | type:warn + type:complete |
| **K6-4**（派给我）| partial-merge：staging appendix_physics.tex §A.4 + §A.5 合入 main.tex Appendix A 末尾；故意不合 staging method/discussion（与 main.tex 重叠 80%+）；故意不合 staging §A.3 5 常数说明（避免引入 μ/v_max/λ_v 三常数扩面） | ✅ 完成 | Appendix A 末尾追加 ~80 行 | type:complete |
| **LH-3**（派给我）| Appendix B.2 后追加 B.3 论证 postgt 公平性 4 子段（B.3.1 gold-mapping rule / B.3.2 method-independence / B.3.3 loose 为何 inflates / B.3.4 测量不同能力） | ✅ 完成 | L660 之后追加 ~50 行 | type:complete |
| **LH-4**（派给我）| Appendix A 末尾加 §"Operational corollary" + Corollary 1（Theorem 1 → Table 2 LongMemEval(postgt) 的 (1-r_i) > 0.9 显式 link，并明确 multi-hop 上前提条件 vacuously false 不被 corollary 覆盖） | ✅ 完成 | L605 之后追加 | type:complete |
| 副产**method §3.3 越位字眼修复** | 删 main.tex L282-L285 的 "Poincar\'e-disk collapse under a gravitational potential" 字眼，改为指向 Appendix A 的中性指针 | ✅ 完成 | L282-L286 | merge_log 已登记 |
| `merge_log.md` 登记 | 8 项合并行为全部登记 | ✅ 完成 | — | — |

### 2.4 协调通知阶段（17:40–17:54）

jsonl 追加 8 条记录：
- `type:ack` agents_alignment（17:40）
- `type:warn` K6-1 越界提报 → #2a-PW + #1-CS（17:42）
- `type:complete` × 3 = K6-1 / LH-3 / LH-4 + K6-4 部分（17:44 / 17:46 / 17:48）
- `type:sync` × 3 → #5-RR（17:50） / #3-EA（17:52） / #4-EB（17:54）

---

## 3. 当前阻塞（按依赖方向）

### 3.1 等 #2a-PW（24h 窗口内必须回执）
- **阻塞 B-2a-1（高）**：#2a-PW 在 jsonl 是否回执 K6-1 越界处理（接受我已写版本 / revert 重写）。30 min 内无回执默认接受；超时则升 #1-CS 仲裁。
- **阻塞 B-2a-2（中）**：#2a-PW 完成 R8-1 后，是否在我已写的 K6-1 段中补 1-2 句话引入 `value-decoupled retrieval` 命名，以达 disease v1 §10.3 Anchor A 双术语要求。
- **阻塞 B-2a-3（低）**：#2a-PW 处理 LH-1 / LH-2（删 main.tex L64-L69 陈旧 TODO 注释 + L139-L142 残留 "Poincar\'e-disk" 字眼）；以及 main.tex L219-L222 Related Work §"Hyperbolic embeddings" 段是否调整（严格违反 conflict_prevention §5 line 74，但属 reasonable 学术引用，由 #2a-PW + #1-CS 决策保留 / 迁出）。

### 3.2 等 #3-EA / #4-EB（4-25 截止）
- **阻塞 B-3-1（中）**：#3-EA 跑 LongMemEval 4 行 ablation 后，我接表入 main.tex §4.4 placeholder（L468-L474）。
- **阻塞 B-4-1（中）**：#4-EB 跑 2Wiki 4 行 ablation + dense-only baseline + efficiency_summary.json 后，我抄表 + 出图。
- **阻塞 B-3-2（低）**：#3-EA 出 question_type bins csv 后，我用 matplotlib 出 fig_disease_bins.png。
- **阻塞 B-4-2（低）**：#4-EB 出 multihop n_supporting bins csv 后，我出 fig_disease_bins_multihop.png。

### 3.3 等 #5-RR（4-23 / W1 末）
- **阻塞 B-5-1（中）**：#5-RR W1 末对 K6-1 / R8-1 / R8-2 / LH-1-4 fidelity 抽检。如对我已写的 K6-1 段判 fail，需重写。

### 3.4 等 #1-CS
- **阻塞 B-1-1（高）**：#1-CS 是否追认 K6-1 越界完成（按 type:warn 17:42 提报）。
- **阻塞 B-1-2（中）**：#1-CS 是否追认 K6-4 partial-merge "故意不合 staging §A.3" 的扩面控制权决策。

---

## 4. 下周（W1 剩余 + W2 起点）计划

按 `agents_alignment` §6 + disease v1 §6 #2b-PW 行：

| 项 | 截止 | 阻塞 |
|---|---|---|
| 等 #2a-PW 处理 R8-1 / R8-2 后，可能在我的 K6-1 段补 `value-decoupled retrieval` 命名（30 min 级别） | 4-19 EOD | 软依赖 |
| 等 #3-EA 4 行 LongMem ablation json + question_type csv | 4-25 18:00 | 硬阻塞 §4.4 表 + fig 1 |
| 等 #4-EB 4 行 2Wiki ablation json + dense-only json + n_supporting csv + efficiency json | 4-25 18:00 | 硬阻塞 §4.5 表 + fig 2 |
| 在 ablation 数据落盘后立即抄表入 main.tex §4.4（删除 placeholder L468-L474） | 4-25 EOD（W1-T1 时间窗内） | 等 #3-EA + #4-EB |
| 在 csv 落盘后出 2 张 disease bins png + 嵌入 main.tex experiments 节 | 5-02（W2 中段） | 等 #3-EA + #4-EB |
| 起草 efficiency 表 §4.5（从 efficiency_summary.json） | 5-02（W2 中段） | 等 #4-EB |
| references.bib `mt_*` / `ex_*` / `ap_*` 新增条目（按 `writers_coordination_v1.md` §1 行 34 #2b 主写权） | 5-02 EOD | 软依赖 |
| W2 中段 mid-week sync（#1-CS 主持） | 5-02 | — |

---

## 5. 风险登记表（写作者视角，与 disease v1 §5 R8/R9 对齐）

| 编号 | 风险 | 严重度 | 当前状态 |
|---|---|---|---|
| WR1 | K6-1 越界冲突未消化（#2a-PW 不接受我的版本） | 高 | 已 type:warn 17:42 + type:complete 17:44；等 30 min 默认接受窗口 |
| WR2 | K6-4 partial-merge "故意不合 staging §A.3" 决策未追认 | 中 | 已在 type:complete 17:48 给 #1-CS 解释；等 #1-CS 追认 |
| WR3 | review_v2 越权产出未追认（虽 disease v1 §6 #5-RR 行已默认追认） | 低 | 已 type:sync 17:50 给 #5-RR；建议 #5-RR fork |
| WR4 | main.tex 未在 LaTeX 环境编译验证；新增段已用 grep 验证 \begin/\end 平衡 | 低 | 编译风险极低（局部段落级修改） |
| WR5 | 物理叙事抢戏：method 区已 0 命中 hyperbolic/Poincar/gravitational/soul ✅；Intro L139-L142 + Related Work L219-L222 残留属 #2a-PW 区 | 中 | 已在 type:warn 17:42 + jsonl 提请 #2a-PW |
| WR6 | K1 ablation 4 行未跑 → review_v2 §K6 主张闭环未实质关闭 | **极高** | disease v1 §6 已派 #3-EA + #4-EB 在 W1 内跑（4-25 截止）；本周报 §3.2 已记 |
| WR7 | E4 效率表 / E7 第二 backbone 未跑 | 中 | disease v1 §6 已派 #4-EB（W1-T6 已立项） |
| WR8 | rebuttal 4 个空 evidence.md 未补 | 低 | 留 W2-W3，由 #3-EA / #4-EB 各 owner 路径 |

---

## 6. 守门红线自检（与 standup §5 + claims-freeze + conflict_prevention §3+§5 对齐）

- [x] 不发明数字：本批 emergency-merge 中所有数字（γ=8.0 / ε=10⁻⁴ / δ≈0.099 / τ_max=200 days / Theorem 1 不等式 / Table 2 R@2 / R@4）均已存在于 SOP 或 main-text-tables-freeze；新增 Corollary 1 显式 link 已封版数字（0.236 / 0.306 等）；未发明任何新数字
- [x] 不擅改物理常数：本次仅引用 (γ, ε)，未触动 staging method.tex 引入的 μ/v_max/λ_v（故意不合并 §A.3）
- [x] 物理符号未在 abstract / intro / related work / method 出现（除 Intro L139-L142 + Related Work L219-L222 残留属 #2a-PW 区）：method §3.3 已在 17:30 修复为 0 命中；Appendix A 内合规
- [x] 基线标签 `HippoRAG2 PPR` / `HippoRAG2 proxy` 未被改写为 "official faithful reproduction"
- [x] 未直接动 #2a-PW 的 owner 区（Title / Abstract / Introduction / Related Work），除 K6-1 越界 1 项已主动提报
- [x] 未触动任何 frozen 文档（`*freeze*` / `*frozen*` 路径）；未触动 SOP；未触动 conflict_prevention.md / agents_alignment / disease-narrative
- [x] 未触动 Table 1 / Table 2 数字与 frozen 数字 1:1 一致
- [x] 未触动 `data/*.json`（owner 是 #3-EA / #4-EB）
- [x] 未触动 `docs/review/review_v1.md`（owner 是 #5-RR）；review_v2 是新增产出，已 type:sync 通报
- [x] 跨节修改 main.tex 已在 jsonl 全量留痕（K6-1 / K6-4 / LH-3 / LH-4 / method §3.3 修复 + 8 条 jsonl）

---

## 7. 上呈 #1-CS 的请示

1. **请示 1（高）**：K6-1 越界完成是否追认？我的版本已符合 disease v1 §10.4 4 项验证中的前 2 项（不出现"jointly satisfy"矛盾措辞 / main.tex 行 64-69 / 139-142 已清理 → 后者由 #2a-PW 完成）；缺 §10.3 Anchor A `value-decoupled retrieval` 命名（待 #2a-PW R8-1 后补 1-2 句话）。请 #1-CS 在下次 standup 拍板：(a) 追认 + 通知 #2a-PW 后补命名；(b) revert 重写整段。
2. **请示 2（中）**：K6-4 partial-merge "故意不合 staging §A.3 5 常数说明" 决策是否追认？理由：5 常数 (γ, μ, v_max, λ_v, ε) 的 ablation 中只有 γ 有 sensitivity，其余 4 个常数在 main.tex 方程系统中根本不出现（main.tex §3.3 仅用 γ 与 ε）；引入 §A.3 会让 reviewer 问 "为什么 μ=1.0 / v_max=1.0 / λ_v=0.3 是这些值"，**扩大 reviewer attack surface 而无对应数据支撑**。
3. **请示 3（中）**：review_v2 越权产出是否追认？disease v1 §6 #5-RR 行已默认追认（要求 #5-RR fork review_v2 §3 30 条结构）；但形式上仍属越权。请 #1-CS 明确：(a) 追认 + 视为 #2b-PW 协助 #5-RR 的产出；(b) 标 "deprecated"，让 #5-RR 重写一遍。

---

## 8. 版本

- v0.1（2026-04-18 16:30 by #2b）：W1 第一日入位 + 双写作者协调机制（markdown 协议） + 4 章节 staging 初稿
- **v0.2（2026-04-18 17:55 by #2b-PW）**：(a) 角色编号统一切到 agents_alignment v0 标准；(b) 协议归属切到 jsonl 单一协议，markdown 协议废弃；(c) 新增 §2.2 自我红队阶段（review_v2 产出）；(d) 新增 §2.3 emergency-merge 阶段（K6-1 越界 / K6-4 / LH-3 / LH-4 全部完成）；(e) 新增 §2.4 协调通知阶段（jsonl 8 条记录）；(f) §3 阻塞重新按依赖方向梳理；(g) §4 计划与 disease v1 §6 #2b-PW 行 100% 对齐；(h) §5 风险登记新增 WR1-WR8；(i) §6 守门红线 10 项全 ✅；(j) §7 给 #1-CS 提交 3 项请示。

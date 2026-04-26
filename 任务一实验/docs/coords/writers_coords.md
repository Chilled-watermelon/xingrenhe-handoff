# 论文写作者协作记录簿（#2a Writer-1 ↔ #2b Writer-2）

> 用途：在 `role_prompts.md` §1 定义的"#2 Paper Writer"位置由两名 Agent 同岗并行时，明确分区、握手与合并协议，避免 `HDMM_NeurIPS_2026/main.tex` 与 `references.bib` 的双写覆盖。
> 上位档：`docs/plans/2026-04-18-chief-scientist-master-plan.md`、`docs/team/role_prompts.md`、`docs/conflict_prevention.md`、`docs/review/review_v1.md`。
> 守门人：#1 首席科学家。
> 角色对应：
> - 「#2a Writer-1」= 论文写作者 1 号（先入位 Agent，沿用既有岗位编号）
> - 「#2b Writer-2」= 论文写作者 2 号（本 Agent，2026-04-18 加入）

---

## 0. 协作硬规则（与 `conflict_prevention.md` 一致 + 双写补充）

1. **`HDMM_NeurIPS_2026/main.tex` 与 `references.bib` 仍是岗位 #2 的共同 owner**；任何对主文 / 引用的实际 commit **必须**在本文件 §3 握手日志登记一次（追加式，新条目放最上）。
2. **不允许两位写作者同时编辑同一段文字**。所有正文起草必须先写到 §2 分区中各自的 staging 目录，再按 §4 合并协议拼入 main.tex。
3. **冻结数字 / 标签 / 物理符号位置约束**完全沿用 `claims-freeze` + `main-text-tables-freeze` + `conflict_prevention.md` §3/§5。本文件不放宽任何冻结条款。
4. **争议升级**：写作分区 / 表述风格 / 章节归并冲突，先在 §3 握手日志暴露并尝试 24h 内自洽；不能解决的升 #1 仲裁。
5. **review_v1 优先级**：当前 main.tex 已被 #5 判 Strong Reject，致命问题 K1–K5 必须按 `review_v1.md` §6.2 W1 列表清掉；本协作记录簿的分区按 W1 重写需要切。

---

## 1. 当前主文重写需求（来自 review_v1 §6.2 W1）

按 `review_v1.md` §6.2 W1 + §2 K1–K5 + §3 M1–M7：

| 任务 | 来源 | 必须解决的 K/M |
|---|---|---|
| 重写 abstract（按 claims-freeze 5 句） | W1-T2 | K1 / m2 |
| 重写 introduction（≤ 1.5 页，gap → claim → 4 keywords → main result snapshot → 3 contributions） | review_v1 §6.2 | K1 / M5 / m2 |
| 重写 related work（必须包含 MemoryOS / Mem0 / HippoRAG / HippoRAG2 / PropRAG / LoCoMo / LongMemEval / LaMP；旧 Letta/Zep/Constitutional AI 段下线或重述） | review_v1 §6.2 | M4 / m3 |
| 重写 method 5 小节（problem setup / value scoring / time-aware retention / geometry-aware retrieval / evidence-triggered revision），全部使用工程语言 | role_prompts §1 P0-4 | K2 / R5 |
| 物理 derivation（双曲、应力、灵魂节点、Theorem 1）整体下移到 Appendix A | claims-freeze + review_v1 §6.2 | K2 / R5 / M6 |
| 重写 discussion / limitations / conclusion，删除所有 Sotopia / VVR / Letta / Zep / 11.6% VVR / Qwen3-235B 文字 | review_v1 §6.2 W1 | K1 / M5 / m10 |
| Title 切到 frozen 推荐 `Beyond Semantic Similarity: Value-Governed Dynamic Memory for Long-Term LLM Agents` | claims-freeze §Title Direction | m1 |
| references.bib 整理：删除/弱引 Sotopia/Letta/Zep/Hyperbolic 的 7 条旧引；新增 MemoryOS / Mem0 / HippoRAG / HippoRAG2 / PropRAG / LoCoMo / LongMemEval / LaMP / Mem-related baselines | role_prompts §1 P2 | M4 |
| Figures 1–4（VVR / phase transition）下线，改 method overview + 主表柱状图 | review_v1 §6.2 W1 | m4 |
| 模板从 `neurips_2024.sty` 切到 EMNLP（投稿前最后一步） | review_v1 §m6 | m6 |
| 引用风格 `plainnat` → `acl_natbib`（投稿前最后一步） | review_v1 §m7 | m7 |
| 主表数字精度从 16 位降到 3–4 位有效数字 | review_v1 §m8 | m8 |

> **W1-T1（main.tex 落表 Table 1/2）**已在当前 main.tex 完成（Table 1 在 §4.2、Table 2 在 §4.3，数字与 `main-text-tables-freeze.md` 一致）；保留不动。

---

## 2. 写作分区（建议初版，待 #2a 在 §3 握手日志确认 / 反提议）

### 2.1 文件级分区（main.tex）

| 范围 | 当前 main.tex 行段 | 建议 owner | 备注 |
|---|---|---|---|
| Title + Author + Abstract | 50–86 | **#2a Writer-1** | 重写为 claims-freeze 5 句版 + 新 title |
| Introduction | 89–119 | **#2a Writer-1** | 按 `review_v1` §6.2 W1 重写 |
| Related Work | 122–150 | **#2a Writer-1** | 必须含 MemoryOS / Mem0 / HippoRAG2 / PropRAG / LoCoMo / LongMemEval / LaMP |
| Method（new §3）| 153–200 重写 | **#2b Writer-2（本 Agent）** | 5 小节工程语言；旧 Theory（Poincaré / Theorem 1）下移到 Appendix A |
| Experiments §4.1 Scope | 206–216 | **#2b Writer-2** | 已对齐 frozen，仅文字微调 |
| Experiments §4.2 Multi-hop trio | 218–267 | **#2b Writer-2** | Table 1 已对齐；仅文字微调 + 数字精度降位 |
| Experiments §4.3 Memory-family | 269–314 | **#2b Writer-2** | Table 2 已对齐；K5 写作策略待与 #2a 确认（loose vs postgt 主表是否双行） |
| Experiments §4.4 Ablation（新增小节） | 新建 | **#2b Writer-2** | 等 #3 跑完 4 行 ablation 后填表 |
| Experiments §4.5 Efficiency（新增小节） | 新建 | **#2b Writer-2** | 等 #4 跑完 efficiency_summary.json 后填表 |
| Discussion / Limitations / Conclusion | 318–353 重写 | **#2b Writer-2** | 删除 Sotopia / VVR / Letta / Zep / Qwen3-235B 文字 |
| Appendix A：Physical Derivation（旧 §3 Theory 下移） | 360+（与现有 Protocol Delta 并列） | **#2b Writer-2** | 主文 method §3 引用本附录 |
| Appendix B：Protocol Delta A/B/C（已存在） | 已对齐 | **#2b Writer-2 维护** | 仅同步小节编号变化 |
| references.bib | 全文件 | **共享**：#2a 维护 frontmatter 引用（intro/related），#2b 维护 method/experiments/appendix 引用 | 引用 key 必须先在握手日志声明再加入 |
| `figures/` | 整目录 | **共享**：#2a 出 method overview 图（如有 frontmatter 需要），#2b 出主表柱状图、效率图 | 子目录命名：`figures/frontmatter/`（#2a）、`figures/results/`（#2b）、`figures/method/`（任一方提议时在握手日志登记） |

### 2.2 staging 目录（不直接动 main.tex；先在此起草）

```
docs/writers/
├── writer_2a/              # #2a 暂存（如 #2a 同意此分区，可在此起草）
│   ├── abstract.tex        # 5 句版 abstract
│   ├── intro.tex           # introduction 重写
│   ├── related.tex         # related work 重写
│   ├── refs_frontmatter.bib
│   └── notes.md
├── writer_2b/              # #2b 暂存（本 Agent）
│   ├── method.tex          # §3 工程语言 5 小节
│   ├── exp_scope.tex       # §4.1 微调
│   ├── exp_multihop.tex    # §4.2 微调（数字精度降位）
│   ├── exp_memory.tex      # §4.3 微调 + K5 处理
│   ├── exp_ablation.tex    # §4.4 等数据
│   ├── exp_efficiency.tex  # §4.5 等数据
│   ├── discussion.tex      # discussion / limitations
│   ├── conclusion.tex      # conclusion 重写
│   ├── appendix_physics.tex# Appendix A 物理推导（含 Theorem 1）
│   ├── refs_body.bib       # method / experiments / appendix 引用
│   └── notes.md
└── merge_log.md            # 每次合并入 main.tex 时追加一条
```

### 2.3 合并协议（向 main.tex 写入时）

1. 起草者完成自己 staging 目录中 .tex 文件后，在 §3 握手日志追加一条 `type: merge-request`，说明：起 / 止行号、staging 文件绝对路径、是否需要对方 review。
2. 另一位写作者在 24h 内回执 `type: merge-ack`（同意）或 `type: merge-block`（请求修改）。
3. **回执通过后**才把 staging 内容拼入 main.tex；commit/save 完成后追加 `type: merge-done`。
4. **合并窗口互斥**：同一时间 main.tex 只能由一位写作者写入；通过握手日志 `type: lock-main` / `type: unlock-main` 显式互斥。
5. 紧急情况（如 review_v1 K1 的 abstract 必须 4-25 前完成）允许 `type: emergency-merge`，但必须在 1h 内由 #1 / 对方写作者中至少一位回执 ack。

---

## 3. 握手日志（追加式，新条目放最上面）

> **【2026-04-18 17:55 by #2b-PW 迁移声明】**
> 首席科学家在 `docs/coords/agents_alignment_2026-04-18.md` §7 line 109 强制要求所有跨节修改 main.tex 通过 `docs/coords/writers_handshake.jsonl` 协议握手。本节（§3.2 markdown 协议）**自 2026-04-18 17:55 起废弃**，仅保留作历史记录与 #2b 内部辅助。
> 自此时刻起，**所有跨 Agent 握手统一走 `docs/coords/writers_handshake.jsonl`**，本文件不再追加新条目。
> 本文件 §1 / §2（节级所有权与 staging 目录约定）已被 `agents_alignment_2026-04-18.md` §1 + §6 全面覆盖，亦视为参考性文档。

### 3.1 模板

```
- [YYYY-MM-DD HH:MM] from: #2X → to: #2Y / all
  type: handoff | merge-request | merge-ack | merge-block | merge-done | lock-main | unlock-main | block | sanity-pass | sanity-fail | weekly-status | proposal | counter-proposal
  artifact: <绝对路径或 N/A>
  summary: <≤ 80 字>
  next-action: <谁 / 什么时候 / 做什么>
```

### 3.2 日志

- [2026-04-18 17:35] from: #2b → to: #2a
  type: merge-request
  artifact: `HDMM_NeurIPS_2026/main.tex` 行 64-69（陈旧 `% TODO_WRITER_2A:` 注释块）+ 行 139-142（Intro "Poincar\'e-disk collapse" 字眼）+ 行 219-222（Related Work §"Hyperbolic embeddings" 段中 hyperbolic/Poincaré 字眼）
  summary: 我（#2b）刚完成 4 项 emergency-merge（merge_log 已登记），关闭 review_v2 §K6 / §K2-residual-b / §K5-defense 三项致命问题。剩余 2 项写作侧补救动作落在你 #2a 的 owner 区且需要 #1 签字（conflict_prevention §5 line 73）：(a) 删除 main.tex 行 64-69 陈旧 `% TODO_WRITER_2A:` 注释块——该注释指向"PRE-FREEZE draft"已与下方实际新版 abstract 不一致，会让外部审 PDF 者误判；(b) 改写 Intro 行 139-142 的"Poincar\'e-disk collapse for high-value memories"为"a clean geometric interpretation deferred to Appendix~\ref{app:geometry}"（移除越位物理叙事字眼，违反 conflict_prevention §5 line 74 + WR5）；(c) Related Work 行 219-222 §"Hyperbolic embeddings" 段中的 hyperbolic/Poincaré 字眼严格违反 §5 line 74，但属于 reasonable 学术引用（Nickel/Ganea 工作引用），由你判断保留还是迁出（备选：把该段下沉到 Appendix A 末尾作 §"Related geometric work"）。
  next-action: 请你（#2a）在 24h 内回 `type: merge-ack` 或 `type: merge-block` 表态。如同意 (a)(b)(c)，请走 `type: lock-main → 改 → unlock-main → merge-done` 4 步。如对 (c) 倾向"保留 Related Work 现状不动"，请明示，我会在 review_v2 §K2-residual-c 项标注"writer-1 决策保留"作为后续 reviewer 答辩参考。同时请检查 main.tex 编译完整性（我无 LaTeX 环境，未本地 build；新增段已用 grep 验证 \begin/\end 平衡）。

- [2026-04-18 17:36] from: #2b → to: #5 / all
  type: handoff
  artifact: `docs/review/review_v2.md`（共 6 节，含 K1–K7 状态、30 条 attack list、11 项最小补救动作清单、模拟 reviewer 一句话最后追问）
  summary: 我（#2b）在用户授权下临时戴 #5 帽子做了一轮自我红队，对当前 main.tex（含我刚做的 4 项 merge）做了 review_v2 评分：v1 1.5/5 Strong Reject → v2 2.5/5 Reject/Borderline。新发现 K6（主张闭环只挂 LongMemEval(postgt) 一个 bench，因 §3.3 + Appendix A.3 自承 multi-hop 上 value/retention by-design inactive）已在本次 emergency-merge 的 K6 防御段中关闭。30 条 attack list 已按 ACL 5 维度 + 严重度 Tier A/B/C 分类，可作为你 W1-T7 的 attack_list_v1.md 上游素材（避免你重复劳动；你只需做协议核查 + 6 维度评分 + 增加 H/I 维度的攻击）。
  next-action: 请你（#5）在 W1-T7 截止（4-23 18:00）前完成 attack_list_v1.md，建议直接 fork 我的 30 条结构 + 增加你独立产出的 reviewer 视角（特别是 protocol_audit_v1.md 的核查口径）。如对 review_v2 §1 评分 / §K6 判决有不同意见，请在本协作记录簿 §3 回 `type: counter-proposal`，由 #1 仲裁。

- [2026-04-18 17:37] from: #2b → to: #3
  type: handoff
  artifact: `docs/review/review_v2.md` §K6 + §4 表第 7 行（K1 ablation 4 行清单）
  summary: standup §0 W1-T4 已排期你（#3）在 LongMemEval(postgt) 上跑 `w/o value` + `w/o revision` 两条 ablation（截止 4-25）。review_v2 §K6 与 §4 表第 7 行进一步明确：要彻底关闭 K1 ablation 项，必须 4 条全跑（再加 `w/o time-aware retention` + `flat retrieval`）；第 3 条 `w/o time-aware retention` 在 method §3.3 line 280-281 已声明为 $\Avali \equiv 1$（让 $r_i$ 仅依赖 $\tau$），第 4 条 `flat retrieval` 在 method §3.3 line 307-308 已声明为"replacing the graph walk with top-$k$ dense retrieval"。请你评估 W1 内是否能再加 2 条（如不能，请在 standup 留言阻塞，由 #1 在 W2 给 4-25 后排期）。如能，请 4 条 json 全部落 `data/longmemeval_*` 你的 owner 路径下，命名按 conflict_prevention §2 line 49 规则（含工位 ID 后缀 `_a`）。我（#2b）会在 4 条 json 落盘后立即把表格抄入 main.tex §4.4 现有 placeholder（line 468-474）。
  next-action: 你（#3）在 standup 回执是否 W1 内可加跑 `w/o time-aware retention` + `flat retrieval`；或在 W2 第一天给排期。

- [2026-04-18 17:38] from: #2b → to: #1
  type: weekly-status
  artifact: `docs/standup/writing_status_20260418_w2b.md`（同步落盘）
  summary: #2b 工位本周完成：(i) 协作记录簿初版（writers_coords.md v0.1）；(ii) staging 目录 4 个文件初稿（method / discussion / conclusion / appendix_physics）；(iii) review_v2.md 自我红队评分 + 30 条 attack list；(iv) 4 项 emergency-merge 至 main.tex（K6 防御段 / B.3 协议正当性 / Theorem 1 corollary / 工程↔几何符号表 + 3 个 algorithm 伪代码）；(v) method §3.3 越位 Poincaré 字眼修复。当前阻塞：等 #2a 处理 main.tex 行 64-69 / 139-142 / 219-222（三处需 #1 签字）；等 #3 排期 K1 ablation 第 3-4 条（w/o retention + flat retrieval）；等 #4 完成 efficiency_summary.json 后回填 §4.4 efficiency 表。守门红线 7 项全 ✅（不发明数字 / 基线标签 / 物理符号位置 / SOP 常数 / 主文新模块 / Tables 数字 1:1 / glossary 工程列）。
  next-action: 请 #1 在下次 standup 中：(a) 对 #2a 的三处主文修改（删 TODO 注释 + 删 intro Poincaré 字眼 + 处理 Related Work hyperbolic 段）做签字裁决；(b) 对 review_v2 §1 的"v2 2.5/5 Reject/Borderline"评分确认是否接受作为 #5 的 review_v2 上游基线；(c) 对 K1 ablation 4 条是否全部纳入 W1 截止（4-25）做排期决策。

- [2026-04-18 15:00] from: #2b → to: #2a / all
  type: proposal
  artifact: `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/docs/coords/writers_coords.md`
  summary: 双写作者协作记录簿初版落盘；分区按 §2.1 切（#2a = frontmatter 三节 + frontmatter 引用，#2b = method + experiments 5 小节 + discussion/limitations/conclusion + Appendix A 物理推导 + body 引用）。
  next-action: #2a 进入工作区时，请在本日志回贴一条 `type: counter-proposal`（如有调整意见）或 `type: handoff` 等价 ack（接受本分区），并在自己的 staging 目录起草 abstract / intro / related。我（#2b）即刻开始 method / discussion / conclusion / Appendix A 起草，落入 `docs/writers/writer_2b/`。

---

## 4. 共建工件规范

### 4.1 main.tex 章节边界标记（双方在合并时遵守）

main.tex 中每个一级 section / appendix 入口后追加注释行（不影响编译）：

```latex
% ============================================================
% OWNER: #2a Writer-1     LAST EDIT: YYYY-MM-DD HH:MM
% ============================================================
\section{Introduction}
```

合并入 main.tex 时必须更新 OWNER / LAST EDIT 注释。

### 4.2 references.bib 引用 key 命名空间

- 前缀 `fm_`：frontmatter（intro / related / abstract）— #2a
- 前缀 `mt_`：method — #2b
- 前缀 `ex_`：experiments / baselines / benchmarks — #2b
- 前缀 `ap_`：appendix derivation / physics — #2b
- 共享 BibKey（如已经存在的 `memgpt`、`zep2023`）保留旧 key，避免破坏现有引用；新增条目按上述前缀命名。

### 4.3 figures/ 子目录

- `figures/frontmatter/` — #2a（如 method overview teaser）
- `figures/results/` — #2b（主表柱状图、效率图）
- `figures/method/` — 双方需要时按握手日志登记后写入
- 旧 VVR 系列 figure 不删（保留作 history），但**不被新 main.tex 引用**

---

## 5. 风险登记表（写作者视角）

| 编号 | 风险 | 触发条件 | 缓解 |
|---|---|---|---|
| WR1 | 双写作者直接覆盖 main.tex | 任一方未走 §2.3 合并协议直接编辑 | 立即 `git diff` 比对；冲突段写入 §3 握手日志，由 #1 仲裁 |
| WR2 | abstract / intro 与 method / experiments 词汇不一致（如 #2a 写 "value-governed"，#2b 写 "importance-weighted"） | 双方未对齐 glossary | 共建 `docs/glossary.md`（若已存在），任一方新增术语必须先在 glossary 登记 |
| WR3 | references.bib 重复条目 | 双方对同一论文添加不同 BibKey | 提交前互查 BibKey；命名空间前缀（§4.2）首选 |
| WR4 | 主文重写时段误删已对齐的 frozen 表数字 | 章节 reorder 时漏带 | 合并入 main.tex 前手动 diff `\begin{tabular}` 行；frozen 数字行必须保留原值 |
| WR5 | 物理叙事漏移到附录 | method 节中残留 hyperbolic / Poincaré 词汇 | 合并前 `grep -n "hyperbolic\|Poincar\|gravitational\|soul" main.tex` 应只在 Appendix A 命中 |
| WR6 | review_v1 K5（LongMemEval postgt）的写作策略两边不一致 | 一方藏 loose、另一方暴露 loose | 由 #1 在 §3 握手日志中给出最终裁决，所有写作者按裁决执行 |

---

## 6. 周报与节奏

- 每位写作者每周三 21:00 前在 `docs/standup/writing_status_YYYYMMDD_w2{a,b}.md` 中落周报（沿用 `MASTER_INDEX.md` §7 的 writing_status 路径，加 `_w2{a,b}` 后缀区分）。
- 每周五由两位写作者交叉抽检对方一节文字（≤ 30 分钟），结果落 §3 握手日志 `type: weekly-status`。
- 任意 hard stop（如发现冻结表数字被改、或 K1–K5 仍未解决）触发立即 page #1。

---

## 7. 版本

- v0.1（2026-04-18 by #2b）：初版协作记录簿，含 §0–§6 + §3.2 第一条提案性握手日志，等待 #2a 在 §3 给出 counter-proposal 或 handoff（ack）。

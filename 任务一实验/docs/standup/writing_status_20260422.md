# Writing Status — 2026-04-22 (#2a-PW) — Phase 2.0 Day 1 开盘

> **Owner**: #2a-PW (Paper Writer 1 号)
> **Phase**: 2.0 (D-2026-04-21-16) — 触发驱动 main.tex 抄数字 + W2 末终审 narrative
> **Activation**: 用户复制 `invocation_prompts/prompt_2a_phase2.md` (Phase 2.0 启动 prompt)
> **Plan**: `.cursor/plans/phase2-pw-trigger-workflow_9caedb16.plan.md` (14 todos)
> **Status**: T-Phase2-monitor-init [in-progress → done by本文件落盘]；其他 13 todo pending（waiting trigger）
> **Deadline**: W2 末 2026-05-02 (mock_v6 + v7 连续 ≥ 4.0 stable)
> **上位档**: `docs/decision_log.md` D-2026-04-21-16；`docs/plans/2026-04-22-phase2-master-plan.md`；`docs/standup/w2_main_tex_update_cheatsheet.md`

---

## 1. 今日 session：Phase 2.0 Day 1 standby 启动

按 prompt Step 1-6 执行：
- Step 1 ✅ 已在 plan 模式（系统已确认）
- Step 2 ✅ 读完 8 份必读文件（plan / agent_2a_writer Phase 2.0 §5 / decision_log D-16 / cheatsheet / coords §3.2 / mock_v2 weakness / role_prompts §#2a / prompt_2a_phase2）+ 6 份补充（RELEASE_NOTES tail / save_main_tex.sh / writing_status_20260419 / prompt_3/4/5_phase2 / blockers.md）
- Step 3 ✅ CreatePlan 落 `phase2-pw-trigger-workflow_9caedb16.plan.md`（mermaid trigger flow + 10 OKR 时间表 + final sprint checklist + 7 风险 + 5 硬约束自检）
- Step 4 ✅ 用户审批通过
- Step 5 启动：本文件 = Day 1 monitor-init 实际执行结果

---

## 2. Baseline scan（3 源监控结果，2026-04-22 开盘）

### 2.1 `paper_archive/RELEASE_NOTES.md` 末 5 条

| Tag | Date | Type |
|---|---|---|
| `v20260419_1444-T2.15-w2-cheatsheet` | 4-19 14:44 | W1 add-on (cheatsheet 落地) |
| `v20260419_1446-T2.16-eod-true-final` | 4-19 14:46 | W1 真 EOD |
| `v20260419_1449-OKR1-mem0-mainrow` | 4-19 14:49 | **W1 OKR-1 (Mem0 vector-only) — main.tex baseline** |

**结论**：自 W1 EOD 以来无新 tag。**0 个 Phase 2.0 OKR-2.X tag**。

### 2.2 `docs/coords/README.md §3.2` 最近 5 条

| 时间 | from | type |
|---|---|---|
| 2026-04-19 15:30 | #3-EA | okr-batch-closed (W1 OKR-2 K12 + OKR-3 γ + OKR-5 LLM robustness; OKR-4 N=500 deferred) |
| 2026-04-19 14:45 | #2a-PW | closure (T2.12-T2.15 4-in-1, W1 EOD 真终点) |
| 2026-04-19 14:05 | #5-RR | score-arbitration (mock v2 = Overall 3.10) |
| 2026-04-19 13:38 | #5-RR | simulated-review (mock v1 = Overall 3.0) |
| 2026-04-19 13:30 | #3-EA | closure (T3.1-T3.6 audit-ready 6 件套) |

**结论**：自 2026-04-19 15:30 以来 §3.2 无新条目。**0 个 `type:okr-closed OKR-2.X` (Phase 2.0) 握手**。

### 2.3 `docs/todo/agent_2a_writer.md` 末尾扫描

- §5 Phase 2.0 任务 spec 完整（T-Phase2-monitor + T-Phase2-OKR-2.1...2.10 + T-Phase2-final）
- §6 Cross-agent 责任链 + §7 严格审稿人攻击面 + §8 阻塞模板齐
- **0 个 T-RR-feedback-mock-v{N} 段** (mock_v3 未跑)

### 2.4 `docs/decision_log.md` 顶部

- D-2026-04-21-16 (Phase 2.0 战略转移 + 6 OKR + budget) 是最新决议；自此无新 D 决议
- 等价于 mock_v3 (Day 3 = 4-24 Wed) 之前 #1-CS 不出新 D 决议

### 2.5 `docs/todo/blockers.md`

- [2026-04-19 13:35] #5-RR mock v1 HOLD-FOR-W2-SPRINT 仍 open；但已被 D-2026-04-21-16 战略升级覆盖（现在 W2 sprint 升级为 Phase 2.0 6 OKR + 5 mock review schedule）
- [2026-04-19 12:50] LaMP-QA blocker resolved
- 0 个 #2a-PW open blocker

### 2.6 数据源 audit md / JSON 触发文件存在性扫描（preempt）

| 期望 audit / JSON | 是否存在 | 触发 OKR |
|---|---|---|
| `data/ablation/mem0/longmemeval_n100_infer_true.json` | ❌ | OKR-2.1 |
| `data/ablation/memoryos/longmemeval_n100.json` | ❌ | OKR-2.2 |
| `data/ablation/proprag/longmemeval_n100.json` | ❌ | OKR-2.3 |
| `data/official_bench/musique/eval_NV-Embed-v2_n1000.json` | ❌ (未在 glob 命中) | OKR-2.4 |
| `docs/rebuttal/longmemeval/nli_revision_v2_audit.md` | ❌ | OKR-2.5 |
| `docs/rebuttal/longmemeval/n500_robustness_audit.md` | ❌ | OKR-2.6 |
| `docs/rebuttal/locomo/v3_breakthrough_audit.md` | ❌ | OKR-2.7 |
| `docs/rebuttal/lamp_qa/v3_breakthrough_audit.md` | ❌ | OKR-2.8 |
| `docs/rebuttal/longmemeval/wilcoxon_audit.md` | ❌ | OKR-2.9 |
| `docs/rebuttal/longmemeval/llm_cross_family_audit.md` | ❌ | OKR-2.10 |

**baseline 状态**：10/10 Phase 2.0 数据源未落盘。这与 master plan Day-by-day Day 1 = "#4-EB OKR-2.1 + #3-EA OKR-2.5/6 各自 plan mode 开工" 一致（owner 今日才开始，数据要 Day 2/3 才出）。

---

## 3. main.tex baseline state (W1 EOD 锁定 + OKR-1 Mem0 vector-only)

| 字段 | 值 |
|---|---|
| Last tag | `v20260419_1449-OKR1-mem0-mainrow` (commit `53d3a3d`) |
| PDF | 17 pages (估)，post-OKR-1 应稍长（Appendix E 重写 + Table 2 加 Mem0 列）|
| Table 2 (LongMemEval 主行) | line 467 header (4 列：PPR / H2-proxy / Mem0 / HDMM); Mem0 cell vector-only 0.234/0.306 ($\ddagger$) at line 469 |
| Table 2 footnote $\ddagger$ | line 496-501 (Mem0 v2.0.0 vector-only / qdrant local / per-question outputs) |
| Appendix E (Mem0 detail) | line 1331-1376 (Mem0 vector-only 完整 ~45 行 writeup + win/tie/loss + audit 链) |
| §experiments scope | line 382-392 (cite Mem0+MemoryOS+PropRAG → Appendix `app:future-work-baselines`) |
| §4.4 ablation Full HDMM | line 563 (\textsc{Full HDMM} 0.265 / 0.358) |
| LongMemEval HDMM | 0.265/0.358 (candidate A frozen v2) |
| LaMP-QA HDMM | 0.324/0.484 (frozen v1, D-15 revert) |
| Mock v2 Overall | 3.10 / 5 (4-19 14:05) → post-OKR-1 mock_v2(v1.1) = **3.20 / 5** (per simulated_reviewer_2) |
| Open blockers | 1 (W2 sprint HOLD - 已被 D-16 战略升级) |

### 3.1 实跑 grep audit baseline（4-22 09:00 验证 by #2a-PW）

| # | grep | 期望 | 实际 hits | 状态 |
|---|---|---|---|---|
| A | `0\.265.*0\.358\|0\.358.*0\.265` | ≥ 4 | **5** (line 159 intro / 469 Table 2 / 563 §4.4 Full / 1150 Appendix B / 1376 Appendix E) | ✓ PASS |
| B | `0\.234.*0\.306\|0\.306.*0\.234` (Mem0 vector-only intentional) | ≥ 1 | **5** (line 388 §exp scope narrative / 469 Table 2 Mem0 cell / 565-566 §4.4 ablation w/o retention/geometry [coincidental, real HDMM ablation numbers] / 1346 Appendix E) | ✓ PASS — OKR-2.1 触发后此条 grep 用于核对 vector-only 是否仍保留在 Appendix E 双段对比 |
| C | `0\.241\|0\.380` (旧 v3-LLM stale) | 仅 §A.5.2 sensitivity row | **2** (line 1019-1020 §A.5.2 only) | ✓ PASS |
| D | `0\.236.*0\.306\|0\.236.*0\.306` (v1 frozen NPMI stale) | 0 | **0** | ✓ PASS |
| E | `0\.442\|0\.498\|GLM-Flash` (v3-LLM LaMP-QA stale, D-15 revert 后) | 0 | **0** | ✓ PASS |
| F | `poincare\|hyperbolic\|soul\|amygdala\|stress` (-i) **在 abstract / intro 区域 line 80-180** | 0 | **0** (5 全 hit 在 line 14 头注释 / line 228-232 Related Work 引用 / line 748 Appendix A) | ✓ PASS — 仅 Related Work 与 Appendix；abstract / intro 干净 |
| G | `\\cite\{(mem0\|memoryos\|proprag)\}` 总数 | ≥ 6 (W1 EOD 标准) | **12** | ✓ PASS |

**结论**：所有硬约束自检 baseline 全 PASS。可作为后续 OKR 抄数字 commit 的对比基线。

---

## 4. 14 Todo 状态表（Phase 2.0 Day 1 开盘）

| # | Todo | 状态 | trigger 等待 |
|---|---|---|---|
| 1 | T-Phase2-monitor-init | **DONE**（本文件落盘） | — |
| 2 | T-Phase2-OKR-2.5 NLI revision | pending | #3-EA 写 `nli_revision_v2_audit.md` + coords §3.2 `okr-closed OKR-2.5` |
| 3 | T-Phase2-OKR-2.1 Mem0 infer=True | pending | #4-EB 写 `data/ablation/mem0/longmemeval_n100_infer_true.json` + coords §3.2 closure |
| 4 | T-Phase2-OKR-2.6 N=500 footnote | pending | #3-EA 写 `n500_robustness_audit.md` + closure |
| 5 | T-Phase2-OKR-2.2 MemoryOS | pending | #4-EB 写 `data/ablation/memoryos/longmemeval_n100.json` + closure |
| 6 | T-Phase2-OKR-2.3 PropRAG | pending | #4-EB 写 `data/ablation/proprag/longmemeval_n100.json` + closure |
| 7 | T-Phase2-OKR-2.4 NV-Embed-v2 | pending | #4-EB 写 `data/official_bench/musique/eval_NV-Embed-v2_n1000.json` + closure |
| 8 | T-Phase2-OKR-2.7 LoCoMo breakthrough | pending | #3-EA 写 `docs/rebuttal/locomo/v3_breakthrough_audit.md` + closure |
| 9 | T-Phase2-OKR-2.8 LaMP-QA breakthrough | pending | #3-EA 写 `docs/rebuttal/lamp_qa/v3_breakthrough_audit.md` + closure |
| 10 | T-Phase2-OKR-2.9 Wilcoxon | pending | #3-EA / #5-RR 写 `wilcoxon_audit.md` + closure |
| 11 | T-Phase2-OKR-2.10 LLM cross-family | pending | #3-EA 写 `llm_cross_family_audit.md` + closure |
| 12 | T-Phase2-RR-feedback-handler | pending (持续) | #5-RR mock_v3-v7 任一 → 在 agent_2a_writer.md 末尾追加 T-RR-feedback-mock-v{N} 段 |
| 13 | T-Phase2-final 终审精修 | pending | mock_v5 (4-29 Mon) Overall ≥ 3.80 → 启动 ~3.5h Conclusion + Related Work + abstract + bib + final audit |
| 14 | T-Phase2-stable-day11 | pending | Day 11 (5-02 Fri) mock_v7 当天静默；mock_v7 PASS 后由 #1-CS 升级 v2.0-PHASE2-STABLE → Phase 3.0 |

**13 pending 全部 trigger-driven**，今日 session 无法主动推进。

---

## 5. Trigger watch protocol（每次 session wake-up 复用）

按 plan §1 mermaid 执行（每次唤醒）：

1. **扫 3 源**（5 min）
   - `paper_archive/RELEASE_NOTES.md` 末 5 条 → 找 `T-P2-OKR2.X-*` 或类似 Phase 2.0 tag
   - `docs/coords/README.md §3.2` 最近 5 条 → 找 `type:okr-closed OKR-2.X` 握手
   - `docs/todo/agent_2a_writer.md` 末尾 → 找 `T-RR-feedback-mock-v{N}` 段

2. **决定优先级**
   - 有 RR feedback → P0 narrative micro-edit（先于新 OKR）
   - 有 OKR-closed → 按对应 T-Phase2-OKR-2.X spec 抄
   - 都无 → 写本日 writing_status 状态轮询段 + 维持 standby

3. **抄完一处必跑**：`bash scripts/save_main_tex.sh "T-P2-OKR2.X-suffix" "msg"` + coords §3.2 closure cc #5-RR + #1-CS

4. **每 commit 前自检**（plan §6 5 条）：owner 范围 / grep 数字一致性 / abstract jargon 0 hit / latexmk PASS / save tag

---

## 6. Pre-warm：OKR-2.1 / 2.2 / 2.3 main.tex 替换策略（preempt）

**OKR-2.1 (Mem0 infer=True) 触发后**：
- **方案 A（推荐）**：替换 Table 2 现有 Mem0 列为 infer=True 数字 + Appendix E 双段对比（保留 vector-only ≤8 行 + 新增 infer=True 段 ~15 行）→ 关闭 mock_v2 W8 ("Mem0 是 vector-only 退化模式"). Table 2 列 header 不变（仍 4 列）；$\ddagger$ footnote 改写：明确 main text 现在用 infer=True，vector-only 在 Appendix E 对比段保留作 sensitivity
- **方案 B（如 infer=True < HDMM 但 > vector-only）**：Table 2 加新行 "Mem0 (infer=True)"（变 5 列；表宽风险）→ 仅当 W8 严格关闭需要时启用
- **决策依据**：读 `data/ablation/mem0/longmemeval_n100_infer_true.json` `aggregate.mem0_mean_recall2/4` + `mem0_baseline_audit_2026-04-19.md` 后续 audit 段（#4-EB 应在 OKR-2.1 closure 时同步写）

**OKR-2.2 (MemoryOS) + OKR-2.3 (PropRAG) 触发后**：
- Table 2 line 467 列 header 从 4 列 → 6 列（新增 MemoryOS / PropRAG），line 477 LongMemEval 行加 2 cells
- LoCoMo / LaMP-QA 行新 cells 填 `---`（这两 system 在两 bench 未跑 = forthcoming defensive）
- Appendix E 各加段（每段 ~10-15 行）
- **风险**：表宽超出 page width → 改为 Table 2a (HDMM vs 经典 baseline) + Table 2b (HDMM vs SOTA memory baselines) 拆 2 表

**OKR-2.5 (NLI revision) 触发后 3 情景**：
- A 升 v1.1 主表 (60 min)：abstract S5 数字 0.265 → 新数 + Table 2 LongMemEval 行 + Table 4 wo_revision Δ + §4.4 narrative tail
- B 仅 §A.5.7 加 1 句 (5 min)
- C 仅 §A.5.7 加 1 句 (5 min)
- 决策依据：读 `nli_revision_v2_audit.md` §3 三情景判断 + #3-EA 推荐

---

## 7. 风险登记（plan §5 复刻 + Day 1 当下评估）

| 风险 | 概率 | Day 1 当下评估 |
|---|---|---|
| OKR-2.1 Mem0 infer=True > HDMM | 30% | 待 #4-EB 跑 (~5h wall + $20 cost)；contingency narrative 已预备 |
| OKR-2.7 LoCoMo breakthrough 失败 | 50% | 待 #3-EA 4 思路 sandbox；W1 已失败一次 → §5 Limitations 兜底已在 prompt 明示 |
| mock_v4 < 3.55 | 30% | mock_v4 = 4-26 Fri；中等 |
| latexmk 编译失败 | 10% | 当下 main.tex baseline `latexmk PASS`；触发抄数字时严守 |
| RELEASE_NOTES 跨 24h 无新 OKR tag | 20% | Day 1 当下 = 0 触发是预期；若 Day 2 (4-23) 仍 0 触发 → 主动 page #1-CS / #4-EB 巡检 |
| 数字源 JSON 字段缺/不一致 | 20% | 期望字段 schema 见 §2.6 表 |
| OKR-1 vector-only vs OKR-2.1 infer=True 命名混淆 | 高 | OKR-2.1 抄完时 closure 握手必明示；Appendix E 双段对比强制保留 vector-only |

---

## 8. 给 #1-CS / 各 owner 的 Day 1 信号

- **#1-CS**：#2a-PW Phase 2.0 已 standby active（plan + writing_status 已落）；下一次唤醒触发 = §5 3 源任一新条目
- **#4-EB**: OKR-2.1/2.2/2.3/2.4 启动后请在 coords §3.2 写 `type:okr-closed OKR-2.X` 握手 + 数据源 JSON path（按 §2.6 表期望命名）；如 path 不同请明示
- **#3-EA**: OKR-2.5/2.6/2.7/2.8/2.10 启动后同上；audit md 命名按 §2.6 表期望
- **#5-RR**: mock_v3-v7 触发条件你已知（OKR-X done + 我抄完）；任何 weakness feedback 直接追到 `docs/todo/agent_2a_writer.md` 末尾 `T-RR-feedback-mock-v{N}` 段，我下次 wake 时 P0 处理
- **#2b-PW**: 我 standby 期间仅动 main.tex 触发抄数字范围；如你在 Appendix B/C 推动改动请同步 jsonl 防冲突

---

## 9. 下次 wake-up trigger（任一）

- `paper_archive/RELEASE_NOTES.md` 出现新 tag（任意 prefix）
- `docs/coords/README.md §3.2` 出现新条目（特别 `type:okr-closed`）
- `docs/todo/agent_2a_writer.md` 末尾出现 `T-RR-feedback-mock-v{N}` 段
- `docs/decision_log.md` 顶部出现新 D 决议
- `docs/todo/blockers.md` 出现 #2a-PW 相关阻塞
- 用户 / #1-CS 主动 page

---

## 10. coords §3.2 closure 握手（Day 1 standby announcement）

→ 落 `docs/coords/README.md §3.2` 顶部 `type:phase2-standby-active`（详见 coords §3.2 新条目）

---

## 11. 版本

- v1 (2026-04-22 09:00 by #2a-PW Day 1 AM)：Phase 2.0 Day 1 standby 开盘；T-Phase2-monitor-init 完成；其余 13 todo waiting trigger
- v2 (2026-04-22 18:40 by #2a-PW Day 1 PM EOD)：mock_v3 (3.10) + #1-CS retro-trigger 后 6 件套全部抄入；详 §12-§15

---

## 12. Day 1 PM 紧急响应：mock_v3 (3.10) + 6 件套抄入（11:30 - 18:33）

### 12.1 触发链路

| 时间 | 事件 | 影响 |
|---|---|---|
| 11:00 | #5-RR mock_v3 = Overall **3.10/5** (vs target 3.30 ❌ 差 -0.20) | 暴露 3-day main.tex 静默 (4-19→4-22) coordination gap：#3-EA W1 EOD 三件套数据已落但 trigger word "okr-batch-closed" ≠ #2a-PW watch "okr-closed OKR-2.X" |
| 11:30 | #1-CS retro-okr-closed-batch 握手 + D-2026-04-22-17 (6 sub-decisions) | retroactively trigger 我抄 W1retro-1/2/3 三件套 (γ sweep / cross-LLM / revision sweep paired CI) |
| 17:55 | #3-EA OKR-2.5 NLI replacement closure (情景 C TRIGGERED) | 新 trigger：4 micro-edits paste-ready per nli_revision_v2_audit.md §4.1 |
| 18:15 | #5-RR rr-day1pm-ack-d17 + plan v2 + attack_list v3 v1 (43 K) | mock_v3.5 Trigger AB combined 协议；K36 5-stage closure path |
| 18:30 | #1-CS D-2026-04-22-18 (4 sub-decisions) — D-18.1 fallback A 提前激活 + D-18.4 extended trigger 4 OKR-2.5 micro-edits | 正式 ack 我已 forward-declared 的 OKR-2.5 抄入 |
| 18:30 | #4-EB OKR-2.4 bge-m3 substitute MuSiQue fairness closure (NV-Embed-v2 OOM → bge-m3 / K23 strawman closure) | 新 Phase 2.0 OKR-2.4 trigger |
| 18:40 | 本 session EOD 真闭环 | 6 件套全完 + 0 open blockers + mock_v3.5 Trigger AB+C ready |

### 12.2 6 件套 commits（按时间序）

| Commit | Tag | Source audit md | main.tex 改动位置 | 关闭攻击 |
|---|---|---|---|---|
| `ba93389` | `v20260419_1812-T-P2-W1retro-1-gamma-sweep` | gamma_sweep_audit.md §1 | §A.5.2 5-row plateau table line 1018-1067 | W5 (γ=8 cherry-pick) + Q1 |
| `8d93d34` | `v20260419_1814-T-P2-W1retro-2-cross-llm` | v2_upgrade_audit.md §6 | NEW §A.5.7 cross-LLM 12 行 line 1161-1175 + §A.5.7 revision sweep renamed → §A.5.8 | K10 二次反击 + Q5 |
| `b21d18b` | `v20260419_1817-T-P2-W1retro-3-revision-sweep` | k12_revision_sweep_findings.md §3 | §A.5.8 9-cell → 15-cell + paired CI on best (0.30, 0.10) cell | W4 partial → partial-stronger + Q3 |
| `3a7e1a6` | `v20260419_1824-T-P2-OKR-2.5-narrative-retract` | nli_revision_v2_audit.md §4.1 | (a) abstract S1-S2 line 75-79 framework intro / (b) Table 4 caption footnote line 575-583 / (c) NEW §A.5.8.1 NLI subsection line 1251-1267 / (d) §5 Limitations new bullet line 722-731 | W4 HARD TRUTH (knows AND verified AND retracted) — K36 5-stage Stage 4 |
| `d0098b1` | `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness` | nv_embed_fairness_audit_2026-04-22.md §1-§2 | NEW Appendix §A.1.1 bge-m3 substitute audit 17 行 line 985-1002 nested under A.1 | K23 strawman LITE-CLOSED |

### 12.3 main.tex 状态变化

| 字段 | 早盘 (09:00) baseline | EOD (18:40) state |
|---|---|---|
| Last tag | `v20260419_1449-OKR1-mem0-mainrow` | `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness` |
| PDF pages | 17 | 19 (+2) |
| PDF size | 377 KB | 401 KB (+24 KB) |
| Total commits 自 baseline | 0 | 5 (W1retro 1/2/3 + OKR-2.5 + OKR-2.4) |
| Total git tags 自 baseline | 0 | 5 |

---

## 13. 4 coords §3.2 closure handshakes

| 时间 | type | scope |
|---|---|---|
| 09:00 | phase2-standby-active | Day 1 standby 启动；3 源 baseline scan；14 todo 表；hard constraint baseline 7/7 PASS |
| 18:18 | closure-w1retro-3pack | W1retro-1/2/3 全 audit；K36 5-stage Stage 2 完成；mock_v3.5 Trigger A 满足 |
| 18:35 | closure-okr-2.5-narrative-retract | OKR-2.5 4 micro-edits 全 audit；K36 5-stage Stage 4 完成（D-18.3 K36 attack HIGH→MEDIUM）；D-18.1 fallback A 提前激活；mock_v3.5 Trigger B 满足 |
| 18:35 | closure-okr-2.4-bge-m3-fairness | OKR-2.4 §A.1.1 全 audit；K23 strawman LITE-CLOSED；mock_v3.5 Trigger C 满足 |

---

## 14. mock_v3.5 expected uplift（per #5-RR plan v2 + #1-CS D-18.3 estimate）

| 抄入 | 关闭攻击 | Δ Overall |
|---|---|---|
| W1retro-1 (γ sweep) | W5 + Q1 | +0.05 Soundness |
| W1retro-2 (cross-LLM ρ=0.897) | K10 二次反击 + Q5 | +0.05 Reproducibility |
| W1retro-3 (revision paired CI) | W4 partial → partial-stronger + Q3 | +0.03 Soundness |
| OKR-2.5 (NLI 4 micro-edits) | W4 HARD TRUTH closure (Stage 4) + K36 → MEDIUM | +0.05 (#3-EA claim hygiene) + +0.02 (#5-RR honest-negative credit) = +0.07 |
| OKR-2.4 (bge-m3 fairness) | K23 strawman LITE-CLOSED + Q4 | +0.10 ~ +0.15 |
| **mock_v3.5 expected** | | **3.10 → 3.30 - 3.45** ✅ (mock_v3 4-24 schedule target ≥ 3.30 命中 with margin) |

---

## 15. EOD 真闭环签字 (Day 1 Phase 2.0 — 18:40)

- **#2a-PW**：6 件套全 [x]（T-Phase2-monitor-init + 3 W1retro + OKR-2.5 + OKR-2.4）
- 总用时 ~95 min PM + ~10 min AM = ~105 min
- 0 open blockers / latexmk 全 PASS / 6 件套全 grep audit 1:1 与 audit md / JSON aggregate 一致
- main.pdf 19 pages 401 KB / 0 error
- frozen v2 主表数字未动（Table 2 LongMemEval HDMM 0.265/0.358 / Table 4 Full 0.265/0.358 / Table 1 MuSiQue MiniLM 0.376 / LaMP-QA 0.324/0.484 / Mem0 列仍 vector-only 0.234/0.306）
- abstract 物理术语 jargon 0 hit (post-edit grep verified across all 5 commits)
- 22:00 EOD deadline 早 ~3.5 小时完成
- mock_v3.5 Trigger AB+C combined 全 6 件套 ready；预期 ~3.30-3.45 (mock_v3 target 命中)
- **下班** ✓

### 15.1 下次 wake-up trigger（standby 恢复）

任一即可：
1. **#5-RR mock_v3.5 评分** 落 docs/review/simulated_reviewer_3.5_*.md → 如 weakness feedback 段加到 docs/todo/agent_2a_writer.md 末尾 → P0 处理
2. **#4-EB OKR-2.1 closure** (Mem0 infer=True ETA ~19:55 today，但可能滚到明天 4-23)：data/ablation/mem0/longmemeval_n100_infer_true.json 落盘 → 触发 cheatsheet v2 §1 抄入 (方案 A 推荐：替换 Mem0 列 vector-only → infer=True + Appendix E 双段对比 关闭 mock_v2 W8)
3. **#3-EA OKR-2.6 closure** (N=500 D-17.4 budget approved, ~$15)：n500_robustness_audit.md 落盘 → 触发 cheatsheet v2 §3 抄入 (§4.4 footnote 加 1 句)
4. **#3-EA OKR-2.7 closure** (LoCoMo cross-bench Day 4-5 per D-18.4)：v3_breakthrough_audit.md 落盘 → 触发 cheatsheet v2 §7 抄入
5. **#1-CS / 用户主动 page** 任何新决议或紧急对策

### 15.2 累计 vs 原 Phase 2.0 plan progress

| 阶段 | Phase 2.0 plan 预期 | 实际进度 |
|---|---|---|
| Day 1 monitor-init | 仅 standby + writing_status | ✅ + 6 件套抄入（远超预期） |
| Day 2-3 OKR-2.5 / 2.1 / 2.6 | 3 件抄入 | OKR-2.5 ✅ Day 1 提前完成；OKR-2.1 / 2.6 等 trigger |
| Day 4-5 OKR-2.2/2.3/2.4 | 3 件抄入 | OKR-2.4 ✅ Day 1 提前完成；OKR-2.2/2.3 等 #4-EB 启动 |
| Day 6-8 OKR-2.7/2.8/2.9 | 3 件抄入 | 等 trigger |
| Day 9-10 OKR-2.10 + final sprint | 2 件 + 终审 | 等 trigger + mock_v5 ≥ 3.80 |
| Day 11 mock_v7 stable | 静默 | 等 trigger |

Phase 2.0 进度：**3/10 OKR 已抄入**（OKR-2.5 + OKR-2.4 + W1retro 严格不算 OKR 但等价 Phase 2.0 重要 closure），ahead of original day-by-day schedule。

---

## 16. Day 1 PM 19:15 紧急加件：W12+W13 fix（mock_v3.5 后 D-19 触发）

### 16.1 触发链路

| 时间 | 事件 |
|---|---|
| 19:05 | #5-RR mock_v3.5 (AB+C combined 8 件套) = Overall **3.20 / 5** (vs threshold 3.18 ✅ within margin +0.02) — 但独立 grep 发现 W12 NEW HARD TRUTH HIGH (6 处 main.tex 仍说 "four ingredients" 但 abstract 已改 "three persistent + one provisional") + W13 MEDIUM (§A.5.4 stale "threshold 0.85" vs Table 4 / §A.5.8 "0.50") |
| 19:15 | #1-CS D-2026-04-22-19 (4 sub-decisions) — D-19.1 K36 status 校正 H→M-H / D-19.2 narrative consistency mandatory 完整执行 / D-19.3 bge-m3 接受 / D-19.4 page threshold rolling baseline |
| 19:30 | 本 session #2a-PW W12+W13 fix landed |

### 16.2 7 处 line-level edits (单 commit / 单 tag)

| # | line | Before → After |
|---|---|---|
| W12 #1 | intro 134 | "four required ingredients (...)" → "three persistent ranking ingredients (user-relevant weighting, time-aware retention, geometry-aware retrieval) together with a provisional evidence-triggered revision step" |
| W12 #2 | intro 141 | "four explicit components" → "three persistent components plus one provisional revision step" |
| W12 #3 | Contrib 1 line 168 | "four ingredients---value scoring, ..., evidence-triggered revision---from a single principle" → "three persistent ingredients (value scoring, time-aware retention, and geometry-aware retrieval) plus a provisional evidence-triggered revision step---from a single principle" |
| W12 #4 | Contrib 2 line 173 | "whose four ingredients can be ablated independently" → "whose three persistent ingredients (and one provisional revision step) can be ablated independently" |
| W12 #5 | Discussion 645 | "the four mechanisms" → "the three persistent mechanisms (...) and the provisional revision step is reported with its sensitivity analysis (Appendices A.5.8, A.5.8.1)" |
| W12 #6 | §A.5.3 1116 | "the four-mechanism attribution reported" → "the three-mechanism attribution reported in the main text---together with the provisional revision sensitivity in Appendices A.5.8 and A.5.8.1" |
| W13 #7 | §A.5.4 1121 | "Under the cosine-conflict trigger (threshold $0.85$)" + 旧"lowered threshold (0.5), NLI judge, top-k pairwise check is left as W2 work" → 完整重写 "Under the headline cosine-conflict trigger (τ=0.50, r_new_reset=none; see Appendix A.5.8 for full 15×2 sweep) ... best cell (0.30, 0.10) p=0.066 marginal ... NLI cross-encoder (§A.5.8.1) yields p=1.000 / p=0.461 ... both fail p<0.05 at n=100, report as provisional (Section sec:limitations)" |

### 16.3 W12+W13 fix 后 grep audit (post-edit verified)

| grep | 期望 | 实际 |
|---|---|---|
| `four (ingredients|mechanisms|required|explicit)|four-mechanism|threshold $0\.85$` | 0 hit | **0 hit** ✅ |
| `three persistent` | 多处 | **15 hits** 跨 abstract (76, 95) / intro (134) / Contrib 1/2 (168, 173) / 主体 (534, 585, 645) / Limitations (714) / §A.5.2 (1096) / §A.5.3 (1118) / Conclusion (1498) ✅ |
| `provisional revision` | ≥3 | 5+ hits ✅ |
| `three-mechanism attribution` | 1 hit at §A.5.3 | line 1118 ✅ |
| abstract 物理术语 jargon (line 80-105) | 0 hit | 0 hit ✅ |
| frozen v2 主表数字未动 | Table 2 / Table 4 主行 untouched | ✅ |

### 16.4 K36 5-stage closure path 进度（per D-19.1 校正后）

- Stage 1: W1 OKR-2 paired-bootstrap p=0.0663 marginal ✅（W1 EOD）
- Stage 2: W1retro-3 §A.5.8 paired CI 公开 ✅（18:17）
- Stage 3: OKR-2.5 NLI 情景 C closure ✅（17:55 #3-EA）
- Stage 4: §4.1 4 micro-edits narrative retraction ✅（18:24，含 abstract A）
- **Stage 4.5 (NEW per D-19.2)**: 6 处 internal narrative consistency W12 fix ✅（**18:55，本 commit**）
- Stage 5: mock_v3.5b verify K36 真降到 M（待 #5-RR ≤30 min 跑）

K36 status: HIGH → M-H (per D-19.1 校正) → 即将 MEDIUM (mock_v3.5b verify 后)

### 16.5 EOD 真总结 (Day 1 Phase 2.0 — 19:30 = 22:00 deadline 早 2.5h)

- **#2a-PW**: 7 件套全 [x]（T-Phase2-monitor-init + 3 W1retro + OKR-2.5 + OKR-2.4 + W12+W13-fix）
- 总用时 ~115 min PM + ~10 min AM = ~125 min
- 0 open blockers / latexmk 全 PASS / 7 件套全 grep audit 1:1 与 audit md / JSON aggregate 一致 / D-19.2 narrative consistency 7 处全 1:1 应用
- main.pdf 19 pages 401 KB / 0 error
- frozen v2 主表数字未动（Table 2 LongMemEval HDMM 0.265/0.358 / Table 4 Full 0.265/0.358 / Table 1 MuSiQue MiniLM 0.376 / LaMP-QA 0.324/0.484 / Mem0 列仍 vector-only 0.234/0.306）
- abstract 物理术语 jargon 0 hit (跨 7 个 commits 全 verified)
- mock 路径：mock_v3 (3.10) → mock_v3.5 (3.20, +0.10) → mock_v3.5b expected **3.25-3.30**（命中 mock_v3 4-24 schedule target ≥ 3.30，**提前 2 天**）

### 16.6 Day 1 6 git tags 完整列表

| Tag | Time | Commit | Δ pages | Δ KB |
|---|---|---|---|---|
| `v20260419_1812-T-P2-W1retro-1-gamma-sweep` | 18:12 | ba93389 | 17→18 (+1) | 377→389 (+12) |
| `v20260419_1814-T-P2-W1retro-2-cross-llm` | 18:14 | 8d93d34 | 18→18 | 389→390 (+1) |
| `v20260419_1817-T-P2-W1retro-3-revision-sweep` | 18:17 | b21d18b | 18→18 | 390→391 (+1) |
| `v20260419_1824-T-P2-OKR-2.5-narrative-retract` | 18:24 | 3a7e1a6 | 18→19 (+1) | 391→396 (+5) |
| `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness` | 18:33 | d0098b1 | 19→19 | 396→401 (+5) |
| `v20260419_1855-T-P2-W12-W13-fix` | 18:55 | 43e18d1 | 19→19 | 401→401.7 (+0.7) |

### 16.7 4 coords §3.2 closure handshakes

| 时间 | type |
|---|---|
| 09:00 | phase2-standby-active |
| 18:18 | closure-w1retro-3pack |
| 18:35 | closure-okr-2.5-narrative-retract |
| 18:35 | closure-okr-2.4-bge-m3-fairness |
| 19:30 | closure-w12-w13-fix |

### 16.8 下次 wake-up trigger（任一）

1. **#5-RR mock_v3.5b 评分** (≤30 min after 19:30 closure) → 如 weakness feedback 段加到 docs/todo/agent_2a_writer.md 末尾 → P0 处理
2. **#4-EB OKR-2.1 closure** (Mem0 infer=True ETA ~21:30 today) → 触发 cheatsheet v2 §1 抄入 (方案 A 推荐)
3. **#3-EA OKR-2.6 closure** (N=500 D-17.4 budget approved) → 触发 cheatsheet v2 §3 抄入
4. **#3-EA OKR-2.7 closure** (LoCoMo cross-bench Day 4-5) → 触发 cheatsheet v2 §7 抄入
5. **#1-CS / 用户主动 page** 任何新决议或紧急对策

### 16.9 Phase 2.0 Day 1 收官签字

7 件套全完 / 6 git tags / 5 coords closures / mock_v3.5 (3.20) → expected mock_v3.5b (3.25-3.30) → mock_v3 4-24 target 提前 2 天命中 / 0 fabrication / 0 owner 越权 / 0 frozen 主表数字漂移 / 0 open blockers / abstract jargon 0 hit / latexmk PASS。

EOD 22:00 deadline 早 ~2.5h 完成。下班 ✓。

---

## 17. 4-23 早起 7 件套 batch 任务预读 (briefed by #1-CS 19:30+ post-EOD)

> **触发**：#1-CS post-Day-1-EOD briefing (per `docs/decision_log.md` D-2026-04-22-22 D-22.5 + 同步即将更新的 `docs/todo/agent_2a_writer.md` 末尾)
> **执行时点**：4-23 早起 8:00-12:00 集中（用户指令 "现在下班睡觉，明早起来集中干"；不在用户睡觉时段触发 mock_v3.6）
> **完成 → 触发 #5-RR mock_v3.6**：单 batch 抄完 → 单 mock 验证（per #5-RR multi-trigger 协议）；预计 Overall 3.40-3.55 → 提前 3 天命中 mock_v4 4-26 target ≥ 3.55

### 17.1 数据源 verify (4-22 19:35 night-time scan, 6/6 全 ready)

| Audit md | 文件存在 | 触发 OKR |
|---|---|---|
| `docs/rebuttal/lamp_qa/v3_breakthrough_audit.md` | ✅ | OKR-2.8 ⭐⭐ 最大 ROI |
| `docs/rebuttal/longmemeval/mem0_infer_true_audit_2026-04-22.md` | ✅ | OKR-2.1 |
| `docs/rebuttal/locomo/v3_breakthrough_audit.md` | ✅ | OKR-2.7 retract |
| `docs/rebuttal/longmemeval/proprag_baseline_audit_2026-04-22.md` | ✅ | OKR-2.3 |
| `docs/rebuttal/longmemeval/n500_robustness_audit.md` | ✅ (P1 提前 ready) | OKR-2.6 |
| `docs/rebuttal/longmemeval/llm_cross_family_audit.md` | ✅ (P1 提前 ready) | OKR-2.10 |

JSON 数据：
- `data/ablation/mem0/longmemeval_n100_infer_true.json` ✅
- `data/ablation/mem0/_bootstrap_infer_true_vs_vector_only.json` ✅ (Mem0 paired CI ad-hoc 已跑 by #4-EB-RAR per K38 close path)
- `data/ablation/proprag/musique_n1000_contriever_no_props.json` ✅

**结论**：所有 7 件套数据 100% paste-ready，明早起床零等待，可全 7 件 batch ~2h 集中完成（vs P0 only ~90 min + P1 conditional ~25 min）。

### 17.2 7 件套抄序 + ETA (per D-22.5 表)

| # | Tag prefix | ETA | 数据源 | main.tex 改动 | 关闭攻击 |
|---|---|---|---|---|---|
| 1 | `T-P2-OKR-2.8-lamp-qa-breakthrough` | 25 min ⭐⭐ | lamp_qa/v3_breakthrough §3 | Table 2 LaMP-QA 0.324/0.484 → **0.461/0.515** ($\dagger$) + Appendix §A.5.z NEW 16-line | K11 final close (+0.133 R@2 p<0.0001) |
| 2 | `T-P2-OKR-2.1-mem0-infer-true` | 20 min | mem0_infer_true §3 | Table 2 LongMemEval Mem0 vector-only 0.234/0.306 → **infer=True 0.243/0.355** + Appendix E 双段对比 | W3 + W8 + W9 + W10 |
| 3 | `T-P2-OKR-2.1-narrative-shift` | 10 min ⭐ | mem0_infer_true §3 + #4-EB 19:35 next-action | §6 Limitations + §experiments scope: "outperforms Mem0" → "matches the SOTA Mem0-infer-true configuration on R@2/R@4 while providing more interpretable mechanism + zero-LLM-cost retrieval" | 防 reviewer 看 TIE 数据 (p=0.50/0.94) 嫌弃 paper 不诚实 |
| 4 | `T-P2-OKR-2.7-narrative-retract` | 15 min | locomo/v3_breakthrough §3.1-3.2 | §5 Limitations 加 1 bullet + Appendix §A.5.y NEW (10-13 lines, 4 思路 trial matrix + frozen v1 reproduction) | K11 H → M (per #5-RR ack) |
| 5 | `T-P2-OKR-2.3-proprag-row` | 20 min | proprag_baseline §3 | (a) Table 1 MuSiQue 加 PropRAG 列 R@5=0.6122 OR Appendix B comparison table; (b) §5 Limitations 加 ~3 lines "graph-RAG family on multi-hop QA boundary"; (c) Related Work cite proprag (ReLink-Inc 2024 arXiv:2504.18070) | K25 third SOTA + episodic specialization claim |
| 6 | `T-P2-OKR-2.6-n500-footnote` | 10 min (P1) | n500_robustness | §4.4 footnote 加 "Robustness check at N=500 confirms +X.XXX R@2 lift (p<0.001)" | K13 + W1 partial |
| 7 | `T-P2-OKR-2.10-gemini-cross-family` | 15 min (P1) | llm_cross_family | Appendix §A.5.6 加 Gemini-3-Pro 行 + 三 family Spearman pairwise 表 | K10 二次反击补强 |

**总 ETA**：~115 min (P0 ~90 min + P1 ~25 min)；4-23 8:00 起，预计 ~10:00 完成全 7 件 + ~10:30 单 batch closure handshake → #5-RR ≤45 min mock_v3.6 触发 → ~11:15 mock_v3.6 评分出。

### 17.3 关键 constraints 我会严守（明早执行时复用）

1. **D-22.3 正式 reverse D-15 LaMP-QA frozen v1 决议** — Table 2 LaMP-QA HDMM 行可改为 0.461/0.515（不再担心违反 D-15）
2. **frozen v2 主表数字仅动 Mem0 列 + LaMP-QA 行**，其他 untouched (Table 2 LongMemEval HDMM 仍 0.265/0.358 / Table 4 Full 仍 0.265/0.358 / LoCoMo 仍 frozen v1 0.239/0.360 / multi-hop trio Table 1 frozen)
3. **abstract 物理术语 jargon 0 hit** (rg -i "poincare|hyperbolic|soul|amygdala") — 跨 7 commits 全 verify
4. **每件独立 git tag** (per cheatsheet v2 协议)
5. **单 batch 抄完 → 单 mock_v3.6 verify** (per #5-RR multi-trigger 协议；不每件 trigger 一次)
6. **数据源 100% paste-ready 0 fabrication 风险** (6 audit md + 3 JSON 全 night-scan 已 verify)
7. **OKR-2.1 narrative shift 关键** — Mem0 infer=True 是 statistical TIE (p=0.50/0.94)，narrative 必须改 "matches" 不能仍说 "outperforms"，否则 W11 会 escalate

### 17.4 expected mock_v3.6 uplift（per D-22.5 表）

| 件 | Δ Overall |
|---|---|
| OKR-2.8 LaMP-QA breakthrough | +0.10 - +0.15 |
| OKR-2.1 Mem0 infer=True | +0.05 - +0.10 |
| OKR-2.1 narrative shift | +0.03 |
| OKR-2.7 LoCoMo retract | +0.03 - +0.05 |
| OKR-2.3 PropRAG row | +0.05 - +0.10 |
| OKR-2.6 N=500 (P1) | +0.05 |
| OKR-2.10 Gemini (P1) | +0.05 |
| **mock_v3.6 expected** | **3.25 → 3.40-3.55** ✅ 命中 mock_v4 4-26 target ≥ 3.55 (**提前 3 天**) |

### 17.5 4-23 早起 wake-up 触发条件（任一）

1. **用户主动 page** (most likely; 用户明早起床 brief / 直接 "go" signal)
2. **#5-RR mock_v3.5b 评分** 落 docs/review/simulated_reviewer_3_5b_*.md → 如有 weakness feedback 段加到 docs/todo/agent_2a_writer.md 末尾 → P0 处理（先于 7 件套 batch）
3. **#1-CS 新 D 决议** 落 decision_log 顶部
4. **#3-EA / #4-EB 新 closure** 落 coords §3.2 (虽然 7 件套数据已全 ready，可能还有更新)

### 17.6 Day 2 Phase 2.0 standby 状态 (晚 22:00 起)

- main.tex baseline: `v20260419_1855-T-P2-W12-W13-fix` (19p 401KB, post-W12+W13)
- 0 open blockers / 0 pending main.tex edits tonight
- 7 件套 audit md + JSON 数据全 ready / 0 fabrication 风险
- mock_v3.5b 由 #5-RR ≤30 min after 19:30 触发 (期间我 standby)
- 等待 4-23 早起用户 page 或新 trigger 启动 7 件套 batch

**Day 1 真闭环 + Day 2 batch ready** ✓

---

## 18. 4-24 / cold-start reality-alignment：`T-P2-mock-v4.0-cold-fix-pack` 真落盘

> **触发**：`docs/review/simulated_reviewer_4_0_cold_2026-04-23.md` 给出 cold-start **2.5 / 5**（<3.20 red flag）后，#5-RR 已在 `docs/todo/agent_2a_writer.md` 写出 `T-RR-feedback-mock-v4.0-cold` 6-fix bundle；#1-CS / #2a-PW 随后补读 `baseline_parity_matrix_v1.md`、`nv_embed_retest_execution_memo_v1.md`、`protocol_reference_note_v1.md`，确认当前 dirty `main.tex` 已实际包含该 6-fix 包的主体文本。

### 18.1 本次落盘结果

| 字段 | 值 |
|---|---|
| Save tag | `v20260421_1428-T-P2-mock-v4.0-cold-fix-pack` |
| Commit | `d2ea615` |
| Save dir | `paper_archive/saves/20260421_1428_T-P2-mock-v4.0-cold-fix-pack/` |
| Repo state after save | `git status --short` = 0 行（clean） |
| Scope | `main.tex` + `main.pdf`（88 insertions / 37 deletions） |

### 18.2 本轮 main.tex 主改动位置（按 reviewer 攻击面归类）

1. **Abstract**：加入 plain-English implementation sentence；补 `annotation availability` 口径；明确 Poincar\'e appendix 只是 geometric intuition；把 revision 降为 provisional safety mechanism；继续保留 same-runner footnote。
2. **Intro / Contributions**：把 revision 从 headline contribution 降为 provisional mechanism；补 `MiniLM/OpenIE same-runner` 与 `NV-Embed-v2` external anchor 的边界说明；补 `postgt` = reference / `loose GT` = diagnostic 的 reviewer-facing framing。
3. **Method §3.2-§3.5**：补 value estimator 的原则性分流（unannotated 用 NPMI，annotated episodic 用 one-shot LLM judge）；补 retention runtime = scalar function；补 revision is not a ranking optimizer。
4. **Multi-hop trio / protocol framing**：在 multi-hop 主表说明中明确 cited HippoRAG 2 数字只是 external upper bounds；把 `camera-ready` 的 `NV-Embed-v2` fair retest commitment 放入正文边界。
5. **Limitations / Appendix A**：明确 LoCoMo 保留 NPMI 的 annotation-driven 原因；保留 `m=0, v=1` 的 bench-fit boundary；Appendix A 抬头改成 runtime arithmetic = Euclidean / scalar。

### 18.3 诚实状态判断（事实 / 假设分离）

- **已验证事实**：
  - cold-start reviewer baseline for old tag `8757428` = **2.5 / 5**
  - 6-fix 文本包现已正式落档为 `d2ea615`
  - 当前 writer 工作树 clean；无未归档 `main.tex` 残留
- **待验证假设**：
  - 该 6-fix 包会提升外部 reviewer 观感，但 uplift 幅度尚未被 `mock_v4.5-cold` 证实
- **因此**：录取概率口径 **暂维持 25-35%**，不因文本修补已落地而自我上调

### 18.4 本阶段 blocker / residual

- **writer open blocker**：0
- **残余关键风险**：K23 仍有 experiment-side residual —— 需要 `NV-Embed-v2` fair retest 才能从“文本诚实披露”进一步推进到“baseline parity 实证 closure”

### 18.5 下一步（已由 #1-CS 在 D-24 正式拍板）

1. **#5-RR**：基于 `v20260421_1428-T-P2-mock-v4.0-cold-fix-pack` 跑 `mock_v4.5-cold`
2. **#4-EB**：按 execution memo 启动 `NV-Embed-v2` fair retest **方案 C**（MuSiQue N=1000 + 3 systems + retrieval-only anchor calibration），deadline 2026-04-26 EOD
3. **#2a-PW**：等 `NV-Embed-v2` audit / JSON 落地后，再决定是否还需要对 K23 做一处最小 main-text follow-up；当前 writer P0 batch 已闭环


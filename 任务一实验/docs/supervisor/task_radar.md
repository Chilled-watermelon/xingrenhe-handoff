# HDMM 实时任务雷达（Task Radar）

> 维护人：监工（Supervisor）+ 各角色**自我登记**
> 用途：实时显示"当前 W 周内谁在动哪个文件 / 数据集 / GPU"，防止两人同时改同一文件。
> 工作方式：
>   - 任何角色启动一项**会写文件 / 占用 GPU > 30 min / 占用 API > 10k 请求**的任务前，**自我**追加一条到 §1。
>   - 完成或终止时**自我**把状态改为 `done` / `aborted` 并填 finished_at。
>   - 监工每次巡检读 §1 + 实际文件 mtime，发现"某文件正被 in-progress 锁住但同时另一人 mtime 更新"立即写 `worklog.md` 一条 conflict event。

---

## 0. 字段定义

| 字段 | 含义 |
|---|---|
| `task_id` | 形如 `T-YYYYMMDD-HHMM-#N`（开始时间 + 角色编号） |
| `who` | #1 / #2 / #3 / #4 / #5 |
| `intent` | 一句话描述：要写哪个文件 / 跑哪个 bench |
| `targets` | 涉及的文件 / 数据集 / GPU / API（绝对路径或资源名） |
| `started_at` | ISO 8601 |
| `eta` | 预计耗时 |
| `status` | `in-progress` / `done` / `aborted` / `blocked` |
| `finished_at` | 完成 / 中止时间 |
| `notes` | 备注（postmortem 链接、阻塞原因） |

---

## 1. 当前周（W1：2026-04-18 → 2026-04-25）任务雷达

> **格式**：每条任务一段表格 + 状态行；新任务追加在最上面。

---

### T-2026-04-19-#3-EA ｜ Path 3a candidate A 突破 audit-ready：bootstrap CI + per-question 分桶 + 跨 baseline 一致性 + LoCoMo / LaMP-QA 诚实 negative result

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-19-#3-EA` |
| `who` | #3-EA（持续 #3-EA owner，承接 #1-CS 2026-04-19 06:30 D-2026-04-19-14 + risk-register-v2 R8 / R9） |
| `intent` | 把 candidate A (LongMemEval v1+LLM-m+γ=8 → R@2=0.265 / R@4=0.358) 升级为 audit-ready：T3.1 cross-baseline 一致性 (PPR + H2-proxy 同 HDMM 数字)；T3.2 per-question 分桶 (Tables A/B/C/D)；T3.3 evidence.md v2 段；T3.4 v2 upgrade audit (5 节：bootstrap CI + leakage audit + cost/wall-clock + per-Q diff + SOP 6 铁律)；T3.5 LoCoMo / LaMP-QA 诚实 negative result；T3.6 task_radar + closure handshake。直接反击 R8 (LLM judge leakage) + R9 (跨 bench 不一致) + 严格审稿人 10 条攻击。 |
| `targets` | (write 新增) `data/ablation/v1_llm_proxy/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`；`docs/rebuttal/longmemeval/baseline_independence_audit_v2.md`；`experiments/audit/per_question_diagnostics_longmemeval_v2.py`；`data/ablation/longmemeval_per_question_diagnostics_v2.md`；`docs/rebuttal/longmemeval/v2_upgrade_audit.md`；`docs/rebuttal/locomo/v2_negative_result.md`；`docs/rebuttal/lamp_qa/v2_negative_result.md`。(write 修改) `docs/rebuttal/longmemeval/evidence.md` (加 v2 win/tie/loss 段 + Tables C/D 抄入)；`docs/todo/agent_3_experiment.md` (6 项 [x])。**不动**：`main.tex` / `verify_musique_sandbox.py` / `data/official_bench/**` / frozen freeze 文档 / 多 hop trio frozen Table 1。 |
| `started_at` | 2026-04-19 ~12:00 |
| `eta` | T3.1 (10 min) + T3.2 (45 min) + T3.3 (15 min) + T3.4 (30 min) + T3.5 (30 min) + T3.6 (10 min) ≈ **2.5h**（早期 T3.1-T3.3 已落，本会话主要补 T3.4 / T3.5 / T3.6） |
| `status` | **done + OKR-batch closed (2026-04-19 ~15:30)** |
| `outcome` | ✅ 6 项全部 [x] + 后续 5 项 OKR (T3.7 / T3.8 / T3.9 / OKR-2 / OKR-3)：**T3.1-T3.6 audit-ready 8 件套** (前一会话已写入)；**T3.7 K10 NPMI counter** (`data/ablation/v1_npmi_counter_k10/...full_n100.json` + `docs/rebuttal/longmemeval/k10_counter_experiment_npmi.md` 15 行；NPMI+γ=8 collapse to R@2=0.148, candidate A vs T3.7 paired bootstrap **Δ R@2=+0.117 [+0.079, +0.157] p<0.0001**)；**T3.8 / OKR-2 K12 revision sweep** (15 cells × 2 variants = `data/ablation/v1_llm_revision_sweep/` 30 JSON + `_sweep_summary.tsv` + `docs/rebuttal/longmemeval/k12_revision_sweep_findings.md` 40 行；CLI `--revision-tau-conflict` 加 plumbing；情景 C TRIGGERED — best cell tau=0.30 r=0.10 wo_rev Δ R@4=−0.0121 p=0.0663 marginal not <0.05；推荐 #2a-PW 走 §4.4 footnote + Appendix §A.5.7 路径；W2 P0-A NLI replacement 是真正 closure)；**T3.9 / OKR-5 LLM robustness** (`data/longmemeval_s_100k_snapshot_v3_llm_judged_gpt54med.json` 1228 KB 1477 ok + `v2_upgrade_audit.md` §6；GPT-5.4 m std=0.3218 vs Sonnet 0.3284 Δ=−2.0%；Spearman ρ=0.8969 ≫ 0.85 threshold；K10 二次 falsified)；**OKR-3 γ sensitivity** (`data/ablation/gamma_sweep_okr3/g{1,2,4,8,16}/...{full,wo_value}_n100.json` 10 JSON + `docs/rebuttal/longmemeval/gamma_sweep_audit.md` 24 行；γ ∈ {2,4,8,16} 统计 plateau, p≥0.40, CI 跨 0；γ=8 是 paper default 而非 cherry-picked optimum)；**OKR-4 deferred** (LongMemEval s_100k corpus 仅 100q / snapshot 1477 particles 与 oracle 500 不对齐；defer to W2 P0-X 待 #1-CS budget 决议 ~1h + ~$15)。 |
| `notes` | **K10 三重反击 enforce**：(a) T3.4 §2 grep 0 specific entity / 0 numeric / 4 task-shape bigram from prompt own examples; (b) T3.7 NPMI counter +0.117 R@2 p<0.0001 (NPMI+γ=8 collapse); (c) T3.9 cross-LLM Spearman 0.897 std Δ −2.0% (跨 family 一致). **K12 closure path**：sweep 提供方向证据 prior (best cell 是 frozen 9.3× effect size 但 N=100 power 不足跨 sig)；W2 P0-A NLI replacement 预期 trigger rate 0%→30% 自然破 sig. **γ cherry-pick 反击**：γ ∈ {2,4,8,16} statistical plateau. **下一棒**：#5-RR mock v2 reviewer + #2a-PW 周一开盘 5 min 决策 (k12 §3 三情景 + §A.5.2 5-row table 替换). |

---

### T-2026-04-18-2010-#3-EA ｜ Path 3 执行：HDMM scoring v3 method 重设计（用户拍板，承接 Option A）

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-2010-#3-EA` |
| `who` | #3-EA（同上） |
| `intent` | 用户在 Option A 三档建议中选 Path 3：method 重设计。新设计：(a) r 解耦于 m（r=sqrt(v·τ/(v·τ+2))，无 γ·m 项）；(b) value m 改为 PPR 边权乘性增强：`w'_ij = w_ij · (1−r_i) · (1+λ·m_i)`；(c) 5 ablation 复跑（含 LoCoMo / LaMP-QA 验证泛化）。**多 hop trio frozen 数字不动**（multi-hop 在 m=0 v=1 静态语料下与新设计等价）。 |
| `targets` | (write 新增) `experiments/hdmm_score_v3.py`；`experiments/run_hdmm_ablation_longmemeval.py` 加 `--score-version v3` 开关；`data/ablation/v3/` 子目录全部新文件；`data/ablation/PATH_3_OUTCOME.md`。**不动**：`verify_musique_sandbox.py`、`run_hdmm_on_hipporag2_bench.py`、`main.tex`、`data/official_bench/**`、frozen `*_postgt.json` |
| `started_at` | 2026-04-18 20:10 |
| `eta` | 设计 + 实现 (~30 min) → sandbox (~15 min) → 全量 LongMemEval/LoCoMo/LaMP-QA (~90 min) → 报告 (~30 min) ≈ **2.5h** |
| `status` | **done-and-frozen-upgraded (2026-04-18 ~23:00)** |
| `outcome` | ✅ **Path 3a candidate A 已被用户拍板执行**：(a) `2026-04-16-main-text-tables-freeze.md` 升级到 v2，LongMemEval HDMM 行从 0.236/0.306 升到 **0.265/0.358** (+0.029 R@2, +0.052 R@4)，源于 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`；(b) §3.2 / §4.4 / Appendix C / Table 2 LongMemEval 行 / abstract 微调 全部 staging 完成于 `docs/writers/path_3a_handoff/`，5 个 .tex 段落待 #2a-PW / #2b-PW partial-merge；(c) `docs/rebuttal/longmemeval/evidence.md` 已升 v2，B.6 / B.7 protocol delta 入位；(d) LoCoMo / LaMP-QA / multi-hop trio frozen 数字 **未动**（不同评测口径，#3-EA W2 P1 单独评估）。 |
| `notes` | RAR 与 #3-EA 给 #1-CS 的两个候选 (v3 γ=1 / v1 γ=8)，用户选了 **v1 γ=8 candidate A**（机制贡献最干净 −0.029~−0.031 R@2 三机制全正向）。SOTA 约束：用户 "追求全面 SOTA"，但 LoCoMo 上 LLM-m 边际改进 (+0.003 R@2) 不足以 升 frozen，LaMP-QA 上 LLM-m 协议错配（doctrine/finance QA 不同于 episodic memory），两 bench 保 frozen 是 honest 路径。 |

---

### T-2026-04-18-1840-#3-EA ｜ Option A 执行：硬剥离 ablation + 公理重设计 + snapshot v2（响应 escalation_002）

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-1840-#3-EA` |
| `who` | #3-EA（即原 `agent3_fidelity_guard`，本会话延续） |
| `intent` | 执行用户拍板的 Option A：(a) 强化 4 机制隔离（per escalation_002 §6.A：retention 改为 r≡1，revision 阈值降到 0.5）；(b) 用 5 条 LongMemEval-task-aligned 公理 + 余弦 m 重算粒子物理量，落 snapshot v2；(c) 新 snapshot 上重跑 5 个 variant，输出第二组 ablation JSON；(d) 出 OPTION_A_OUTCOME.md 给 #1 / #5 决议 |
| `targets` | (write) `experiments/run_hdmm_ablation_longmemeval.py` (本人前手新建，自有写权)；`experiments/build_longmemeval_snapshot_v2.py`（新增）；`data/longmemeval_s_100k_axioms_v2.json`（新增）；`data/longmemeval_s_100k_snapshot_v2_axiom_aligned.json`（新增）；`data/ablation/longmemeval_s_100k_v2_*_hdmm_ablation_*_n100.json`（新增 10 文件）；`data/ablation/OPTION_A_OUTCOME.md`（新增）。**不动**：`data/longmemeval_s_100k_snapshot.json`（v1）/ frozen `*_postgt.json` / 任何 `data/official_bench/**` / `main.tex` |
| `started_at` | 2026-04-18 18:40 |
| `eta` | Prong 1（强化 ablation N=100 复跑）：30 min；Prong 2（snapshot v2 + 重跑）：60-90 min；总计 ~2h |
| `status` | **done (2026-04-18 ~20:00)** |
| `finished_at` | 2026-04-18 ~20:00 |
| `notes` | **完成产出**：(a) `experiments/build_longmemeval_snapshot_v2.py`；(b) `data/longmemeval_s_100k_axioms_v2.json`（5 条 L2/L3 公理，含 leakage_audit）；(c) snapshot v2 max + mean 两版；(d) v1_strong / v2_full / v2_mean / v2_sandbox 共 ~30 个 ablation JSON；(e) **`data/ablation/OPTION_A_OUTCOME.md`** — 含三档决议建议交 #1-CS。**核心数字**：v2_max @ γ=8 把 wo_value − full 差距从 +0.088 收缩到 +0.028；HDMM full @ γ=8 从 0.148 提升到 0.208。但 wo_value 仍 > full，说明问题是 method（value 与几何耦合反向）而非 data。**推荐 Path 1**：γ=1 留主表 + γ=8 进附录 + 正面 limitation。等 #1-CS 决议。 |

---

### T-2026-04-18-1730-SV-COORD ｜ 监工协调提醒（Agent 3 ↔ Agent 4-EB-RAR LongMemEval ablation 重叠）

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-1730-SV-COORD` |
| `who` | 监工（仅协调提醒，不抢任何 owner 路径） |
| `intent` | 提醒 #4-EB-RAR：Agent 3（`agent3_fidelity_guard`）已复活并且后台正在跑 PID 35717 N=100 LongMemEval ablation → T-2026-04-18-1745-#4-EB-RAR-cand 的 ablation 启动**已经发生重叠**，请勿擅自启动云端 ablation；改与 Agent 3 同步 |
| `targets` | 仅 `docs/supervisor/task_radar.md`（本条）+ `docs/supervisor/worklog.md`（L-..-23）+ `docs/supervisor/overlap_register.md`（O-15） |
| `started_at` | 2026-04-18 17:30（监工巡检时刻） |
| `eta` | 5 min |
| `status` | done（已写完本条 + 三处文档同步） |
| `notes` | **关键提醒给 #4-EB-RAR**：备注里"#3-EA 已阵亡监工接管"是 **stale 信息**；用户 15:15 给该信息，但 17:00 后 Agent 3 (`agent3_fidelity_guard`) 已经复活并自己跑 PID 35717 N=100 ablation。请 #4-EB-RAR 在 writers_handshake 或 coords/README 与 Agent 3 同步，避免双跑 LongMemEval ablation。监工**绝不替**两位拍板谁来跑；只是预警重叠 |

---

### T-2026-04-18-1730-#4-EB-RAR ｜ RAR 拓展 + O-2 mitigation 提案

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-1730-#4-EB-RAR` |
| `who` | #4-EB-RAR（4 号实验员 / RAR 级证据大管家分支） |
| `intent` | (a) 拓展 `experiments/audit/audit_table_consistency.py` 加 efficiency / ablation schema invariants；(b) 起草 O-2 mitigation 一页提案给 #1；(c) 写 `experiments/audit/postgt_consistency_verifier.py` 单脚本（消化 F-01） |
| `targets` | `experiments/audit/audit_table_consistency.py`、`experiments/audit/postgt_consistency_verifier.py`（新增）、`docs/coords/proposals/O-2_ablation_naming_mitigation.md`（新增） |
| `started_at` | 2026-04-18 17:30 |
| `eta` | 60 min（无 GPU） |
| `status` | in-progress |
| `notes` | 不动任何 owner 文件；只动自己的 audit/ 子目录与 docs/coords/proposals/ 子目录（新建） |

---

### T-2026-04-18-1745-#4-EB-RAR ｜ （候选 → **withdrawn**）LongMemEval 4 行 ablation 云端启动

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-1745-#4-EB-RAR-cand` |
| `who` | #4-EB-RAR |
| `intent` | ~~候选：云端跑 LongMemEval ablation 5 variants~~ → **withdrawn** |
| `started_at` | 未启动 |
| `status` | **withdrawn** (2026-04-18 18:15) |
| `withdrawal_reason` | 响应 supervisor L-..-23 的发现：Agent 3 PID 35717 已在 17:00 前后跑完 N=100 全套 5 variants；如果 RAR 也跑会造成 O-15 双跑 → 同意监工方案 A：撤候选，转去做 RAR 升级（已完成 6 份 evidence.md 升级 + 写 ablation_findings_2026-04-18.md 补强 Agent 3 escalation_002） |
| `notes` | 撤回不影响 W1 进度；RAR 已用空出来的时间产出：`postgt_consistency_verifier.py` (15/15 PASS) + `audit_ablation_naming.py` + `O-2_ablation_naming_mitigation.md` 提案 + `ablation_findings_2026-04-18.md` 补强报告 |

---

### T-2026-04-18-2200-#4-EB-RAR ｜ H-6 LoCoMo + LaMP-QA v3-LLM 拓展（启动）

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-2200-#4-EB-RAR` |
| `who` | #4-EB-RAR（RAR 接管 a3 后继续） |
| `intent` | 把 v3-LLM Path 3a 从 LongMemEval 拓展到 LoCoMo + LaMP-QA。完成后 K6 完全闭环（value mechanism 在 3 个 memory bench 都立）；中稿率 +0.2~0.3 Soundness。预计本会话内完成。 |
| `targets` | (write 新增) `experiments/build_locomo_snapshot_v3_llm_judged.py`、`experiments/build_lamp_qa_snapshot_v3_llm_judged.py`；`data/locomo_100k_snapshot_v3_llm_judged_*.json`、`data/lamp_qa_sc_100k_snapshot_v3_llm_judged_*.json`；`data/ablation/v3_llm_locomo/`、`data/ablation/v3_llm_lamp_qa/` 全部新文件；`data/ablation/PATH_3a_LoCoMo_LaMP_OUTCOME.md`；docs/rebuttal/ablation/evidence.md / RAR_HARDENING_REPORT §7 / worklog L-..-NN 同步 |
| `started_at` | 2026-04-18 22:00 |
| `eta` | LLM build (~12 min) + ablation 5×2 (~64 min) + audit + report ≈ **2h** |
| `status` | in-progress |
| `notes` | 用户在持久对话指令"自己计划下一步最有价值动作打造无可置疑证据链"。RAR 启动 H-6 因 a3 状态未知；如 a3 复活，立即让出 owner。LemonAPI key 通过 inline env (不写入任何文件)。预算：~3000 LLM calls × ~$0.001 ≈ $3-4。 |

---

### T-2026-04-18-1810-#4-EB-RAR ｜ Agent 3 escalation_002 RAR 补强（in-progress → done）

| 字段 | 值 |
| --- | --- |
| `task_id` | `T-2026-04-18-1810-#4-EB-RAR` |
| `who` | #4-EB-RAR |
| `intent` | 对 Agent 3 escalation_002（4-keyword ablation 区分度问题）做 N=100 全量数字补强 + γ=8.0 sensitivity 新发现 |
| `targets` | `docs/rebuttal/ablation_findings_2026-04-18.md`（新建）；只读 `data/ablation/*n100.json` 与 `data/ablation/sandbox/...n50.json` |
| `started_at` | 2026-04-18 18:00 |
| `eta` | 30 min（无 GPU、纯审计） |
| `status` | done (2026-04-18 18:18) |
| `notes` | 补强结论：(a) Agent 3 N=50 sandbox 结论在 N=100 全量上完全成立；(b) γ=8.0 sensitivity 新增 finding（full 比 ablation 还差 0.088）；(c) 立场与 Agent 3 方案 A 一致，追加附录承认 γ bench-specific |

---

## 2. 监工巡检快照（snapshot）

> 监工不替任何角色登记任务；但会在每次巡检时拍一张"实际文件最近 24h mtime"的快照贴这里，便于和 §1 登记对比。

### 快照 2026-04-18 14:55（W1 启动 + 监工首次进场）

| 类别 | 文件 / 资源 | mtime | 说明 |
|---|---|---|---|
| 团队规则 | `docs/team/role_prompts.md` | 2026-04-18 14:39 | #1 落地，已对外发布 |
| 协作 | `docs/conflict_prevention.md` | 2026-04-18 14:49 | #1 落地 |
| 协作 | `docs/coords/README.md` | 2026-04-18 14:50 | #4 起表（首条握手日志） |
| 索引 | `docs/MASTER_INDEX.md` | 2026-04-18 14:55 | #1 启动 |
| 决策 | `docs/decision_log.md` | 2026-04-18 14:55 | #1 已写 4 条 D-2026-04-18-* |
| 站会 | `docs/standup/standup_20260418.md` | 2026-04-18 14:48 | W1 启动版 |
| 评审 | `docs/review/review_v1.md` | (历史) | #5 已有 v1 草稿，需检查是否符合本周 W1-T7 要求 |
| 主文 | `HDMM_NeurIPS_2026/main.tex` | （未巡检具体 mtime） | 监工下一轮巡检补 |
| 数据 | `data/longmemeval_*_postgt.json` | （未巡检） | 等 W1-T3 复跑触发 |
| 数据 | `data/official_bench/efficiency_summary.json` | （尚不存在） | 等 W1-T6 #4 起表 |

### 快照备注

- W1 才启动半天，暂无任务执行；监工首次巡检主要确认**规则文档已就位**。
- 已发现 `docs/review/review_v1.md` 早于本周 W1-T7 deadline（4-23）就存在，需 #5 在新版本号说明：现在的 v1 是历史版还是 W1 任务版本。这件事会在下一轮巡检列入 worklog。

---

### 快照 2026-04-18 16:35（监工重入巡检 — W1 启动同日下午）

| 类别 | 文件 / 资源 | mtime | 说明 / 变化 |
|---|---|---|---|
| 团队规则 | `docs/team/role_prompts.md` | 2026-04-18 14:39 | 未变 |
| 协作 | `docs/conflict_prevention.md` | 2026-04-18 14:49 | 未变 |
| 协作 | `docs/coords/README.md` | 2026-04-18 14:49:54 | #3 #4 握手簿（已含 17 条） |
| **新协作** | `docs/coords/writers_coords.md` | 2026-04-18 落地 | **#2a #2b 双写作者协调合同 v0.1**（新文件） |
| **新协作** | `docs/coords/writers_handshake.jsonl` | 2026-04-18 落地 | **二写作者共享握手日志，已 17 条** |
| 索引 | `docs/MASTER_INDEX.md` | 2026-04-18 15:02:35 | **新加 7 条政策文档；缺 docs/coords/ + docs/supervisor/** |
| 决策 | `docs/decision_log.md` | 2026-04-18 15:02:25 | **共 8 条决议（D-01..D-08）；与 audit_findings A-1/A-2/A-3 未对齐** |
| 站会 | `docs/standup/standup_20260418.md` | 2026-04-18 14:48:44 | 未变 |
| 写作周报 | `docs/standup/writing_status_20260418.md` | 2026-04-18 15:07:25 | **#2a 周报**（已直接动 main.tex Table 2） |
| 写作周报 | `docs/standup/writing_status_20260418_w2b.md` | 2026-04-18 15:02:35 | **#2b 周报**（4 节 .tex 落 staging） |
| 评审 | `docs/review/review_v1.md` | 2026-04-18 14:52:51 | 仍是历史 v1；W1-T7 attack_list 尚未出现 |
| 主文 | `HDMM_NeurIPS_2026/main.tex` | 2026-04-18 **15:12:44** | **#2a 已抄 Table 2 数字，1:1 等于 frozen ✅** |
| 引用 | `HDMM_NeurIPS_2026/references.bib` | 2026-04-18 15:03:12 | 未巡检具体增量 |
| 数据 | `data/longmemeval_*_postgt.json` | 2026-04-14 ~ 4-14 | sanity diff = 0 ✅（无需重跑） |
| 数据 | `data/locomo_100k_report_*.json` | 2026-04-13 19:17 | frozen 一致 ✅ |
| 数据 | `data/lamp_qa_sc_100k_report_*.json` | 2026-04-13 15:04~06 | frozen 一致 ✅ |
| 数据 | `data/official_bench/efficiency_summary.json` | 2026-04-18 15:09:50 | **W1-T6 v0 已落（监工产出）** |
| 数据 | `data/longmemeval_*_hdmm_ablation_*.json` | （不存在） | **W1-T4 仍未启动** |
| 数据 | `data/postmortem_*.json` | （不存在） | 无 sanity 失败 ✅ |
| 监工自身 | `docs/supervisor/worklog.md` | 2026-04-18 16:35（本轮新增） | L-..-09 patrol 重入巡检 |
| 监工自身 | `docs/supervisor/overlap_register.md` | 2026-04-18 16:35（本轮新增） | 新立 O-13（双 #2 staging 合并） |
| 监工自身 | `docs/supervisor/audit_findings.md` | 2026-04-18 16:35（本轮新增） | 新增 A-11 / A-12 + A-10 状态更新 |

### 快照备注（重入巡检）

- **#2a 已直接 commit main.tex Table 2**（合规：main.tex owner = #2 单一）；与 frozen 1:1 对齐 → fidelity 通过；但 #2b 的 staging 4 节正排队等合并 → **新立 O-13** 已写入 overlap_register。
- **W1-T4（LongMemEval ablation 4 条）仍未启动**，runner `experiments/run_hdmm_ablation_longmemeval.py` 已确认存在（支持 4 旗 + full）→ 是 #2 写作 §4.4.1 的硬阻塞 + 监工接管 #3 的最大欠账。
- **rebuttal evidence.md 4/6 待补**（locomo / lamp_qa / 2wiki / hotpot），全部归监工接管的 #3/#4。
- **O-11（HotpotQA / 2Wiki artifact 缺失）仍未消化**，是 W2 efficiency latency 测试的硬阻塞。
- 监工等待用户决策："仅做监工" vs "继续以 executor 身份推 W1-T4 / 补 evidence.md / 处理 O-11"。

---

## 3. GPU / API 占用看板

> 监工不实时追踪硬件使用；本节由 #3/#4 在跑大实验时**自我**填表。

| 资源 | 当前占用人 | 起止 | 备注 |
|---|---|---|---|
| 本地 GPU | — | — | 空闲 |
| 云端 GPU | — | — | 空闲 |
| GLM-4-Plus quota | — | — | 空闲 |
| GLM-Embedding-3 quota | — | — | 空闲 |

---

## 4. 文件占用锁（自我宣告）

> 当某人即将编辑某文件 ≥ 1h，**自我**追加一条；完成后撤销。
> 监工不强制执行；但发现锁未撤销 + 文件被他人覆盖时立即报警。

| 文件 | 锁定人 | 锁定时间 | 预计释放 | 状态 |
|---|---|---|---|---|
| — | — | — | — | — |

---

## 5. 版本

- 2026-04-18 v1：监工首次设立任务雷达；W1 起空表；含 1 张监工初始快照。

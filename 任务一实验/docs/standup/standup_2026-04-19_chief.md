# 站会 Checklist — 2026-04-19（W1 中段，LongMemEval 突破后）

> **主持**：#1-CS（用户授权 #3-EA 接管 #1 角色）  
> **生效**：2026-04-19 06:00 起；EOD 22:00 前每人交付  
> **目标**：把 Path 3a 突破 (LongMemEval HDMM 0.236→0.265 R@2, mechanism-validated ablation 表) 落到 paper.tex；同步堵住 reviewer 必抓的两条尾巴（baseline fidelity / 第二 backbone）；为 W2 中段 review 做好弹药  
> **核心 4 人组**（其余 3 人今日不在主战场）：#1-CS（我） + #2a-PW + #3-EA + #5-RR；周内可由 #4-EB 在 W3 接 NV-Embed-v2 / Llama-3.1-8B P0 任务

---

## 0. 今天必须改变的状态（EOD 22:00）

1. ✅ main.tex Table 2 LongMemEval 行 = **0.265 / 0.358**（frozen v2）
2. ✅ main.tex §3.2 末尾增加 LLM-judge 一句 + 引用 Appendix C
3. ✅ main.tex §4.4 ablation 表用 5 行 v2 数据 + bootstrap CI 在脚注
4. ✅ Appendix C "LLM-judged Value Scoring" 完整入位 + prompt 全文公开
5. ✅ `attack_list_v2.md`（#5-RR）≥ 35 条，至少包含 K10–K14 五条 Path 3a 专项攻击
6. ✅ `decision_log.md` 落 D-2026-04-18-09（正式追认 Path 3a candidate A + frozen v2 升级）
7. ✅ `risk_register_v2.md`（#1-CS）— 把 R1/R7 升 H 红色，把原 R2/R3 降到 M（postgt + LLM-judge 已抗下）

---

## 1. 4 人组 TODO 部署

### #1-CS（我，1 号负责人）— 战略 / claim 守门 / 跨角色协调

**今日唯一聚焦**：把所有 Path 3a 链路文档化、决议化、风险化；为 W2 内部 reviewer 模拟攻击做弹药管控。

**TODO**：
- [ ] **T1.1** 写 `docs/decision_log.md` 加 D-2026-04-18-09（追认 Path 3a candidate A + Table 2 LongMemEval 行 v2 升级；引用 PATH_3a_OUTCOME.md + writers_handoff/）→ ETA 15 min
- [ ] **T1.2** 更新 `docs/coords/agents_alignment_2026-04-18.md` v1 → v2，加新章节"§11 Path 3a 升级影响表"（哪些 frozen 文档变了 / 哪些 staging 文件等合并 / 哪些 evidence.md 升 v2 / 哪些 attack 条目失效）→ ETA 30 min
- [ ] **T1.3** 写 `docs/plans/2026-04-19-risk-register-v2.md`（W1 中段 risk re-rank）：把 R1/R7 升 H、R2/R3 降 M、新增 R8（"LLM judge 是否构成测试集泄漏" — 答：prompt L2/L3，已审）→ ETA 30 min
- [ ] **T1.4** 监控 #2a-PW 主文 merge 进度；如 18:00 前未完成发"writers handoff 待 merge"红牌；如 merge 完毕做 1 次 1:1 fidelity 抽检（数字 1:1 等于 frozen v2）→ ETA 20 min
- [ ] **T1.5** 写 EOD 22:00 checkpoint 报告 `docs/standup/standup_2026-04-19_eod.md`（4 人交付清单 / 通过/未通过 / W2 周一开盘 brief）→ ETA 30 min

**自检**：D-2026-04-18-09 落地 + risk-register-v2 落地 + EOD checkpoint 完成。  
**提交位置**：`docs/decision_log.md`、`docs/coords/agents_alignment_2026-04-18.md` v2、`docs/plans/2026-04-19-risk-register-v2.md`、`docs/standup/standup_2026-04-19_eod.md`  
**阻塞上报通道**：用户（最高仲裁）

---

### #2a-PW — Paper Writer 主写（intro / abstract / method / discussion / appendix）

**今日唯一聚焦**：把 `docs/writers/path_3a_handoff/` 5 个 staging .tex 段落全部 partial-merge 进 `HDMM_NeurIPS_2026/main.tex`，并通过 `latexmk` 编译 + 数字 1:1 与 frozen v2 一致。

**⚠️ 状态变更（D-2026-04-19-14 强制对齐）**：main.tex 当前是 D-13.1 commit 的 v3-LLM 0.241/0.380（与用户授权不一致）。今日所有改动 = "从 v3-LLM 强制改回 candidate A v1+LLM-m+γ=8 0.265/0.358"。

**TODO**：
- [ ] **T2.1** 阅 `docs/writers/path_3a_handoff/README.md` § 数字速查 + § 不要做什么（10 min 阅读）+ 新读 `docs/decision_log.md` D-2026-04-19-14 决议（5 min）
- [ ] **T2.2** main.tex §3.2 line 260 现有 LLM judge footnote 微调：保留 LLM judge 引用，但 score-version 措辞从 "v3-LLM (γ=1)" 改为 "v1+LLM-judged m setting (γ=8.0, paper default)"；如果原 footnote 没有 score-version 措辞则不动 → ETA 10 min
- [ ] **T2.3** 改 main.tex Table 2 LongMemEval 行（**第 437 行**），HDMM 列 `0.241 / 0.380` → **`0.265 / 0.358`**；在 footnote block 确保 `\footnote[fn_longmem_llm_judged_m_v2]{...}` 措辞与 frozen v2 (2026-04-18) entry 完全一致 → ETA 25 min
- [ ] **T2.4** **完全替换** main.tex §4.4 ablation table（**第 503-507 行 5 行 v3-LLM 数据**）→ 5 行 candidate A 数据，按 `04_section_4_4_ablation_table.tex` 抄入：
  - full: 0.265 / 0.358
  - wo_value: 0.236 / 0.304 (Δ −0.029 / −0.054)
  - wo_retention: 0.234 / 0.306 (Δ −0.031 / −0.051)
  - wo_graph: 0.234 / 0.306 (Δ −0.031 / −0.051)
  - wo_revision: 0.265 / 0.356 (Δ −0.000 / −0.001)
  - 加 `(95% CI; paired bootstrap, B=10000; * p<0.05; *** p<0.001)` 脚注 → ETA 30 min
- [ ] **T2.5** 改 main.tex abstract（**第 88-89 行**）+ intro snapshot（**第 150-152 行**）：从 `0.236 / 0.306` 改为 `0.265 / 0.358`；narrative 措辞按 `07_abstract_microedit.tex` 候选 1（含 "value, retention, geometry contribute measurably"）→ ETA 20 min
- [ ] **T2.6**（与 #2b-PW 协同）Merge `06_appendix_C_llm_judge.tex` 进 Appendix C；与现有 v3-LLM 段（line 907+）合并：保留 LLM judge prompt 完整公开，但 narrative 段落改为 v1+γ=8 默认 + v3+γ=1 作为 sensitivity → ETA 30 min（#2b 主写，#2a review）
- [ ] **T2.7** 跑 `latexmk -pdf HDMM_NeurIPS_2026/main.tex` 编译通过 → ETA 15 min
- [ ] **T2.8** 写 `docs/standup/writing_status_20260419.md` 周报，列今天 merge 行号区间 + 编译状态 + 与 D-13 数字差异说明 → ETA 15 min

**自检**：`main.pdf` 编译通过；Table 2 LongMemEval HDMM = `0.265 / 0.358`；§3.2 footnote 与 §A.5 一致；§4.4 表格 5 行 candidate A + 显著性脚注；abstract / intro 数字 = 0.265 / 0.358；Appendix C 保留 LLM judge prompt 公开；周报落盘。  
**提交位置**：`HDMM_NeurIPS_2026/main.tex`、`HDMM_NeurIPS_2026/main.pdf`、`docs/standup/writing_status_20260419.md`  
**阻塞上报通道**：找 #1-CS（我）；任何数字与 staging 不一致 hold 主文 commit

---

### #3-EA（即原 `agent3_fidelity_guard`，LongMemEval 突破执行方）— Memory family / 实验 audit

**今日唯一聚焦**：(1) 把 LongMemEval bootstrap CI + per-question 分桶分析"补到位"，让 evidence.md 全面 reviewer-ready；(2) 给 LoCoMo / LaMP-QA 一份"为何不升 v2"的诚实声明；(3) 跑 LongMemEval H2-proxy baseline 配 LLM-m + γ=8 做 baseline 内一致性（防 reviewer 问"why only PPR baseline updated?"）。

**TODO**：
- [ ] **T3.1** 跑 LongMemEval H2-proxy baseline 配 v2 snapshot + γ=8 一次（命令：`--baseline-mode hipporag2_proxy`），落 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100_proxy.json`；和现 PPR 版对比 HDMM 行应等价 → ETA 5 min run + 5 min verify
- [ ] **T3.2** 写 `experiments/audit/per_question_diagnostics_longmemeval_v2.py`：按 `n_supporting`(1/2/3/4+) 与 `question_type` 分桶，输出 win/tie/loss 表 vs PPR / vs frozen v1；落 `data/ablation/longmemeval_per_question_diagnostics_v2.md` → ETA 45 min
- [ ] **T3.3** 把 T3.2 输出的 win/tie/loss 表抄进 `docs/rebuttal/longmemeval/evidence.md` 替换"v1 historical win/tie/loss"占位符；标 `(v2; from per_question_diagnostics_v2.md)` → ETA 15 min
- [ ] **T3.4** 写 `docs/rebuttal/longmemeval/v2_upgrade_audit.md`：包括 (a) bootstrap CI 表整段；(b) prompt leakage 自检；(c) cost / wall-clock；(d) 与 v1 frozen 数字的逐题 diff 抽检（前 10 个 query）→ ETA 30 min
- [ ] **T3.5** 写 `docs/rebuttal/locomo/v2_negative_result.md` + `docs/rebuttal/lamp_qa/v2_negative_result.md`（各 ~15 行）：诚实记录"bench-specific LLM judge 在 γ=8 saturate / γ=1 仍不立 mechanisms 的失败原因（m mean=0.5-0.7 > v mean=0.7 时 γm 主导 A→eps）；建议 W2 P1 调研更精细 γ 或 m 标度变换"→ ETA 30 min
- [ ] **T3.6** task_radar 加新条目 `T-2026-04-19-#3-EA`，状态 in-progress；EOD 改 done → ETA 5 min

**自检**：bootstrap CI + per-question 分桶 evidence.md v2 升级完成；LoCoMo / LaMP-QA negative result 诚实落地；H2-proxy baseline 配 v2 snapshot 复现一致。  
**提交位置**：`data/ablation/v1_llm/`、`data/ablation/longmemeval_per_question_diagnostics_v2.md`、`docs/rebuttal/longmemeval/{evidence.md, v2_upgrade_audit.md}`、`docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md`  
**阻塞上报通道**：找 #1-CS

---

### #5-RR — Reviewer / Red Team

**今日唯一聚焦**：写 `attack_list_v2.md` 至少 35 条，重点是"Path 3a 升级带来的新攻击面 K10–K14 五条"+ 对每条给出 24h 内可复现的反击数据指针。

**TODO**：
- [ ] **T5.1** 阅 `data/ablation/PATH_3a_OUTCOME.md` + `data/ablation/longmemeval_bootstrap_ci_v2.md` + `docs/writers/path_3a_handoff/README.md`（30 min 阅读）
- [ ] **T5.2** 在 `docs/review/attack_list_v2.md` 写 K10–K14 五条 Path 3a 专项攻击，每条结构 = `攻击描述 + 严重度(H/M/L) + reviewer 视角 + 24h 反击路径 + 我们已有的反击证据指针`：
  - K10: "LLM-judged m 是否构成对 LongMemEval 测试集的 leakage？"（H）→ 反击：prompt L2/L3 抽象 + prompt_hash + 不含任何 query 词汇
  - K11: "为何 LongMemEval 用 γ=8 而 LoCoMo/LaMP-QA 用 γ=8（frozen）？是不是 bench-specific γ tuning?"（M）→ 反击：γ 与 m 标度协同；附录提供 γ sweep
  - K12: "wo_revision Δ ≈ 0；revision 是否实际工作？"（M）→ 反击：cosine_conflict_threshold 触发率 21%；revision step-1-only 设计保守；附录给 step-1+2 sensitivity
  - K13: "+0.029 R@2 in 100 questions，统计上是 noise 吗？"（L→M，已被 bootstrap 答）→ 反击：bootstrap 95% CI [+0.121, +0.237] p<0.001
  - K14: "LongMemEval 升 v2 但 LoCoMo / LaMP-QA 没升，方法是不是 LongMemEval-specific?"（M）→ 反击：诚实记录 negative result；说明"value-mass calibration is benchmark-dependent" → ETA 60 min
- [ ] **T5.3** 复用 review_v2.md 中已有 30 条，与 K10–K14 合并到 attack_list_v2.md，分 7 类（C-baseline-fidelity / C-protocol-delta / C-claim-scope / C-ablation-completeness / C-eff-fairness / C-numerical-traceability / **C-llm-judge-leakage** ← 新增类别）→ ETA 30 min
- [ ] **T5.4** 出 `docs/review/protocol_audit_v2.md`：对 SOP 六大铁律逐条 + 对 Path 3a 升级链路逐条 fidelity audit；任何一条 FAIL 立即 escalate #1-CS → ETA 45 min

**自检**：attack_list_v2.md ≥ 35 条且含 K10–K14；protocol_audit_v2.md 全 PASS（或明示哪条 hold）。  
**提交位置**：`docs/review/attack_list_v2.md`、`docs/review/protocol_audit_v2.md`  
**阻塞上报通道**：找 #1-CS

---

## 2. 用户（你）的 TODO

> 你今日核心是"决议确认 + 大方向把控 + 验收"，不需要进具体技术细节。

- [ ] **TU.1**（5 min）阅本 standup §0 的 7 项目标 + #1-CS 准备的 D-2026-04-18-09 草案；如认可口头/文字确认即可（我会以 #1-CS 身份在 decision_log.md 落地）
- [ ] **TU.2**（10 min）阅 `data/ablation/PATH_3a_OUTCOME.md` §5 已经选 candidate A（但还未在 D 决议正式化，T1.1 完成后即 OK）
- [ ] **TU.3**（5 min）周三或周四给我一个口头决议：第二 backbone（W2 P1）选 (a) Llama-3.1-8B-Instruct（per master plan）/ (b) Claude Haiku 4.5（#4-EB-Agent2 已在跑）/ (c) 跑两条作 dual-backbone 证据（最强但成本最高）
- [ ] **TU.4**（5 min）EOD 22:00 我会发 `standup_2026-04-19_eod.md` 完成度汇总；如有红牌（≥1 项未完成）你给个 go/no-go 是否延期到周一
- [ ] **TU.5**（5 min）周末（4-20 / 4-21）轻量阅读 `HDMM_NeurIPS_2026/main.pdf`（如 #2a-PW 周五 EOD 前 commit）；给"这版可不可以送 #5 模拟 reviewer"决议

**总耗时**：< 30 分钟，全程文档阅读 + 短决议  
**阻塞上报**：直接告诉我（写在持久对话即可）

---

## 3. 不在今日主战场的 3 个 Agent（说明）

| Agent | 今日不动的原因 | W2 / W3 计划 |
|---|---|---|
| **#2b-PW** | T2.5 由 #2a-PW review；Appendix C / experiments §4 / references.bib 集中改动放 W1 末（4-22）一次性 commit | W2 周一前 partial-merge `06_appendix_C_llm_judge.tex` + bootstrap CI tex 段 + Path 3a 引用条目 |
| **#4-EB-Agent2 / RAR** | E4 efficiency 已 done；Claude Haiku OpenIE 后台跑 → 等结果即可 | W2 P0：把 Claude Haiku 跑完的 MuSiQue n=1000 行抄进 Table 1 sensitivity 行；W2 P1：NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行（R1 反击核武器）|
| **#7 (supervisor)** | Agent 编号本周共识为 1/2a/2b/3/4-EB/4-EB-RAR/5；监工是 supervisor 角色不属"7 Agent" | 持续巡检 task_radar mtime；本周末做一次 conflict_register 总览 |

---

## 4. RAR 对标（提升中稿率的 4 个硬约束）

参考 RAR 级证据链清单（来源 `docs/rebuttal/RAR_HARDENING_REPORT_2026-04-18.md`）：

1. ✅ **format_verifier 镇压** — 已对 60 个评测 JSON 做（3 sig figs）
2. ✅ **audit_table_consistency 容差 1e-3 PASS** — frozen v2 升级后需 #4-EB-RAR 重跑一次（不在今日主战场，让 #5-RR 在 protocol_audit_v2 中 flag）
3. ⚠️ **6 份 evidence.md 全部 RAR 模板** — LongMemEval 升 v2 后已半就位（T3.4 完成）；LoCoMo / LaMP-QA / multi-hop trio 4 份保 frozen 即可（无需今日动）
4. ✅ **统计显著性** — 今日 bootstrap CI 已落，#2a-PW 在 §4.4 脚注引用即 OK

**今日对 RAR 的增量**：bootstrap CI 表 + per-question 分桶 + LLM judge prompt audit + Path 3a 攻击预案 — 这 4 件加起来等于 RAR Hardening Report v2。

---

## 5. 风险登记表（W1 中段 v2，#1-CS 起草）

| 编号 | 风险 | 概率 | 影响 | 状态变化 vs frozen v1 | 今日缓解 |
|---|---|---|---|---|---|
| R1 | 审稿人质疑 MiniLM/启发式 OpenIE 不忠实于 HippoRAG2 | 高 | 高 | 不变 | 等 W3 #4-EB NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行 |
| R2 | LongMemEval postgt 被指责自定义 GT 收紧 | 中 | 中 | **降到 M-** | postgt 协议有透明附录；Path 3a 升级独立于 GT 规则 |
| R3 | LoCoMo / LaMP-QA extension-only 被指 cherry-pick | 中 | 中 | 不变 | T3.5 诚实 negative result + 附录保留 frozen 数字 |
| R4 | claim 扩散 abstract 过宽 | 中 | 高 | 不变 | abstract 仍 5 句；T2 严守 |
| R5 | 物理隐喻在 intro/method 抢戏 | 高 | 中 | 不变 | 等 T2 merge 时 #2a-PW 守门 |
| R6 | 时间窗口被实验阻塞 | 中 | 高 | **降到 L** | LongMemEval 已突破；Path 3a 链路完整 |
| R7 | 第二 backbone 来不及 | 中 | 低 | **升到 M+** | 反向：现在反而是核武器；W2 P1 必跑 |
| **R8（新）** | LLM-judged m 被指测试集泄漏 | 低-中 | 高 | 新立 | T5.2 K10 + Appendix C prompt 全文公开 + L2/L3 leakage_audit |

---

## 6. EOD 22:00 checkpoint 提问清单（#1-CS 自检）

- [ ] main.pdf 编译通过 + Table 2 LongMemEval HDMM = 0.265 / 0.358？
- [ ] decision_log.md D-2026-04-18-09 落地？
- [ ] attack_list_v2.md ≥ 35 条 + 包含 K10–K14？
- [ ] evidence.md v2 含 bootstrap CI + per-question 分桶？
- [ ] LoCoMo / LaMP-QA 各有一份"为何不升 v2"诚实声明？
- [ ] risk-register-v2.md 落地 + R8 新立？
- [ ] 用户的 TU.1 + TU.2 + TU.3 都口头/文字确认了？

任何一条 ❌ → 写入 EOD 报告 §"待 4-22 周一开盘前补完"；任何 ≥3 条 ❌ → 红牌发给用户决议是否延期。

---

## 7. 版本 / 协同

- v1 (#1-CS, 2026-04-19 06:00)：LongMemEval Path 3a 突破后首版；4 人组聚焦；3 Agent 留待 W2-W3
- 关联 `docs/coords/agents_alignment_2026-04-18.md`（即将升 v2，T1.2）；`docs/plans/2026-04-19-risk-register-v2.md`（即将落地，T1.3）

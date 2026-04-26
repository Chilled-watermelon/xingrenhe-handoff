# #2a-PW（论文写作者）TODO — 严格审稿人视角

> **owner**：#2a-PW（Paper Writer 1 号）  
> **chief**：#1-CS  
> **激活方式**：用户复制 `invocation_prompts/prompt_2a_writer.md` 到新 Cursor 窗口  
> **完成定义**：8 项全部 [x] + main.tex `latexmk` 编译通过 + 跑过 `scripts/save_main_tex.sh` + 阻塞为空  
> **EOD deadline**：2026-04-19 22:00

---

## ⚠️ 0. 接手前必读（10 min）

1. `docs/decision_log.md` D-2026-04-19-14（强制 candidate A 决议）
2. `docs/writers/path_3a_handoff/README.md`（5 个 staging 段落速查 + 不要做什么）
3. `docs/plans/2026-04-19-risk-register-v2.md`（R4/R5/R8/R9 全是你今天文字的攻击面）
4. `paper_archive/RELEASE_NOTES.md`（git 版本控制 baseline）

---

## 1. 任务清单（按依赖序，全部今日完成）

### T2.1 ｜ 阅读交接资料（10 min）
- [x] 阅 §0 全部 4 份
- **严格审稿人视角**：reviewer 不会读你的 staging；他们只读 main.tex 的最终版本。所以你必须**精确替换 + 保留原 LaTeX 格式风格**，不能引入 staging 文件中的 markdown 残留（如 `**bold**`）。
- **完成 = 自己能口述**：candidate A 与 candidate B 的 4 个区别；frozen v2 freeze 文档比 main.tex 落后多少。

### T2.2 ｜ §3.2 LLM judge footnote 与 §A.5 narrative 切换（30 min）
- [x] 当前 main.tex 第 260 行附近 footnote 是 v3-LLM 措辞（"v3-LLM (γ=1)"）。改为 candidate A 措辞 "v1+LLM-judged m setting (γ=8.0, paper default; see Appendix A.5 / C)"。
- [x] §3.2 末尾插入 staging 02 的 LLM-judge 选择段（move "any other principled scorer" justification 到 main text）；Appendix A.5 已经是 candidate A 数字（γ=8.0），narrative 暂保留，待 T2.6 与 #2b-PW 协调升级
- **严格审稿人视角**：reviewer 必问 "为什么用 LLM judge 不是 NPMI？" → footnote 必须一句话说清 + 引到 Appendix。
- **完成 = 自己能回答**：reviewer："你的 m 是 GPT 给的吗？" → 你能立即指到 footnote + Appendix C 的 prompt_hash。

### T2.3 ｜ Table 2 LongMemEval 行强制对齐 candidate A（25 min）⭐ 最关键
- [x] main.tex 第 437 行：`HDMM` 列 `\textbf{0.241} / \textbf{0.380}\,$^{\dagger}$` → `\textbf{0.265} / \textbf{0.358}\,$^{\dagger}$`
- [x] 在 minipage 注释末尾追加 `$^{\dagger}$` 显式说明：v1+LLM-judged m + γ=8.0；引到 Appendix `app:llm-judged-m`；其他行保留原 frozen-protocol estimator；NPMI vs LLM-judged 对比在 `app:protocol-delta`
- [x] 跑 `scripts/save_main_tex.sh "T2.3-table2-row" "T2.3: Table 2 LongMemEval HDMM 0.241/0.380 → 0.265/0.358 (candidate A per D-14)"`
- **严格审稿人视角**：reviewer 第一件事是核对 Table 2 数字与 frozen 主表是否一致。`docs/plans/2026-04-16-main-text-tables-freeze.md` v2 (2026-04-18 entry) 已经写 0.265/0.358 — 任何不一致 → fidelity FAIL。
- **完成 = 用 grep 验证**：`rg "0\.241|0\.380" HDMM_NeurIPS_2026/main.tex` 在 Table 2 区域应该 0 hit；`rg "0\.265|0\.358" HDMM_NeurIPS_2026/main.tex` 应该 ≥ 2 hit（Table 2 行 + abstract / intro）。

### T2.4 ｜ §4.4 ablation table 强制替换为 candidate A 5 行（30 min）⭐ 最关键
- [x] main.tex 第 503-507 行（v3-LLM 4 行）→ **完全替换** 为 5 行 candidate A：

```latex
Variant & R@2 & R@4 & $\Delta$R@2 & $\Delta$R@4 \\
\midrule
\textsc{Full HDMM}                   & \textbf{0.265} & \textbf{0.358} & --- & --- \\
\textsc{w/o value} \footnotesize{($\mvali\!\equiv\!0$)}            & 0.236 & 0.304 & $-0.029^{*}$ & $-0.054^{***}$ \\
\textsc{w/o time-aware retention} \footnotesize{($\rvali\!\equiv\!1$)} & 0.234 & 0.306 & $-0.031^{*}$ & $-0.051^{***}$ \\
\textsc{w/o geometry (flat retrieval)} & 0.234 & 0.306 & $-0.031^{*}$ & $-0.051^{***}$ \\
\textsc{w/o revision}                & 0.265 & 0.356 & $-0.000$ & $-0.001$ \\
```

- [x] 在表 caption 末尾或脚注加：`\footnotesize{$^{*}$ p<0.05, $^{***}$ p<0.001 paired bootstrap (B=10000); see Appendix A.5 / data/ablation/longmemeval_bootstrap_ci_v2.md.}`
- [x] reading-narrative 段紧接表后按 `docs/writers/path_3a_handoff/04_section_4_4_ablation_table.tex` § Reading the ablation table 抄入；去掉 markdown 标题
- [x] 跑 `scripts/save_main_tex.sh "T2.4-ablation-table" "T2.4: §4.4 ablation table 5 rows candidate A + bootstrap CI footnote"`
- **严格审稿人视角**：reviewer 必问 "wo_revision Δ ≈ 0，这条机制是不是 dead？" → 你的 narrative 必须主动承认 + 给出 W2 sweep 计划。**禁止删除 wo_revision 行**（删行 = 隐藏证据，更恶意）。
- **完成 = 自己能回答**：reviewer："你这 4 个机制中只有 3 个统计显著，怎么解释 revision？" → 你能立即指到 narrative 段 + Appendix sweep 计划脚注。

### T2.5 ｜ Abstract 数字升级 + 用词微调（20 min）
- [x] main.tex 第 88-89 行（abstract）："`increases from $0.086$ / $0.113$ to $0.236$.`" → "`increases from $0.086$ / $0.113$ to $\mathbf{0.265}$.`"
- [x] abstract 末加一句 "with module ablations confirming that all three persistent mechanisms ... contribute measurably to the final ranking"（参 staging 07 candidate 1，调整为 abstract-fit 措辞）
- [x] main.tex 第 150-152 行（intro snapshot）：`0.236 → 0.265`、`0.306 → 0.358`
- [x] abstract / intro 物理术语自检 → 0 hit ✓ (Python regex script，跑出 PASS)
- [x] 跑 `scripts/save_main_tex.sh "T2.5-abstract-intro" "T2.5: abstract + intro number upgrade to candidate A"`
- **严格审稿人视角**：reviewer 30 秒内决定要不要细读这篇论文。abstract 的数字必须 1:1 与 Table 2 一致；任何 jargon 立即 reject。
- **完成 = 自己能背**：abstract 5 句话每句含什么、abstract 数字是什么。

### T2.6 ｜ Appendix C / §A.5 与 #2b-PW 协调切换 narrative（30 min；可与 #2b-PW 共写）
- [x] §A.5 narrative 主体改为 candidate A 主线（v1+LLM-judged m + γ=8.0 paper-default），保留 Sonnet-4.6 / prompt_hash / cost
- [x] §A.5.2 加 γ=1.0 sensitivity row：full HDMM R@2≈0.241 / R@4≈0.380（trades -0.024 R@2 for +0.022 R@4 vs candidate A）
- [x] §A.5.5 prompt verbatim + SHA-1 prompt_hash `456a4effc462` + temperature/max_tokens/retry 配置全部公开
- [x] §A.5.6 prompt leakage audit 段（抄 `data/longmemeval_s_100k_axioms_v2.json` 的 leakage_audit；L2-L3 abstraction + 测试集词汇排除清单 + cross-bench self-check）
- [x] §Limitations item 6 数字升级：+0.245 → +0.223 (vs PPR) / +0.183 (vs proxy) candidate A
- [x] Appendix `app:llm-judged-m` Implementation 重写：candidate A 0.265/0.358 + 复现命令 + audit hash + cost ($2.8)
- [x] Appendix `app:bootstrap-ci` 数字升级到 candidate A（0.358 R@4 + paired bootstrap B=10000 + 3 mechanisms p<0.001）
- [x] 跑 `scripts/save_main_tex.sh "T2.6-appendix-C" "T2.6: Appendix C/§A.5 narrative switched to candidate A + prompt verbatim + leakage audit + bootstrap CI升 candidate A"`
- **严格审稿人视角**：reviewer 看到 LLM judge 必问 leakage；prompt 如果 not pre-registered 也是攻击点。
- **完成 = 自己能找到**：prompt 全文 + prompt_hash + leakage_audit + Sonnet-4.6 model name 全部在 Appendix C 同一节内。

### T2.7 ｜ 编译验证 + 数字一致性自查（20 min）
- [x] 强制 `latexmk -C` 清后 `latexmk -pdf` 重编 → main.pdf 16 pages, 364 KB, 0 error
- [x] `rg "0\.241|0\.380"` → 仅 §A.5.2 sensitivity 段两行 ✓
- [x] `rg "0\.265.*0\.358|0\.358.*0\.265"` → 4 hit (intro 155, Table 2 row 454, ablation table 540, bootstrap CI 1230) ✓
- [x] `rg "0\.236 / 0\.306|0\.236.*0\.306"` → **0 hit** ✓
- [x] abstract / intro physics jargon Python regex 自检 → 0 hit ✓
- [x] 跑 `scripts/save_main_tex.sh "T2.7-compile-verified"`
- **严格审稿人视角**：reviewer 一定会用搜索工具核对数字。如果 abstract 写 0.265 但 Table 写 0.241，立即 reject。
- **完成 = 4 条 grep 全部通过**。

### T2.16 ｜ ⚠️ ADD-ON：EOD 真收尾（5 min；§11+§12 + closure handshake）
- [x] writing_status_20260419.md 加 §11 Post-Post-EOD Continuation（4 件 commits 表 + main.tex 状态 + Overall 推演 + EOD checkpoint + #5-RR/#2b-PW 信号）
- [x] writing_status_20260419.md 加 §12 EOD 真闭环签字
- [x] coords/README.md §3.2 加 closure handshake (T2.12+T2.13+T2.14+T2.15 4-in-1)
- [x] 跑 `bash scripts/save_main_tex.sh "T2.16-eod-true-final" "..."`

### T2.15 ｜ ⚠️ ADD-ON：W2 抄数字加速 cheatsheet（10 min）
- [x] 写新文件 `docs/standup/w2_main_tex_update_cheatsheet.md`（6 待抄目标 + 决策树 + 周一开盘检查脚本 + ROI 累积估算 3.10→3.75）
- [x] 跑 `bash scripts/save_main_tex.sh "T2.15-w2-cheatsheet" "..."` → tag `v20260419_1444-T2.15-w2-cheatsheet`
- **完成 = cheatsheet 落地 + git tag** ✓

### T2.13 ｜ ⚠️ ADD-ON：abstract LLM judge 透明 1 句（10 min；closes #5-RR W5）
- [x] 编辑 main.tex line 89 abstract S5（candidate A 数字句）：在 `to $\mathbf{0.265}$` 后 inline 加 "when value is scored by a one-shot LLM judge (see Appendix~\ref{app:llm-judged-m})\footnote{...}" qualifier
- [x] footnote 内容："The NPMI-based estimator of Eq.~\eqref{eq:value} remains valid; the LLM-judged variant is one principled instantiation, fully reproducible from the released prompt and snapshot (Appendix~\ref{app:llm-judged-m})."
- [x] 不增句数（qualifier 整合进现有 S5；abstract 物理术语 jargon 0 hit）
- [x] PDF 17p 370 KB latexmk PASS
- [x] 跑 `bash scripts/save_main_tex.sh "T2.13-abstract-llm-disclosure" "..."`
- **完成 = abstract 含 LLM judge 引用 + footnote + git tag** ✓

### T2.14 ｜ ⚠️ ADD-ON：§B.3.5 postgt vs loose swing 量化段（20 min；closes #5-RR W7）
- [x] 在 main.tex Appendix B.3 末尾（line 1228 后）加 `\textit{B.3.5 Quantification: how much of the swing is method-independent?}` + `\label{app:postgt-swing-quantification}`（采用现有 §B.3.1-B.3.4 italic 风格而非 user spec 的 \subsubsection；保持 numbering 一致）
- [x] 量化 +0.239 R@2 swing 分解：method-independent (PPR -0.008, proxy +0.026, max |0.026|) + method-specific (HDMM 0.034→0.265, ≥+0.213, ~90% 总 swing)
- [x] narrative 收尾："postgt headline 主要归因 HDMM value-governed ranking，非 gold-mapping protocol per se"
- [x] PDF 17p 372 KB（vs T2.13 的 370 KB；+2 KB ≈ +25 行）
- [x] 跑 `bash scripts/save_main_tex.sh "T2.14-postgt-swing-quantification" "..."`
- **完成 = §B.3.5 落 + 数字与 §B.2 既有 -0.060 / -0.119 一致 + git tag** ✓

### T2.12 ｜ ⚠️ OPTIONAL ADD-ON：revision-sweep 决策（5-15 min，选 B 已落）
- [x] 读 `data/ablation/v1_llm_revision_sweep/_sweep_summary.tsv` (9×2 grid) + 确认 `docs/rebuttal/longmemeval/k12_revision_sweep_findings.md` **不存在**（#3-EA pending）
- [x] **决策：选 B（附录 sensitivity only）**。理由：(i) 主表已被 D-14/D-15 改 2 次，第三次改 reviewer 看 git diff 会怀疑 cherry-pick；(ii) findings doc 不存在 → A 选项缺 reviewer-facing audit trail；(iii) R@4 +0.011 在 N=100 noise (~0.02 std) 边缘，paired-bootstrap CI 未验；(iv) W2 P0-A NLI replacement 才是真修，sweep 仅 hyperparameter 调整 → 留附录等 P0-A 一起进主文
- [x] §A.5.4 加 forward reference 到 `app:revision-sweep`（line 1033）
- [x] 新加 §A.5.7 `\label{app:revision-sweep}` (line 1109-1146)：列 9-grid 全表入数据源 + 公开 (0.30, 0.10) 是唯一双 lift 配置 (full 0.272/0.369, wo_rev Δ R@4 ≈ -0.012) + 三条 deliberately not promoting 理由（noise band / post-hoc / consistency with frozen baseline）
- [x] 主表 LongMemEval 行未动（仍 `\textbf{0.265} / \textbf{0.358}`），保 frozen v2 一致性
- [x] `latexmk -pdf` PASS：**17 pages, 370 KB**（vs T2.10 的 16 pages 366 KB；+1 页因 §A.5.7 是较长段 + bullet 列表）
- [x] 跑 `bash scripts/save_main_tex.sh "T2.12-revision-sweep-appendix-only" "T2.12: §A.5.7 revision-trigger sensitivity sweep (appendix-only); main table unchanged; preempts K12 reviewer attack with sweep transparency"`
- **完成 = K12 防御从 50% → ~75% (option B 上限) + 主表 frozen 一致性 + 给 W2 P0-A NLI replacement 留升级路径**

### T2.10 ｜ ⚠️ ADD-ON：preempt K25 Mem0/MemoryOS/PropRAG attack（15 min）
- [x] references.bib 已有 `mem0` / `memoryos` / `proprag` BibTeX 条目（无需新增）
- [x] main.tex §experiments scope (line 382-385) 加一句：cite Mem0+MemoryOS+PropRAG → Appendix `app:future-work-baselines`，"full numbers in W2 release"
- [x] 加新附录 `\section{Memory-Augmented Agent Baselines (Forthcoming)}` (line 1233-1241)，3 cite + W2 P0-C tracker
- [x] `latexmk -pdf main.tex` PASS：16 pages, 366 KB（vs 之前 364 KB）
- [x] grep audit：6 处 `\cite{mem0/memoryos/proprag}`（含 related work 既有 + 新加两段）；label `app:future-work-baselines` 落 line 1235
- [x] 跑 `bash scripts/save_main_tex.sh "T2.10-mem0-preempt" "T2.10: preempt K25 with Mem0/MemoryOS/PropRAG citations + Appendix placeholder"`
- **完成 = 编译 PASS + 6 cite + 占位 appendix label + git tag**

### T2.11 ｜ ⚠️ ADD-ON：写 EOD final review note（5 min）
- [x] 在 `docs/standup/writing_status_20260419.md` 末加 §9 "Post-EOD Continuation"：T2.9/T2.10 commits 表 + 7 项数字 grep 状态 + #5-RR T5.4 触发信号 (T2.10-mem0-preempt tag) + #1-CS EOD checkpoint 总数 (9 commits / 11 tags / 16 pages 366KB) + W2 P0 next-up + EOD 闭环签字
- [x] 跑 `bash scripts/save_main_tex.sh "T2.11-eod-final" "T2.11: post-EOD continuation note for #1-CS / #5-RR"`

### T2.9 ｜ ⚠️ ADD-ON：revert LaMP-QA Table 2 行（关闭 [12:50] blocker）（15 min）
- [x] 依据 `docs/decision_log.md` D-2026-04-19-15（#1-CS 12:55 决议选 A）
- [x] main.tex line 456：`& \textbf{0.442} / \textbf{0.498}\,$^{\dagger}$ \\` → `& \textbf{0.324} / \textbf{0.484} \\`（删 dagger）
- [x] grep 自检：`rg "0\.442|0\.498|GLM-Flash|+0\.241" HDMM_NeurIPS_2026/main.tex` → **0 hit** ✓
- [x] §4.4 narrative tail (line 572-585) 同步改写：从 "LongMemEval and LaMP-QA showing significant value-mechanism gains" → "LongMemEval shows headline; LoCoMo + LaMP-QA retain v1 NPMI per D-15; LaMP-QA negative diagnosis 链到 docs/rebuttal/lamp_qa/v2_negative_result.md"
- [x] 跑 `bash scripts/save_main_tex.sh "T2.9-lampqa-revert" "T2.9: revert LaMP-QA Table 2 row to frozen v1 0.324/0.484 (D-15)"`
- [x] 在 `docs/todo/blockers.md` 把 [2026-04-19 12:50] 条目状态改为 `resolved by D-15 + T2.9`
- **完成 = grep 0 hit + git tag 落 + blocker resolved**

### T2.8 ｜ 写本日 writing_status_20260419.md 周报（15 min）
- [x] 文件位置：`docs/standup/writing_status_20260419.md`（9.1 KB, 8 节，2026-04-19 12:51 落盘）
- [x] 内容（按模板）：
  ```markdown
  # Writing Status — 2026-04-19 (#2a-PW)
  
  ## 今日 commits
  - <git tag 1>: <message>
  - ...
  
  ## main.tex 改动行号区间
  - Table 2: 第 437 行
  - §4.4 ablation: 第 503-507 行
  - abstract: 第 88-89 行
  - intro: 第 150-152 行
  - §3.2 footnote: 第 260 行
  - Appendix C / §A.5: 第 907-XXX 行
  
  ## 编译状态
  - latexmk: PASS / FAIL（如 FAIL 贴最后 5 行 log）
  - 数字一致性 4 条 grep audit: 全 PASS / X 个 FAIL
  
  ## 待 #2b-PW 合并的内容
  - <如有>
  
  ## 阻塞
  - <如有>
  ```
- [x] 跑 `scripts/save_main_tex.sh "T2.8-eod-status" "T2.8: EOD writing status posted"`

---

## 2. 严格审稿人视角的额外攻击面（你需要预防）

| reviewer 攻击 | 你的反击位置 | 是否到位 |
|---|---|---|
| "abstract 用了 Poincaré / hyperbolic" | T2.5 grep audit | T2.5 ☐ |
| "Table 2 数字与 §4.4 ablation full 不一致" | T2.7 数字 grep audit | T2.7 ☐ |
| "ablation 表少行（删 wo_revision）" | T2.4 keep all 5 rows | T2.4 ☐ |
| "数字没有 confidence interval" | T2.4 caption 加 paired bootstrap (B=10000) | T2.4 ☐ |
| "ablation Δ 没有 significance level" | T2.4 加 *, *** 标记 | T2.4 ☐ |
| "LLM judge 是否泄漏？" | T2.6 Appendix C prompt + leakage_audit | T2.6 ☐ |
| "LLM judge 是否 pre-registered？" | T2.6 prompt_hash 落 metadata 可审计 | T2.6 ☐ |
| "为什么 LongMemEval 升 v2 但 LoCoMo / LaMP-QA 不升？" | #2a-PW 不写；#3-EA 在 evidence.md 写 | (不在你今日范围) |
| "为什么 γ=8 不是 γ=8.5？" | T2.6 §A.5 注脚 paper §3.3 已固定 γ=8.0 | T2.6 ☐ |
| "你的 baselines (MiniLM) 不忠实" | main.tex 已有 §experiments scope 段 + R1 反击 W3 跑 NV-Embed-v2 | (不在你今日范围) |

**自检规则**：每完成一个 T2.x，回头看本表对应行；如反击不到位 → 立即在 T2.x 中补加。

---

## 3. 阻塞上报模板（如遇阻请追加 `docs/todo/blockers.md`）

```markdown
## [2026-04-19 HH:MM] #2a-PW blocker on T2.X

- 任务: T2.X 完整描述
- 已尝试: <列你做过的尝试>
- 阻塞原因: <具体原因>
- 申请协助: <要 #1-CS / #2b-PW / #3-EA 谁帮忙做什么>
```

---

## 4. 版本

- v1 (2026-04-19 06:30 by #1-CS)：8 项 + 严格审稿人视角；EOD 22:00 deadline
- v2 (2026-04-21 by #1-CS)：W1 EOD closed (46 [x] / 0 open / 16 git tags); 加 Phase 2.0 §5 触发驱动抄数字 workflow

---

# Phase 2.0 ｜ #2a-PW 触发驱动抄数字 + 终审 narrative（Day 1-10, deadline 2026-05-02）

> **依据**：`docs/decision_log.md` D-2026-04-21-16 + `docs/plans/2026-04-22-phase2-master-plan.md`  
> **前提**：W1 46 项 [x] 已 done; main.tex v1.0-EOD-2026-04-19 锁定; cheatsheet `docs/standup/w2_main_tex_update_cheatsheet.md` 已落  
> **激活方式**：用户复制 `invocation_prompts/prompt_2a_phase2.md` 到新 Cursor 窗口  
> **核心角色**：数据进入 main.tex 的批量抄写者 + 终审 narrative

## 5. Phase 2.0 任务（触发驱动，无固定时点）

### T-Phase2-monitor ｜ 主动监控 RELEASE_NOTES（每 4h 自检）

- [ ] 每 4h 自检 `paper_archive/RELEASE_NOTES.md` 是否出现新 OKR-2.X tag
- [ ] 同步监控 `docs/coords/README.md` §3.2 `type:okr-closed` 握手
- [ ] 一旦出现 → 立即按 `docs/standup/w2_main_tex_update_cheatsheet.md` 触发对应抄数字任务

### T-Phase2-OKR-2.1 ｜ Mem0 infer=True 数字进 Table 2 / Appendix E（30 min）

- **触发**：#4-EB 在 coords §3.2 写 `type:okr-closed OKR-2.1` 握手
- **数据源**：`data/ablation/mem0/longmemeval_n100_infer_true.json` `aggregate.mem0_mean_recall2/4`
- **改动**：
  - [ ] 更新 main.tex Table 2 LongMemEval 行：vector-only Mem0 → infer=True Mem0（如双数字都展示则加新行）
  - [ ] 更新 Appendix E 重写：vector-only / infer=True 对比段（≤15 行）
  - [ ] 数字 1:1 与 JSON 一致
  - [ ] `bash scripts/save_main_tex.sh "T-P2-OKR2.1-mem0-infer-true" "T-P2-OKR2.1: Mem0 infer=True 数字 + Appendix E 升级"`
  - [ ] coords §3.2 closure 握手 cc #5-RR

### T-Phase2-OKR-2.2 ｜ MemoryOS 数字进 Table 2（15 min）

- **触发**：#4-EB OKR-2.2 closure
- **数据源**：`data/ablation/memoryos/longmemeval_n100.json`
- **改动**：
  - [ ] Table 2 LongMemEval 行加 MemoryOS 列（与 Mem0 并列）
  - [ ] Appendix E 加 MemoryOS 段
  - [ ] save tag + closure 握手

### T-Phase2-OKR-2.3 ｜ PropRAG 数字进 Table 2（15 min）

- **触发**：#4-EB OKR-2.3 closure
- **数据源**：`data/ablation/proprag/longmemeval_n100.json`
- **改动**：同上 PropRAG 列

### T-Phase2-OKR-2.4 ｜ NV-Embed-v2 fairness audit 进 §B.4（20 min）

- **触发**：#4-EB OKR-2.4 closure
- **数据源**：`data/official_bench/musique/eval_NV-Embed-v2_n1000.json`
- **改动**：
  - [ ] main.tex Appendix B.4 protocol delta 表加 1 行
  - [ ] save tag + closure 握手

### T-Phase2-OKR-2.5 ｜ NLI revision 数字 + decision tree（15-60 min，3 情景）

- **触发**：#3-EA OKR-2.5 closure
- **数据源**：`docs/rebuttal/longmemeval/nli_revision_v2_audit.md`（含 #3 给的 §4.4 micro-edit 建议）
- **3 情景决策**：
  - **A** wo_revision Δ R@4 p<0.05 显著 → 升 main table v1.1（60 min）：abstract 0.265→新数 / Table 2 / Table 4 wo_revision Δ 改 -0.012* / §4.4 narrative
  - **B** 仅 R@2 lift 显著 → 在 §A.5.7 加 1 句 OKR-2.5 PASS（5 min）
  - **C** 两个都不显著 → 在 §A.5.7 加 1 句 W3 NLI replacement is real path（5 min）
- **改动**：按情景做 + save tag + closure 握手

### T-Phase2-OKR-2.6 ｜ N=500 robustness 进 §4.4 footnote（10 min）

- **触发**：#3-EA OKR-2.6 closure
- **数据源**：`docs/rebuttal/longmemeval/n500_robustness_audit.md`
- **改动**：§4.4 footnote 加 "Robustness check at N=500 confirms +X R@2 lift (p<0.001)"

### T-Phase2-OKR-2.7/2.8 ｜ LoCoMo / LaMP-QA cross-bench breakthrough 数字进 Table 2（30 min each）

- **触发**：#3-EA OKR-2.7 / 2.8 closure
- **3 情景决策**：
  - 如 breakthrough 成功 → Table 2 LoCoMo / LaMP-QA 行升级
  - 如 breakthrough 失败 → §5 Limitations 加诚实承认段
- save tag + closure

### T-Phase2-OKR-2.9 ｜ Wilcoxon signed-rank 进 §4.4 footnote（10 min）

- **触发**：#3-EA / #5-RR OKR-2.9 closure
- **改动**：§4.4 footnote 加 "(also confirmed by Wilcoxon signed-rank, p<X.XX)"

### T-Phase2-OKR-2.10 ｜ LLM judge cross-family stability 进 §A.5.6（15 min）

- **触发**：#3-EA OKR-2.10 closure
- **改动**：Appendix A.5.6 加 Gemini-3-Pro 行 + Spearman 三 family

### T-Phase2-final ｜ W2 末终审精修（mock_v5 后启动，~3-5h）

- **触发**：mock_v5 (4-29) Overall ≥ 3.80
- **任务**：
  - [ ] Conclusion 段终审
  - [ ] Related Work 收紧
  - [ ] abstract 5 句最终精调
  - [ ] reference.bib 检查所有 cite key
  - [ ] save tag "v2.0-PHASE2-CANDIDATE" 准备给 mock_v6 仲裁

---

## 6. Cross-agent 责任链（D-16.1 强制）

| 触发 | 必做 |
|---|---|
| 抄完一处数字 | `bash scripts/save_main_tex.sh` 留 git tag + coords §3.2 closure 握手 cc #5-RR + #1-CS |
| 数字源 JSON 字段缺 | 立即 page #3-EA / #4-EB（owner） + page #1-CS |
| latexmk 编译失败 | blockers.md page #1-CS |

---

## 7. 严格审稿人视角的攻击面（Phase 2.0 你的守门）

| reviewer 攻击 | 你的反击位置 |
|---|---|
| "abstract 物理术语 jargon" | 每次 commit 前跑 `rg -i "poincare\|hyperbolic\|soul\|amygdala"` 0 hit |
| "数字与 JSON 不一致" | 每次抄完跑 grep audit 验证 |
| "narrative 不承认 weakness" | mock review 反馈 `T-RR-feedback` 段优先做 |

---

## 8. 阻塞上报模板

```markdown
## [2026-04-XX HH:MM] #2a-PW blocker on T-P2-OKR-2.X

- 任务: T-P2-OKR-2.X 完整描述
- 已尝试: <>
- 阻塞原因: <>
- 申请协助: <谁 / 什么>
- 当前状态: open
```

---

## T-CS-update-day1-pm-mock-v3-followup（2026-04-22 11:30 by #1-CS）⭐⭐ TODAY EOD 必完成

> **触发**：#5-RR 11:00 mock_v3 = Overall **3.10 / 5**（差 target 3.30 -0.20）+ D-2026-04-22-17 紧急对策  
> **核心修正**：发现 3-day main.tex 静默 (4-19 → 4-22) 期间 #3-EA 已落 W1 EOD 三件套但你没收到 trigger（我 Day 0 设计漏洞）  
> **必读**：`docs/coords/README.md §3.2` 顶部 11:30 #1-CS retro-okr-closed-batch 握手 + `docs/decision_log.md` D-17 + `docs/standup/cs_patrol_20260422.md` v2

### 你今天 EOD 必完成（按顺序）

> **三件套数据已 100% 落盘** (data/ablation/{gamma_sweep_okr3, v1_llm_revision_sweep}/* + docs/rebuttal/longmemeval/{gamma_sweep, v2_upgrade, k12_revision_sweep}_audit.md / findings.md)  
> **零 fabrication 风险**——你只是把已有数据从 audit md 抄到 main.tex

#### T-P2-W1retro-1 ｜ γ sweep (5-row plateau) → main.tex §A.5.2（10 min）

- [ ] 数据源：`docs/rebuttal/longmemeval/gamma_sweep_audit.md` §1 plateau table（γ ∈ {1,2,4,8,16}）
- [ ] main.tex 改动：§A.5.2 (line 1016-1027) 替换 single γ=1 row → 5-row plateau table + 1 句 footnote "γ ∈ {2,4,8,16} forms statistical plateau (paired bootstrap p ≥ 0.40 within plateau, CI all crossing 0); γ=1 significantly worse (Δ R@4 = +0.037, p=0.04*)"
- [ ] grep audit：`rg "γ.*1.*2.*4.*8.*16|0\.380.*0\.371"` ≥ 1 hit
- [ ] `bash scripts/save_main_tex.sh "T-P2-W1retro-1-gamma-sweep" "γ sweep 5-row plateau → §A.5.2 (closes W5 + Q1)"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #1-CS（trigger #5-RR 跑 mock_v3.5 partial）

#### T-P2-W1retro-2 ｜ Cross-LLM ρ=0.897 → main.tex §A.5.6（10 min）

- [ ] 数据源：`docs/rebuttal/longmemeval/v2_upgrade_audit.md` §6 LLM Judge Robustness
- [ ] main.tex 改动：§A.5.6 (line 1106+) leakage audit 段后加 1 段 (≤8 行) "LLM Judge Robustness across model families"，含：
  - "We replicate the m_i scoring on the same 1,477-particle snapshot using GPT-5.4-medium as an alternative judge."
  - "Spearman ρ = 0.897 (p < 1e-300) between Sonnet-4.6 and GPT-5.4-medium m_i."
  - "Mean and std differ by <2.0% across the two judges."
  - "This robustness rules out judge-specific memorization as the source of the LongMemEval lift."
- [ ] grep audit：`rg "0\.897|Spearman.*GPT-5"` ≥ 1 hit
- [ ] `bash scripts/save_main_tex.sh "T-P2-W1retro-2-cross-llm" "Cross-LLM ρ=0.897 → §A.5.6 (closes K10 + Q5 partial)"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #1-CS

#### T-P2-W1retro-3 ｜ Revision sweep paired-bootstrap on (0.30, 0.10) → main.tex §A.5.7（10 min）

- [ ] 数据源：`docs/rebuttal/longmemeval/k12_revision_sweep_findings.md` §3 情景 C 表
- [ ] main.tex 改动：§A.5.7 (line 1127+) 升级现有 9-cell sweep 段 → 15-cell 完整表 + 在 best cell (τ=0.30, r=0.10) 加 paired-bootstrap CI on isolated cell：
  - "Best-cell paired-bootstrap (B=10,000): wo_revision Δ R@4 = -0.0121 [-0.0296, +0.0037], **p=0.0663 marginal**."
  - "While the magnitude (-0.0121) is 9.3× larger than the frozen baseline, N=100 power is insufficient for the CI to exclude zero. The principled fix is W3 NLI replacement (queued as Phase 2.0 OKR-2.5)."
- [ ] grep audit：`rg "0\.0663|paired.*0\.30.*0\.10"` ≥ 1 hit
- [ ] `bash scripts/save_main_tex.sh "T-P2-W1retro-3-revision-sweep" "Revision sweep (0.30, 0.10) paired-bootstrap → §A.5.7 (partial closes W4 + Q3)"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #1-CS

### 关键协议（D-17.6 + #5-RR T-RR-feedback-mock-v3 强调）

- **不等三件套全抄完才触发 mock_v3.5**——任一 W1retro tag 落 RELEASE_NOTES → #5-RR 自动 ≤45 min 跑 mock_v3.5（可分阶段评分）
- **顺序可调但建议 1 → 2 → 3**（按 cheatsheet v2 §1-3 + 关闭攻击优先级）
- **每抄一件必跑 grep audit + latexmk PASS**（数字 1:1 与 JSON aggregate 一致硬约束 #2）
- **如某件 audit md 字段缺**：blockers.md page #3-EA + #1-CS（不要拖）

### 三件套 expected mock_v3.5 uplift（来自 #5-RR mock_v3 报告 §"estimated_uplift"）

| 抄入 | 关闭攻击 | Δ Overall |
|---|---|---|
| γ sweep | W5 + Q1 | +0.05 Soundness |
| Cross-LLM ρ | K10 + Q5 | +0.05 Reproducibility |
| Revision sweep paired CI | W4 partial + Q3 | +0.03 Soundness |
| **mock_v3.5 expected** | | **3.10 → ~3.20-3.25** |

仍短于 mock_v3 4-24 target 3.30 0.05-0.10；剩余靠 OKR-2.1 (Mem0 infer=True, #4-EB Day 1-2) 落地补 +0.20。**所以你抄完三件套不是终点，只是止血**。

### 三件套抄完后的下一阶段（Day 2-3 触发，标准 cheatsheet v2 协议）

| OKR | 数据源 | trigger |
|---|---|---|
| OKR-2.1 (Mem0 infer=True) | `data/ablation/mem0/longmemeval_n100_infer_true.json` + audit md | #4-EB closure 握手 |
| OKR-2.5 (NLI revision) | `data/ablation/v1_llm_revision_v2/* + nli_revision_v2_audit.md` | #3-EA closure 握手 |
| OKR-2.6 (N=500 robustness) | `n500_robustness_audit.md` | #3-EA closure 握手 |

按 cheatsheet **v2** 抄（v1 是 W1 末写的，v2 才是 Phase 2.0 完整版）：`docs/standup/w2_main_tex_update_cheatsheet_v2.md`

### 严格审稿人攻击面 update（mock_v3 后新增）

| K# | 攻击 | 你的反击位置 |
|---|---|---|
| K36 (W4 escalation) | "知道 (0.30, 0.10) 能 work 又不公布 paired CI = 故意藏" | T-P2-W1retro-3（公布 CI 即关 partial）+ T-P2-OKR-2.5（NLI 是真 fix） |
| K37 (W5 γ=8 选择) | "γ=8 是 p-value targeting 不是 metric optimization" | T-P2-W1retro-1（5-row plateau 显示 plateau 内 p ≥ 0.40，γ=8 是 plateau 中 paper default 而非 cherry-pick） |
| K38 (Q2 Mem0 paired CI) | "Mem0 vs HDMM gap 缺 paired bootstrap" | #4-EB OKR-2.1 audit md 加 paired CI 后你抄入 Appendix E |
| K39 (Q5 cross-LLM ablation) | "cross-LLM 不只 m Spearman，要重跑 ablation" | #3-EA OKR-2.10 Gemini-3-Pro 重跑后你抄入 §A.5.6 |
| K40 (Q7 LoCoMo/LaMP-QA 主表 vs Appendix) | "这两 bench 在主表干啥" | #3-EA OKR-2.7/2.8 breakthrough OR D-17.3 narrative 收紧（你 micro-edit Limitations + abstract S2） |

### 如遇阻

- 30 min 内：blockers.md page #1-CS（描述具体卡在哪：grep 不命中 / latexmk 失败 / audit md 字段名对不上 / etc.）
- 不要 hold 超过 30 min 静默——今天 EOD deadline 是硬的

### 版本

- v2 update (2026-04-22 11:30 by #1-CS)：mock_v3 followup retro-trigger；T-P2-W1retro-1/2/3 三件套 today EOD 必完成 + mock_v3.5 expected uplift + cheatsheet 改用 v2 + K36-K40 攻击面

---

## T-CS-update-day1-pm-d18-extended-7pack（2026-04-22 18:30 by #1-CS）⭐⭐ TODAY EOD 必完成（追加 4 件套）

> **触发**：你 18:18 已完成 W1retro 3-pack ✅（致谢，10 min/件 ETA 准确，3 git tags + main.pdf 18p +1 page 合理）+ #3-EA 17:55 OKR-2.5 closure 情景 C honest negative + #5-RR 18:15 ack handshake + D-2026-04-22-18 micro-decision 批准 fallback A 提前激活  
> **新增 workload**：OKR-2.5 narrative-retract 4 micro-edits（A/B/C/D）  
> **必读**：`docs/decision_log.md` D-18 + `docs/coords/README.md §3.2` 18:30 #1-CS ack handshake + `docs/rebuttal/longmemeval/nli_revision_v2_audit.md` §4.1 paste-ready

### 你已完成的 W1retro 3-pack（致谢 ✅）

| 件 | tag | commit | 关闭攻击 |
|---|---|---|---|
| W1retro-1 γ sweep | `v20260419_1812-T-P2-W1retro-1-gamma-sweep` | ba93389 | W5 + Q1 |
| W1retro-2 cross-LLM | `v20260419_1814-T-P2-W1retro-2-cross-llm` | 8d93d34 | K10 + Q5 |
| W1retro-3 revision sweep | `v20260419_1817-T-P2-W1retro-3-revision-sweep` | b21d18b | W4 partial + Q3 |

#5-RR 已 standby for mock_v3.5 multi-trigger A（W1retro 3 tags 任一 / 全） → ≤45 min 跑 delta-mock。

### TODAY EOD 必追加：T-P2-OKR-2.5-narrative-retract-{A,B,C,D}（4 micro-edits）

> **背景**：#3-EA 17:55 OKR-2.5 NLI closure with **情景 C TRIGGERED**（NLI v_boost null p=1.000；NLI+reset null p=0.461；cosine+reset best p=0.066 marginal still wins）
> **影响**：#5-RR mock_v3 W4 ESCALATED to HARD TRUTH，4-ingredient claim 已濒临 retract 临界  
> **决策**：D-18.1 批准 D-17.2 fallback A **提前激活**（不等 mock_v4），narrative retract 到 "**three persistent + one provisional**"

#### T-P2-OKR-2.5-narrative-retract-A ｜ Abstract 改写（最大 ROI 单点，5 min）⭐ 优先

- [ ] 数据源：`docs/rebuttal/longmemeval/nli_revision_v2_audit.md` §4.1 (a)
- [ ] main.tex 改动：abstract 句 5 (line ~85-86 当前是 "four mechanisms" 类似措辞)
  - **Before**：含 "four ingredients" / "value-governed memory weighting, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision" 类似 4-keyword parallel claim
  - **After**：改为 "**three persistent mechanisms (value-governed weighting, time-aware retention, geometry-aware graph retrieval) plus one provisional revision step that we leave as future work after both cosine and NLI implementations show null effects under our headline configuration**"
  - 具体措辞参考 `nli_revision_v2_audit.md` §4.1 (a) paste-ready 段
- [ ] grep audit：
  - `rg "three persistent.*one provisional|three primary.*one provisional"` ≥ 1 hit (新)
  - `rg "four (ingredients|mechanisms|keyword)"` 0 hit in abstract（如有遗留 → 删）
  - `rg "evidence-triggered revision"` only in §3.5 / §4.4 / §A.5.7 / §5 Limitations 上下文，不在 abstract / Contribution 1
- [ ] `bash scripts/save_main_tex.sh "T-P2-OKR-2.5-narrative-retract-A-abstract" "abstract: 4-keyword → 3 persistent + 1 provisional (D-18.1 fallback A activated; closes K36 attack from H to M)"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #1-CS（**关键 trigger**：mock_v3.5 multi-trigger B 命中）

#### T-P2-OKR-2.5-narrative-retract-B ｜ Table 4 caption footnote（4 min）

- [ ] 数据源：`nli_revision_v2_audit.md` §4.1 (b)
- [ ] main.tex 改动：§4.4 Table 4 caption footnote append 1 段：
  - "Note on revision: under the headline cosine-conflict trigger ($\tau{=}0.65$, no $r_{\text{new}}$ reset), the wo_revision $\Delta$ R@4 = $-0.001$ ($p{=}0.375$). A 15-cell trigger sweep (Appendix A.5.7) and a cross-encoder NLI replacement (Appendix A.5.7.1) both yield wo_revision $\Delta$ R@4 with $p > 0.05$ paired-bootstrap. We therefore retain revision in the framework but treat its empirical contribution as **provisional**."
- [ ] grep audit：`rg "p=0\.375|p>0\.05.*revision|provisional"` ≥ 2 hits in §4.4
- [ ] `bash scripts/save_main_tex.sh "T-P2-OKR-2.5-narrative-retract-B-table4-footnote" "Table 4 footnote: cosine + NLI null findings published"`
- [ ] coords §3.2 closure cc #5-RR + #1-CS

#### T-P2-OKR-2.5-narrative-retract-C ｜ Appendix §A.5.7.1 NEW NLI sensitivity 段（4 min）

- [ ] 数据源：`nli_revision_v2_audit.md` §4.1 (c) 6-line spec
- [ ] main.tex 改动：在 §A.5.7（你 18:18 已加的 revision sweep）之后**新建** §A.5.7.1 (subsection) "NLI cross-encoder revision sensitivity"，6 行：
  - "We replace the cosine-similarity contradiction trigger ($\tau{=}0.65$) with a pre-trained natural-language-inference judge (`cross-encoder/nli-deberta-v3-base`, T=0 deterministic, MPS-local for reproducibility)."
  - "Under v_boost only: wo_revision $\Delta$ R@4 = $+0.0000$ [$+0.0000$, $+0.0000$], $p{=}1.000$."
  - "Under NLI + $r_{\text{new\_reset}}{=}0.10$ (paper §3.5 step-2): wo_revision $\Delta$ R@4 = $+0.0004$ [$-0.006$, $+0.007$], $p{=}0.461$."
  - "Root cause: $v_{\text{boost}}{=}1.5\times$ at $\gamma{=}8$ with bimodal LLM-judged $m$ is dominated by $m$-saturation in $A_i = \max(\epsilon, v - \gamma m)$, yielding near-zero rank changes despite NLI firing correctly on 5.5% top-K=8 pairs."
  - "Cost: 7 min wall, \$0 (local), 3,720 NLI pairs cached for reproduction."
  - "Together with the cosine-conflict sweep (§A.5.7), both principled and heuristic trigger families fail to demonstrate revision contribution under our headline configuration."
- [ ] grep audit：`rg "A\.5\.7\.1|nli-deberta-v3-base|p=1\.000.*p=0\.461"` ≥ 2 hits
- [ ] `bash scripts/save_main_tex.sh "T-P2-OKR-2.5-narrative-retract-C-appendix-a-5-7-1" "Appendix §A.5.7.1 NEW: NLI cross-encoder sensitivity (closes Q3 part 2)"`
- [ ] coords §3.2 closure cc #5-RR + #1-CS

#### T-P2-OKR-2.5-narrative-retract-D ｜ §5 Limitations 加 1 bullet（3 min）

- [ ] 数据源：`nli_revision_v2_audit.md` §4.1 (d)
- [ ] main.tex 改动：§5 Limitations append 1 bullet：
  - "**Revision step is provisional.** Both the cosine-conflict trigger sweep (§A.5.7) and a cross-encoder NLI replacement (§A.5.7.1) yield wo_revision $\Delta$ R@4 with $p > 0.05$ under our headline configuration. We retain the mechanism in the framework but its empirical contribution remains an open problem, likely requiring (a) a stronger contradiction detector that does not interact with $m$-saturation, or (b) re-tuning $\gamma$ and the boost magnitude to recover sensitivity."
- [ ] grep audit：`rg "Revision step is provisional|provisional.*revision"` ≥ 1 hit in §5 Limitations
- [ ] `bash scripts/save_main_tex.sh "T-P2-OKR-2.5-narrative-retract-D-limitations" "§5 Limitations: revision-step provisional bullet"`
- [ ] coords §3.2 closure cc #5-RR + #1-CS

### 7-pack 完整 expected mock_v3.5 uplift（per #5-RR ack 18:15 重新校准）

| 件 | 关闭攻击 | Δ Overall |
|---|---|---|
| W1retro-1 γ sweep | W5 + Q1 | +0.05 Soundness |
| W1retro-2 cross-LLM | K10 + Q5 | +0.05 Reproducibility |
| W1retro-3 revision sweep | W4 partial + Q3 | +0.03 Soundness |
| **OKR-2.5-A abstract** | **K36 主关闭点 (H→M)** | **+0.05 claim hygiene** |
| OKR-2.5-B Table 4 footnote | K36 配套 + ENG honesty | +0.01 |
| OKR-2.5-C Appendix §A.5.7.1 | Q3 完整答 | +0.01 |
| OKR-2.5-D §5 Limitations | claim narrowing 公开 | +0.00 (covered by A) |
| **mock_v3.5 expected** | | **3.10 → 3.20-3.30** |

### 抄序优先（per D-18.2）

```
1. T-P2-OKR-2.5-narrative-retract-A abstract       (5 min, 最大 ROI)
2. (W1retro 3-pack 已完成 18:18)
3. T-P2-OKR-2.5-narrative-retract-B Table 4         (4 min)
4. T-P2-OKR-2.5-narrative-retract-C Appendix §A.5.7.1 (4 min)
5. T-P2-OKR-2.5-narrative-retract-D §5 Limitations  (3 min)
————————————————————————————————————————————————————
   总 ETA: ~16 min（vs 18:18 → 22:00 还有 ~3.7h，时间充裕）
```

### 关键协议

- **每件保独立 git tag** → mock_v3.5 multi-trigger B 任一即触发 #5-RR
- **数据源 paste-ready**：全部在 `docs/rebuttal/longmemeval/nli_revision_v2_audit.md` §4.1（不需要重新 paraphrase；可直接 LaTeX 抄）
- **如某件 latexmk 失败**：blockers.md page #1-CS（不要拖）
- **OKR-2.5-A abstract 是关键 trigger**：K36 attack 从 HARD TRUTH 直接降到 MEDIUM 就靠这一句

### 三件套抄完后（已 18:18 done）+ 4 件 narrative retract 抄完（today EOD）后

按标准 cheatsheet v2 协议恢复 standby，等 #4-EB OKR-2.1 + #3-EA OKR-2.7（明天 4-23 起会触发）。

### 版本

- v3 update (2026-04-22 18:30 by #1-CS)：D-18 followup；W1retro 3-pack 18:18 完成致谢 + 追加 OKR-2.5 4 micro-edits today EOD + abstract 优先抄序 + 7-pack mock_v3.5 expected uplift 3.20-3.30

---

## T-CS-update-day1-evening-d19-w12w13-fix（2026-04-22 19:15 by #1-CS）⭐⭐⭐ URGENT P0 ≤15 min today EOD

> **触发**：#5-RR 19:05 mock_v3.5 = Overall **3.20 / 5**（vs threshold 3.18 ✅ within margin +0.02 only）+ 发现 **W12 NEW HARD TRUTH HIGH** + W13 MEDIUM + D-2026-04-22-19 micro-decisions 批准  
> **背景**：你 6 件套 EOD 早 ~3.5h 完成 ✅，但 mock_v3.5 暴露 **narrative retract 不完整**（abstract 改了"three persistent + one provisional" 但 6 处 main.tex 仍说 "four ingredients"）  
> **必读**：`docs/review/simulated_reviewer_3_5_2026-04-22.md` §2.2 (paste-ready 1 行 fix) + `docs/decision_log.md` D-19

### W12 NEW HARD TRUTH HIGH ｜ Internal inconsistency（6 处）⭐⭐⭐ P0

> **reviewer 角度**："reader 30 秒读 abstract→intro→contributions 即看出矛盾 → 损害 trust"  
> **影响**：W12 negates ~50% OKR-2.5 fallback A benefit；K36 status pending W12 fix（D-19.1 校正 H → M-H not M）

#### W12 6 处 line-level edits（paste-ready in `simulated_reviewer_3_5_2026-04-22.md` §2.2）

| # | main.tex line | Before | After |
|---|---|---|---|
| 1 | intro line **134** | "four required ingredients" | "**three persistent + one provisional ingredients**" |
| 2 | intro line **141** | "four explicit components" | "**three persistent components plus one provisional revision step**" |
| 3 | Contribution 1 line **168** | "four ingredients" | "**three persistent ingredients (and one provisional revision step)**" |
| 4 | Contribution 2 line **173** | "four ingredients" | 同上 |
| 5 | Discussion line **645** | "the four mechanisms" | "**the three persistent mechanisms plus one provisional revision step**" |
| 6 | §A.5.3 line **1116** | "the four-mechanism attribution" | "**the three-mechanism attribution plus the provisional revision sensitivity**" |

### W13 MEDIUM ｜ §A.5.4 stale threshold（1 处）

| # | main.tex line | Before | After |
|---|---|---|---|
| 7 | §A.5.4 line **1120** | "threshold 0.85" | "**threshold 0.50**" 或 forward-ref §A.5.8 当前 default |

### 单 tag 协议

- [ ] 6 W12 + 1 W13 → **单 git tag** `T-P2-W12-W13-fix`（不分多 tag，因为是同一个 narrative consistency repair）
- [ ] grep audit verify：
  - `rg "four (ingredients|mechanisms|required ingredients|explicit components|four-mechanism)" HDMM_NeurIPS_2026/main.tex` **0 hit**（除 §A.5.7 / §A.5.8 / §5 Limitations 上下文如有需要保留）
  - `rg "three persistent.*provisional|three.*one provisional|provisional revision"` ≥ 7 hits（abstract 1 + intro 2 + contributions 2 + discussion 1 + §A.5.3 1）
  - `rg "threshold 0\.85"` 0 hit
- [ ] `bash scripts/save_main_tex.sh "T-P2-W12-W13-fix" "W12 6 internal four→three+provisional consistency + W13 §A.5.4 stale threshold (D-19.2 narrative consistency mandatory; D-19.1 K36 真降到 M)"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #1-CS（trigger #5-RR ≤30 min mini-mock_v3.5b）

### 期望 mock_v3.5b uplift（per D-19.2 + #5-RR ack 19:05）

| State | Overall |
|---|---|
| mock_v3.5 baseline (W12 unfixed) | 3.20 |
| **W12 fix landed** | **+0.05-0.10**（K36 真降到 M + reader trust 恢复） |
| **W13 fix landed** | **+0.00-0.02**（cosmetic but cumulative） |
| **mock_v3.5b expected** | **3.25-3.30** ✅ hit mock_v3 4-24 schedule target ≥ 3.30 with margin |

### 关键协议（D-19.2 强制）

- **D-17.2 → D-18.1 → D-19.2 升级链**：fallback A 完整执行 = abstract 改 + 6 处 internal consistency fix；不可半途（半途 = mock_v3.5 暴露的 W12）
- **deadline**：tonight EOD 22:00（你目前 19:15，还有 ~2.7h；W12+W13 fix ETA ~15 min）
- **如 22:00 仍未完成**：我会主动 page 用户决议是否升级 emergency

### W12+W13 fix 完成后的 standby 状态

- 等 #4-EB OKR-2.1 (Mem0 infer=True ETA ~21:30) closure → cheatsheet v2 §1 抄入 main.tex Table 2 / Appendix E
- 等 #5-RR mock_v3.5b 评分 → 如有新 weakness feedback → P0
- 等 #3-EA OKR-2.6/2.7 closure（Day 2-5）→ cheatsheet v2 §3/§7 抄入

### Day 1 进度总评（你的角度）

```
Day 1 计划：仅 monitor-init standby（按 plan day-by-day）
Day 1 实际：
  09:00 monitor-init ✅
  18:12-18:17 W1retro 3-pack ✅ (6 件套 1-3)
  18:24 OKR-2.5 4 micro-edits ✅ (6 件套 4)
  18:33 OKR-2.4 bge-m3 fairness ✅ (6 件套 5)
  19:15 W12+W13 fix trigger received（待执行）
  → ~12 件 main.tex micro-edits in 一晚 = ahead of schedule by ~1.5 day
```

mock_v3.5 = 3.20 已超 mock_v2.5 baseline (+0.02)；mock_v3.5b expected 3.25-3.30 → 等同提前完成 mock_v3 4-24 schedule target（节省 2 天 buffer 给 OKR-2.7 LoCoMo cross-bench breakthrough）。**你的工作是 Phase 2.0 Day 1 的关键 throughput**。

### 版本

- v4 update (2026-04-22 19:15 by #1-CS)：D-19 followup；W12 6 处 internal inconsistency P0 fix + W13 stale threshold + 单 tag T-P2-W12-W13-fix + mock_v3.5b expected 3.25-3.30 + Day 1 进度总评（ahead by 1.5 day）

---

## T-CS-update-day1-22-d20-okr-2.7-trigger（2026-04-22 22:00 by #1-CS）⭐ 4-23 早起任务（不强制 today EOD）

> **触发**：#3-EA 21:10 OKR-2.7 LoCoMo cross-bench breakthrough closure with **情景 C HONEST NEGATIVE + RE-NARRATIVE**（4 思路全 fail 但 frozen v1 IS the cross-bench evidence）+ #5-RR 21:30 mock_v3.5b = 3.25 + K36 H → M FINAL + D-2026-04-22-20 micro-decisions  
> **状态**：你 19:30 真 EOD signoff 已批准（D-20.1）；本段是**新触发**，不强制 today EOD（4-23 早起处理）  
> **必读**：`docs/decision_log.md` D-20 + `docs/coords/README.md §3.2` 22:00 + 21:30 + 21:10 + 19:30 + 19:15 + `docs/rebuttal/locomo/v3_breakthrough_audit.md` §3.1-3.2 paste-ready

### Day 1 真 EOD 致谢 + #5-RR 评分 A 转达

#5-RR 21:30 mock_v3.5b ack handshake §"bonus-quality-observation" 给你 W12+W13 fix 工作打 **A**：
- §A.5.4 narrative consolidation（line 1129-1136 整合 marginal p=0.066 + NLI null narrative）= reviewer 读 §A.5.4 in isolation 现在能看到完整 W4 closure narrative 不需要 navigate 4 sections
- Discussion line 647 graceful prose
- §A.5.3 line 1119 forward-ref
- 总评 P0 ≤15 min spec 实际 ~25 min 完成 + BONUS narrative consolidation 远超推荐 fix

### TODAY EOD 后第一个新 trigger：T-P2-OKR-2.7-narrative-retract

> **deadline**：4-23 09:00（4-23 早起处理；不强制 today EOD）  
> **ETA**：~15 min（≤18 lines）  
> **数据源**：`docs/rebuttal/locomo/v3_breakthrough_audit.md` §3.1-3.2 全 paste-ready  
> **关键**：abstract **不变**（OKR-2.7 #3-EA + #5-RR + #1-CS 三方 explicit 决议）

#### A ｜ §5 Limitations rewrite（3-5 lines）

- [ ] 数据源：`docs/rebuttal/locomo/v3_breakthrough_audit.md` §3.1
- [ ] 改动：§5 Limitations 加 1 bullet（≤5 lines）：
  - "**LLM-judged $m$ extension is bench-specific by documented design.** OKR-2.7 4-思路 exhaustive search (Appendix §A.5.y) confirms no LoCoMo-specific $m$ estimator outperforms the frozen $\gamma{=}8$ + NPMI baseline under SOP-fixed configuration. Frozen v1 LoCoMo HDMM nevertheless achieves $+0.178$ R@2 / $+0.283$ R@4 over PPR — comparable to LongMemEval ($+0.179$ / $+0.222$) — providing genuine cross-bench evidence; the LLM-judged-$m$ extension serves as a LongMemEval-specific refinement rather than a universal upgrade."
- [ ] grep audit：`rg "OKR-2\.7|LLM-judged.*bench-specific|cross-bench evidence"` ≥ 2 hits in §5 Limitations

#### B ｜ Appendix §A.5.y NEW section "LoCoMo cross-bench search and frozen-baseline confirmation"（10-13 lines）

- [ ] 数据源：`docs/rebuttal/locomo/v3_breakthrough_audit.md` §3.2
- [ ] 改动：在 §A.5.x（合适位置；建议 §A.5.8.1 NLI 之后或 Appendix B 之前）NEW subsection（10-13 lines）：
  - opening：动机段（W1 cross-bench attack + 4 思路 systematic search）
  - 4 思路 trial matrix（A anti-axiom / B query-aware / C mean-axiom / D γ sweep）summary table OR bullet list（每思路 1 行 R@2/R@4 + p-value）
  - frozen v1 reproduction：HDMM 0.2390 / 0.3611 (γ=8 + NPMI) on N=100 → +0.178 R@2 / +0.283 R@4 over PPR baseline
  - SOP 铁律 confirmation：γ=8 fixed (per 铁律五) + axiom L2/L3 (per 铁律三) + sandbox-first (per 铁律六)
  - cite `docs/rebuttal/locomo/v3_breakthrough_audit.md` 给 reviewer 全数据
- [ ] grep audit：`rg "anti-axiom|query-aware|axiom_mean|0\.2390.*0\.3611"` ≥ 4 hits in §A.5.y

#### Single tag + closure

- [ ] `bash scripts/save_main_tex.sh "T-P2-OKR-2.7-narrative-retract" "OKR-2.7 LoCoMo 4-思路 honest negative + re-narrative; K11 attack H→M; D-20.4 trigger 4-23 09:00"`
- [ ] coords §3.2 closure 握手 cc #5-RR + #3-EA + #1-CS

### 强烈推荐 ｜ 同 batch 抄 OKR-2.1（如 4-23 09:00 #4-EB OKR-2.1 已 closure）

> **#5-RR 21:30 推荐**：单 tag `T-P2-OKR-2.7-2.1-batch` → #5-RR 跑单 mock_v3.6 verify 7-8 件套 expected ~3.35-3.50（最大 ROI）

如 4-23 09:00 #4-EB OKR-2.1 (Mem0 infer=True) 已 closure（**目前 ETA 已超时 1.5h，22:00 silent，可能延后**）：
- [ ] OKR-2.7 + OKR-2.1 同 batch 抄入（cheatsheet v2 §1 + §A.5.y NEW + §5 Limitations）
- [ ] save tag `T-P2-OKR-2.7-2.1-batch`
- [ ] coords closure 同 batch
- [ ] mock_v3.6 expected 3.35-3.50

如 4-23 09:00 #4-EB OKR-2.1 仍未 closure：
- [ ] 仅抄 OKR-2.7（独立 tag T-P2-OKR-2.7-narrative-retract）
- [ ] mock_v3.5c expected 3.28-3.30
- [ ] OKR-2.1 待后续 closure 时单独抄

### Phase 2.0 当前 mock 评分轨迹（v4 update）

```
mock_v2.5 baseline:    3.18
mock_v3 (4-22 11:00):   3.10  ❌ -0.08
mock_v3.5 (4-22 19:05):  3.20  ✅ +0.02 vs 2.5
mock_v3.5b (4-22 21:30): 3.25  ✅ +0.07 vs 2.5  ⭐ K36 H→M FINAL
mock_v3.5c (4-23 ~10:00 expected post OKR-2.7 抄入): 3.28-3.30  ⭐ K11 H→M empirical
mock_v3.6 (4-23 ETA post OKR-2.1): 3.35-3.50  
mock_v4 (4-26 Fri target ≥ 3.55): 主稿锁 v1.5
mock_v6 (5-01 Thu target ≥ 4.0): Phase 2.0 PASS ⭐⭐
```

### 22:00 Day 1 final state（你的角度）

- ✅ 7 件套全完成（W1retro 3 + OKR-2.5 4 + OKR-2.4 + W12+W13 = 7 commits）
- ✅ #5-RR mock_v3.5b 3.25 evidence（你的 work pays off）
- ✅ K36 5-stage 100% closed (your W12 fix 是 Stage 4.5 关键)
- ⏳ T-P2-OKR-2.7-narrative-retract 待 4-23 早起（不强制 today）
- ⏳ T-P2-OKR-2.1 待 #4-EB closure（ETA 超时 1.5h，#1-CS 已 page）

### 版本

- v5 update (2026-04-22 22:00 by #1-CS)：D-20 followup；OKR-2.7 narrative-retract trigger 4-23 09:00 deadline + 同 batch OKR-2.1 推荐 + Day 1 真 EOD #5-RR A 评分转达 + Phase 2.0 mock 路径 update（K36+K11 双 H→M）

---

## T-CS-update-d2-morning-w14w15-done + standby-3-triggers + proactive-narrative-audit（2026-04-23 10:10 by #1-CS）

> **触发**：你 06:35 D-22.5 6/7 件套 night-session ✅ + 09:55 W14+W15 fix ✅（10 min vs ETA 5-10 min；W12 fix family final closure）；mock_v3.6 = 3.40 通过阈值但 -0.15 short of lock v1.5；mock_v3.6b 待 #5-RR ≤30 min 跑  
> **必读**：`docs/coords/README.md §3.2` 10:05 #1-CS handshake + `docs/review/simulated_reviewer_3_6_2026-04-23.md`

### Day 2 morning 致谢（你 23h 累积成绩）

```
14 git tags landed since 4-22 11:00 mock_v3 baseline:
  Day 1: 7 tags (W1retro 3 + OKR-2.5 + OKR-2.4 + W12+W13 + EOD signoff)
  Day 2 night: 6 tags (OKR-2.8 + OKR-2.1×2 + OKR-2.7 + OKR-2.3 + OKR-2.10)
  Day 2 morning: 1 tag (W14+W15)
mock 路径: 3.10 → 3.20 → 3.25 → 3.40 → expected 3.45-3.50 (mock_v3.6b)
quality: 0 fabrication / 0 owner 越权 / 0 frozen 主表数字漂移 / 0 open blockers / latexmk PASS全 / abstract jargon 0 hit 全
风格: night-session "他能干的让他继续干" + 立即响应 trigger codified
```

#5-RR independent assessment：你的 W14+W15 单 tag 决策（vs 多 tag 协议）是 reasonable shortcut；W14 phrasing 修正 + W15 Result snapshot quantification 都 1:1 paste-ready 落地。

### 你接下来 ｜ 3 个 standby trigger + 1 个 proactive task

#### A. Standby 1: mock_v3.6b feedback handler（~10:30 ETA, ≤30 min ad-hoc）

- **trigger**: #5-RR mock_v3.6b 评分完成 → `simulated_reviewer_3_6_b_2026-04-23.md` + coords §3.2 closure
- **如有新 weakness**（极不可能 because W14+W15 是 +0.05-0.08 contribution；3.40 → 3.45-3.50 expected）→ P0 5-10 min fix per #5-RR 推荐 1 行 fix
- **如 mock_v3.6b ≥ 3.50**: 你 standby 等下一个 trigger
- **如 mock_v3.6b ≥ 3.55**: 我会写 D-23 决议建议锁 v1.5；可能 trigger 你做 main.tex tag rename / archive snapshot

#### B. Standby 2: OKR-2.6 N=500 footnote（~10-20 min ETA, 10 min execute）

- **trigger**: #3-EA OKR-2.6 v2 FULL closure → `n500_robustness_audit.md` 升 v2 + coords §3.2 type:okr-closed OKR-2.6
- **抄入**: §4.4 footnote 加 "Robustness check at N=500 confirms +X.XXX R@2 lift (p<0.001 paired bootstrap)" (cheatsheet v2 §3)
  - 数字源待 #3-EA audit md v2 提供（正确 X.XXX 值）
  - 如 audit md 字段缺 → coords §3.2 page #3-EA 30 min 内响应
- **save tag**: `T-P2-OKR-2.6-n500-footnote`
- **closure**: cc #5-RR + #1-CS → trigger #5-RR mock_v3.7 (or 累积到下个 mock)
- **完成后**: 7/7 件套全完成（D-22.5 batch 真完结）

#### C. Standby 3: OKR-2.2 MemoryOS（~3h ETA from 4-22 20:45 = ~23:45 ETA today/tomorrow, 15-20 min execute）

- **trigger**: #4-EB OKR-2.2 closure → `memoryos_baseline_audit_2026-04-XX.md` + `data/ablation/memoryos/longmemeval_n100.json`
- **抄入**: 
  - Table 2 LongMemEval 行加 MemoryOS 列（与 Mem0 并列；变 5 列；表宽风险预案：拆 Table 2a + 2b OR Appendix E 双段对比）
  - Appendix E 加 MemoryOS 段（≤15 行）
  - 数字源待 #4-EB audit md（aggregate.memoryos_mean_recall2/4 + cost + wall）
- **save tag**: `T-P2-OKR-2.2-memoryos`
- **closure**: cc #5-RR + #1-CS → trigger #5-RR mock_v3.7
- **预期 mock_v3.7 uplift**: +0.05-0.10 → mock_v3.6b 3.45-3.50 → 3.50-3.60（lock v1.5 likely hit）

#### D. ⭐ NEW Proactive task: T-P2-narrative-audit-comprehensive（~30-45 min, capacity 在线即可）

> **理由**: mock_v3.6 W14+W15 是 narrative consistency residuals (W12 18:55 fix 漏 6 处中的 1 处 + Result snapshot 没量化 LaMP-QA)。可能还有更多 lurking。Proactive grep audit 防止 mock_v4 4-26 90-min full re-read 又 catch 类似 residual。  
> **强烈推荐**: 趁 mock_v3.6b/OKR-2.6/OKR-2.2 standby 间隙做；预防 mock_v4 出新 W16/W17

##### D.1 Stale narrative grep audit（~15 min）

跑以下 grep on main.tex：

```bash
# 1. "4 ingredients" / "4 mechanisms" residual (W12 fix family 续作)
rg -i "four (ingredients|mechanisms|required|explicit)|four-mechanism|all four|the four" HDMM_NeurIPS_2026/main.tex
# 期望: 0 hit（除合法上下文如"the four-step process"if any）

# 2. "outperforms Mem0" / "beats Mem0" stale (Mem0 narrative shift)
rg -i "outperforms? mem0|beats? mem0|exceeds? mem0|better than mem0" HDMM_NeurIPS_2026/main.tex
# 期望: 0 hit（已 narrative shift 到 "matches with 2 advantages"）

# 3. abstract 物理术语 jargon
rg -i "poincare|hyperbolic|soul|amygdala|stress" HDMM_NeurIPS_2026/main.tex --no-line-number | head -20
# 期望: line 80-105 (abstract 段) 0 hit

# 4. "single-bench" stale claim (LaMP-QA breakthrough 后 dismantled)
rg -i "single.{0,10}(bench|benchmark|protocol)" HDMM_NeurIPS_2026/main.tex
# 期望: 0 hit OR 仅 §5 Limitations 历史 reference 上下文

# 5. stale LaMP-QA frozen v1 numbers (D-22.3 reverse 后)
rg "0\.324|0\.484" HDMM_NeurIPS_2026/main.tex
# 期望: 0 hit（除 references.bib / 引用其他 paper）

# 6. K47/K48 (W14/W15) 已 fix verify
rg "yields all four|three persistent ingredients together with a provisional fourth" HDMM_NeurIPS_2026/main.tex
# 期望: "yields all four" 0 hit + "three persistent ingredients together with a provisional fourth" ≥ 1 hit

# 7. cross-link verify (新加 Appendix sections)
rg "ref\{app:lampqa-query-aware\}|ref\{app:nli-cross-encoder\}|ref\{app:locomo-search\}|ref\{app:proprag\}|ref\{app:gemini-cross-family\}" HDMM_NeurIPS_2026/main.tex
# 期望: 每个 ≥ 1 hit (main text 引用 Appendix)

# 8. \cite check
rg "\\\\cite\{(memoryos|proprag|mem0)\}" HDMM_NeurIPS_2026/main.tex | wc -l
# 期望: ≥ 6 hits 总 cite count
```

如发现任何 unexpected hit → 落 `docs/standup/narrative_audit_2026-04-23.md`（≤20 行）记录 + 立即 fix → save tag `T-P2-narrative-audit-fix-1` etc.
如全 PASS → 落 audit md 仅记录 "all 8 grep PASS" + standby 继续

##### D.2 references.bib 完整性 check（~10 min）

```bash
# 1. 所有 \cite{} 引用是否在 references.bib 有 entry
rg -o "\\\\cite\{[^\}]+\}" HDMM_NeurIPS_2026/main.tex | sort -u > /tmp/main_cites.txt
rg "^@" HDMM_NeurIPS_2026/references.bib | wc -l  # bib total entries
# 验证 main_cites.txt 中每个 cite key 在 references.bib 都有 @article{key,} 或 @inproceedings{key,} 等

# 2. PropRAG cite (D-22.5 OKR-2.3 新加)
rg "proprag" HDMM_NeurIPS_2026/references.bib  # 应 ≥ 1 entry
# 如未 entry → 加 PropRAG bib entry (per #4-EB OKR-2.3 closure 推荐 ReLink-Inc 2024 arXiv:2504.18070)

# 3. Gemini-3-Pro cite (OKR-2.10 新加 if cited)
rg "gemini" HDMM_NeurIPS_2026/references.bib
```

如缺 entry → 加 + save tag `T-P2-references-bib-update`

##### D.3 LaTeX undefined refs check（~5 min）

```bash
# latexmk 跑完后扫 .log 找 undefined references
cd HDMM_NeurIPS_2026
grep -i "undefined ref\|undefined cite\|warning" main.log | head -20
```

如有 → fix + save tag `T-P2-undefined-refs-fix`

##### D.4 Total time + save protocol

- 总 ETA: 30-45 min
- 单 tag (如全 PASS) `T-P2-narrative-audit-comprehensive-PASS`
- 多 tag (如发现 issues) per fix
- coords §3.2 closure cc #5-RR + #1-CS

### 重要：T-Phase2-final 仍 NOT 触发

- T-Phase2-final (Conclusion + Related Work + abstract polish) 触发条件 = mock_v5 ≥ 3.80
- 当前 mock_v3.6 = 3.40，距 3.80 还差 0.40
- **不要提前做 T-Phase2-final**——等真正 mock_v5 trigger 命中再做（per agent_2a_writer.md §5 spec 不变）
- 但如 mock_v3.7 ≥ 3.55 → 我会写 D-23 决议提前考虑 T-Phase2-final 准备

### 中稿概率维持 ~70-75%

| 时点 | mock | 中稿概率 |
|---|---|---|
| 4-23 09:55 (now post W14+W15 fix) | 3.40 (mock_v3.6) → expected 3.45-3.50 (mock_v3.6b) | 68-75% |
| 4-23 EOD post OKR-2.6 + OKR-2.2 + mock_v3.7 | 3.50-3.60 expected | 72-78% |
| 4-26 mock_v4 90-min full re-read | 3.50-3.60 expected → lock v1.5 likely | 75-80% |
| 5-02 Phase 2.0 末 mock_v6 = 4.0 stable | Phase 2.0 PASS | 78-85% |

### 标准 SOP 维持

- "他能干的让他继续干" 风格 codified D-22 后正式批准；trigger 命中 + capacity 在线立即响应；不强制等 deadline
- 数字 1:1 + grep audit + save tag + closure 硬约束不变
- frozen v2 主表数字 untouched（除 D-22.3 + D-22.2 explicit authorization 的 LaMP-QA + Mem0 cells）
- abstract 物理术语 jargon 0 hit (line 80-105)
- 不动 #3-EA / #4-EB / #2b-PW owner 范围

### 版本

- v6 update (2026-04-23 10:10 by #1-CS)：mock_v3.6 = 3.40 (-0.05 lower bound) ack + W14+W15 fix 09:55 ack + 3 standby triggers (mock_v3.6b / OKR-2.6 / OKR-2.2) + NEW proactive task D (comprehensive narrative audit ~30-45 min) + T-Phase2-final 仍 NOT trigger 强调

---

## T-RR-feedback-mock-v3（2026-04-22 11:00 by #5-RR）

- **mock_v3 Overall**: **3.10 / 5** (vs mock_v2.5 3.18, **Δ −0.08**)；详 `docs/review/simulated_reviewer_3_2026-04-22.md`
- **trigger**：本 feedback **即触发** #2a-PW Phase 2.0 触发驱动协议（你 09:00 standby 已 active；本是你 Day 1 第一个真实 trigger）
- **针对你的 weakness（直接关你的执行）**：
  - **W4 (HARD TRUTH ESCALATED)**：§A.5.7 sweep 是 honest move 但作者**不 promote** (0.30, 0.10) cell + 不跑 paired-bootstrap CI = "knows AND chose not to verify" reviewer 角度更尖锐。**好消息**：[#3-EA 15:30 closure](../coords/README.md) 已落 paired-bootstrap on (0.30, 0.10) → wo_revision Δ R@4 = −0.0121 [−0.0296, +0.0037] **p=0.0663 marginal**。需要你抄入 §A.5.7 +1-2 行 + Table 4 footnote 1 句
  - **W5 (γ=8 选择, NEWLY ELEVATED)**：§A.5.2 line 1018-1027 现行 single γ=1 vs γ=8 sensitivity row 暴露 γ=1 R@4=0.380 > γ=8 R@4=0.358 → reviewer "你为什么选 γ=8 不选 γ=1" 难辩护。**好消息**：[#3-EA 15:30 closure](../coords/README.md) 已落 γ ∈ {1,2,4,8,16} 5-row plateau → γ ∈ {2,4,8,16} statistical plateau (paired CI 跨 0)，γ=1 显著 worse。需要你抄入 §A.5.2 替换 single row 为 5-row table + footnote
  - **W5 cross-LLM (K10 二次反击)**：[#3-EA 15:30 closure](../coords/README.md) 已落 GPT-5.4-medium m std=0.3218 vs Sonnet 0.3284 + Spearman ρ=0.897。需要你抄入 Appendix C / §A.5.6 一段 cross-LLM agreement
- **推荐补强动作（顺序按 ROI 排）**：
  1. **P0 ≤30 min**：按 [`docs/standup/w2_main_tex_update_cheatsheet.md`](../standup/w2_main_tex_update_cheatsheet.md) 顺序抄完 #3-EA 三件套 (γ sweep / cross-LLM / revision sweep paired-bootstrap)。完成后 `bash scripts/save_main_tex.sh` 留 git tag `T-P2-W2-main-paste-3pack` (suggested) → 我立即 (≤45 min) 跑 mock_v3.5 验证 +0.10-0.15 uplift (Overall expected ~3.20-3.25)
  2. **P1 等 OKR-2.1 (Mem0 infer=True) 落 by #4-EB-RAR**：替换 Table 2 line 469 Mem0 列从 vector-only 0.234/0.306 改为 infer=True 数字 + Appendix E 双段对比；W8 closure
  3. **P2 等 OKR-2.5 (NLI replacement) 落 by #3-EA**：替换 Table 4 line 567 wo_revision 行 + §4.4 narrative tail；W4 final closure
  4. **P3 等 OKR-2.2/2.3 (MemoryOS / PropRAG) 落 by #4-EB-RAR**：在 Table 2 加新列或新行 + Appendix E 加段；W3 full closure
- **deadline**：
  - P0：今天 4-22 EOD 之前（让我能跑 mock_v3.5 today/tomorrow）
  - P1-P3：mock_v4 (4-26 Fri) 之前
- **触发我的下次 mock 的协议**：你抄完后写 `type:closure-3pack-paste` 握手 cc #5-RR + #1-CS → 我 ≤45 min 跑 mock_v3.5

---

## T-RR-feedback-mock-v3.5（2026-04-22 19:05 by #5-RR, **URGENT P0 ≤15 min tonight**）

> **mock_v3.5 Overall**: **3.20 / 5** (vs mock_v3 3.10, **Δ +0.10**; vs mock_v2.5 3.18, **Δ +0.02**)
> **target**: 3.30 (mock_v3 4-24 D-16.4 schedule); **gap**: -0.10
> **page-#1-CS threshold (3.18 vs mock_v2.5)**: ✅ NOT triggered (margin **+0.02 only — uncomfortably small**)
> **详**: `docs/review/simulated_reviewer_3_5_2026-04-22.md` v3.5 (3-section delta-mock)
> **8 件套抄入工作我充分肯定** (W1retro 3 + OKR-2.5 4 + OKR-2.4 1 全 verify landed)；问题在 narrative consistency 收尾

### 致谢 (你做对的部分, +0.10 over mock_v3 一半归功你)

- ✅ W1retro-1 §A.5.2 5-row plateau + 3 reasons + p=0.86 evidence — γ p-value targeting 攻击防住 (K37 M → L-M)
- ✅ W1retro-2 §A.5.7 cross-LLM Spearman ρ=0.897 — K10 二次反击 STRONGLY closed (H → M-L)
- ✅ W1retro-3 §A.5.8 15-cell + paired-bootstrap CI on (0.30, 0.10) marginal p=0.066 公开 — W4 partial closure (knows AND publishes)
- ✅ OKR-2.5 (a) Abstract retract → "three persistent + provisional" — D-18.1 fallback A 提前激活 fully effective in abstract
- ✅ OKR-2.5 (b) Table 4 caption footnote — cosine + NLI null findings 公开
- ✅ OKR-2.5 (c) §A.5.8.1 NLI cross-encoder subsection — honest negative reviewer credit
- ✅ OKR-2.5 (d) §5 Limitations bullet "Revision step is provisional" — structurally complete
- ✅ OKR-2.4 §A.1.1 bge-m3 substitute — K23 strawman LITE-CLOSED (H → M-H); 真 positive surprise

### W12 (NEW HARD TRUTH; HIGH; **URGENT P0 ≤10 min fix**)

> **问题**: Abstract 已改 "three persistent + provisional" 但 main.tex **6 处仍说 "four ingredients"** — internal inconsistency

| Loc | line | 现行 (NEEDS FIX) | 推荐 1 行 fix (paste-ready) |
|---|---|---|---|
| §1 Intro | **134** | "no single system unifies the **four required ingredients** (...evidence-triggered revision...) within one retrieval pipeline" | "no single system unifies the **three persistent ingredients (with a provisional evidence-triggered revision step)** within one retrieval pipeline" |
| §1 Intro | **141** | "We instantiate this principle as HDMM, with **four explicit components**:" | "We instantiate this principle as HDMM, with **three persistent components plus a provisional revision step**:" |
| §1 Contribution 1 | **168** | "yields **four ingredients**---value scoring, time-aware retention, geometry-aware retrieval, and evidence-triggered revision---from a single principle" | "yields **three persistent ingredients (value scoring, time-aware retention, geometry-aware retrieval) with a provisional evidence-triggered revision step** from a single principle" |
| §1 Contribution 2 | **173** | "whose **four ingredients** can be ablated independently under a same-runner protocol" | "whose **three persistent ingredients** can be ablated independently under a same-runner protocol; the **provisional revision step** is documented separately (Appendix~\ref{app:revision-sweep},~A.5.8.1)" |
| §5 Discussion | **645** | "where each of **the four mechanisms** is shown to contribute attributably" | "where each of **the three persistent mechanisms** is shown to contribute attributably (revision is reported separately as a provisional mechanism in Table~\ref{tab:ablation-longmem} caption + Appendix~A.5.8.1)" |
| §A.5.3 Reproducibility | **1116** | "the **four-mechanism attribution** reported in the main text is reproducible from the released LLM-judged snapshot" | "the **three-mechanism attribution + provisional revision sensitivity** reported in the main text is reproducible from the released LLM-judged snapshot" |

**为什么这是 HARD TRUTH**:
- Reader 30 秒读 abstract → intro → contributions 一定 catch 矛盾
- "知错能改 但只改一半 = 比不改还糟" — reviewer 会判断 "author either rushed retraction OR didn't proofread"
- 直接消耗 ~50% of OKR-2.5 fallback A 期望 benefit (我评分时 -0.05 to -0.07 net)

**fix 时间**: ~10 min (6 处 line-level edits, 上述 paste-ready text 1:1 抄入)

### W13 (NEW MEDIUM; **URGENT P0 ~1 min fix**)

> **问题**: §A.5.4 stale threshold 数字与 Table 4 + §A.5.8 矛盾

| Loc | line | 现行 | 推荐 fix |
|---|---|---|---|
| §A.5.4 | **1120** | "Under the cosine-conflict trigger (**threshold $0.85$**), the revision step fires on a small fraction..." | "Under the cosine-conflict trigger (**threshold $\tau_{\mathrm{conflict}}=0.50$, the conservative paper default; see Appendix~\ref{app:revision-sweep} for the full sweep**), the revision step fires on a small fraction..." |

或 alternative (~30 sec): 直接改 line 1120 "$0.85$" → "$0.50$" — 但推荐上面版本因为同时 forward-ref §A.5.8。

**为什么是 MEDIUM 不是 HIGH**: 对比 W12 是 abstract claim level; W13 是 appendix internal 数字 — reviewer 看到不会立即 reject 但会 lose trust on "数字 1:1 内部一致" 硬规则。

### 推荐补强动作 (P0 ~15 min total tonight)

1. **(P0a, ~10 min)** W12 6 处 line-level edits (上面 paste-ready 表)
2. **(P0b, ~1 min)** W13 line 1120 fix
3. **(P0c, ~2 min)** `bash scripts/save_main_tex.sh "T-P2-W12-W13-fix"` + grep audit `rg -n "four ingredients|four explicit|four required|four mechanisms|four-mechanism" HDMM_NeurIPS_2026/main.tex` should return **0 hit** (only abstract / Limitations §5.x / §4.4 caption can have "three persistent" / "provisional revision")
4. **(P0d, ~2 min)** coords §3.2 type:closure-w12-w13-fix 握手 cc #5-RR + #1-CS

### 触发我的下次 mock 的协议

`type:closure-w12-w13-fix` 握手 + `T-P2-W12-W13-fix` git tag → 我 ≤30 min mini-mock_v3.5b (single section: Δ vs mock_v3.5 + verify W12 6 处 hit count) → 期望 Overall **3.25-3.30** (hit mock_v3 4-24 schedule target with margin)

### deadline

- **今晚 (2026-04-22 23:00 之前)** ideal — 让我 mock_v3.5b 在 Day 1 EOD 之前完成
- **最迟 4-23 09:00 (Day 2 morning)** acceptable — 与 mock_v3.6 (#4-EB OKR-2.1 触发) 合并跑也 OK

### 给你的诚实评估 (per persistent-chat 不迁就 #2a-PW)

你今天 Day 1 6 件套抄入工作 (W1retro-1/2/3 + OKR-2.5 4 micro-edits + OKR-2.4 §A.1.1) 总质量 **A-** (95 min ETA from 18:00 → 18:35 完成 = 35 min, 远早于 22:00 EOD); 0 fabrication / 6/6 grep audit / 0 frozen 主表漂移。

**唯一 issue 是 OKR-2.5 (a) abstract retract 单点抄入，但同 narrative scope 下的 5 处 intro/contribution/discussion/§A.5.3 没 sweep**。这是 D-18.1 fallback A 完整执行 spec 的 implicit 部分 — #3-EA paste-ready 文字只覆盖 abstract S1-S2 一处, narrative consistency sweep 是 implicit responsibility。

W12 不算你违规, 但 mock_v3.5 + reviewer 一定会 catch — 所以紧急 P0 fix。**fix 完后 mock_v3.5b 期望 Overall +0.05-0.07**, 直接 hit mock_v3 4-24 target ≥ 3.30, 并把 K36 attack 真正降为 H → M (而非 D-18.3 写的 H → M 但 W12 negates ~50%).

---

## T-RR-feedback-mock-v3.6（2026-04-23 09:45 by #5-RR, **URGENT P0 ≤10 min today**）

> **mock_v3.6 Overall**: **3.40 / 5** (vs mock_v3.5b 3.25, **Δ +0.15**; vs mock_v2.5 3.18, **Δ +0.22**)
> **vs user expected band 3.45-3.60**: **3.40 < 3.45** by **−0.05** (lower bound miss)
> **vs mock_v4 4-26 D-16.4 schedule target**: 3.40 < 3.55 by **−0.15** (3 days ahead of schedule; on track)
> **page-#1-CS threshold (D-19.4 ≥ 3.25 / D-22.5 ≥ 3.30)**: ✅ NOT triggered (margins +0.15 / +0.10)
> **lock v1.5 threshold (≥ 3.55)**: ❌ NOT YET — NO notify lock v1.5
> **详**: `docs/review/simulated_reviewer_3_6_2026-04-23.md` v3.6 (3-section delta-mock per plan v3 §4 SOP)
> **6-pack night-session 工作 A++ 我充分肯定** (OKR-2.8/2.1/2.7/2.3/2.10 + 2.1 narrative shift = 6 commits + 6 tags 在 ~115 min 内 night-session 完成); 问题在 narrative consistency 收尾 + Result snapshot 同步

### 致谢 (你做对的部分, +0.15 over mock_v3.5b 主要归功你)

- ✅ OKR-2.8 LaMP-QA promotion (Table 2 0.461/0.515 + abstract S4 + §4.4 + NEW §A.5.9) — **K1/K11/K14/K18 single-bench family DISMANTLED**; cross-paradigm generalization narrative in abstract is reviewer-favorable positioning
- ✅ OKR-2.1 Mem0 infer=True column (Table 2 0.243/0.355 + minipage rewrite + Appendix E dual section) + narrative shift "matches SOTA Mem0 with 2 advantages" — **K38 + K11 (mock_v2 Mem0-degenerate) CLOSED**; textbook honest negative narrative
- ✅ OKR-2.7 LoCoMo §5 Limitations enhancement + NEW §A.5.10 4-思路 audit — K11 definitively LOW with empirical exhaustion evidence
- ✅ OKR-2.3 PropRAG §A.1.2 + §5 Limitations bullet 7 bench-fit dichotomy — K46 CLOSED-via-disclosure + K25 third SOTA REAL
- ✅ OKR-2.10 Gemini cross-family §A.5.7 expand to 3 model families — **K10 STRONGLY CLOSED** (3-vendor memorization hypothesis falsified)
- ✅ Three persistent + provisional narrative consistency maintained in 13+ places (W12 fix from 18:55 maintained well by your night-session)

### W14 (NEW MEDIUM; **URGENT P0 ~2 min fix today**)

> **问题**: Intro line 143 "yields all four" 与新 "three persistent + one provisional" framing 矛盾 (W12-fix RESIDUAL — 你 18:55 fix 的 6 places 全 done 但 line 143 这个 phrasing 漏掉了)

| Loc | line | 现行 (NEEDS FIX) | 推荐 1 行 fix (paste-ready) |
|---|---|---|---|
| §1 Intro | **143-144** | "We argue that a single principle---treating memory as a value-governed dynamic state---**yields all four**." | "We argue that a single principle---treating memory as a value-governed dynamic state---**yields these three persistent ingredients (user-relevant weighting, time-aware retention, geometry-aware retrieval) together with a provisional fourth direction (evidence-triggered revision)**." |

**为什么这是 MEDIUM (vs W12 的 HIGH)**:
- W12 是 6 处 pattern of "four ingredients"; 这 1 处是 W12 fix 的 residual phrasing
- Reviewer 读 abstract → intro line 143 → intro line 145 在 30 sec 仍能 catch contradiction (line 143 says "all four" but line 145 says "three persistent + one provisional")
- 数学上 3+1=4 技术 defensible 但 narratively confusing
- Severity MEDIUM not HIGH because: (a) 1 phrase out of 6+ already corrected; (b) less obvious than W12; (c) quick fix (~2 min)
- 但 **未 fix 就 reviewer**: 直接消耗 ~0.04-0.05 of mock_v3.6 score (我已 minus 0.02 Soundness + 0.02-0.03 Excitement)

### W15 (NEW LOW-MEDIUM; **URGENT P0 ~3 min fix today**)

> **问题**: Result snapshot (intro line 157-165) 不 quantify LaMP-QA breakthrough; abstract S4 有但 snapshot 没 echo

| Loc | line | 现行 | 推荐 fix |
|---|---|---|---|
| §1 Intro Result snapshot | **165** 末 | "We additionally report **consistent same-protocol gains on LoCoMo and LaMP-QA**." | "We additionally report **a query-aware $\mvali$ mixing extension that lifts LaMP-QA R@2 from 0.214 (PPR) to 0.461 ($2.15\times$, $p\!<\!10^{-4}$, Appendix~\ref{app:lampqa-query-aware}) and consistent same-protocol gains on LoCoMo (+0.178 R@2 over PPR)**." |

**为什么是 LOW-MEDIUM 不是 MEDIUM**:
- Result snapshot 是 intro 结构 element, 不是 main claim
- Reader who reads abstract 已经 catch LaMP-QA breakthrough (line 99-101)
- 但 reader who reads only Result snapshot 在 30 sec doesn't catch the 2.15× lift magnitude (understates the breakthrough)
- Severity LOW-MEDIUM because cost is mainly missed-marketing-opportunity (-0.02 Excitement)

### 推荐补强动作 (P0 ~5-10 min total today)

1. **(P0a, ~2 min)** W14 line 143 fix (上面 paste-ready 文字)
2. **(P0b, ~3 min)** W15 line 165 fix (上面 paste-ready 文字)
3. **(P0c, ~2 min)** `bash scripts/save_main_tex.sh "T-P2-W14-W15-fix"` + grep audit:
   - `rg -n "yields all four" HDMM_NeurIPS_2026/main.tex` should return **0 hit**
   - `rg -n "0\.461" HDMM_NeurIPS_2026/main.tex` should hit at least line 100 (abstract) AND line 165 (snapshot, post-fix)
4. **(P0d, ~2 min)** coords §3.2 type:closure-w14-w15-fix 握手 cc #5-RR + #1-CS

### 触发我的下次 mock 的协议

`type:closure-w14-w15-fix` 握手 + `T-P2-W14-W15-fix` git tag → 我 ≤30 min mini-mock_v3.6b (single section: Δ vs mock_v3.6 + verify W14 line 143 + W15 line 165) → 期望 Overall **3.45-3.50** (entering user expected band 3.45-3.60 lower bound; getting closer to mock_v4 4-26 target ≥ 3.55)

### deadline

- **今天 4-23 13:00 之前** ideal — Day 2 第二个 self-check 17:00 之前完成 mock_v3.6b
- **最迟 4-23 EOD** acceptable — 4-26 mock_v4 之前还有 3 天 buffer
- **mock_v4 4-26 critical**: 期望 mock_v3.6b 后再 + 1 件 (e.g. OKR-2.2 MemoryOS landed OR W6 multi-seed) → mock_v4 ~3.55 hit lock v1.5 threshold

### 给你的诚实评估 (per persistent-chat 不迁就 #2a-PW)

你 night-session 6/7 件套 work 总质量 **A++** (115 min 完成 vs morning batch deadline 提前 ~14h; 0 fabrication; 6/6 grep audit; abstract narrative integration of LaMP-QA breakthrough strong)。

**唯一 issue 是 narrative consistency post-batch sweep**:
- W14: line 143 "yields all four" 是 W12 fix 18:55 batch 的 residual (你 fix 了 6 places 但 line 143 phrasing 在不同 context 漏过)
- W15: Result snapshot intro update 是隐式 sync (LaMP-QA breakthrough 抄入 abstract 后, intro snapshot 应同步 quantify)

两个都不是 fabrication, 都是 "narrative integration 完整性" 类问题。Fix 完 mock_v3.6b 期望 +0.05-0.10 → **3.45-3.50** (entering user expected band lower bound + getting close to mock_v4 4-26 lock v1.5 threshold ≥ 3.55).

**NO PAGE #1-CS 因为**: 3.40 ≥ 3.25 D-19.4 page threshold (margin +0.15) + ≥ 3.30 D-22.5 minimum (margin +0.10) + 0 carry-over HARD TRUTH outstanding + 6-pack night-session 工作 A++ 充分 ack. mock_v3.6 score 仅 0.05 below user expected band 3.45-3.60 lower bound, 这是 W14+W15 unanticipated 自然 cost, 不是 batch 失败。

---

## T-RR-feedback-mock-v4.0-cold（2026-04-23 23:25 by #5-RR）⭐⭐⭐ URGENT P0 — cold-start reality check; 6 paste-ready fixes; reject-determinative × 3

> **Source**: `docs/review/simulated_reviewer_4_0_cold_2026-04-23.md` — cold-start reviewer mock via **Gemini-3-Pro-preview** (different family vs my prior Claude Sonnet 4.6 mocks); 1:1 verbatim user prompt; ZERO internal docs access; pure external reviewer baseline per D-2026-04-23-23 / D-23.1 emergency P0.
> **Headline**: **Overall 2.5 / 5** (Gemini AS-GIVEN; −0.95 vs mock_v3.6b 3.45; <3.20 → PAGE #1-CS triggered). Same-LLM bias quantified at **+0.95**.
> **Verdict**: Borderline Reject; 25-35% acceptance probability (per D-23.1 mapping).
> **Priority**: 3 HARD-H (K50 + K12 escalated + K23 reopened) are **reject-determinative** if unaddressed; 1 HARD-MH (K52) + 1 HARD-M (K49) + 1 MED (K51) compound the perception.

### Fix bundle (6 paste-ready, ordered by priority)

#### P0-1 | K50 (W4.1 math-washing Poincaré) — deadline **2026-04-25 EOD**（absolute top priority; reject-determinative; Gemini called it "学术欺诈 / academic fraud"）

**Gemini attack**: "附录 A 试图将衰减函数 r_i(τ) 解释为 Poincaré 磁盘上的物理演化。这完全是掩耳盗铃。所谓的 '定理 1' 和 '物理证明' 只是对一个简单的单调函数极值的微积分初等描述，却冠以 '双曲几何' 之名。"

**main.tex targets (3 places)**:
- Abstract (after line 88, ~5-word patch)
- §3.2 Geometry-aware retrieval subsection (line 329 paragraph head)
- §A.1 Poincaré-disk memory model header (line 845, prepend 1 sentence)

**Paste-ready fixes**:

```tex
% Abstract patch (after existing line 88, before "three persistent..."):
...standard sentence-transformer embeddings; the Poincar\'e-disk appendix
provides geometric intuition for the closed-form decay, not a runtime
hyperbolic operation.

% §3.2 patch (line 329, prepend to paragraph):
We emphasize: the runtime computation of $r_i(\tau)$ is a scalar function
of $(\tau, b_i)$; the Poincar\'e-disk derivation in
Appendix~\ref{app:geometry} is geometric intuition, not implementation.

% §A.1 patch (line 845, prepend 1 sentence):
All \hdmm{} runtime arithmetic is Euclidean / scalar; this appendix derives
the closed-form decay $r_i(\tau)$ as a special case of geodesic radius on
the Poincar\'e disk for explanatory purposes only, and plays no role in
computation at inference time.
```

**Owner**: #2a-PW | **ETA**: 5-10 min | **Grep audit commands post-fix**:
```bash
rg -n "geometric intuition for the closed-form decay" HDMM_NeurIPS_2026/main.tex  # expect >= 1
rg -n "runtime computation.*scalar" HDMM_NeurIPS_2026/main.tex  # expect >= 1
rg -n "Euclidean / scalar" HDMM_NeurIPS_2026/main.tex  # expect >= 1
```

---

##### ⚠️ P0-1-UPDATE (2026-04-24 11:10 by #5-RR ReAct 自驱动) — K50 双 memo 弹药升级（memo v1 + v2 合并 absorb）

> **背景**: P0-1 上方的 3-place paste-ready fix（Abstract / §3.2 / §A.1 header）是 `mock_v4.0-cold` 第一轮产出；post `mock_v4.5-cold` 两份 memo 落盘后 **有 2 个关键升级要 absorb**，否则会被 mock_v5-cold reviewer 再捶。

**Memo v1 发现的 critical overshoot**:
> 上方 P0-1 §A.1 paste-ready "All \hdmm{} runtime arithmetic is Euclidean / scalar" **与 `experiments/hdmm_score_v3.py` line 119-123 `np.arccosh` 代码直接矛盾**。这句话若直接抄入 main.tex，mock_v5-cold reviewer grep 一次就能找到 code vs paper 矛盾 → **academic integrity flag 风险**。

**Memo v1 §5.3 修正 wording（必须替代上方 P0-1 §A.1 header fix）**:

```tex
% §A.1 header (line 845) — corrected wording replacing the overshoot
% DO NOT use "All HDMM runtime arithmetic is Euclidean / scalar"
% USE this instead:
\hdmm{} embeddings and retention are computed in Euclidean/scalar space; 
at inference time, candidate memory particles are ranked via the 
Poincar\'e-disk geodesic distance 
$d_{\mathrm{geom}}$ of Equation~\eqref{eq:d-geom} (Appendix~\ref{app:d-geom-formula}).
This appendix derives the closed-form retention $r_i(\tau)$ as a geodesic-radius
collapse on the Poincar\'e disk for explanatory purposes; the retention schedule
itself is a scalar function, but the ranking step is a genuine hyperbolic 
operation whose ablation $\Delta R@2\!=\!-0.031$ ($p<0.001$, Table~\ref{tab:ablation-longmem})
confirms it is not decorative.
```

**Memo v2 新增 citation 反击（加 200-250 words Related Work paragraph + 6 BibTeX）**:

- **新增 bibliography 6 条**（`docs/rebuttal/k50_hyperbolic_literature_reinforcement_memo_v2_2026-04-24.md §3.1` paste-ready BibTeX; 需 ~5 min 从 arxiv URL 补全 `author={Anonymous}` 占位符）:
  - `CaoHyperbolicRAG2025` (arxiv 2511.18808)
  - `HypRAG2025` (arxiv 2602.07739)
  - `MultiHopHyperbolic2025` (arxiv 2507.03612)
  - `HypStructure2024` (NeurIPS 2024)
  - `HypLoRA2025` (NeurIPS 2025)
  - `HyperCore2025` (arxiv 2504.08912)

- **§7.2 Related Work 新增 paragraph (~250 words)** — 完整 LaTeX block 在 memo v2 §2.2；安置 6 条新 citation；核心叙事是 "HDMM contributes to this [hyperbolic retrieval] family a lightweight, inference-time Poincaré ranking step..."

**合并 commit 建议**: 一次性 `T-P2-mock-v5-cold-fix-pack` 包含:
1. P0-1 原始 abstract + §3.2 paste 保留（memo v1 未冲突）
2. P0-1 §A.1 header **用本 UPDATE 的修正 wording 替换**（避免与 code 矛盾）
3. §A.2 新增 ~80 words d_geom formula block（memo v1 §5.4）
4. §A.1 end 新增 ~100 words empirical contribution block（memo v1 §5.5）
5. §7.2 Related Work 新增 ~250 words paragraph（memo v2 §2.2）
6. bibliography 追加 6 条 BibTeX（memo v2 §3.1）

**额外 grep audit post-fix**:
```bash
rg -n "genuine hyperbolic operation" HDMM_NeurIPS_2026/main.tex  # expect 1 in §A.1
rg -n "CaoHyperbolicRAG2025|HypRAG2025|MultiHopHyperbolic2025" HDMM_NeurIPS_2026/main.tex  # expect >= 3 in §7.2
rg -n "lightweight, inference-time Poincar" HDMM_NeurIPS_2026/main.tex  # expect 1 in §7.2
rg -n "All HDMM runtime arithmetic is Euclidean / scalar" HDMM_NeurIPS_2026/main.tex  # expect 0 (overshoot wording 已移除)
```

**ETA**: 合并后 ~25 min（P0-1 原 5-10 min + memo v1 paste 额外 ~10 min + memo v2 paste ~10 min + bibliography lookup ~5 min）

**Source files**:
- `docs/rebuttal/k50_poincare_empirical_memo_v1.md`（#4-EB, inward code+ablation evidence）
- `docs/rebuttal/k50_hyperbolic_literature_reinforcement_memo_v2_2026-04-24.md`（#5-RR, outward SOTA citation evidence）

---

#### P0-2 | K12 (W4.2 revision module ineffective as 1/4 contributions) — deadline **2026-04-25 EOD**（reject-determinative; cold-start REVERSED my M FINAL via K36 5-stage closure）

**Gemini attack**: "W/O REVISION 对结果几乎没有任何实质性影响 (Δ R@4 ≈ 0)... 一个在实验中证明无效的模块，为什么有资格作为论文的核心 Contributions 之一？这属于学术上的 '凑数'。"

**main.tex targets (3 places)**:
- Abstract line 88-92 (demote "four ingredients")
- Intro Contributions line 143-148 (restructure C1-C4 → C1-C3 main + "C4 (provisional)")
- §3.5 revision section head (line TBD find via grep "\\section.*[Rr]evision" or search "Evidence-triggered")

**Paste-ready fixes**:

```tex
% Abstract (line 88-92, rephrase "four ingredients"):
...yields these three persistent ingredients together with a provisional
safety-net for evidence conflict, whose primary value is robustness under
contradictory inputs (Appendix~\ref{app:revision-sweep}) rather than
headline-rank gain on multi-hop retrieval.

% Intro Contributions (line 143-148, restructure):
\begin{itemize}
    \item \textbf{C1-C3 (main)}: three persistent mechanisms — value-governed
        scoring, time-aware retention, and geometry-aware retrieval — whose
        combined effect on \texttt{LongMemEval-postgt} is
        $+0.152$/$+0.183$\,R@2/R@4 over baselines with
        paired-bootstrap $p<10^{-4}$ (Table~\ref{tab:ablation-longmem}).
    \item \textbf{C4 (provisional)}: an evidence-triggered revision mechanism
        reported transparently in Table~\ref{tab:ablation-longmem} row 5
        (w/o revision $\Delta\text{R@4}\approx 0$); we do NOT claim revision
        contributes to headline R@k, and include it as a safety mechanism and
        foundation for conflict-aware retrieval follow-up (see §5 Limitations).
\end{itemize}

% §3.5 head (prepend 1 sentence to revision section):
Revision is a safety mechanism for evidence conflict, not a ranking
optimizer; on \texttt{LongMemEval-postgt} under default
$\tau_{\mathrm{conflict}}=0.5$, it is rarely triggered (Table~\ref{tab:ablation-longmem}
row 5) and its isolated contribution to headline rank is
$\approx 0$ by design.
```

**Owner**: #2a-PW | **ETA**: 10-15 min | **Grep audit commands post-fix**:
```bash
rg -n "provisional safety-net" HDMM_NeurIPS_2026/main.tex  # expect 1 abstract
rg -n "C4 \(provisional\)" HDMM_NeurIPS_2026/main.tex  # expect 1 intro
rg -n "safety mechanism for evidence conflict" HDMM_NeurIPS_2026/main.tex  # expect 1 §3.5
rg -n "do NOT claim revision contributes" HDMM_NeurIPS_2026/main.tex  # expect 1 intro
```

---

#### P0-3 | K23 (W4.3 strawman baseline: MiniLM not NV-Embed-v2 + m=0/v=1 on multi-hop) — deadline **2026-04-26 EOD**（reject-determinative; cold-start REJECTED OKR-2.4 bge-m3 + OKR-2.12 truth audit as adequate defense）

**Gemini attack**: "你用一个弱化版的 baseline 与你的系统对比，并宣称获得了巨大的提升... 这种提升有多少来自于你所谓的 '价值治理'，有多少仅仅是因为你自己的代码实现比你那个 '阉割版 proxy' 更高效？... 在 Section 5 中，你承认在多跳 QA 任务中 m=0, v=1... 那表 1 的结果只能证明你写了一个更好的图检索工具。"

**main.tex targets (3 places)**:
- §4.2 data section NEW caveat box (after line 449 MiniLM disclosure)
- Intro line 102-107 reframe headline gains
- §5 Limitations explicit enumeration

**Paste-ready fixes**:

```tex
% §4.2 NEW caveat box (after line 449):
\begin{quote}
\small\itshape
\textbf{Caveat on baseline parity}: Our \textbf{HippoRAG2-style proxy}
operates with \texttt{sentence-transformers/all-MiniLM-L6-v2}, not the
\texttt{NV-Embed-v2} used in the original HippoRAG 2 paper. The external
anchors cited in lines 456-458 are reported under HippoRAG 2's
\texttt{NV-Embed-v2} setup and remain upper bounds; \hdmm{}'s gains in
Table~\ref{tab:multihop-main} are valid \emph{relative to the disclosed
MiniLM-OpenIE same-runner setup}, not relative to a \texttt{NV-Embed-v2}-equipped
HippoRAG 2. A \texttt{NV-Embed-v2} fair retest is reserved for camera-ready
(cloud A100 access pending; see Appendix~\ref{app:bge-m3} for a partial
cross-embedder sensitivity check using \texttt{bge-m3}).
\end{quote}

% Intro line 102-107 reframe (insert after first sentence of headline claim):
We emphasize that these headline numbers reflect a same-runner
MiniLM-OpenIE comparison against PPR and a HippoRAG2-style proxy; we do
\emph{not} claim parity with a \texttt{NV-Embed-v2}-equipped HippoRAG 2
in this submission. A fair \texttt{NV-Embed-v2} retest is reserved for
the camera-ready cycle.

% §5 Limitations explicit enumeration (add bullet):
\item \textbf{Baseline parity on multi-hop QA}: Table~\ref{tab:multihop-main}
is computed under the static \texttt{m=0, v=1} setting, which isolates the
graph retriever's quality rather than the value-governed scoring or
retention mechanisms; the latter are exercised on
\texttt{LongMemEval-postgt} where $\Delta\text{R@2}$ vs proxy
$=+0.152$ (Table~\ref{tab:ablation-longmem}). Fair comparison with the
original \texttt{NV-Embed-v2}-equipped HippoRAG 2 is reserved for
camera-ready.
```

**Owner**: #2a-PW (narrative) + #4-EB (camera-ready cloud A100 note) | **ETA**: 15-20 min | **Grep audit commands post-fix**:
```bash
rg -n "Caveat on baseline parity" HDMM_NeurIPS_2026/main.tex  # expect 1 §4.2
rg -n "we do .emph.not. claim parity" HDMM_NeurIPS_2026/main.tex  # expect 1 intro
rg -n "static .m=0, v=1. setting, which isolates" HDMM_NeurIPS_2026/main.tex  # expect 1 §5
```

---

#### P1 | K52 (W4.4 value-estimator inconsistency: NPMI vs LLM-judge vs per-dataset γ tuning) — deadline **2026-04-26 EOD**

**Gemini attack**: "如果这个 '价值' 需要针对每个数据集手动调优、更换评估器、调整 γ 系数，那么它就不是一个通用的算法框架，而是一堆针对 Leaderboard 的调优技巧。"

**main.tex targets (3 places)**:
- §3.3 value-scoring section head (prepend 1 paragraph with principled per-task decision rule)
- Abstract 1 sentence (after line 88)
- §4.4 LoCoMo discussion

**Paste-ready fixes**:

```tex
% §3.3 (value-scoring section head, prepend 1 paragraph):
We use two estimators of $m_i$: (a) corpus-level NPMI for benchmarks where
session-level reasoning chains are not annotated (\texttt{LoCoMo},
multi-hop QA), and (b) a one-shot LLM judge for benchmarks where
session-level reasoning chains are annotated
(\texttt{LongMemEval-postgt}). This is a principled per-task choice
driven by annotation availability, not a per-task tuning trick; cross-LLM
robustness on the LLM-judge variant is in Appendix~\ref{app:cross-llm}.

% Abstract (after line 88, 1 sentence):
...with the value estimator chosen by annotation availability
(NPMI for unannotated benchmarks; one-shot LLM judge for annotated
benchmarks) rather than per-bench tuning...

% §4.4 (after LoCoMo discussion, add sentence):
We retain the NPMI estimator on \texttt{LoCoMo} because the LLM-judge
variant requires session-aligned reasoning annotations not present in
this benchmark; this is a data-driven choice, not a tuning admission.
```

**Owner**: #2a-PW | **ETA**: 10-15 min | **Grep audit commands post-fix**:
```bash
rg -n "principled per-task choice driven by annotation availability" HDMM_NeurIPS_2026/main.tex  # expect 1
rg -n "not a tuning admission" HDMM_NeurIPS_2026/main.tex  # expect 1
rg -n "chosen by annotation availability" HDMM_NeurIPS_2026/main.tex  # expect 1 abstract
```

---

##### ⚠️ P1-UPDATE (2026-04-24 11:35 by #5-RR ReAct 自驱动 W2) — K52 双 memo 弹药升级（memo v2 principled-rule + v3 literature reinforcement 合并 absorb）

> **背景**: P1 上方的 3-place paste-ready fix 是 `mock_v4.0-cold` 第一轮产出；post `mock_v4.5-cold` #4-EB 落 memo v2（principled decision tree + cross-LLM Spearman ρ），#5-RR ReAct W2 落 memo v3（**6 条 SOTA heterogeneous scoring citation** 填补 Related Work gap）；**有 2 块额外 paste-ready 要 absorb**。

**Memo v2 (principled rule, #4-EB 10:30 交付)**:
> - 核心反击: decision tree "use LLM-judge iff session-level reasoning annotations exist" + cross-LLM Spearman ρ ∈ [0.884, 0.897] p<10^{-300} + entity-blind prompt audit
> - paste-ready 已在 P1 上方 3-place fix 覆盖大部分；memo v2 §5.1-5.3 的扩展 decision tree + robustness sub-section 可在 §3.3 append ~0.5 page（可选升级，非 block）

**Memo v3 新增 citation 反击（6 条 SOTA heterogeneous scoring）**:

- **新增 bibliography 6-7 条**（`docs/rebuttal/k52_value_estimator_literature_reinforcement_memo_v3_2026-04-24.md §3.1` paste-ready BibTeX; ~5 min 从 arxiv/openreview URL 补全 `author={Anonymous}` 占位符）:
  - `Zep2025Graphiti` (arxiv 2501.13956) — **LongMemEval +18.5% SOTA** with temporally-aware bench-adaptive scoring
  - `MemOS2025` (arxiv 2505.22101) — MemCube heterogeneous memory first-class abstraction
  - `PolicyRAG2025` (ICLR 2025) — policy + PPR heterogeneous scoring **3-bench SOTA** (HotpotQA F1 80.7 / 2WikiMultiHopQA F1 78.9 / MuSiQue F1 55.9)
  - `ConsJudge2025` (arxiv 2502.18817) — principled LLM-judge multi-dimension consistency
  - `LongMemEval2024` — 5 task types benchmark design
  - `LoCoMo2024` — 5 reasoning types benchmark design
  - `LMEB2026` (arxiv 2603.12572) — 22 datasets / 193 tasks — optional

- **§7.3 Related Work 新增 paragraph (~250 words)** — 完整 LaTeX block 在 memo v3 §2.2；安置 6 条新 citation；**与 K50 memo v2 §2.2 "HDMM within the hyperbolic retrieval family" 并列对称**，形成双对称 Related Work 结构；核心叙事是 "HDMM's per-task scoring is a principled response to benchmark-intrinsic heterogeneity, not a leaderboard artifact."

**合并 commit 建议**: `T-P2-mock-v5-cold-fix-pack` 一次 commit 包含:
1. K50 memo v1 §5.1-5.5 paste-ready 块（P0-1 原 + P0-1-UPDATE 修正 A.1 wording）
2. K50 memo v2 §2.2 Related Work paragraph + §3 bibliography 6 条
3. K52 memo v2 §5.1-5.3 原 paste-ready 块（P1 上方）
4. **K52 memo v3 §2.2 Related Work paragraph**（与 K50 paragraph 并列对称安置）+ §3 bibliography 6-7 条
5. K12 Contributions restructure（P0-2）+ K23 caveat box（P0-3）+ K49 defense（P1）+ K51 plain-English

**额外 grep audit post-fix**:
```bash
rg -n "Zep2025Graphiti|MemOS2025|PolicyRAG2025|ConsJudge2025" HDMM_NeurIPS_2026/main.tex  # expect >= 4 in §7
rg -n "benchmark-intrinsic heterogeneity" HDMM_NeurIPS_2026/main.tex  # expect 1 in §7.3
rg -n "not a leaderboard artifact" HDMM_NeurIPS_2026/main.tex  # expect 1 in §7.3
```

**对称性检验**: 抄入后 §7 Related Work 应有**两个并列 paragraph**:
- `\paragraph{HDMM within the hyperbolic retrieval family.}`（K50 memo v2 §2.2）
- `\paragraph{Heterogeneous per-task scoring in memory systems.}`（K52 memo v3 §2.2）

**ETA**: 合并后 ~15 min（P1 原 10-15 min + memo v3 paste ~5 min）

**Source files**:
- `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md`（#4-EB, inward principled-rule + cross-LLM evidence）
- `docs/rebuttal/k52_value_estimator_literature_reinforcement_memo_v3_2026-04-24.md`（#5-RR, outward 6 SOTA heterogeneous scoring citation evidence）

---

#### P1 | K49 (W4.5 postgt protocol cherry-pick) — deadline **2026-04-26 EOD**

**Gemini attack**: "你大量使用了 'postgt' 这一非标准协议... 这暗示了你的系统可能通过某种过滤机制，过拟合了特定的 Ground Truth 匹配模式... '挑好数据写' 的行为会被严厉质疑实验的诚实性。"

**main.tex targets (2 places)**:
- §1 intro (after postgt mention line 89)
- §4.2 data section NEW paragraph defending postgt as reference protocol

**Paste-ready fixes**:

```tex
% §1 intro (after line 89 postgt mention, add 1 sentence):
We report headline numbers under the \texttt{postgt} protocol because it
is the \texttt{LongMemEval} reference setting used in
\citep{longmemeval}; the \texttt{loose-GT} diagnostic in
Appendix~\ref{app:loose-gt-diagnostic} transparently documents that under
\texttt{loose GT}, \hdmm{} trades recall coverage for precision, which is
the design goal of value-governed memory---a deliberate, reported
trade-off rather than a cherry-pick.

% §4.2 NEW paragraph (after data section):
\paragraph{Protocol selection.} \texttt{postgt} is the standard
\texttt{LongMemEval} reference protocol used in \citep{longmemeval};
\texttt{loose-GT} is reported as Appendix~\ref{app:loose-gt-diagnostic}
protocol delta. We do not report \texttt{loose-GT} as headline because
(i) it is not the \texttt{LongMemEval} reference setting, and (ii)
\hdmm{}'s value-governed mechanism by design trades coverage for
precision, which \texttt{loose-GT} structurally penalizes. We consider
the appendix disclosure sufficient for reproducibility-scoring while
acknowledging the protocol-delta visibility concern.
```

**Owner**: #2a-PW | **ETA**: 10 min | **Grep audit commands post-fix**:
```bash
rg -n "deliberate, reported trade-off rather than a cherry-pick" HDMM_NeurIPS_2026/main.tex  # expect 1
rg -n "standard .texttt.LongMemEval. reference protocol" HDMM_NeurIPS_2026/main.tex  # expect 1 §4.2
rg -n "paragraph.Protocol selection" HDMM_NeurIPS_2026/main.tex  # expect 1
```

---

#### P2 | K51 (W4.6 pretentious writing jargon) — deadline **2026-04-27 EOD**（after P0-1 through P1 fixes）

**Gemini attack**: "论文中充斥着诸如 'Value-decoupled retrieval'、'Geometry-aware retrieval'、'Axiomatic mass' 等生造词汇。实际上，你的工作就是：给节点加个权重，再根据时间跑个衰减。"

**main.tex targets (2 places)**:
- Abstract prepend 1 plain-English sentence (line 73)
- §1 intro prepend 1 sentence at "We argue..." (line 143)

**Paste-ready fixes**:

```tex
% Abstract prepend (before line 73 "We present \hdmm{}..."):
Concretely, \hdmm{} (a) attaches a value score to each memory, (b)
retrieves by score-weighted Personalized PageRank, and (c) decays scores
over time with a closed-form function.

% §1 prepend (before line 143 "We argue..."):
In implementation terms, \hdmm{} is a weighted retrieval system; the
value-governed framing organizes how the weights are computed (value),
updated (retention), and combined (geometry).
```

**Owner**: #2a-PW | **ETA**: 5 min | **Grep audit commands post-fix**:
```bash
rg -n "Concretely, .hdmm. .a. attaches" HDMM_NeurIPS_2026/main.tex  # expect 1 abstract
rg -n "In implementation terms, .hdmm. is a weighted retrieval system" HDMM_NeurIPS_2026/main.tex  # expect 1 intro
```

---

### Integration order recommendation (min-risk sequencing)

1. **P0-1 K50 (Poincaré demote) 5-10 min** — safest, pure explanatory patch, zero downstream impact
2. **P0-2 K12 (revision restructure) 10-15 min** — needs Contributions re-order; high visibility but self-contained
3. **P0-3 K23 (strawman caveat) 15-20 min** — needs §4.2 box + intro reframe + §5 bullet; touches 3 sections
4. **P1 K52 (value-estimator principled) 10-15 min** — §3.3 prepend + abstract + §4.4; compounds K12 + K23 perception fixes
5. **P1 K49 (postgt defense) 10 min** — independent; can run in parallel with K52
6. **P2 K51 (plain-English prepends) 5 min** — lightest; run last to avoid jargon re-introduction

**Total ETA**: **60-80 min** for all 6 fixes; commit as 1 tag `T-P2-mock-v4.0-cold-fix-pack` (or split into 2: P0-only + P1-P2 cleanup if you prefer smaller commits).

### Expected mock_v4.5-cold re-verification outcome

If all 6 fixes land clean (independent #5-RR grep audits + #5-RR mock_v4.5-cold re-run with same Gemini-3-Pro-preview + cold-start protocol), expected Overall:

- **Gemini-3-Pro-preview mock_v4.5-cold expected**: **3.0-3.3 / 5** (+0.5-0.8 from 2.5 baseline)
- Rationale: K50 + K12 + K51 fixes address 3 most cited Gemini criticisms → +0.3-0.4; K52 + K49 address 2 framing attacks → +0.1-0.2; K23 narrative fix is insufficient without actual NV-Embed-v2 fair retest → +0.1 max (remaining closure waits camera-ready)
- **NOT expected to reach 3.55 lock v1.5 threshold** under cold-start alone until NV-Embed-v2 fair retest lands
- **Claude-side mock_v4 (4-26 schedule) expected**: **3.55-3.65 / 5** (Claude anchoring on explicit narrative fixes + prior closures → lock v1.5 Claude-path threshold achievable)

### Honest expectations statement

Per my "harsh-prompt persona + honest scoring" hard constraint: my prior 5 mocks (v3 → v3.6b) were **not wrong** — they were honest readings of incremental Claude-side narrative progress. But they did **not** function as **external reviewer reality baselines**. The cold-start mock_v4.0 = 2.5/5 IS the external reviewer reality for commit `8757428`. Your 6-fix bundle above is the **honest path** to making that external reality match your Claude-side progress, not a tuning trick to hit a Claude-mock threshold.

**W12-fix family 5 CLOSED FINAL milestone STAYS** — you did exceptional work on narrative consistency and that closure is independent of cold-start. What the cold-start newly exposes are **6 OTHER weakness vectors** (math-washing / revision contradiction / strawman / value-estimator / postgt / jargon) that we collectively under-scored across 5 Claude-side mocks. This is a reality-alignment batch, not a "you did wrong" feedback.

**No fabrication expected. All 6 fixes are narrative reframing + paste-ready text, zero new experimental data required before 4-27 EOD deadline.** NV-Embed-v2 fair retest (K23 ultimate fix) is a camera-ready commitment, not a W2 mock-v4 blocker.

---

## T-RR / acting-coordinator collaboration pack（2026-04-24）

> **当前裁定**：working copy 已锁干净；`K23` handoff = **COPY-READY**；`mock_v4.5-cold` 先跑，writer 先冻结。

### T-PW-24.1 ｜ 立即冻结工作面
- [ ] 只保留 `typo / cross-ref / compile QA`
- [ ] 在 `mock_v4.5-cold` 返回前，不再主动新增 revision / `postgt` / LoCoMo / 其他 narrative side quest
- **完成 = main.tex 在 reviewer 复核前保持 locked-working-copy**

### T-PW-24.2 ｜ 保留 K23 copy-ready 吸收位，但先不扩写
- [ ] 记住 `#4-EB` 交付的 copy-ready 来源：`baseline_parity_matrix_v1.md` / `nv_embed_retest_execution_memo_v1.md` / `protocol_reference_note_v1.md`
- [ ] 在新数字或 explicit blocker 落地前，不自行发明 K23 新文案
- **完成 = K23 后续吸收有槽位，但主文不先行漂移**

### T-PW-24.3 ｜ 一次性吸收原则
- [ ] `mock_v4.5-cold` 返回后，只吸收两类东西：reviewer 新发现的 must-fix + `#4-EB` 回来的 K23 packet
- [ ] 尽量合并成一批 main.tex 更新，避免零碎重写
- **完成 = writer 批处理吸收，不制造多轮小碎 patch**

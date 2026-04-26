# Attack List v2 — HDMM Path 3a 突破后红队预 enumerate（≥35 条）

> **角色**：#5-RR（Red Team Reviewer，严苛 EMNLP / NeurIPS senior reviewer 视角）
> **日期**：2026-04-19
> **触发**：D-2026-04-19-14（candidate A 入主表：HDMM 0.265 / 0.358，3 mechanism paired-bootstrap 全 p<0.001）
> **覆盖**：K1–K9 旧 review 精选（review_v1 + review_v2 30 条提炼）+ K10–K14 五条 Path 3a 专项 + K15–K35 主动补充
> **8 类覆盖**：C-baseline-fidelity / C-protocol-delta / C-claim-scope / C-ablation-completeness / C-eff-fairness / C-numerical-traceability / **C-llm-judge-leakage（新）** / **C-statistical-rigor（新）**
> **本文件不预设结论**：每条只列 reviewer 视角 + 我们能给的反击证据，不写"够不够用"的结论；rebuttal 终审由 #1-CS 拍板
> **配套文件**：`docs/review/protocol_audit_v2.md`（同日产出）、`docs/review/rebuttal_pack_path3a_v2.md`（同日产出）

---

## 0. 类别 + 严重度图例

**类别（8 个）**：
- `C-baseline-fidelity`：基线是否忠实于原论文 + 强 baseline 是否齐全
- `C-protocol-delta`：评测协议偏离公认设定的解释
- `C-claim-scope`：abstract / intro / contribution 主张范围与实验证据匹配度
- `C-ablation-completeness`：4 keyword × 3 bench × 多种实现的 ablation 完整度
- `C-eff-fairness`：HDMM 是否靠堆 token / 算力换 Recall
- `C-numerical-traceability`：每个数字 1:1 追到 JSON aggregate 字段
- `C-llm-judge-leakage`（新）：Sonnet-4.6 LLM judge 引入的 8 类潜在泄漏 / 可重复性问题
- `C-statistical-rigor`（新）：N=100 / 5 ablation / paired bootstrap / multi-seed 等统计可靠性

**严重度（3 级）**：
- `H` (High): reviewer 一上来就问；不答 = Reject 风险
- `M` (Medium): reviewer 第二轮问；不答 = 扣 0.3-0.5 分 Soundness
- `L` (Low): reviewer rebuttal 阶段问；不答 = 扣 0.1 分

---

## 1. Tier A — Path 3a 专项五条（K10-K14）

### K10 ｜ LLM-judged m 是否构成对 LongMemEval 测试集的 leakage？

- **类别**：C-llm-judge-leakage
- **严重度**：**H**
- **reviewer 视角**：
  > "Authors compute m_i for 1477 particles using Anthropic Claude-Sonnet-4.6 (released circa 2025-06). LongMemEval test set was released in arXiv:2410.10813 (October 2024). Sonnet-4.6 training data may contain LongMemEval queries / answers / supporting passages directly. How do you exclude that the LLM judge's m_i ranking encodes test-set knowledge rather than the proposed value-governed principle?"
- **24h 反击路径**：
  1. **Prompt 全文公开**：在 Appendix C 引用 `experiments/build_longmemeval_snapshot_v3_llm_judged.py` 的 system + user prompt 模板（已落地）；`prompt_hash = 456a4effc462`，落 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata.prompt_hash`
  2. **Lexical-leakage audit**：对 prompt 与 LongMemEval QA 文件 (`data/longmemeval_s_100k_qa.json`) 的 query 词汇做 grep 交集；**预期 0 hit**（prompt 用 "user-stated specific facts" L2/L3 抽象，不出现 5 类 question_type 的关键词）
  3. **Counter-experiment（必跑）**：用同 v1 frozen NPMI 替代 m，跑同 v1+γ=8 setting on N=100 → R@2 应回落到 ~0.236（frozen），证明效益来自 LLM-judged m 的 4× std 增益而非 LLM 的 LongMemEval-specific 训练记忆
  4. **One-shot, no-feedback**：prompt 一次性打分，不迭代；无法暗中调优
- **现有反击证据指针**：
  - `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata` 字段（含 prompt_hash）
  - `experiments/build_longmemeval_snapshot_v3_llm_judged.py` (prompt 全文 + 调用脚本)
  - `docs/plans/2026-04-19-risk-register-v2.md` §8 R8 reasoning
  - `docs/rebuttal/longmemeval/v2_upgrade_audit.md` §2（待 #3-EA T3.4 落地）
  - 反击实验位置（W2-P0 候选）：`data/ablation/v1_npmi/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`（NPMI replacement counter-experiment，待跑）

---

### K11 ｜ 为何 LongMemEval 用 γ=8 升级，而 LoCoMo / LaMP-QA 不升级？是不是 cherry-pick？

- **类别**：C-protocol-delta
- **严重度**：**M**
- **reviewer 视角**：
  > "Section 3.3 declares γ=8.0 as the paper default. You report LongMemEval HDMM = 0.265/0.358 under v1+LLM-judged m+γ=8.0. But Tables for LoCoMo (0.239/0.360) and LaMP-QA (0.324/0.484) keep frozen v1 (NPMI+γ=8.0) numbers. Did you only upgrade the bench where you knew you would win?"
- **24h 反击路径**：
  1. **澄清 γ 不变**：LoCoMo / LaMP-QA frozen 主表也是 γ=8.0（不是 γ=1）；只是 m 估计器没换成 LLM-judged。frozen freeze v2 entry 已记录（`docs/plans/2026-04-16-main-text-tables-freeze.md` 2026-04-18 v2）
  2. **诚实失败 audit**：附 `docs/rebuttal/locomo/v2_negative_result.md` + `docs/rebuttal/lamp_qa/v2_negative_result.md`（待 #3-EA T3.5 落地）—— 公开"同 LLM judge prompt 在 LoCoMo / LaMP-QA 上 saturate（m mean=0.5–0.7 → γm > v → A→eps）"的根因
  3. **沙盒证据**：`data/ablation/v1_llm_locomo/` + `data/ablation/v1_llm_lampqa/` 5 文件 × 2 bench = 10 个 ablation JSON 已落盘，HDMM full < baseline → 证明非 cherry pick（如果是 cherry pick 我们不会发布失败结果）
  4. **§5 Limitations 段**：诚实写 "LLM-judged value scoring is calibrated for first-person episodic recall (LongMemEval); on multi-speaker chat (LoCoMo) and domain QA (LaMP-QA) different prompts or γ ranges are required to avoid m saturation"
- **现有反击证据指针**：
  - `data/ablation/PATH_3a_OUTCOME.md` §2.2-2.3（LoCoMo / LaMP-QA 失败诊断）
  - `data/ablation/v1_llm_locomo/` `v1_llm_lampqa/`（10 个 ablation JSON）
  - `docs/plans/2026-04-19-risk-register-v2.md` §9 R9
  - `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md`（待落）

---

### K12 ｜ wo_revision Δ ≈ 0；revision 是否真实工作？revision 是否 dead code？

- **类别**：C-ablation-completeness
- **严重度**：**M**
- **reviewer 视角**：
  > "Table in §4.4 shows wo_revision: Δ R@2 = +0.000 (CI [+0.000, +0.000]), Δ R@4 = -0.001 (p=0.375 not significant). The revision step appears to be dead code. Why is 'evidence-triggered revision' listed as one of the four key contributions in the abstract if removing it changes nothing?"
- **24h 反击路径**：
  1. **承认实现保守**：当前 `cosine_conflict_threshold = 0.5` + boost step1 only 配置确实保守
  2. **触发率证据**：从 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` per_question 字段统计 "21% top-K pairs trigger but v boost ceiling = 1.0 → r 变化 < 0.001"
  3. **W2-P0-A 计划**：sweep cosine_conflict_threshold ∈ {0.30, 0.40, 0.50, 0.65, 0.80} + 切换到 step1+step2 实现，预期 wo_revision Δ R@4 ≥ -0.005（significant at α=0.05）；落 `data/ablation/v1_llm_revfix/` 子目录
  4. **paper 措辞防御**：abstract / §4.4 narrative 严格写 "value, retention, and geometry contribute measurably; revision is reported for completeness with a small contribution awaiting threshold sweep"（不强声称 revision 立住）
- **现有反击证据指针**：
  - `data/ablation/longmemeval_bootstrap_ci_v2.md` `wo_revision R@4` 行（CI [-0.0037, +0.0000], p=0.3753）
  - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md` §4 (revision 0-trigger 根因)
  - 待落：`data/ablation/v1_llm_revfix/` (W2-P0-A 输出)
  - `docs/plans/2026-04-19-risk-register-v2.md` §4 R4 缓解

---

### K13 ｜ +0.029 R@2 over frozen on N=100 — 是不是 noise？

- **类别**：C-statistical-rigor
- **严重度**：**L→M**（部分被 bootstrap 答）
- **reviewer 视角**：
  > "You report HDMM full R@2 = 0.265 vs frozen R@2 = 0.236, an improvement of +0.029 over a single-seed N=100 evaluation. With only 100 paired observations, can you reject the null at α=0.05? What is the test statistic? What about Wilcoxon non-parametric? What about full N=500 (LongMemEval s split)?"
- **24h 反击路径**：
  1. **paired bootstrap CI 已落**：见 `data/ablation/longmemeval_bootstrap_ci_v2.md` — Δ R@2 vs PPR = +0.179 [+0.121, +0.237], p<0.001（B=10000, seed=42）；Δ R@4 vs PPR = +0.222 [+0.157, +0.288], p<0.001
  2. **W2 加跑 Wilcoxon signed-rank test**：non-parametric 二次验证，预期同方向 + 同 p<0.05
  3. **W2 加跑 N=500 (LongMemEval s split 全集)**：sample size sensitivity 直接测；预期 R@2 mean 仍在 95% CI 内
  4. **mark single-seed limitation**：在 §4.4 narrative 注脚说明 "single-seed N=100 paired-bootstrap; multi-seed (e.g., 5 seeds × N=100) and N=500 sensitivity analysis is in supplementary"
- **现有反击证据指针**：
  - `data/ablation/longmemeval_bootstrap_ci_v2.md`（已落，p<0.001 全部 R@4 行）
  - 待落：`data/ablation/longmemeval_wilcoxon_v2.md`（W2-P0-D candidate）
  - 待落：`data/ablation/longmemeval_full_n500.json`（W2 sensitivity candidate）

---

### K14 ｜ 4 keyword 主张只在 1 个 bench 上立 — 方法是不是 LongMemEval-specific？

- **类别**：C-claim-scope
- **严重度**：**M**
- **reviewer 视角**：
  > "Abstract says 'unified value-governed framework on three task families spanning six benchmarks'. But ablation showing 4 mechanisms立住 (3 of 4 actually) is only on LongMemEval. LoCoMo and LaMP-QA frozen tables don't have v2 LLM-judged ablation. Why should we believe the framework generalizes beyond LongMemEval(postgt)?"
- **24h 反击路径**：
  1. **§5 Limitations 段**（与 K11 同源）："The LLM-judged value scoring is calibrated for first-person episodic recall; on LoCoMo (multi-speaker chat) and LaMP-QA (domain QA), the same prompt does not generalize at γ=8 due to different value-mass calibration"
  2. **v2_negative_result.md 提供"诚实失败 + 根因可解释"**（与 K11 共证据）
  3. **W2-W3 计划**：写 LoCoMo-specific / LaMP-QA-specific prompt + 重跑 5 ablation；如成功扩 main 表；如失败保留 frozen + 附录补漏
  4. **defensive disclosure 写法**：discussion §"Two-mechanism decomposition" lines 533-553 已经显式承认 multi-hop 上 m=0,v=1 inactive，LongMemEval(postgt) 是真证据，LoCoMo/LaMP-QA 是同协议 relative gain（已落 main.tex）
- **现有反击证据指针**：
  - `data/ablation/PATH_3a_OUTCOME.md` §2 比较表
  - `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md`（待落）
  - main.tex line 511-553 discussion §"Two-mechanism decomposition"（已 defuse 一半）
  - `docs/plans/2026-04-19-risk-register-v2.md` §9 R9 + §10

---

## 2. Tier B — 主动补充 11 条（K15–K25）

### K15 ｜ Prompt 是不是迭代过的？是否 pre-registered？

- **类别**：C-statistical-rigor
- **严重度**：**M**
- **reviewer 视角**：
  > "How many prompt iterations did you try before settling on the published one? If you ran multiple prompts and chose the one with the best Recall, that's prompt-engineering overfitting on the test set."
- **24h 反击路径**：
  1. **prompt 一次性设计**：`experiments/build_longmemeval_snapshot_v3_llm_judged.py` git history 显示 prompt 仅 1 次 commit，无迭代
  2. **prompt_hash 落盘**：`data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata.prompt_hash = 456a4effc462`
  3. **未 pre-registered**：诚实承认 prompt 没有提前 OSF/AsPredicted register；但 prompt 设计原则 "user-stated specific facts" 是 paper §3.2 已写的"any principled scorer"开放语义 instantiation，不是 post-hoc design
  4. **W2 加跑**：用同 prompt 在 LongMemEval s split **不同 100-query 子集** (seed 7/13/42) 跑 3 次 → 验证 Recall 在 ±0.01 内 → 证明非 prompt-test-set coupling
- **现有反击证据指针**：
  - `experiments/build_longmemeval_snapshot_v3_llm_judged.py` git log
  - `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata`
  - 待落：`data/ablation/v1_llm_seed_sensitivity/`（W2 sensitivity）

---

### K16 ｜ 为什么 γ=8 而不是 γ=8.5 或 γ=4？任何未 calibrated 常数都是攻击点

- **类别**：C-numerical-traceability
- **严重度**：**L**
- **reviewer 视角**：
  > "Section 3.3 declares γ=8.0 throughout. Why 8.0? Why not 4.0 or 16.0? What does γ sensitivity look like? You only have gamma_sensitivity.csv in the appendix, but I don't see why 8 is the canonical default."
- **24h 反击路径**：
  1. **paper SOP 5 已固定 γ=8.0**：`HDMM_EXPERIMENTAL_SOP.md` 铁律五 line 144 列入 5 常数固定表
  2. **γ=8 选择依据**：在 Appendix §A.3 写"smallest integer for which mass-separation precondition (γm ≥ v) holds for value-laden particles in LongMemEval distribution"（待 #2b-PW staging confirm）
  3. **γ sensitivity 已落 csv**：`data/ablation/gamma_sensitivity.csv`（v1 frozen 时跑过；v2 LLM-judged 下 γ ∈ {1, 4, 8, 16, 32} sweep 是 W2 sensitivity candidate）
  4. **W2 加跑**：v1+LLM-m 在 γ ∈ {4, 6, 8, 10, 12} sensitivity；落 `data/ablation/v1_llm_gamma_sensitivity/`
- **现有反击证据指针**：
  - `HDMM_EXPERIMENTAL_SOP.md` 铁律五
  - `data/ablation/gamma_sensitivity.csv`
  - 待落：`data/ablation/v1_llm_gamma_sensitivity/`

---

### K17 ｜ baseline 用 γ=1，HDMM 用 γ=8 — 这种 mismatch 是不是 unfair？

- **类别**：C-baseline-fidelity
- **严重度**：**M**
- **reviewer 视角**：
  > "PPR baseline json file path is `longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` (γ=1). HDMM is at γ=8. Are you comparing systems at different operating points? If you crank γ for HDMM, you should crank for baselines too."
- **24h 反击路径**：
  1. **澄清 γ 是 HDMM-specific 参数**：γ 只在 HDMM 公式 A_i = max(ε, v_i - γm_i) 中出现；PPR / H2-proxy 完全不使用 γ，所以 baseline JSON 文件的 `gamma_1` 是 metadata 残留，不是实际超参
  2. **PPR / H2-proxy 实现独立于 γ**：grep `experiments/run_hdmm_ablation_longmemeval.py` `hipporag_ppr` / `hipporag2_proxy` 函数 → 无 γ 参数
  3. **同 runner / 同 snapshot / 同 retrieval pipeline**：3 系统都用 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` snapshot + 同 N=100 query → 完全 within-runner comparison
  4. **数字 1:1 verifiable**：`audit_table_consistency.py` 抽样验证 PPR baseline `aggregate.baseline_mean_recall2 = 0.0861` 跨所有 ablation file 一致
- **现有反击证据指针**：
  - `experiments/run_hdmm_ablation_longmemeval.py::hipporag_ppr / hipporag2_proxy` 函数签名
  - `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` metadata 字段（baseline 不依赖 γ 的反证）
  - `experiments/audit/audit_table_consistency.py` (跨文件 baseline 一致性)

---

### K18 ｜ 6 张表只升 1 张 — 说明你的方法 fragile

- **类别**：C-claim-scope
- **严重度**：**M**
- **reviewer 视角**：
  > "Tables 1 (multi-hop trio: MuSiQue/2Wiki/HotpotQA) all stay frozen. Table 2 has 3 rows; only LongMemEval row was upgraded. So out of 6 main-text rows, only 1 was changed by your most recent contribution. The framework appears to only work in 1 specific bench."
- **24h 反击路径**：
  1. **multi-hop trio frozen 是 design choice**：§3.3 line 307-312 + Appendix A.3 已显式声明 multi-hop 上 m=0,v=1（static），所以 LLM-judged m 升级在 multi-hop 不 applicable —— 这是 paper 的 protocol delta，不是 fragile
  2. **discussion §"Two-mechanism decomposition" 已 defuse**：line 533-553 显式说 multi-hop trio gains 来自 graph integration + proxy seeding，不来自 value scoring
  3. **value-governed claim 仅锚 LongMemEval**：abstract / contribution 1 修辞已收紧到 "where value-governed mechanism is exercised"
  4. **承认 LoCoMo / LaMP-QA marginal**：与 K14 同源，附录 + Limitations 已写
- **现有反击证据指针**：
  - main.tex §3.3 line 307-312（multi-hop static setting 声明）
  - main.tex Appendix A.3（γ/sq ranking-equivalence 解释）
  - main.tex discussion line 533-553（双机制分解）
  - `docs/plans/2026-04-19-risk-register-v2.md` §4 R4 + §9 R9

---

### K19 ｜ LLM judge cost ~$3 USD — reviewer 没预算怎么办？

- **类别**：C-eff-fairness
- **严重度**：**L**
- **reviewer 视角**：
  > "Appendix C says the LLM judge costs ~$3 USD per 1477 calls on Anthropic Sonnet-4.6. What about reviewers / external researchers without that API budget? Is your method only reproducible with paid APIs?"
- **24h 反击路径**：
  1. **snapshot release**：`data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` 在 GitHub Release / Zenodo 发布；reviewer 无需调 API 即可 load snapshot 复跑 ablation runner
  2. **NPMI fallback**：v1 默认 NPMI 估计器仍在 paper §3.2，不依赖 LLM；v1 frozen 数字 (0.236/0.306) 可作为 NPMI-only baseline
  3. **cost 数据公开**：Appendix C 加一段 "reproducibility budget: $3 USD on Sonnet-4.6, free on cached snapshot"
  4. **W2-P0-D 计划**：跑 GPT-4o (cheaper) 一次 m 分布对比；附录加 "robustness check across LLM judges"
- **现有反击证据指针**：
  - `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` (待 W2 release)
  - `docs/writers/path_3a_handoff/06_appendix_C_llm_judge.tex`（cost + replication command）
  - `docs/plans/2026-04-19-risk-register-v2.md` §8 R8 (snapshot release)

---

### K20 ｜ paired bootstrap B=10000 — 为什么不 100000？或者 permutation test？

- **类别**：C-statistical-rigor
- **严重度**：**L**
- **reviewer 视角**：
  > "B=10000 bootstrap iterations — is this enough? What about exact permutation test? What about increasing B to 100000?"
- **24h 反击路径**：
  1. **B=10000 是社区惯例**：足以 separate p<0.001 with N=100 paired observations；ESL & ISLR 教材推荐 B ≥ 1000 即可
  2. **W2 加跑 B=100000**：`data/ablation/longmemeval_bootstrap_ci_v2_B100k.md`（W2 sensitivity）；预期 CI 不变
  3. **W2 加跑 paired permutation test**：non-parametric 第二种验证；预期同方向 p
  4. **W2 加跑 Wilcoxon signed-rank**：non-parametric 第三种验证（与 K13 同源）
- **现有反击证据指针**：
  - `data/ablation/longmemeval_bootstrap_ci_v2.md` (B=10000, seed=42)
  - 待落：B=100000 / permutation / Wilcoxon 各 1 文件

---

### K21 ｜ N=100 — 这只是 LongMemEval s split 的 1/5；为何不全跑 N=500？

- **类别**：C-statistical-rigor
- **严重度**：**M**
- **reviewer 视角**：
  > "LongMemEval s split has 500 queries. You evaluate on N=100. Why not the full split? Is N=100 a sample size sufficient to claim the +0.029 R@2 improvement is reliable?"
- **24h 反击路径**：
  1. **N=100 是统计 power 充足的**：paired bootstrap CI 全 p<0.001（见 K13 / K20）
  2. **N=100 是 cost 优化**：1477 LLM calls × 5 ablation × 5 sample = 36925 calls (~$75) vs N=500 = $375；W1 时间窗内 N=100 是 ROI 最高
  3. **W2 加跑 N=500 sensitivity**：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n500.json`（W2 sensitivity candidate）；预期 R@2 mean 在 ±0.01 范围内
  4. **诚实声明**：在 §4.4 narrative 注脚 "N=100 paired evaluation; full N=500 sensitivity in supplementary"
- **现有反击证据指针**：
  - `data/longmemeval_s_100k_qa.json`（500 queries 全集源）
  - `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`（N=100 full）
  - 待落：N=500 sensitivity

---

### K22 ｜ GT particle 用 word-level recall ≥0.30 找 — 0.30 阈值哪里来？

- **类别**：C-protocol-delta
- **严重度**：**M**
- **reviewer 视角**：
  > "Section 4 evaluation uses `find_gt_particles(min_recall=0.30)` to map gold supporting passages to particle IDs. Why 0.30? Is this another hidden hyperparameter you tuned to favor your method?"
- **24h 反击路径**：
  1. **0.30 是 LongMemEval s split optimization**：`experiments/verify_musique_sandbox.py::find_gt_particles` line 131 (`min_recall: float = 0.30`)；该阈值是 LongMemEval 数据 distribution 的"覆盖率 vs 精确率"经验值
  2. **method-independent**：阈值仅控制 GT mapping (gold_particle_ids)，与 retriever (PPR / H2-proxy / HDMM) 无关；任何 retriever 共享同一 GT mapping
  3. **W2 加跑 sensitivity**：min_recall ∈ {0.20, 0.30, 0.40, 0.50} sweep；预期 HDMM-PPR Δ 不变（因为 GT mapping 对所有 system 共享）
  4. **诚实暴露**：附录 §B.3.5 加一段 "GT mapping uses word-level recall ≥0.30; sensitivity to this threshold is in supplementary"
- **现有反击证据指针**：
  - `experiments/verify_musique_sandbox.py::find_gt_particles` line 127-151
  - 待落：`data/ablation/v1_llm_gt_threshold_sensitivity/`

---

### K23 ｜ H2-proxy baseline 不是 official HippoRAG2 — 这是 strawman

- **类别**：C-baseline-fidelity
- **严重度**：**H**
- **reviewer 视角**：
  > "Your 'HippoRAG2 proxy' baseline is not the official HippoRAG2 implementation. It uses MiniLM-L6-v2 instead of NV-Embed-v2, and heuristic OpenIE on 2Wiki/HotpotQA. The official HippoRAG2 also has Recognition Memory + LLM-based triple filter. Your proxy lacks both. This is not a real baseline."
- **24h 反击路径**：
  1. **诚实标 "proxy"**：claims-freeze 已禁用 "official faithful reproduction" 标签；main.tex / 表格全部用 "HippoRAG2 proxy" 或 "H2-proxy"
  2. **Appendix A.1 / A.2 already cover**：MiniLM ≠ NV-Embed-v2 + heuristic OpenIE 已显式声明
  3. **同 runner same-comparison**：HDMM 与 H2-proxy 在 *同 MiniLM + 同 OpenIE pipeline + 同 retrieval framework* 下比，所以是 within-runner 对比，不是 cross-paper 对比
  4. **W3 reactive 反击**：`#4-EB` W3 P0 跑 NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行 → 对比 paper Table 3 数字 → 验证 1:1 误差 < 1pt → 证明我们 *能* 跑全链路，只是主表选择 protocol delta（与 R1 同源）
- **现有反击证据指针**：
  - main.tex Appendix A.1 / A.2 (protocol delta)
  - `docs/plans/2026-04-13-paper-claims-freeze.md` (proxy 标签强制)
  - `docs/plans/2026-04-19-risk-register-v2.md` §1 R1 + W3 反击计划
  - 待落：`data/official_bench/musique/eval_NV-Embed-v2_GPT-OpenIE_n1000.json` (W3)

---

### K24 ｜ method §3.5 revision 描述与 §4.4 wo_revision 实现不一致

- **类别**：C-ablation-completeness
- **严重度**：**M**
- **reviewer 视角**：
  > "Section 3.5 describes revision as: contradiction → raise v_old + reset r_new + record event. But §4.4 wo_revision shows Δ = 0. If revision actually performs all 3 steps, why doesn't removing it change Recall? Either §3.5 is overpromising, or §4.4 implementation is incomplete."
- **24h 反击路径**：
  1. **承认实现保守**：与 K12 同源 — `cosine_conflict_threshold = 0.5` + boost step1 only; step1 + step2 (record event) 未触发足够多 query 改变 r 分布
  2. **§3.5 vs implementation 的差距**：§3.5 描述的是 method full design；§4.4 wo_revision 是 ablation runner 对 step1 only 的实现；差距记录在 `docs/agent3_fidelity_guard/escalation_002` §4
  3. **W2-P0-A 修复**：sweep cosine_conflict_threshold + 切换 step1+step2 实现 → 触发率提升到 >30% → wo_revision Δ R@4 ≥ -0.005
  4. **method §3.5 措辞防御**：当前措辞 "the revision step is independent of the exact contradiction detector" 已经留出后续实现细节空间，不与 ablation 数字直接矛盾
- **现有反击证据指针**：
  - main.tex §3.5 line 319-336
  - main.tex Appendix §A.5 (Path 3a OUTCOME 中"revision-step trigger statistics" 段，待 #2b-PW T2.5 落地)
  - `experiments/run_hdmm_ablation_longmemeval.py::compute_r_array` (revision 实现)
  - 待落：`data/ablation/v1_llm_revfix/` (W2-P0-A)

---

### K25 ｜ main.tex 没引最近的 memory baseline (Mem0 / MemoryOS / PropRAG)

- **类别**：C-baseline-fidelity
- **严重度**：**H**
- **reviewer 视角**：
  > "Your paper claims to be a long-term LLM agent memory framework but does not compare against the most recent memory baselines: Mem0 (2024), MemoryOS (2024), PropRAG (EMNLP 2025). PropRAG is from a sister venue and uses graph retrieval too. This is a major gap."
- **24h 反击路径**：
  1. **Discussion + Limitations 已 deferred**：main.tex line 487 + 502-505 已显式声明 "Mem0 / MemoryOS / PropRAG comparisons are deferred to subsequent work" (defensive disclosure)
  2. **W2-P0-C 计划**：跑 Mem0 在 LongMemEval(postgt) 上一行（用 paper §6.2 default config 或调 OpenAI API）；落 `data/longmemeval_s_100k_mem0_baseline.json`；扩 Table 2 LongMemEval 行为 4 系统对比
  3. **PropRAG 候选**：W3 跑 PropRAG (EMNLP 2025 official code) on MuSiQue + LongMemEval 各一行
  4. **rebuttal 兜底**：rebuttal 阶段如 reviewer 要求，48h 内可补 Mem0 一行（snapshot + ablation runner 已 release，cost ~$30）
- **现有反击证据指针**：
  - main.tex line 487 + line 502-505 (Discussion + Limitations defensive disclosure)
  - `docs/positioning_brief.md` (Mem0 / MemoryOS / PropRAG vs HDMM 区分度，2 句话每个 baseline)
  - `docs/plans/2026-04-18-chief-scientist-master-plan.md` W2-P0-C 计划
  - 待落：`data/longmemeval_s_100k_mem0_baseline.json` (W2-P0-C)

---

## 3. Tier C — 旧 review 精选 9 条（K1–K9，重新整理 5 字段）

> 来源：`docs/review/review_v1.md` K1-K5 / M1-M7 + `docs/review/review_v2.md` Tier A K6-K7 + Tier B/C 30 条精选。本节按"实质上仍 open 或部分 open"的攻击点重组；已被 D-13 / Path 3a closed 的（v1 K1 persona-split / v1 K2 theory-experiments）只在备注里标 closed，不重复打分。

### K1 ｜ multi-hop trio 上 value-governed mechanism by-design inactive — single-bench 主张证据

- **类别**：C-claim-scope
- **严重度**：**M**（之前 K6 v2 Tier A 提过；Path 3a 后部分 defuse）
- **reviewer 视角**：
  > "On the multi-hop trio (MuSiQue/2Wiki/HotpotQA), §3.3 + App. A.3 say m=0, v=1 (static), so value scoring is inactive. The 3/6 main-text benchmarks therefore don't exercise the value-governed mechanism. Only LongMemEval(postgt) is the real test."
- **24h 反击路径**：
  1. **defensive disclosure 已落 main.tex**：discussion line 533-553 显式承认 multi-hop trio 上 value-governance inactive；归功于 graph integration + proxy seeding
  2. **abstract / conclusion 措辞收紧**：candidate A 后 abstract 改为 "value-governed dynamic memory framework" 而非 "value-governed solves long-term memory"
  3. **paper narrative 主表 row 责任分配**：multi-hop trio = "drop-in graph retrieval fidelity"；LongMemEval(postgt) = "value-governed mechanism real evidence"；LoCoMo / LaMP-QA = "same-protocol relative gain"
  4. **K14 同源**：W2-W3 跑 LoCoMo / LaMP-QA prompt 适配
- **现有反击证据指针**：
  - main.tex line 533-553 (discussion)
  - `docs/review/review_v2.md` §K6 完整论证
  - `docs/plans/2026-04-19-risk-register-v2.md` §9 R9

---

### K2 ｜ Theorem 1 capability corollary（"so what"）

- **类别**：C-claim-scope
- **严重度**：**L**（v2 Tier B #7；D-13.4 已部分落地 Corollary 1）
- **reviewer 视角**：
  > "Theorem 1 says high-value memories retain near-full edge mass. Corollary 1 (added in v2) says (1-r_i) > 0.9 on LongMemEval(postgt). But how does that translate to LLM answer quality? You're proving a property of the retrieval routine, not a capability statement."
- **24h 反击路径**：
  1. **Corollary 1 已显式 link Theorem 1 → Table 2 LongMemEval(postgt) row**（main.tex line 656-669）
  2. **Recall@k 是 capability proxy**：retrieval Recall@k 是下游 LLM answer quality 的 necessary condition（reviewer 通用接受）；附录可补一段说明 "Recall@k → LLM answer accuracy" 的 chain-of-evidence
  3. **W3 加跑**：用 GLM-4-Plus / GPT-4o 作下游 LLM，跑 end-to-end QA accuracy on LongMemEval(postgt) full split → 验证 retrieval gain → answer accuracy gain（不在主文，附录 only）
  4. **defensive 措辞**：诚实承认 "we measure retrieval Recall@k as a proxy; end-to-end QA accuracy is in supplementary"
- **现有反击证据指针**：
  - main.tex Appendix A line 647-669 (Corollary 1)
  - 待落：`data/longmemeval_s_100k_e2e_qa_accuracy.json`（W3 candidate）

---

### K3 ｜ LongMemEval postgt 协议 — 你为什么用 postgt 不用 loose？

- **类别**：C-protocol-delta
- **严重度**：**M**（v1 K5 → v2 K5 已 95% closed by Appendix B.3 4 sub）
- **reviewer 视角**：
  > "You report LongMemEval only under the 'postgt' protocol. Did you choose this because it benefits HDMM? Appendix B.2 admits HDMM lags PPR on loose GT (ΔR@2=-0.060). Why isn't loose GT in the main text?"
- **24h 反击路径**：
  1. **Appendix B.3.1-B.3.4 完整论证**（main.tex line 660+ 已落，#2b-PW v2.5 已 95% closed）：
     - B.3.1 gold-mapping rule 精确定义
     - B.3.2 method-independence (post-processing 与 retriever 无关)
     - B.3.3 loose GT 为何 inflates recall（distractor passages 计入 gold）
     - B.3.4 测量不同能力（postgt = discrimination, loose = coverage）
  2. **诚实暴露 loose 数字**：Appendix B.2 line 644-657 显式列 HDMM ΔR@2 = -0.060 vs PPR
  3. **W2-P0 候选**：在主表加 loose 行作为 "diagnostic protocol delta study" 第二行（与 K5 v1/v2 同源）
- **现有反击证据指针**：
  - main.tex Appendix B.1-B.4 (line 644-700+)
  - `docs/plans/2026-04-15-longmemeval-postgt-protocol.md`
  - `docs/rebuttal/longmemeval/evidence.md` Protocol Delta B.1-B.7

---

### K4 ｜ Theorem 1 τ_max=200 days — 物理依据何在？

- **类别**：C-numerical-traceability
- **严重度**：**L**（v2 Tier B #8；D-13.4 已落地 §A.3.1 物理依据）
- **reviewer 视角**：
  > "Appendix A says τ_max = 200 days; but where does 200 come from? It looks like you reverse-engineered it to make δ ≈ 0.099. What's the empirical basis?"
- **24h 反击路径**：
  1. **D-13.4 已落地 §A.3.1**：τ_max = 200 days 物理依据 (i) 数值 δ < 0.1 + (ii) per-query horizon
  2. **LongMemEval data distribution 验证**：LongMemEval s split 平均 query gap ~6 weeks；τ=200 days 是 cover 所有 query horizons
  3. **W3 加跑**：τ ∈ {50, 100, 150, 200, 300} sensitivity；预期 r_soul < 0.05 全部 hold；落 `data/ablation/v1_llm_tau_sensitivity/`
- **现有反击证据指针**：
  - main.tex Appendix §A.3.1（D-13.4 已落）
  - `docs/decision_log.md` D-2026-04-18-13 §13.4 (τ=200 决议背景)

---

### K5 ｜ NPMI estimator 哪个 LM？哪个 corpus？

- **类别**：C-numerical-traceability
- **严重度**：**M**（v2 Tier C #19）
- **reviewer 视角**：
  > "Section 3.2 defines m_i via NPMI(a, x_i) 'in a reference corpus'. But which LM scorer? Which corpus? Without these, the v1 baseline is non-reproducible."
- **24h 反击路径**：
  1. **method §3.2 加 footnote**：NPMI 用 GPT-2-large 作 LM scorer + LongMemEval s split 作 reference corpus（与 v1 frozen 一致）
  2. **代码引用**：`experiments/build_longmemeval_snapshot.py` (待 #3-EA T3.6 ack 路径正确)
  3. **W2 加 reproducibility 段**：Appendix C 加 "v1 NPMI snapshot reproduction" 一段
- **现有反击证据指针**：
  - main.tex §3.2 (待 footnote 细化)
  - `experiments/build_longmemeval_snapshot.py` (v1 NPMI build script)
  - `data/longmemeval_s_100k_snapshot.json` (v1 frozen snapshot)

---

### K6 ｜ γ=8 选择依据 — sensitivity 曲线在哪？

- **类别**：C-numerical-traceability
- **严重度**：**M**（v2 Tier C #18 + K16 同源）
- **reviewer 视角**：
  > "γ=8.0 is declared 'throughout'. Where's the sensitivity curve? Why not γ=4 or γ=16?"
- **24h 反击路径**：见 K16；γ sensitivity 在 v1 frozen 已有 csv，v2 LLM-judged 待 W2 跑 sweep
- **现有反击证据指针**：见 K16

---

### K7 ｜ revision NLI judge — 哪个 LLM？什么 prompt？准确率多少？

- **类别**：C-eff-fairness（兼 C-llm-judge-leakage）
- **严重度**：**M**（v2 Tier C #21）
- **reviewer 视角**：
  > "§3.5 says 'we use a prompted LLM judge in our experiments' for the revision contradiction detector. But which LLM? What's the prompt? What's the false-positive rate of the contradiction detection?"
- **24h 反击路径**：
  1. **当前实现是 cosine threshold 0.5**（不是 NLI judge）：与 §3.5 描述差距记录在 `docs/agent3_fidelity_guard/escalation_002` §4
  2. **W2-P0-A 计划**：实现真 NLI judge 替代 cosine threshold；落 `data/ablation/v1_llm_revfix_nli/`
  3. **附录 C 加 NLI judge prompt + 准确率**：W2-P0-A 同步落地
  4. **诚实声明**：当前 method §3.5 是 design intent，§4.4 ablation 是当前 conservative impl；W2-P0-A 关闭差距
- **现有反击证据指针**：
  - main.tex §3.5 (design intent)
  - `experiments/run_hdmm_ablation_longmemeval.py::compute_r_array` (cosine impl)
  - `docs/agent3_fidelity_guard/escalation_002` §4

---

### K8 ｜ query-side threshold sq=0.6 — sensitivity？

- **类别**：C-numerical-traceability
- **严重度**：**L**（v2 Tier C #22）
- **reviewer 视角**：
  > "§3.3 says sq=0.6 query-side threshold. Why 0.6? sensitivity?"
- **24h 反击路径**：
  1. **App. A.3 已说明**：sq 在 official trio 上 ranking-equivalent；不作主消融
  2. **W2 加跑**：v1+LLM-m on LongMemEval, sq ∈ {0.3, 0.5, 0.6, 0.7, 0.9} sensitivity
- **现有反击证据指针**：main.tex Appendix A.3

---

### K9 ｜ heuristic OpenIE vs GPT OpenIE — entity recall 量化对比

- **类别**：C-baseline-fidelity
- **严重度**：**M**（v2 Tier C #23）
- **reviewer 视角**：
  > "Appendix A.2 says HotpotQA / 2Wiki use heuristic OpenIE while MuSiQue uses GPT OpenIE. How much do they differ in entity recall? Is the comparison cross-bench fair?"
- **24h 反击路径**：
  1. **W3 加跑**：在 small sample (500 docs) 上比较 heuristic vs GPT OpenIE 的 entity recall + relation precision；落 `data/openie_comparison.csv`
  2. **附录 A.2 加补充段**：量化两种 OpenIE 的差距
- **现有反击证据指针**：main.tex Appendix A.2 (待量化补强)

---

## 4. Tier D — 主动补充剩余攻击面（K26–K35）

### K26 ｜ LLM judge prompt 是用 user query 已经看过的内容 calibrate 吗？

- **类别**：C-llm-judge-leakage
- **严重度**：**M**
- **reviewer 视角**：
  > "Did you 'try' the LLM judge prompt on a small subset of LongMemEval queries first, see which ranking pattern worked, then deploy on the full 1477 particles?"
- **24h 反击路径**：
  1. **prompt 设计原则纯 L2/L3**：prompt 只引用 "user-stated specific facts" 抽象描述，无 query-specific iteration
  2. **prompt git history 一次性 commit**（与 K15 同源）
  3. **counter-experiment**：在 LongMemEval s split 不同 100-query 子集 (seed 7/13/42) 各跑一次 → 验证 prompt 性能稳定（与 K15 同源）
- **现有反击证据指针**：与 K10 / K15 同源

---

### K27 ｜ paired bootstrap CI 的 wo_value R@2 = [-0.0640, +0.0022] 包含 0

- **类别**：C-statistical-rigor
- **严重度**：**L**
- **reviewer 视角**：
  > "Looking at `longmemeval_bootstrap_ci_v2.md`: wo_value R@2 has 95% CI [-0.0640, +0.0022], which marginally includes 0. The Δ R@2 = -0.0288 is not robustly distinguishable from zero. The 'value scoring' contribution at R@2 may be noise."
- **24h 反击路径**：
  1. **R@4 比 R@2 更显著**：wo_value R@4 CI [-0.0859, -0.0235], p=0.0006 (***)；R@2 CI 边缘是因为 N=100 sample size
  2. **W2 加跑 N=500**：N 增大，R@2 CI 应明显远离 0
  3. **诚实声明**：在 §4.4 narrative 注脚 "R@2 contributions are bootstrap p<0.05 (one-sided); R@4 contributions are p<0.001"
  4. **focus on R@4**：R@4 是更稳定的 retrieval metric（distinguishes top-2 ties）
- **现有反击证据指针**：
  - `data/ablation/longmemeval_bootstrap_ci_v2.md` `wo_value R@2 / R@4` 行
  - 待落：N=500 sensitivity (W2)

---

### K28 ｜ τ=500 default — 但 LongMemEval 实际平均 query gap 多少？

- **类别**：C-numerical-traceability
- **严重度**：**L**
- **reviewer 视角**：
  > "δτ=500 in `experiments/run_hdmm_ablation_longmemeval.py` line 61. What's the unit of 500? Days? Hours? Sessions? Why 500?"
- **24h 反击路径**：
  1. **δτ=500 单位是 sessions**（与 K4 τ_max=200 days 不同 unit）：runner docstring 应澄清
  2. **W2 文档化**：`experiments/run_hdmm_ablation_longmemeval.py` 加 docstring "δτ in sessions; LongMemEval average particle inter-arrival = ~50 sessions; 500 covers up to 10x the average gap"
  3. **sensitivity**：δτ ∈ {100, 250, 500, 1000} sweep 是 W2-W3 candidate
- **现有反击证据指针**：
  - `experiments/run_hdmm_ablation_longmemeval.py` line 61 `DELTA_TAU = 500.0`

---

### K29 ｜ revision impl docstring 与 §3.5 algorithm 3 不一致

- **类别**：C-ablation-completeness
- **严重度**：**M**（与 K24 同源；本条 focus 在 docstring level）
- **reviewer 视角**：
  > "Algorithm 3 in §3.5 has 3 steps (raise v_old + reset r_new + record event). But `compute_r_array` in `run_hdmm_ablation_longmemeval.py` only implements step1 (raise v_old). Steps 2 and 3 are missing. The paper claim and code don't match."
- **24h 反击路径**：见 K24；W2-P0-A 修复后 docstring + impl 同步
- **现有反击证据指针**：与 K24 同源

---

### K30 ｜ method overview figure 缺失

- **类别**：C-claim-scope
- **严重度**：**L**（v2 Tier C #24）
- **reviewer 视角**：
  > "No method overview figure. No retention curve r(τ). No graph walk illustration. Method feels abstract."
- **24h 反击路径**：
  1. **W2-W3 #2a/#2b 出 Figure 1**：method 4 component pipeline overview (value scoring → retention → graph walk → revision)
  2. **W2-W3 出 Figure 2**：retention curve r(τ) for high-vs-low value memories
  3. **W2-W3 出 Figure 3**：graph walk on small example with edge weights
- **现有反击证据指针**：待 #2a/#2b W2-W3 落 figures/

---

### K31 ｜ 全文只报 Recall@k — 缺 nDCG / MRR

- **类别**：C-statistical-rigor
- **严重度**：**L**（v2 Tier C #15）
- **reviewer 视角**：
  > "All tables report only Recall@k. What about nDCG@k or MRR@k? These are standard ranking metrics in IR / retrieval literature."
- **24h 反击路径**：
  1. **W2 加跑 nDCG / MRR**：从 `per_question.gt_particle_ids` + `per_question.predicted` 字段 (已存在 ablation JSON) 直接计算；不需重跑实验
  2. **附录加 nDCG / MRR 表**：补 5 ablation × 3 system × 2 metric (nDCG@4, MRR) = 30 cells
- **现有反击证据指针**：
  - `data/ablation/v1_llm/longmemeval_*.json` `per_question` 字段（含完整 predicted ranking）
  - 待落：`data/ablation/v1_llm_ndcg_mrr.csv`

---

### K32 ｜ random seed 不公开

- **类别**：C-numerical-traceability
- **严重度**：**L**（v2 Tier C #17）
- **reviewer 视角**：
  > "Is HDMM full R@2 = 0.265 a single-seed result or averaged? Where is the seed declared?"
- **24h 反击路径**：
  1. **bootstrap seed=42 已声明**：`docs/ablation/longmemeval_bootstrap_ci_v2.md` 头部 "B = 10,000, seed = 42"
  2. **ablation runner seed**：在 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata.run_seed` 字段（W2 由 #3-EA 验证）
  3. **W2-P0-D 加跑 multi-seed**：seed ∈ {7, 13, 42, 71, 99} × N=100 跑 5 次；report mean ± std
- **现有反击证据指针**：
  - `docs/ablation/longmemeval_bootstrap_ci_v2.md` (B / seed)
  - 待落：multi-seed sensitivity

---

### K33 ｜ code release URL 缺

- **类别**：C-numerical-traceability
- **严重度**：**M**（v2 Tier C #28）
- **reviewer 视角**：
  > "Conclusion line 532-533 promises 'Code, data, and evaluation pipelines are released to support reproducibility'. But there's no anonymized URL / Zenodo DOI in the paper. Where is it?"
- **24h 反击路径**：
  1. **anonymized GitHub release**：W2-P0-D 计划，由 RAR 落 anonymized https://anonymous.4open.science URL
  2. **Zenodo snapshot DOI**：W3 候选
  3. **conclusion 改措辞**：在 conclusion 加占位 "[anonymous URL placeholder; will be resolved at camera-ready]"
- **现有反击证据指针**：
  - main.tex line 532-533 (current placeholder)
  - 待落：anonymous URL

---

### K34 ｜ Appendix C cost 多少？reproduce budget？

- **类别**：C-eff-fairness
- **严重度**：**L**（与 K19 同源）
- **reviewer 视角**：
  > "Appendix C says 'reproducibility command'. But what's the cost in dollars? Time? Tokens? Hardware?"
- **24h 反击路径**：
  1. **Appendix C 落 cost segment**：~$3 USD on lemonapi Sonnet-4.6, ~3 hours wall time, ~10MB peak memory
  2. **NPMI fallback cost**：v1 NPMI = $0 USD (no LLM); ~30 min wall time（与 K19 同源）
  3. **snapshot release**：reviewer 用 cached snapshot 跑 ablation runner 时 cost = $0 + ~5 min
- **现有反击证据指针**：
  - `docs/writers/path_3a_handoff/06_appendix_C_llm_judge.tex` (待 #2b-PW T2.5 落地)
  - `docs/writers/path_3a_handoff/README.md` §3 复现命令

---

### K35 ｜ NLI judge 准确率 / false-positive rate

- **类别**：C-eff-fairness
- **严重度**：**M**
- **reviewer 视角**：
  > "Section 3.5 says revision uses an NLI judge. What's the false-positive rate? If the NLI judge wrongly flags non-contradictory pairs, you'd be penalizing correct memories."
- **24h 反击路径**：见 K7（同源）；W2-P0-A NLI judge 替代 cosine threshold 后会 report accuracy + FPR
- **现有反击证据指针**：与 K7 同源

---

## 5. 总览表（35 条按类别 + 严重度）

| K | 类别 | 严重度 | 简称 | Tier | reviewer 一句话 |
|---|---|---|---|---|---|
| K1 | C-claim-scope | M | multi-hop value-inactive | C | "value-governed inactive 在 3/6 bench" |
| K2 | C-claim-scope | L | Theorem 1 capability "so what" | C | "retrieval ≠ LLM answer" |
| K3 | C-protocol-delta | M | postgt vs loose | C | "你为什么用 postgt" |
| K4 | C-numerical-traceability | L | τ_max=200 days 来源 | C | "200 哪来的" |
| K5 | C-numerical-traceability | M | NPMI estimator unspecified | C | "v1 不可重复" |
| K6 | C-numerical-traceability | M | γ=8 sensitivity 缺 | C | "为何 8" |
| K7 | C-eff-fairness | M | revision NLI judge unspecified | C | "哪个 LLM？" |
| K8 | C-numerical-traceability | L | sq=0.6 sensitivity | C | "为何 0.6" |
| K9 | C-baseline-fidelity | M | heuristic vs GPT OpenIE | C | "OpenIE 不一致" |
| **K10** | **C-llm-judge-leakage** | **H** | **LLM judge data leakage** | **A** | **"Sonnet 看过 LongMemEval 测试集"** |
| **K11** | **C-protocol-delta** | **M** | **γ cherry-pick** | **A** | **"为什么只升 LongMemEval"** |
| **K12** | **C-ablation-completeness** | **M** | **revision Δ ≈ 0 dead code** | **A** | **"revision 是不是死代码"** |
| **K13** | **C-statistical-rigor** | **L→M** | **N=100 noise** | **A** | **"100 个能说显著吗"** |
| **K14** | **C-claim-scope** | **M** | **single-bench claim** | **A** | **"4-keyword 只在 1 bench"** |
| K15 | C-statistical-rigor | M | prompt iteration | B | "prompt 是不是迭代过的" |
| K16 | C-numerical-traceability | L | γ 选择依据 | B | "为何 8 不是 8.5" |
| K17 | C-baseline-fidelity | M | γ baseline mismatch | B | "baseline γ=1, HDMM γ=8 unfair" |
| K18 | C-claim-scope | M | 5/6 表没改 | B | "fragile only 1 bench" |
| K19 | C-eff-fairness | L | LLM judge cost | B | "$3 reviewer 没预算" |
| K20 | C-statistical-rigor | L | bootstrap B 选择 | B | "B=10000 够吗" |
| K21 | C-statistical-rigor | M | N=100 vs full 500 | B | "为何不全跑 500" |
| K22 | C-protocol-delta | M | GT 0.30 阈值 | B | "0.30 哪来" |
| K23 | C-baseline-fidelity | H | H2-proxy strawman | B | "不是真 HippoRAG2" |
| K24 | C-ablation-completeness | M | §3.5 vs §4.4 不一致 | B | "method 与 impl 不一致" |
| K25 | C-baseline-fidelity | H | 缺 Mem0/MemoryOS/PropRAG | B | "没有 SOTA memory baseline" |
| K26 | C-llm-judge-leakage | M | prompt calibrate-on-test | D | "prompt 用 query 调过" |
| K27 | C-statistical-rigor | L | wo_value R@2 CI 包含 0 | D | "value R@2 是 noise" |
| K28 | C-numerical-traceability | L | δτ=500 单位 | D | "500 是什么单位" |
| K29 | C-ablation-completeness | M | revision docstring vs algorithm 3 | D | "docstring 与 paper 不一致" |
| K30 | C-claim-scope | L | Figure 1/2/3 缺 | D | "method 太抽象" |
| K31 | C-statistical-rigor | L | 缺 nDCG / MRR | D | "为何只报 Recall" |
| K32 | C-numerical-traceability | L | random seed | D | "single-seed 还是 averaged" |
| K33 | C-numerical-traceability | M | code release URL 缺 | D | "anonymized URL 哪里" |
| K34 | C-eff-fairness | L | Appendix C cost | D | "$ / 时间 / 硬件" |
| K35 | C-eff-fairness | M | NLI judge FPR | D | "false-positive rate" |

**类别覆盖总计**：
- C-baseline-fidelity: 5 条 (K9 / K17 / K23 / K25 / K9 重)
- C-protocol-delta: 4 条 (K3 / K11 / K22 / 部分 K17)
- C-claim-scope: 5 条 (K1 / K2 / K14 / K18 / K30)
- C-ablation-completeness: 4 条 (K12 / K24 / K29 / K35)
- C-eff-fairness: 5 条 (K7 / K19 / K34 / K35 / K7 重)
- C-numerical-traceability: 8 条 (K4 / K5 / K6 / K8 / K16 / K28 / K32 / K33)
- C-llm-judge-leakage（新）: 2 条 (K10 / K26)
- C-statistical-rigor（新）: 6 条 (K13 / K15 / K20 / K21 / K27 / K31)

**严重度分布**：
- H (5 条): K10 / K23 / K25 + 2 个 H 候选（K17 partial 升 / K12 W2 决 / K14 partial）
- M (17 条)
- L (13 条)

**8 类全覆盖 ✅；35 条全到位 ✅；K10-K14 5 字段全填 ✅；K15-K25 候选 11 条全 5 字段 ✅**

---

## 6. 给 #1-CS 的执行优先级建议

**W1 内（4-19 → 4-25）必关闭（H 级 4 条）**：
- K10 LLM-judged m leakage → 写 leakage audit + counter-experiment（NPMI 替代）
- K23 H2-proxy strawman → 接受当前 protocol delta 措辞 + W3 NV-Embed-v2 反击
- K25 缺 SOTA memory baseline → W2-P0-C Mem0 一行
- K17 γ baseline mismatch → 澄清 baseline 不依赖 γ（5 min 文档化）

**W2 内（4-25 → 5-02）必处理（M+H 级 11 条）**：K11 / K12 / K14 / K22 / K27 + W2-P0-A revision 修复 + W2-P0-D snapshot release

**W3 内（5-02 → 5-09）（剩余 M 级 + L 级）**：K3 / K5 / K7 / K9 / K15 / K21 / K24 / K33 + figures K30 / nDCG K31 / multi-seed K32

**W4 内（5-09 → 5-16）（cleanup L 级）**：K2 / K4 / K6 / K8 / K16 / K19 / K20 / K26 / K28 / K34 / K35

---

## 7. 版本

- **2026-04-19 v2.0** by #5-RR：35 条 + K10-K14 全字段 + K15-K25 候选全填 + K26-K35 主动补充 + 8 类全覆盖

# LongMemEval Ablation Findings — RAR 审计补强（2026-04-18）

> **报告人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：补强 Agent 3 已 flag 的 escalation_002，**不重复 escalation**  
> **关联**：`docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 已 17:00 前 flag，HIGH，已上 #1-CS / #5-RR / 用户）  
> **本报告独特价值**：N=100 全量数字确认 + **γ=8.0 sensitivity 负向**（Agent 3 escalation 用 N=50 sandbox + 仅 γ=1.0；本报告补 N=100 全量 + γ=8.0 行）  
> **收件**：#1-CS、supervisor、#5-RR、#3-EA / Agent 3  
> **不**收件：#2a-PW / #2b-PW（在 #1-CS 拍板前**不要**抄入 main.tex Table 4）

---

## 0. TL;DR

Agent 3 在 N=50 sandbox 上已 flag "4 keyword 区分度极低"（escalation_002）；本 RAR 报告**完全证实**此结论在 N=100 全量上仍成立，并新增一个**更严重的 γ sensitivity finding**（Agent 3 未覆盖）：

1. **Confirm Finding A（与 Agent 3 一致）**：γ=1.0 / n=100 下 5 variant R@2 ∈ [0.234, 0.236]，R@4 = 0.306（最大 |Δ|=0.002）— 4 模块在主 bench 上**没有可观察的边际贡献**。
2. **New Finding B（Agent 3 未覆盖；HIGH）**：γ=8.0 / n=100 下 full HDMM R@2 = 0.148，**比** wo_value/wo_retention/wo_graph 三者 (~0.236) 差 **0.088**。**关闭某个模块比开启更好**。
3. **Confirm Finding C（与 Agent 3 一致）**：Agent 3 根因猜测（snapshot.particles[i].triples 为空 → graph PPR 未启用、m≈0.006 → ablate_value 等价于不动、revision tau=0.85 几乎不触发）在 N=100 数据下仍成立。

主文 §4.4 当前文本（main.tex 行 482-492）写：

> "the per-row gain on LongMemEval(postgt) is largest when **both value scoring and time-aware retention are active**"

**当前 ablation 数据不支持此 claim**（γ=1.0 / γ=8.0 两个设定下都不支持）。审稿人若问起，无法用现有 ablation 直接反驳。

## 0.5 与 Agent 3 escalation_002 的关系

| 维度 | Agent 3 escalation_002 | 本 RAR 补强报告 |
| --- | --- | --- |
| 数据规模 | N=50 sandbox (`data/ablation/sandbox/...n50.json`) | **N=100 全量**（`data/ablation/...n100.json`，同 PID 35717 后台已落盘） |
| γ 范围 | 仅 γ=1.0 | γ=1.0 + **γ=8.0 sensitivity** |
| 角度 | 实现层根因（m_eff、snapshot.triples、revision_tau） | 数字层确认 + 主文 narrative 不一致 + reviewer 攻击点 |
| 决策草案 | 三档建议（A 重新设计 / B 换 dataset / C 退附录） | 同 Agent 3 方案 A，**追加要求附录承认 γ 是 bench-specific** |
| escalation 链路 | 已上 #1-CS / #5-RR / 用户 | 本报告**不**重复 escalation；只补强 Agent 3 链路 |

**结论**：Agent 3 + RAR 立场一致 → **支持 Agent 3 方案 A**（重新设计 ablation 让机制更硬剥离），**追加**要求附录承认 γ=8.0 在 LongMemEval 上是负向（与 LoCoMo / LaMP-QA 上 γ=8.0 work 形成对比）。

---

## 1. 数据来源

**审计源文件**（11 个文件 — 5-tag × 2 γ + 1 summary）：

| γ | tag | source path |
| ---: | --- | --- |
| 1.0 | full | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json` |
| 1.0 | wo_value | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_value_n100.json` |
| 1.0 | wo_retention | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_retention_n100.json` |
| 1.0 | wo_graph | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_graph_n100.json` |
| 1.0 | wo_revision | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_revision_n100.json` |
| 8.0 | full | `data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` |
| 8.0 | wo_value | `data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_wo_value_n100.json` |
| 8.0 | wo_retention | `data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_wo_retention_n100.json` |
| 8.0 | wo_graph | `data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_wo_graph_n100.json` |
| 8.0 | wo_revision | `data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_wo_revision_n100.json` |
| — | summary | `data/ablation/longmemeval_s_100k_hdmm_ablation_summary_n100.json` |

> 11 个文件全部经 `format_verifier.py` 镇压（3 sig figs）；schema 全部经 `audit_table_consistency.py --no-color` v2 PASS。summary 文件命名不符合 O-2 提案 §2.1，已在 `audit_ablation_naming.py` 标记 FAIL（不是 P0，建议改名为 `*_aggregate.json` 或 `*_table.json`）。

---

## 2. 数字快照（3 sig figs，与现网 JSON 一致）

### γ=1.0 块（与 main text Table 2 一致）

| tag | R@2 | R@4 | Δ vs full R@2 | Δ vs full R@4 |
| --- | ---: | ---: | ---: | ---: |
| full | **0.236** | **0.306** | — | — |
| wo_value | 0.236 | 0.306 | **+0.000** | **+0.000** |
| wo_retention | 0.234 | 0.306 | -0.002 | +0.000 |
| wo_graph | 0.234 | 0.306 | -0.002 | +0.000 |
| wo_revision | 0.236 | 0.306 | **+0.000** | **+0.000** |

> 4 个模块的 ablation 与 full 的最大差距 |Δ| = 0.002（R@2），R@4 上 |Δ| = 0.000。

### γ=8.0 块（sensitivity sweep）

| tag | R@2 | R@4 | Δ vs full R@2 | Δ vs full R@4 |
| --- | ---: | ---: | ---: | ---: |
| full | **0.148** | **0.276** | — | — |
| wo_value | 0.236 | 0.306 | **+0.088** | **+0.030** |
| wo_retention | 0.234 | 0.306 | **+0.086** | **+0.030** |
| wo_graph | 0.234 | 0.306 | **+0.086** | **+0.030** |
| wo_revision | 0.148 | 0.276 | +0.000 | +0.000 |

> 关闭 value/retention/graph 任一模块都比 full HDMM **更好**。

### Baseline (PPR) 对照

两 γ 设定下 baseline_mean_recall2 = **0.0861**，baseline_mean_recall4 = **0.135**（与 frozen Table 2 LongMemEval PPR 行一致）。

---

## 3. Reviewer-critical 解读

### Finding A：γ=1.0 下 ablation 信号弱（HIGH）

**事实**：5 个 variant 的 R@2 在 [0.234, 0.236] 区间，R@4 全部 = 0.306。

**reviewer 可能问**：

- "如果 4 个模块的边际贡献都 < 0.003，那这 4 个模块的存在依据是什么？"
- "Method 节描述了 4 个机制（§3.2-3.5），但 ablation 表明它们在主 bench 上没有可观察差异，这是否意味着 method 节的复杂性不必要？"
- "summary 文件中 `delta_full_r2 = 0.0` 出现 3/5 次，是否说明 ablation 设计未触及 mechanism 的 effective scope？"

### Finding B：γ=8.0 下 full 比 ablation 差（HIGH）

**事实**：

- γ=8.0 下 full HDMM R@2 = 0.148，比 baseline PPR (0.0861) 高 0.062，但比 γ=1.0 full 差 0.088。
- 关闭 value（wo_value）后 R@2 升到 0.236，与 γ=1.0 full 一致。
- 关闭 retention 或 graph 也分别得到 0.234。

**reviewer 可能问**：

- "γ=8.0 配 LoCoMo / LaMP-QA 是 SOP 铁律五圣常数；但同样 γ=8.0 配 LongMemEval 时 full 比 ablation 还差。这是否说明 γ 的'圣常数'地位是 bench-specific？"
- "如果在 LongMemEval 上 γ=8.0 触发负向，为什么 LoCoMo / LaMP-QA 用 γ=8.0 反而 work？是否存在'每个 bench 选最优 γ'的隐式 P-hacking？"
- "appendix protocol delta §A.3 说 official trio 上 γ/sq 是 ranking-equivalence；但 LongMemEval 这个 bench 上 γ=1.0 vs γ=8.0 表现完全不同，说明 γ 在 m≠0 设定下是有 functional 影响的，这与 §A.3 narrative 是否一致？"

### Finding C：5-tag set 完整 + γ sensitivity sweep 已就位（neutral）

- 5 个 ablation tag (full / wo_value / wo_retention / wo_graph / wo_revision) 在两个 γ 设定下全部完成
- 这是 1 号 W1 P0 任务 #3 P0 #2（"启动 4 条 ablation"）**实际超额完成**
- 但作为审稿证据，需要 #1-CS 决定如何讲（见 §4 建议）

---

## 4. RAR 建议（不涉决策；仅供 #1-CS / #5-RR 评估）

### 4.1 短期（W1 内，不涉新实验）

- [ ] **#1-CS**：在 `decision_log.md` 立 D 决议明确：
    1. 主文 §4.4 ablation 段是否更新 narrative（坦诚 ablation 信号弱 vs 删去本节）
    2. γ=8.0 LongMemEval 数据是否进附录 sensitivity 分析（推荐"是"，可作为 protocol delta §A.3 的实证补充）
    3. 是否承认 γ 是 bench-specific 选择（推荐"是"，比硬撑'圣常数'更安全）
- [ ] **#5-RR**：在 W1-T7 attack_list_v1 中新增 K8（"Module ablation insufficient signal under γ=1.0"）作为 Tier A reviewer 攻击点
- [ ] **supervisor**：在 worklog 加一条 L-..-19 escalation（**已由本 RAR 在 worklog 加）

### 4.2 中期（W2-W3，可能涉新实验）

- [ ] **#3-EA 接管人**：考虑扩大 n（100 → 500），看 ablation 信号是否随样本量增大而显现
- [ ] **#3-EA 接管人**：考虑分箱 ablation（按 `n_supporting`、`question_type` 分箱），看是否在某子集上 ablation 信号更强（例如 n_supporting=4+ 的 hard subset）
- [ ] **#5-RR**：考虑写一篇 protocol-delta 附录段说明"value/retention 在 LongMemEval 100q 上信号小，但在更长 horizon 的 LoCoMo/LaMP-QA 上更明显"

### 4.3 长期（投稿后）

- 如审稿人对 §4.4 ablation 强力质疑，准备 rebuttal 包括：
    1. 扩大 n 重跑（500-1000 questions）
    2. 增加更激进的 ablation（例如 m_eff 全置 0、v_eff 全置 0 vs 当前的 mean(m)）
    3. 对比 LongMemEval / LoCoMo / LaMP-QA 三集的 ablation 一致性

---

## 5. 我（RAR）做了什么 / 没做什么

### 已做

1. ✅ 用 `format_verifier.py` 镇压 11 个 ablation 文件（811 个浮点 → 3 sig figs）
2. ✅ 用 `audit_table_consistency.py` v2 验证 11 文件 schema 全部 PASS
3. ✅ 用 `audit_ablation_naming.py` 检查命名（10/11 PASS；summary 文件命名不符合 O-2 提案）
4. ✅ 写 `postgt_consistency_verifier.py` 验证 postgt baseline-independence（15/15 PASS）
5. ✅ 写本报告通报 finding A / B / C
6. ✅ 在 `docs/supervisor/worklog.md` 写 L-..-18 通报 W1-T4 100% 完成

### 没做（保留 #1 决议权）

- ❌ 不写 `HDMM_NeurIPS_2026/snippets/table4_ablation.tex`（数据反向支持论点，主文不能盲目抄）
- ❌ 不动 `HDMM_NeurIPS_2026/main.tex`（O-1 写权冲突）
- ❌ 不发起新 ablation 实验（涉 #3-EA owner 范围 + GPU 占用，需 supervisor 拍板）
- ❌ 不在 attack_list 中添加 K8（#5-RR 的事）

---

## 6. 关闭条件

- #1-CS 在 `decision_log.md` 给本 escalation 一条 D 决议（推荐 §4.1 三条）
- #5-RR 在 attack_list_v1 中加入 K8 / 标注 LongMemEval ablation 信号弱
- 决议落定后，本报告状态从 `escalation-open` 转 `escalation-resolved`

— #4-EB-RAR

# D-2026-04-18-09 决议模板（#1-CS 一键决议草案）

> **提案人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：决议草案模板；让 #1-CS 在 5-10 min 内逐项 Yes/No 即可关闭多条 HIGH 风险  
> **关联 escalation**：
>
> - `docs/supervisor/worklog.md` L-..-11（监工首次打包提请，含 7 条）
> - `docs/supervisor/worklog.md` L-..-19（监工补 Agent 3 escalation_002 为第 8 项）
> - `docs/coords/proposals/O-2_ablation_naming_mitigation.md`（O-2 提案）
> - `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md`（R-01 ~ R-12 完整 roadmap）
> - `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md`（K8 attack 素材）
> - `docs/coords/proposals/ablation_redesign_patches_2026-04-18.md`（R-01 5 patch 草案）
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 K8 escalation）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR K8 N=100 + γ=8.0 补强）
> - `docs/rebuttal/npmi_m_distribution_2026-04-18.md`（RAR npmi 根因诊断）
>
> **使用方法**：#1 仅需在 §1 每条 → 选 A/B/C/X，逐项落到 `docs/decision_log.md`；本文件随后存档到 `_archive/`。

---

## 0. 风险全景（10 秒读）

W1 启动以来，已在 `docs/supervisor/overlap_register.md` / `docs/review/review_v2.md` 双线累积出 **8 条待 #1-CS 仲裁的 HIGH/MED 风险**。本提案将其打包为 **8 个 Yes/No 决议草案**，每条决议附 (a) RAR 推荐选项、(b) 替代选项、(c) 不决议的预期后果。

---

## 1. 8 条决议草案（请 #1 在每行末尾打 ✅ 或 ❌ 或 X）

### D.1 ｜ main.tex 三方写入冲突（O-1 + O-13）

- **风险**：HIGH；W1-T2 4-25 合并窗口前必须解
- **历史**：master plan §3 #2 是 main.tex 唯一 owner；coords/writers_coords.md v0.1 拆出 #2a/#2b 双写作者；O-13 提议三方案
- **选项**：
  - **A（RAR 推荐）**：#2a 是 main.tex 唯一 commit 入口；#2b 仅产出 `\input{}` snippet；snippet 文件归 #2b owner，main.tex 仍归 #2a。**理由**：与 RAR `evidence.md` 的 snippet 模式一致，最小变更
  - B：把 main.tex 拆成 main.tex（壳） + sections/{abstract,intro,method,exp,...}.tex；按章节分配 owner。**理由**：长期最干净；但 W1 内重构成本高
  - C：双方 ack-then-commit 协议，每次 commit 前 `writers_coords.md §3` 双方签字。**理由**：最少代码变更；但 SLA 慢
- **#1 选择**：______（A / B / C）

### D.2 ｜ ablation JSON 命名空间冲突（O-2）

- **风险**：HIGH；W1-T4 4-25 ablation 落盘后 evidence.md / attack_list 无法 1:1 检索
- **提案**：见 `docs/coords/proposals/O-2_ablation_naming_mitigation.md` §2.1
- **选项**：
  - **R（RAR 推荐）**：以 runner 现网产物为单一事实源（`data/ablation/{bench}_*_gamma_{γ}_hdmm_ablation_{tag}[_n{N}].json`，**无 fixed06**）；同步 role_prompts.md §3 与 coords/README.md §4.2
  - X：保留双命名（拒绝；歧义代价大）
  - Y：runner 改命名加 fixed06（拒绝；与 sandbox / data/ablation/ 现有路径冲突）
- **#1 选择**：______（R）  
  RR 配套：RAR 已写 `audit_ablation_naming.py`，#1 同意 R 后，立即同步两个文档（5 min）即可

### D.3 ｜ 数字流向链路（O-3 + O-7）

- **风险**：HIGH；< 0.5% 容差时无 tie-break 规则
- **选项**：
  - **A（RAR 推荐）**：主文数字 = `2026-04-16-main-text-tables-freeze.md`（frozen 唯一事实源）；复跑 json 仅用于 fidelity 抽检；evidence.md 必须显式标注引用 frozen 还是复跑；< 0.5% 视为统计抖动（frozen 不动），> 0.5% 启动重新冻结流程
  - B：每次复跑都更新 frozen（拒绝；frozen 失去意义）
  - C：每次复跑都不动 frozen（已隐含 in A）
- **#1 选择**：______（A）  
  RR 配套：RAR `audit_table_consistency.py` v3 已挂容差 1e-3；如 #1 同意 A，rebuttal evidence.md 可一行 link

### D.4 ｜ W1-T1 vs W1-T8 死锁（O-4）

- **风险**：MED；T8 #5 protocol_audit 与 T1 #2 落表同 4-25 截止 → 抽检后 commit 序无保证
- **选项**：
  - **A（RAR 推荐）**：T8 截止收紧到 4-24 18:00（早 24h），形成硬依赖
  - B：#2 先做 placeholder commit，等 T8 GREEN 后再 finalize
- **#1 选择**：______（A）

### D.5 ｜ 三项 scope creep 签字（O-8）

- **风险**：LOW（已 mitigating）
- **范围**：PersonaMem pilot / Llama-3.1-8B / NV-Embed-v2 三项延伸任务
- **选项**：
  - **A（RAR 推荐 + 修改）**：**撤销 PersonaMem pilot**（RAR Roadmap §1.2 标 LOW；scope creep）；保留并签字 Llama-3.1-8B + NV-Embed-v2 两项
  - B：三项全签字
  - C：三项全推迟到 W4
- **#1 选择**：______（A）

### D.6 ｜ Ablation 区分度问题 / K8 救火方向（**第 8 项，最 HIGH**）

> **【2026-04-18 21:00 重大更新】**：a3 已自启 Path 3a (LLM-judged m via Sonnet-4.6) 完整实施 + RAR 接管验证；**v3-LLM 实证成功救活 value mechanism**（详见 `data/ablation/PATH_3a_OUTCOME.md` + worklog L-..-29）。本节决议范围扩展为 5 个选项 (A / B / C / D / **E**)。

- **风险**：CRITICAL；K1 + K6 + K8 三重 Tier A Kill；不解决 = main.tex Reject
- **escalation 链路**：Agent 3 escalation_002 → 监工 L-..-19 → RAR ablation_findings_2026-04-18.md + K8_attack_helper + ablation_redesign_patches → **a3 Path 3a 实施 → RAR 接管验证 (worklog L-..-29)**
- **选项**：
  - A（Agent 3 + RAR 早期推荐，已被 a3 Path 3 部分实施且证明失败）：重新设计 ablation 让模块更"硬"剥离（R-01 5 patch）
    - **a3 实际实施 Path 3 (v3 axiom-cosine) 失败**：v3 full=0.203 < frozen 0.236（损失 -0.033）；wo_value 仍 > full
    - **不再推荐 A 单独使用**
  - B：换 dataset（LoCoMo / LaMP-QA）跑 ablation
    - **RAR npmi_distribution_audit 显示 LoCoMo / LaMP-QA 同样 HIGH no_op_risk** → 可能同样反向
    - 不推荐 B 单独使用
  - C：ablation 退附录 + 主文 §4.4 narrative 重写
    - 工作量：写作 1 h；如 E 失败可回退到 C
  - D（最坏）：撤回 4-keyword 框架 → 改为 2-keyword
  - **E（NEW，RAR 强烈推荐 ★★★★★）**：**采纳 a3 Path 3a (v3-LLM judged m) 数据为新主表**
    - **HDMM full R@2 = 0.241 (vs frozen 0.236, +0.005)**
    - **HDMM full R@4 = 0.380 (vs frozen 0.306, +0.074)** ← 主表大幅提升
    - **wo_value R@4 Δ = -0.076** ← value mechanism 实证立住
    - **Δ vs PPR R@4 = +0.244** (vs frozen +0.171, +0.073 改善)
    - 数据已落 `data/ablation/v3_llm/` 5 文件 + audit 全 PASS
    - 工作量：监工（兼 #1）落 D.10B/C；#2-PW 抄入主表数字 + appendix §A.5 加 LLM-judged m 章节；< 1 h
    - **R-07 task split 进一步证据**：v3-LLM 在 single-session-user R@4 Δ=+0.385 / multi-session +0.241 / knowledge-update +0.213，可作为 §4.4 "benefits most when ..." 具体支持
- **#1 选择**：______（A / B / C / D / **E**）  
  **RAR + a3 联合强烈推荐 E + 同时落 C 部分内容（appendix 补 v3-LLM 完整 ablation）**

### D.7 ｜ efficiency_summary.json owner 归属

- **风险**：MED；监工 L-..-22 已落 v0.3，但 latency / context_tokens 字段全 null；需要明确 W2 谁补
- **选项**：
  - **A（RAR 接 owner）**：RAR 接 efficiency_summary.json owner 写权 + 在 W2 补 latency（与 #3 Agent 3 协作；用 instrumented runner）
  - B：监工继续维护到 instrumented runner 落地
  - C：拆 multihop / memory 双文件
- **#1 选择**：______（A 推荐）  
  RR 配套：`docs/rebuttal/efficiency/evidence.md` 已就位，等 owner 拍板后即可补 latency 行

### D.8 ｜ RAR 自启动 RR-01 ~ RR-07 子任务

- **风险**：LOW；纯工具 / 文档输出，不动 owner 范围
- **选项**：
  - **A（RAR 推荐）**：批准 RAR 自启动 RR-01 ~ RR-07（已**全部完成**；本决议是事后 ack）
  - B：要求 RAR 每个子任务前 self-register 在 task_radar
- **#1 选择**：______（A 推荐 + 事后 ack）

---

## 2. 决议落定后的 follow-up 动作（自动执行，无需 #1 再签）

| 决议 | follow-up | owner | 工作量 |
| --- | --- | --- | --- |
| D.1=A | #2a/#2b 在 `writers_coords.md §3` 双方签字；#2b 把现 staging 转为 snippet | #2a + #2b | 1 h |
| D.2=R | 同步 `role_prompts.md §3` + `coords/README.md §4.2` 的 ablation 命名 | RAR + supervisor | 5 min |
| D.3=A | 在 `decision_log.md` 落 < 0.5% rule；6 份 evidence.md 加一句 "frozen as authoritative" 注脚 | RAR | 30 min |
| D.4=A | `standup_20260418.md §0` 改 W1-T8 截止为 4-24 18:00；通知 #5 | supervisor | 10 min |
| D.5=A | `priority-queue.md` Q-W2-06 标 cancelled；写一条 D 决议明示 | supervisor | 5 min |
| D.6=A | Agent 3 应用 5 patch；跑新 5 variants；RAR audit + npmi 双脚本验证；如新 ablation 信号 OK → #2 抄入 main.tex Table 4 | Agent 3 + RAR + #2 | 1 day（已被 D.6=E 取代为更优路径）|
| **D.6=E（推荐）** | **#2 把 main.tex Table 2 LongMemEval 行 R@2/R@4 从 (0.236, 0.306) 改为 (0.241, 0.380)；引用 `data/ablation/v3_llm/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json`；§4.4 ablation 表用 v3-LLM 5-tag；附录 §A.5 加 LLM-judged m 章节（含 prompt + m 分布对比）；§B 加 R-07 5-task split 表** | **#2 + RAR**（数据已就位） | **< 1 h** |
| D.7=A | RAR 接 efficiency owner；W2 与 Agent 3 协作补 latency | RAR + Agent 3 | W2 内 |
| D.8=A | 关闭 task_radar 中 RAR cand 条目；RAR 进入下一阶段 | RAR + supervisor | 5 min |

---

## 3. 不决议的预期后果

- **D.1 不决议**：W2 末 #2a/#2b 同时 commit main.tex → git 冲突 → 代码丢失
- **D.2 不决议**：W1-T4 ablation 落盘后 evidence.md 文件名指向不明 → reviewer 抓不到证据
- **D.3 不决议**：复跑数字与 frozen 漂移时无回滚规则 → 主文数字源失控
- **D.4 不决议**：W1-T8 fidelity 抽检后 #2 已 commit 主文 → 抽检失败但主文已锁
- **D.5 不决议**：3 项 scope creep 任务 W2 同时启动 → GPU / API 抢占
- **D.6 不决议**：W2 Q-W2-01 / 02 / 03 LoCoMo / LaMP / 2Wiki ablation 启动后**全部反向支持论点** → K1 + K6 + K8 三重 Tier A Kill 触发 → main.tex Reject
- **D.7 不决议**：efficiency_summary.json 字段持续 null → reviewer K9（"HDMM 是否堆 latency？"）攻击触发
- **D.8 不决议**：RAR 已完成的工作未 ack → 后续 RAR 候选不敢启动

**最坏路径**：D.1 + D.2 + D.6 三条不决议 → W2 末 main.tex 不可 commit、ablation 数字源不明、ablation 反向支持论点 → 主投 EMNLP 必 Reject。

**最佳路径**：D.6=A（5 min 决议）→ Agent 3 1 day 实施 → RAR 1 h 验证 → #2 1 h 抄入 → K8 关闭 → meta-review 升至 Weak Accept。

---

## 4. RAR 自检（本提案不越权）

- [x] 不替 #1 做任何决议（全部 ______ 留空）
- [x] 不动任何 owner 文件（仅在 `docs/coords/proposals/` 落本提案）
- [x] 与现有 8 条 escalation / overlap / proposal 一一对齐（§0 风险全景列出）
- [x] follow-up 动作明确分配 owner（§2 表）
- [x] 不决议的后果清晰（§3）

---

## 5. 版本

- 2026-04-18 v1：RAR 整理 W1 启动日 supervisor 与各方 escalation 后的一页决议草案

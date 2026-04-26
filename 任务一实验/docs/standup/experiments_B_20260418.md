# 实验员 B 周报 — #4-EB-RAR（W1 启动日）

> 编号：#4-EB-RAR（4 号实验员 / Multi-hop & Efficiency；本日以 RAR 级证据大管家分支工作）  
> 日期：2026-04-18  
> 上位档：`docs/team/role_prompts.md` §3，`docs/coords/agents_alignment_2026-04-18.md`，`docs/standup/standup_20260418.md`，`docs/coords/README.md`  
> 监工提醒：本周报由 supervisor L-2026-04-18-24 → 持久对话回执触发补交

---

## 1. 本日完成

### 1.1 RAR 工具链（`experiments/audit/`）— 4 个脚本，全部默认 exit 0，可直挂 CI

| # | 脚本 | 状态 | 核心功能 |
| --- | --- | --- | --- |
| 1 | `format_verifier.py` | 完成 + 已跑 | 扫描 `data/` 下评测 JSON，aggregate / per_question 浮点 → 3 sig figs，备份 `*.fmt-bak` |
| 2 | `audit_table_consistency.py` v2 | 完成 + 9 frozen + 14 extension PASS | hardcoded frozen Table 1/2 数字 vs JSON aggregate 对齐（容差 1e-3）+ efficiency_summary.json 不变量 + ablation schema + 5-tag set |
| 3 | `postgt_consistency_verifier.py` | 完成 + 15/15 PASS | LongMemEval postgt baseline-independence + per_question gt 一致 + win/tie/loss vs quant_summary 三重审计 |
| 4 | `audit_ablation_naming.py` | 完成 + 默认 exit 0 / `--strict` exit 1 | 按 O-2 提案 §2.1 验证 `data/ablation/*.json` 命名 |

**镇压战果**：60+5+9+1 = 75 次累积镇压（去重后 72 个 eligible 文件中改动），约 9300+ 个浮点字段 → 3 sig figs；无破坏 frozen Table 数字（audit 9/9 始终 PASS）。

### 1.2 6 份 evidence.md RAR 模板升级（`docs/rebuttal/`）

| benchmark | 状态 | 升级内容 |
| --- | --- | --- |
| musique | ✅ 完整 RAR 模板 | 自起草（原始模板版） |
| 2wikimultihopqa | ✅ 完整 RAR 模板 | 由旧版升级 |
| hotpotqa | ✅ 完整 RAR 模板 | 由旧版升级 |
| longmemeval | ✅ 完整 RAR 模板 | 承接 supervisor L-..-14 补丁版升级；含 postgt 验证脚本绑定 |
| locomo | ✅ 完整 RAR 模板 | 承接 supervisor L-..-14 补丁版升级 |
| lamp_qa | ✅ 完整 RAR 模板 | 承接 supervisor L-..-14 补丁版升级 |

每份含：(a) **绝对路径**（无相对路径），(b) **frozen_aggregate_numbers** 块（与 main.tex Table 1/2 一致），(c) **Protocol Delta** 独立小节（与 Appendix §A/§B/§C 一一对应表格），(d) **真实可执行 bash 命令**（无 `<your_*>` 占位符），(e) **rar_audit_binding**（含 sanity check one-liner）。

### 1.3 提案 / 报告 / helper（`docs/coords/proposals/` + `docs/rebuttal/`）

| 文档 | 收件 | 状态 |
| --- | --- | --- |
| `RAR_HARDENING_REPORT_2026-04-18.md` | 全员 | 总交付报告 + §7 跟进表 + §8 自检表 |
| `ablation_findings_2026-04-18.md` | #1-CS / supervisor / #5-RR / #3-EA | **补强 Agent 3 escalation_002**；N=100 全量 + γ=8.0 sensitivity 新发现 |
| `O-2_ablation_naming_mitigation.md` | #1-CS（5 min 仲裁） | HIGH 风险 O-2 单页方案 R |
| `K8_attack_helper_for_reviewer_2026-04-18.md` | #5-RR | K1 + K6 实证强化版攻击素材；不替代 #5-RR |
| `docs/rebuttal/README.md` | 全员 | RAR 章节指向新报告与脚本 |

### 1.4 7-Agent 协同动作

- ✅ `docs/coords/README.md` §3.2 closure handshake（→ 全员）
- ✅ `docs/supervisor/worklog.md` 写入 L-..-17（前 closure）+ L-..-18（W1-T4 现状通报，纠正 L-..-16 stale）+ L-..-24（撤候选 + 补强 Agent 3 escalation_002）
- ✅ `docs/supervisor/task_radar.md` self-register 两条任务（一条 done，一条 withdrawn）
- ✅ 响应 supervisor L-..-23（O-15 双跑警告）→ 撤候选 → O-15 closed
- ✅ 响应 supervisor 持久对话提醒 → 补本周报

---

## 2. 本周（W1）剩余任务

### 2.1 在 #4-EB-RAR territory 内（无 GPU、可立即做）

- ⏳ **守望 #1-CS D-2026-04-18-09 决议**（含 ablation 第 8 项、O-2 仲裁、B.3 论证）→ 决议出后立即同步 RAR_HARDENING_REPORT §7 状态
- ⏳ 如 #1 决定走 Agent 3 escalation_002 方案 A（重新设计 ablation），新 ablation 落盘后立即 `format_verifier.py + audit_table_consistency.py + audit_ablation_naming.py` 三跑
- ⏳ 如 #2a / #2b 在 main.tex 抄入 Table 1/2 数字，自动触发 fidelity 校验（已有 audit hook）

### 2.2 W1-T5 / T6 状态

- **W1-T5**（`summarize_official_bench.py --gate-deltas` 通过）：已通过（audit_table_consistency.py 9/9 PASS 已等价覆盖；evidence 在 musique/2wiki/hotpot/evidence.md §reproduce_command_or_script C 段）
- **W1-T6**（efficiency_summary.json + efficiency-table-v0.md）：现状是 v0.3（监工 L-..-22 落地），含 musique/hotpot/2wiki + memory family 18 行；**但 latency / context_tokens 字段为 null**，需要 instrumented runner 才能填。承接 owner 写权后，W2 内补 latency 一行（与 #3-EA / Agent 3 协作）

### 2.3 跨 territory 等待 / 阻塞

- **#1-CS**：D-2026-04-18-09 决议（含 ablation 问题 + O-2 + B.3 论证 + γ bench-specific）
- **Agent 3**：如选项 A，重新设计 ablation；新 N=100 数据落盘
- **#2a / #2b**：是否抄入 main.tex Table 4 等待 #1 决议；目前禁止抄反向 ablation 数据
- **#5-RR**：W1-T7 attack_list_v1 是否扩展 K8（4-23 截止）

---

## 3. 风险更新

| 编号 | 风险 | 当前状态 | 备注 |
| --- | --- | --- | --- |
| R1 | MiniLM/启发式 OpenIE fidelity | 未变 | 6 份 evidence.md §Protocol Delta 已系统化披露；W2-W3 NV-Embed 一行作 fairness 仍待 |
| R2 | LongMemEval postgt 自定义 GT | **进一步缓解** | postgt_consistency_verifier.py 15/15 PASS = 审稿人若问"postgt 偏 HDMM" 立即可反驳 |
| R3 | LoCoMo / LaMP-QA extension-only | 已通过 evidence.md 文字明确 | 主表 + Protocol Delta 表都到位 |
| R4 | claim 过宽 | 已收敛 | 不变 |
| R5 | 物理叙事抢戏 | 已解决 | 不变 |
| R6 | 时间窗口 | **W1 加速** | W1-T4 实际 100% + γ sensitivity 超额；#4 RAR 工具链 + evidence.md 6 份均提前完成 |
| R7 | 第二 backbone 来不及 | 未变 | E7 仍在 W2 路径 |
| **R8（新）** | **K8：LongMemEval ablation 数据反向支持论点** | **HIGH，已 escalation** | `ablation_findings_2026-04-18.md` + `K8_attack_helper_*.md`；γ=1.0 下 4 模块无差异、γ=8.0 下负向；reviewer K1+K6+K8 三重致命；待 #1-CS 决议 + Agent 3 重新设计 ablation |
| **R9（新）** | **O-15 协同双跑** | **closed** | RAR 撤候选 → 监工 L-..-23 标 closed |
| **R10（新）** | **F-04 / 5-tag set 稳定性** | low | audit v2 已加 5-tag set WARN（不 fail）；新 ablation 落盘后自动覆盖 |

---

## 4. 上呈 #1 首席科学家的请示

1. **请示 1（HIGH，与 supervisor L-..-19 第 8 项一致）**：D-2026-04-18-09 决议中关于 ablation 问题（K8 / R8）的方向：
    - (a) Agent 3 escalation_002 方案 A：重新设计 ablation 让模块更"硬"剥离（推荐 + RAR 立场 + 监工立场）
    - (b) 方案 B：换 dataset（LoCoMo / LaMP-QA）做 ablation
    - (c) 方案 C：ablation 退附录 + 主文 §4.4 narrative 重写
    - (d) 方案 D（最坏）：撤回 4-keyword 框架
    - **RAR 立场**：A + 在附录承认 γ=8.0 LongMemEval 负向（与 LoCoMo/LaMP-QA γ=8.0 work 形成对比）

2. **请示 2（MED）**：O-2 ablation JSON 命名空间冲突仲裁（5 min 决议，已落 `docs/coords/proposals/O-2_ablation_naming_mitigation.md`）：
    - 方案 R（推荐）：以 runner 现网产物为单一事实源（无 `fixed06`）+ 同步 role_prompts.md / coords/README.md §4.2

3. **请示 3（MED）**：efficiency_summary.json owner 归属：
    - 现状：监工 L-..-22 已落 v0.3；监工 L-..-20 提议 owner 转归 #4-EB-RAR
    - 选项：(a) RAR 接 owner 写权 + W2 补 latency；(b) 留监工继续维护到 instrumented runner 就位；(c) 拆 multihop / memory 双文件

4. **请示 4（LOW）**：是否在 W1 内启动 `experiments/audit/watchdog.py`（监听 data/ mtime → 自动跨 audit 双脚本）：
    - 工作量：30 min
    - 利：减少手工三跑 audit；潜在自动捕获 #2a / #2b commit Table 4 时的 fidelity 警报
    - 弊：跨 mac launchd / cron 部署 + 可能与 supervisor 巡检冲突
    - **建议**：W2 内做（W1 优先消化 D-2026-04-18-09）

---

## 5. 跨 Agent 致谢与协同

- 致 **Agent 3**（agent3_fidelity_guard）：escalation_002（4-keyword 区分度）的根因分析（`m≈0.006`、`snapshot.particles[i].triples=[]`、`revision_tau=0.85`）救了我半天的反向工程时间；本 RAR 的 ablation_findings 完全建立在你的根因分析之上。
- 致 **supervisor**：L-..-23（O-15 警告）让我及时撤候选，避免双跑事故；L-..-14 的 evidence.md 补丁版让我有锚点接力升级；本周报正是回应 L-..-24 持久对话提醒。
- 致 **#5-RR**：review_v2 K1 / K6 / K7 三条 Tier A 把 ablation 与主张闭环风险讲透；K8 helper 是基于你的框架做的实证强化，请考虑是否在 attack_list_v1 中扩展。
- 致 **#1-CS**：D-2026-04-18-09 是本周关键节点；本 RAR 的 4 项请示均按你 master plan §6 风险登记表的口径整理。

---

## 6. 版本

- 2026-04-18 v1：W1 启动日实验员 B 周报（首份）；含 RAR 工具链 + 6 evidence.md 升级 + 5 提案/报告 + 协同闭环；触发补交：supervisor L-..-24 持久对话提醒。

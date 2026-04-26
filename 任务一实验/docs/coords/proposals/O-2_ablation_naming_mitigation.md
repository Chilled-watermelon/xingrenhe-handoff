# O-2 ｜ ablation JSON 命名空间两套口径 — mitigation 提案

> 提案人：#4-EB-RAR（4 号实验员 / RAR 级证据大管家分支）  
> 时间：2026-04-18 17:35  
> 收件人：#1-CS（首席科学家）；cc supervisor / #2a-PW / #2b-PW / #3-EA / #5-RR  
> 状态：**待 #1 一笔仲裁**；本提案为单页可决议草案；#1 同意后将本文件转入 `docs/decision_log.md` 一条 D 决议即可关闭 O-2

---

## 1. 现状（与 `overlap_register.md` O-2 一致）

| 来源 | 命名规则 | 示例 |
| --- | --- | --- |
| `docs/team/role_prompts.md` §3 P0 任务 2 | `longmemeval_s_100k_gamma_1_hdmm_ablation_{value,retention,revision,flat}.json`（**不含** `fixed06`） | `data/longmemeval_s_100k_gamma_1_hdmm_ablation_value.json` |
| `docs/coords/README.md` §4.2 | `{bench}_<config_tag>_hdmm_ablation_{value\|retention\|revision\|flat}.json`，`<config_tag>` 沿用既有 freeze 标签（如 `gamma_1_fixed06`） | `data/longmemeval_s_100k_gamma_1_fixed06_hdmm_ablation_value.json` |
| `experiments/run_hdmm_ablation_longmemeval.py` 现网产物 | `longmemeval_s_100k_gamma_{γ}_hdmm_ablation_{tag}.json`（**不含** `fixed06`；`tag ∈ {full, wo_value, wo_retention, wo_graph, wo_revision}`） | `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_full.json` |

**冲突点**：

1. **fixed06 后缀**：role_prompts 与 runner 现网均**不含**；coords/README §4.2 要求**含**。
2. **ablation flag 命名**：role_prompts 用 `value/retention/revision/flat`；runner 现网用 `full/wo_value/wo_retention/wo_graph/wo_revision`。
3. **目录归属**：runner 现网默认落 `data/ablation/`；role_prompts 要求落 `data/`。

---

## 2. 推荐方案（**方案 R**，monorepo-friendly）

> 以现网 runner 的产物路径为单一事实源，**不动 runner**，**对齐两份规范文档**。

### 2.1 命名最终格式

```
data/ablation/{bench}_{snapshot_tag}_gamma_{γ}_hdmm_ablation_{tag}.json
```

| 字段 | 取值 |
| --- | --- |
| `{bench}` | `longmemeval_s_100k` / `locomo_100k` / `lamp_qa_sc_100k` / `2wikimultihopqa` / `musique` / `hotpotqa` |
| `{snapshot_tag}` | 多 hop trio 用 `n1000_remote`；memory family **不再带 `fixed06`**（`fixed06` 是 sq_source=fixed/0.6 的简记，已在 metadata.sq_source 字段保留） |
| `{γ}` | 数值，与 runner `--gamma` 一致 |
| `{tag}` | `full` / `wo_value` / `wo_retention` / `wo_graph` / `wo_revision` |

### 2.2 落地动作

| # | 动作 | 谁 | 工作量 | 截止 |
| --- | --- | --- | --- | --- |
| R-1 | 在 `decision_log.md` 立 D-2026-04-18-NN：以 §2.1 为命名单一事实源 | #1-CS | 5 min | 4-19 18:00 |
| R-2 | 修改 `role_prompts.md` §3 P0 任务 2 命名 → §2.1 格式（含 `data/ablation/` 前缀） | #1-CS（owner role_prompts） | 5 min | 4-19 18:00 |
| R-3 | 修改 `coords/README.md` §4.2 命名 → §2.1 格式（去掉 `fixed06`） | supervisor 或 #4-EB-RAR | 5 min | 4-19 18:00 |
| R-4 | 在 `experiments/audit/audit_table_consistency.py` 新增 ABLATION_SCHEMA 检查器，按 §2.1 文件名 glob → 校验 `aggregate.ablation_tag ∈ {full, wo_value, wo_retention, wo_graph, wo_revision}` | #4-EB-RAR | 30 min（**本批一并完成**） | 4-18 18:00 ✅ |
| R-5 | runner 现网无需改动；新增 `experiments/audit/audit_ablation_naming.py`（dry-run 检查 `data/ablation/*.json` 是否符合 §2.1） | #4-EB-RAR | 30 min（**P1 跟进**） | 4-25 18:00 |

### 2.3 兼容性

- `data/ablation/sandbox/...full_n50.json` 等已存在的 sandbox 产物**不受影响**（不在 R-1 命名空间内）。
- `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_full.json` 等本周产物即符合 §2.1。
- 旧 `*_fixed06.json` 命名继续在 `data/` 根目录存在（freeze 表已写死引用），不需要重命名。

---

## 3. 替代方案

### 方案 X（拒绝）：保留双命名

- 拒绝理由：会造成 W2 # 5 attack list、W3 #2 落表、W4 evidence.md 终稿三个时间点都有"哪个命名为准"的歧义。

### 方案 Y（拒绝）：runner 改命名

- 拒绝理由：会与已存在的 `data/ablation/sandbox/` 命名链路打架；且 runner 改名后旧脚本调用入口失效，#3-EA / #4-EB / 监工的复用链路全断。

---

## 4. 一句话决议草案

> D-2026-04-18-NN：ablation JSON 命名以 `experiments/run_hdmm_ablation_longmemeval.py` 现网产物为准（`data/ablation/{bench}_*_gamma_{γ}_hdmm_ablation_{tag}.json`，无 `fixed06`）；`role_prompts.md` §3 与 `coords/README.md` §4.2 按本提案 §2.1 同步修订；`audit_table_consistency.py` 增设 ABLATION_SCHEMA 校验。

---

## 5. 影响关闭的风险

- **O-2**：状态 open → closed
- **F-01（P1）**：postgt 单脚本化（与 ablation 命名解耦后更易写）
- **K6-2 解锁条件之一**：4 行 ablation 产物落盘后 immediate 可被 `audit_table_consistency.py` 抽检

---

## 6. 自检

- [x] 不要求 #1 立刻动 main.tex / data / runner 任何文件
- [x] 仅要求 5 min 的两条文档同步修改 + 1 条决议
- [x] 提案不与 `2026-04-16-main-text-tables-freeze.md` 冲突
- [x] 与 `decision_log.md` D-..-04 / D-..-05 / D-..-06（如有）不冲突（本批 R-1 ~ R-5 是独立编号）

—— #4-EB-RAR

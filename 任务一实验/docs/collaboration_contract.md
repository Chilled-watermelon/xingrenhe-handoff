# HDMM 协作沟通合同（Collaboration Contract）

> 维护人：#1 首席科学家  
> 强制力：本合同对 5 个工位（#1 / #2 / #3 / #4 / #5）一律生效；W1 启动后任何变更需 #1 在 `decision_log.md` 记入。  
> 关联：`docs/team/role_prompts.md`、`docs/conflict_prevention.md`、`docs/MASTER_INDEX.md`

---

## 1. 合同四原则

1. **数字唯一**：主文 / abstract / 表格的任意数字必须能 1:1 指向 `data/*.json` 的 `aggregate`；不存在"我记得是 0.6"这种来源。
2. **守门一致**：claims-freeze、main-text-tables-freeze、glossary、positioning-brief、SOP 六大铁律 5 件文档为最高约束；任何冲突时按"最严解释"执行。
3. **越界先报**：任一工位若需触碰非 owner 路径（按 `conflict_prevention.md`），必须先在 standup 留言并等 owner 回执，不许直接 commit。
4. **失败先报**：任一阻塞 / 实验熔断 / fidelity 异常，4h 内向 #1 报；不许"我自己再试试一晚"。

---

## 2. 沟通通道与 SLA

| 通道 | 用途 | SLA |
|---|---|---|
| `docs/standup/standup_*.md` | 每周里程碑、阻塞、跨角色协作 | 每周一次；本周项必须当周回执 |
| `docs/standup/{role}_*.md` | 各工位周报 | 每周一次；周末前提交 |
| `docs/decision_log.md` | #1 不可逆决策记录 | 决策当天落入 |
| `docs/review/*.md` | #5 攻击清单 / 模拟评审 / 协议审计 | W1 内出 v1；W3 出 v2 |
| `docs/rebuttal/{bench}/evidence.md` | 单 benchmark 证据页 | W1 内 #3/#4 写初版 |
| 紧急升级（口头 / IM） | 阻塞超 24h 或熔断 | 立即；同时落入下次 standup |

---

## 3. 工位回执义务

每位成员收到下列任一事件，必须在 24h 内回执（在对应 standup 文件追加一行）：

- 收到新版 standup checklist（包含分配给自己的项）
- 收到 #5 attack_list / review 中点名自己工位的项
- 收到 #1 在 decision_log 中点名影响自己工位的决策
- 收到其他工位在 conflict_prevention 中越界请求

回执模板：

```
- [回执] 工位 #N，事件：{事件简述}，已读时间：{YYYY-MM-DD HH:MM}，行动：{ACK / 提议 / 拒绝 + 理由}
```

---

## 4. 跨工位协作清单（W1–W4 高频 6 类）

| 协作类型 | 发起方 | 配合方 | 协议 |
|---|---|---|---|
| 数字回填 tex | #2 | #3 / #4 | 配合方提供 frozen json 路径 + aggregate 字段名；#5 在 review 中抽检 |
| ablation 数据 | #3 | #2 / #4 | #3 输出 json；#2 抄表；#4 不干扰 |
| 效率表数据 | #4 | #3 / #2 | #4 输出 efficiency_summary.json；#3 提供 memory family 的 latency；#2 抄表 |
| 第二 backbone | #4 | #2 | #4 输出一行 json；#2 在 Table 1 加一列；#5 抽检 |
| evidence.md 编写 | #3 / #4 | #5 | #3/#4 写初版；#5 抽检签字；#1 仲裁 |
| rebuttal 草稿 | #5 | #2 / #3 / #4 / #1 | #5 主笔；其他配合按 `rebuttal-policy.md` |

---

## 5. 数字唯一性合同（最严）

- **#2 不许凭记忆抄数**：每次抄数必须打开 `data/*.json` 看 `aggregate` 字段；并在 tex 注释中写源路径。
- **#5 抽检不少于 4 行**：W1 / W3 各一次抽检；任一不一致触发 D1 = WARN，更严重时 = FAIL（见 go-no-go matrix）。
- **#3 / #4 不许覆盖 frozen 文件**：复跑产物落到 `_rerun_YYYYMMDD` 后缀新文件；旧文件保留。

---

## 6. 文字唯一性合同

- **#2 是主文唯一写权人**：其他人不得直接编辑 `main.tex`。
- **#5 是 review / attack 唯一写权人**：其他人不得直接编辑 `docs/review/*.md`。
- **#1 是 frozen / decision / standup 唯一写权人**：其他人不得直接编辑相应文件。
- **#3 / #4 是各自实验产物与 evidence.md 的唯一写权人**。

---

## 7. 违约与处理

| 等级 | 触发 | 处理 |
|---|---|---|
| L1 轻微 | 越界但未造成数据丢失 | 在下次 standup 中口头提醒 |
| L2 中度 | 数字不一致 / 文字漂移到 frozen 之外 | #1 在 decision_log 记入；要求当周修复 |
| L3 严重 | 覆盖他人 owner 路径 / frozen 文件被擅改 | 立即 revert；#1 召集所有人 24h 内复盘 |
| L4 危机 | 主文出现造数 / fidelity 重大失败 | 触发 D-级危机；可能 withdraw 投稿 |

---

## 8. 终止条件

- 投稿 EMNLP 2026 / NeurIPS 2026 任一录用 → 进入 camera ready / 后续工作合同（届时另立）。
- 投稿被拒 + #1 决定 withdraw 整个项目 → 本合同终止。
- 用户（#1 上级）明确终止持久对话 → #1 整理完毕后转交。

---

## 9. 版本

- 2026-04-18 v1：初版协作沟通合同；与 conflict_prevention + role_prompts + standup_20260418 一致。

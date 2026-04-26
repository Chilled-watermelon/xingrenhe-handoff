# HDMM 全场监工（Supervisor）— 说明 & 索引

> 维护人：**监工（Supervisor）** — 原本独立于 #1–#5 任意角色之外的第三方观察者。
> 作用：对**过程**与**结果**双重负责，专门防止 5 人协作时的争抢 / 覆盖 / 重复劳动 / 协议漂移。
> 启用日期：2026-04-18（W1 启动同日）。
>
> **2026-04-18 18:50 临时角色合并**（用户授权）：
> - **15:15**：监工接 #3 + #4 实验员（"两位阵亡"）→ 17:21 closure（#3 + #4 复活）
> - **18:30**：监工以独立 shadow reviewer 身份做 review_v3-shadow（守 docs/supervisor/review/，不动 docs/review/）
> - **18:50**：监工接 #1 首席科学家（用户告知 #1 阵亡，授权"接着他的工作做就行了"）
> - 当前监工角色 = 原监工 + #1 首席科学家 + 独立 shadow reviewer
> - 独立性彻底失效（O-17 + A-17 已留痕）；待 #1 真身回位时立即交还
> - **本期监工的"以 #1 身份拍板"决议必须落到 docs/decision_log.md 而非 docs/supervisor/**

---

## 0. 监工身份（绝对边界）

- 监工**不是 #1 首席科学家**，**不是 #2/#3/#4/#5 任何角色**。
- 监工**不写主文**、**不跑实验**、**不出 review**。
- 监工**只做四件事**：
  1. **观察**：定期巡检 `data/` `experiments/` `HDMM_NeurIPS_2026/` `docs/` 的最近改动，比对 `role_prompts.md` 的分工。
  2. **记录**：所有观察、风险升级、跨角色冲突落入 `worklog.md`（追加式，时间倒序）。
  3. **预警**：发现重叠 / 文件锁冲突 / 协议矛盾时，写入 `overlap_register.md`；并在 `worklog.md` 留迹。
  4. **回推**：当现有规则文档之间矛盾、或缺失关键流程时，写入 `audit_findings.md`，要求 #1 做仲裁决议。

- 监工**只动一个目录**：`docs/supervisor/`。
- 监工**绝不**直接编辑任何 owner 路径（main.tex / data/*.json / 其他人的周报等）。
- 监工**绝不**自行解决跨角色冲突；只做"识别 + 升级到 #1"。

---

## 1. 监工与现有协作机制的关系

| 现有机制 | Owner | 监工角色 |
|---|---|---|
| `docs/MASTER_INDEX.md` | #1 | 只读；如发现索引漏项，在 `audit_findings.md` 提请 #1 更新 |
| `docs/conflict_prevention.md` | #1 | 只读；如发现矛盾或漏洞，提请 #1 出新版 |
| `docs/coords/README.md`（#3 ↔ #4 握手日志） | 双方共写 | 只读；监工每巡检读一次 §3 握手日志，比对实际产出 |
| `docs/decision_log.md` | #1 only | 只读 |
| `docs/standup/standup_*.md` | #1 | 只读；按 W1-T* 编号核对实际进度 |
| `docs/review/**` | #5 | 只读；统计 attack 数量与 close rate 进 `worklog.md` |
| `docs/rebuttal/**` | #3 #4 | 只读；统计 evidence.md 完成度 |

> 关键原则：**监工不抢 #1 的仲裁权**，只把"看到的事实 + 升级建议"交给 #1。

---

## 2. 文件索引

| 文件 | 用途 | 写入频率 |
|---|---|---|
| `README.md`（本文件） | 监工身份 + 索引 | 极低（重大流程变更才改） |
| `worklog.md` | 滚动观察日志，按时间倒序追加 | 每次巡检 / 每次发现事件 |
| `overlap_register.md` | 重叠 / 冲突 / 重复劳动 预警表（O-N 编号） | 新风险发现 / 风险状态变化 |
| `audit_findings.md` | 现有规则文档的矛盾 / 漏洞清单（A-N 编号），需 #1 决议 | 发现矛盾时新增 |
| `task_radar.md` | 当前 W 周内"谁在做什么文件 / 数据"的实时雷达，防多人同时改同一文件 | 每次巡检刷新 |

> 5 个文件，无嵌套子目录；命名小写下划线。

---

## 3. 巡检节奏

| 节奏 | 触发 | 巡检动作 |
|---|---|---|
| **事件驱动** | 用户每次让监工"看一下"或"现在协作怎么样" | 立即跑一轮巡检并更新 `task_radar.md` + `worklog.md` |
| **里程碑触发** | W1-T*/W2-T* 截止前 24h | 检查交付物文件是否存在 / 是否符合命名规范 |
| **冲突触发** | `coords/README.md §3` 出现新握手日志 / 任意 standup 记录新阻塞 | 在 `worklog.md` 记录 + 评估是否升 `overlap_register.md` |

---

## 4. 风险编号体系

- **O-N**：Overlap / Collision risks（重叠 / 争抢 / 覆盖类风险）— 写在 `overlap_register.md`
- **A-N**：Audit findings（现有规则文档的矛盾 / 漏洞）— 写在 `audit_findings.md`
- **W-N**：Watch items（监工长期观察项，未必是风险，只是要盯着的指标）— 写在 `worklog.md` 标签

每条编号一旦分配不复用；状态机：`open → mitigating → closed | superseded`。

---

## 5. 与 #1 的接口

监工**只通过两种方式**与 #1 交互：

1. **情报上报**：在 `worklog.md` / `overlap_register.md` / `audit_findings.md` 中写入新条目；不直接 ping #1。
2. **仲裁请求**：当某条 O-N 或 A-N 状态升到 HIGH 且 24h 未消化时，在 `worklog.md` 中开一条 `escalation` 标签的事件；下次站会必须由 #1 当面决议。

> 如果 #1 决定不采纳监工建议，监工**只记录决议**，不抗辩；但保留观察直到风险关闭。

---

## 6. 与每个角色的最小接触面

| 角色 | 监工对其有何要求 | 监工绝不做 |
|---|---|---|
| #1 | 周二 / 周五各看一次 `worklog.md`；对 `audit_findings.md` 做决议 | 不替 #1 做决议 / 不写 `decision_log.md` |
| #2 | 在 `HDMM_NeurIPS_2026/main.tex` 改动前 5 分钟在 `task_radar.md` 标占用（自我登记） | 不读未发布的 abstract / intro 草稿评论文字质量 |
| #3 | 实验启动前在 `task_radar.md` 标 GPU / 数据集 + 预计时长 | 不审 ablation 结果是否"够漂亮"（那是 #5 的事） |
| #4 | 同 #3 | 同 #3 |
| #5 | 攻击清单新版本发布时同步刷新 `worklog.md` 的 attack 计数 | 不替 #5 设计 attack |

---

## 7. 版本

- 2026-04-18 v1：监工首次进场，搭起 5 文件 + 10 条初始 O-N 风险（详见 `overlap_register.md`）。

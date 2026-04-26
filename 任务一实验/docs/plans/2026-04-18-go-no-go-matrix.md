# EMNLP 2026 投稿 Go / No-Go 决策矩阵

> 维护人：#1 首席科学家  
> 用途：在 W4（5-09 → 5-16）做投稿决议时严格按本表执行；提前冻结决策规则，防止临场拍脑袋。  
> 关联：`docs/plans/2026-04-18-chief-scientist-master-plan.md`、`docs/plans/2026-04-18-neurips-backup-plan.md`

---

## 1. 决策三态定义

| 决策 | 含义 | 触发后行动 |
|---|---|---|
| **GO** | 投 EMNLP 2026 main，按 deadline 提交 | 进入提交流程，rebuttal 包随提交一起冻结 |
| **HOLD** | 推迟 1 周内提交（仅作为补强空间） | #1 启动应急 sprint；最迟 1 周后必须 GO 或转 NeurIPS |
| **TURN** | 放弃 EMNLP 2026，转 NeurIPS 2026 备投 | 启动 `2026-04-18-neurips-backup-plan.md` |

---

## 2. 决策维度（7 项必查）

每项独立打 **PASS / WARN / FAIL**。

### D1 主表数字一致性

| 等级 | 判据 |
|---|---|
| PASS | Table 1 / Table 2 全部数字 1:1 命中 frozen json 的 aggregate；脚注键齐全 |
| WARN | 数字一致，但 ≥1 行脚注键缺失或错位 |
| FAIL | 任一数字不一致；或 frozen json 不存在 |

### D2 Ablation 完整度

| 等级 | 判据 |
|---|---|
| PASS | 至少 4 行 ablation 完整：`w/o value` / `w/o retention` / `flat retrieval` / `w/o revision`，覆盖 ≥1 memory bench + ≥1 multi-hop bench |
| WARN | 4 行齐但仅在 1 个 benchmark 上跑过 |
| FAIL | < 4 行 |

### D3 效率表

| 等级 | 判据 |
|---|---|
| PASS | E4 表完整：context tokens / retrieval latency / memory size 三列；6 个 benchmark 至少 4 个有数据 |
| WARN | 三列齐但只覆盖 multi-hop trio |
| FAIL | 三列不全或 < 3 个 benchmark |

### D4 第二 backbone

| 等级 | 判据 |
|---|---|
| PASS | Llama-3.1-8B 至少在 1 个 multi-hop bench + 1 个 memory bench 上有 1 行验证 |
| WARN | 仅 1 行（multi-hop 或 memory 任选其一） |
| FAIL | 完全没跑 |

### D5 主文文字成熟度

| 等级 | 判据 |
|---|---|
| PASS | abstract / intro / method / experiments / related work / appendix / discussion 全部就位；编译无 latex error；通过 #5 v2 评审 |
| WARN | 主文齐但 appendix protocol delta 缺一节 |
| FAIL | 任一节缺失或 latex 编译错 |

### D6 Rebuttal 证据包

| 等级 | 判据 |
|---|---|
| PASS | 6 个 evidence.md 全部由 #5 抽检签字；attack_list_v2 ≥ 30 条且每条都有应对 |
| WARN | 6 个 evidence.md 齐但 ≥1 条 attack 没应对 |
| FAIL | < 6 个 evidence.md，或 attack_list 缺失 |

### D7 内部红队评分

| 等级 | 判据 |
|---|---|
| PASS | #5 在 review_v2.md 给出 EMNLP 6 维度均 ≥ 3/5；overall ≥ 3.5/5 |
| WARN | 任一维度 = 2/5 |
| FAIL | 任一维度 ≤ 2/5；或 overall ≤ 3/5 |

---

## 3. 决策规则（确定性）

> 计票：PASS = 1，WARN = 0.5，FAIL = -∞（任一 FAIL 直接落 TURN）

| 总分 | 决策 |
|---|---|
| ≥ 6.0 且无 FAIL | **GO** |
| 5.0 – 5.5 且无 FAIL | **HOLD**（应急 sprint 1 周后再评） |
| < 5.0 或有任一 FAIL | **TURN**（启用 NeurIPS 备投） |

特殊覆写规则（#1 单独裁定）：

- D1 = FAIL：无条件 TURN；不可覆写。
- D5 = FAIL 且 latex 编译失败：无条件 TURN。
- D7 overall ≥ 4/5 但 D2 / D3 / D4 任一 = WARN：可降级为 GO（#1 签字记入决策日志）。

---

## 4. W4 应急 sprint（HOLD 状态下）

| 优先级 | 行动 |
|---|---|
| P0 | 修复 D1 / D5 任一 WARN |
| P1 | 补 ablation 第 4 行（如 D2 = WARN）|
| P2 | 补 D3 / D4 缺失项 |
| P3 | 重新跑 #5 v3 评审 |

应急 sprint 截止：HOLD 触发后 7 天；超时强制 TURN。

---

## 5. 决策执行流程

1. W4 第 1 天（5-09）：#1 召集所有人提交各维度证据。
2. W4 第 2 天（5-10）：#5 出 D7 评分；其余维度由 owner 上报。
3. W4 第 3 天（5-11）：#1 完成评分计票，记入 `docs/decision_log.md`。
4. W4 第 4-7 天（5-12 → 5-16）：按决策态执行（GO / HOLD sprint / TURN）。

---

## 6. 决策记录模板（落入 decision_log.md）

```
## EMNLP 2026 提交决议
- 评估时间：YYYY-MM-DD HH:MM
- D1: PASS/WARN/FAIL（依据：...）
- D2: PASS/WARN/FAIL（依据：...）
- D3: PASS/WARN/FAIL（依据：...）
- D4: PASS/WARN/FAIL（依据：...）
- D5: PASS/WARN/FAIL（依据：...）
- D6: PASS/WARN/FAIL（依据：...）
- D7: PASS/WARN/FAIL（依据：...）
- 总分：X.X / 7
- 决策：GO / HOLD / TURN
- 签字：#1
- 行动：...
```

---

## 7. 版本

- 2026-04-18 v1：初版决策矩阵；与 master plan 时间线一致。

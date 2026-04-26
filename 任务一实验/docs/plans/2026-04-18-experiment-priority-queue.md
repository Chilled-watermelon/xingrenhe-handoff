# W1–W4 实验优先级队列（Experiment Priority Queue）

> 维护人：#1 首席科学家  
> 使用人：#3 Experimenter A、#4 Experimenter B  
> 用途：统一调度 2 位实验员的工作队列；避免 GPU / API / 资源抢占；防止跑重复或无主的实验。  
> 关联：`docs/team/role_prompts.md`、`docs/conflict_prevention.md`、`docs/plans/2026-04-18-go-no-go-matrix.md`

---

## 1. 全局优先级原则

1. **能提升 D1（数字一致性）的复跑 > 能提升 D2 / D3 / D4 的新跑**。
2. **能关闭 R1（baseline fidelity 风险）的实验 > 能扩张 claim 的实验**。
3. **能给主文加一行的实验 > 能写附录一段的实验**。
4. **已有 frozen 数字的 benchmark > 尚未进入主表的 benchmark**。
5. **24h 内可复跑的证据 > 多日才能跑出的实验**（前者直接服务 rebuttal）。

---

## 2. W1（4-18 → 4-25）队列

| 编号 | 任务 | Owner | 预计时长 | 阻塞关系 | 交付物 |
|---|---|---|---|---|---|
| Q-W1-01 | LongMemEval postgt 复跑校验（sanity） | #3 | < 4h | 无 | 新 json（带 `_rerun_20260420` 后缀），一致性 < 0.5% |
| Q-W1-02 | `summarize_official_bench.py --gate-deltas` 校验 | #4 | < 1h | 无 | stdout 日志；数字通过 gate |
| Q-W1-03 | LongMemEval `w/o value` ablation | #3 | < 6h | Q-W1-01 通过后 | `longmemeval_s_100k_gamma_1_hdmm_ablation_value.json` |
| Q-W1-04 | LongMemEval `w/o revision` ablation | #3 | < 6h | Q-W1-01 通过后 | `..._ablation_revision.json` |
| Q-W1-05 | E4 效率表 v0：multi-hop trio 3 列 | #4 | < 8h | Q-W1-02 通过后 | `data/official_bench/efficiency_summary.json` + `docs/plans/2026-04-18-efficiency-table-v0.md` |
| Q-W1-06 | `docs/rebuttal/{longmemeval,locomo,lamp_qa}/evidence.md` 初稿 | #3 | < 4h | 无 | 3 份 evidence.md |
| Q-W1-07 | `docs/rebuttal/{musique,2wikimultihopqa,hotpotqa}/evidence.md` 初稿 | #4 | < 4h | 无 | 3 份 evidence.md |

**W1 硬截止**：4-25 18:00。超时任一项 → #1 调整 W2 队列。

---

## 3. W2（4-25 → 5-02）队列

| 编号 | 任务 | Owner | 预计时长 | 阻塞关系 | 交付物 |
|---|---|---|---|---|---|
| Q-W2-01 | LoCoMo 4 条 ablation（value/retention/flat/revision） | #3 | < 16h | W1 完成 | 4 份 json |
| Q-W2-02 | LaMP-QA 4 条 ablation | #3 | < 16h | W1 完成 | 4 份 json |
| Q-W2-03 | 2Wiki 4 条 ablation（最具代表性） | #4 | < 16h | W1 完成 | 4 份 json |
| Q-W2-04 | Llama-3.1-8B 在 MuSiQue 一行验证 | #4 | < 6h | Q-W1-02 通过 | `eval_llama3.1_8b_n1000.json` |
| Q-W2-05 | E4 效率表扩展：memory family 3 bench 补 latency | #4 配合 #3 | < 6h | W1 完成 | 扩展后的 efficiency_summary.json |
| Q-W2-06 | PersonaMem pilot（5–10 样本沙盒） | #3 | < 4h | 无 | sanity log；若不通过则放弃 |

**W2 硬截止**：5-02 18:00。

---

## 4. W3（5-02 → 5-09）队列

| 编号 | 任务 | Owner | 预计时长 | 阻塞关系 | 交付物 |
|---|---|---|---|---|---|
| Q-W3-01 | NV-Embed-v2 + GPT-OpenIE 一行（仅 MuSiQue） | #4 | < 24h | W2 完成；GPU 释放 | `eval_nvembed_gptopenie_musique_n1000.json` |
| Q-W3-02 | 机制 sanity：mass separation 在 LongMemEval 补一行 | #3 | < 4h | 无 | `task3_mass_separation.py` 输出 |
| Q-W3-03 | ablation 数据回归校验（抽 2 行重跑） | #5 指定 / #3 或 #4 执行 | < 4h | 无 | 一致性 < 0.5% |
| Q-W3-04 | evidence.md 6 份签字前抽检 + 补齐 | #3 #4 分工 | < 6h | 无 | evidence.md v2 |

**W3 硬截止**：5-09 12:00（留给 W4 决策）。

---

## 5. W4（5-09 → 5-16）队列（仅在 HOLD 时启用补强）

| 编号 | 任务（仅 HOLD 时） | Owner | 预计时长 |
|---|---|---|---|
| Q-W4-01 | 修复 D1 WARN 的具体数字复跑 | 相关实验员 | < 6h |
| Q-W4-02 | 补 D2 / D3 / D4 缺失项 | 相关实验员 | < 8h |
| Q-W4-03 | 为 #5 v3 模拟评审提供最新数字 | 全员 | < 4h |

---

## 6. 资源调度规则

### 6.1 GPU

- W1 GPU 优先级：Q-W1-02 > Q-W1-01 > Q-W1-05 > Q-W1-03 > Q-W1-04
- 同一天内 #3 与 #4 同时需要 GPU 时，按队列编号先小后大。
- 冲突升级：#1 仲裁。

### 6.2 API quota（GLM-4-Plus / GPT）

- W2-W3 API 优先级：Q-W3-01（NV-Embed 一行）> ablation 回归 > 新 ablation
- 一次申请 ≤ 24h 窗口；超窗重申。

### 6.3 LLM cache

- `data/llm_cache_v3/` 所有人只读；写入只允许通过现有脚本 hook。
- 不允许清空；旧 cache key 可让新实验瞬时复用。

---

## 7. 失败与熔断

按 SOP §铁律六：任一 Q-W{N}-{M} 在微缩沙盒失败，立即 exit(1) + postmortem，不改阈值强推。

---

## 8. 周报要求

每周周末前：

- #3 在 `docs/standup/experiments_A_YYYYMMDD.md` 写：完成 / 未完成 / 阻塞 / 下周计划。
- #4 在 `docs/standup/experiments_B_YYYYMMDD.md` 同上。

---

## 9. 版本

- 2026-04-18 v1：W1–W4 队列初版；与 standup + master plan + role_prompts 一致。

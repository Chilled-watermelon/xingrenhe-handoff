# Phase 2.0 ｜ Stable 4.0 协同作战计划 V2（master plan，项目落项目版）

> **创建**：2026-04-21 by #1-CS  
> **生效**：2026-04-22 (Day 1)  
> **截止**：2026-05-02 (Day 11, mock_v7 stability confirm)  
> **目标**：从 Overall 3.10 → stable **4.0**（+0.90）；4 datasets 跨 bench 覆盖；mock_v6 + v7 连续 ≥ 4.0  
> **决议依据**：`docs/decision_log.md` D-2026-04-21-16  
> **agent 引用源**：本文件 + 各自 `docs/todo/agent_*.md` Phase 2.0 § + `invocation_prompts/prompt_*_phase2.md`

---

## 0. 战略转移摘要（V1 → V2）

| V1 错误 | V2 修正 |
|---|---|
| #1-CS 自己列 5 项 TODO 当 executor | **#1-CS 只协调 / 巡检 / 仲裁，不执行** |
| 4 agent 收到指令直接干 | **4 agent 全部 SwitchMode 到 plan mode 开工**，先 CreatePlan 自己的子计划 → 等用户审批 → 才执行 |
| OKR 只在 LongMemEval | **跨 bench 覆盖**（LongMemEval / LoCoMo / LaMP-QA / MuSiQue），无可辩驳证据链需 ≥ 3 bench 立 |
| Agent 各自孤立 | **跨 agent 互相对 TODO 负责**（D-16.1 强制责任链） |

---

## 1. 协同框架图

```mermaid
flowchart TB
    User[User: 拍板 + budget + 仲裁停损]
    CS["#1-CS 巡检 + 阻塞解决 + Phase checkpoint"]
    EA["#3-EA OKR-2.5/6/7/8 LongMem + LoCoMo + LaMP-QA"]
    EB["#4-EB OKR-2.1/2/3/4 baselines + MuSiQue fairness"]
    PW["#2a-PW 监控 RELEASE_NOTES + 抄数字 + 终审"]
    RR["#5-RR mock v3/v4/v5/v6/v7 仲裁器"]

    User --> CS
    CS -.每 4h 巡检 blockers.-> EA
    CS -.每 4h 巡检 blockers.-> EB
    CS -.每 4h 巡检 blockers.-> PW

    EA -->|OKR closed JSON 落 data/ablation| RR
    EB -->|OKR closed JSON 落 data/ablation| RR
    EA -.触发抄数字 cheatsheet.-> PW
    EB -.触发抄数字 cheatsheet.-> PW
    PW -->|main.tex commit + git tag| RR

    RR -->|mock review Overall| CS
    RR -.weakness 直接 update agent TODO.-> EA
    RR -.weakness 直接 update agent TODO.-> EB
    RR -.weakness 直接 update agent TODO.-> PW

    CS -->|Overall stable 4.0 x2| User
```

---

## 2. 跨 agent 责任链（D-16.1 强制）

| 触发动作 | 必做 |
|---|---|
| #3-EA / #4-EB OKR closed | 在 `docs/coords/README.md` §3.2 写 `type:okr-closed` 握手 + cc #2a-PW + #5-RR |
| #2a-PW 抄完数字 | `bash scripts/save_main_tex.sh` 留 git tag + 写 closure 握手 cc #5-RR |
| #5-RR mock review 出 weakness | 在对应 agent `docs/todo/agent_X.md` 末尾追加 `T-RR-feedback-N` 段（具体 weakness + 推荐补强动作） |
| 任何 agent 遇阻 ≥ 30 min | 写 `docs/todo/blockers.md` → #1-CS 5 min 仲裁 |

---

## 3. 跨 bench OKR matrix（10 OKR）

详见 `docs/decision_log.md` D-16.2。简表：

| OKR | Bench | 任务 | Owner | Day | Δ Overall |
|---|---|---|---|---|---|
| 2.1 | LongMemEval | Mem0 infer=True 重跑 | #4-EB | 1 | +0.20 |
| 2.2 | LongMemEval | MemoryOS install + run | #4-EB | 2 | +0.10 |
| 2.3 | LongMemEval | PropRAG install + run | #4-EB | 3 | +0.10 |
| 2.4 | **MuSiQue** | NV-Embed-v2 + GPT-OpenIE fairness audit | #4-EB | 4-5 | +0.15 |
| 2.5 | LongMemEval | NLI replacement for revision | #3-EA | 1-2 | +0.15 |
| 2.6 | LongMemEval | N=500 corpus build + 重跑 | #3-EA | 2-3 | +0.05 |
| 2.7 | **LoCoMo** | anti-axiom + query-aware m breakthrough | #3-EA | 4-5 | +0.15 |
| 2.8 | **LaMP-QA** | query-aware m attempt | #3-EA | 6-7 | +0.10 |
| 2.9 | 全 bench | Wilcoxon signed-rank | #5-RR / #3-EA | 6-7 | +0.05 |
| 2.10 | 全 bench | LLM judge cross-family stability | #3-EA | 8 | +0.05 |

---

## 4. Mock review schedule（数据驱动停损）

| Mock | 时点 | 触发条件 | Overall 目标 | 决策 |
|---|---|---|---|---|
| v3 | 4-24 Wed | OKR-2.1 + OKR-2.5 done | ≥ 3.30 | continue / contingency |
| v4 | 4-26 Fri | OKR-2.1-2.4 done | ≥ 3.55 | 主稿锁 v1.5-W2-INTERNAL-REVIEW |
| v5 | 4-29 Mon | + OKR-2.5/6/7 done | ≥ 3.80 | final sprint 准备 |
| **v6** | 5-01 Thu | + OKR-2.8/9/10 done + #2a 抄完 | **≥ 4.0** | **Phase 2.0 PASS, 锁 v2.0-PHASE2-STABLE** |
| v7 | 5-02 Fri | 同 v6 状态再跑 1 次 | ≥ 4.0 stable | confirm + Phase 3.0 trigger |

---

## 5. Day-by-day 概览

```
Day 0 (4-21 Mon): 用户审批 plan + #1-CS 创建 7 文件 + 用户分发 4 prompt
Day 1 (4-22 Tue): #4-EB OKR-2.1 + #3-EA OKR-2.5/6 各自 plan mode 开工
Day 2 (4-23 Wed): OKR 持续 + #2a-PW 监控 RELEASE_NOTES
Day 3 (4-24 Thu): mock_v3 target 3.30
Day 4 (4-25 Fri): OKR-2.4 / OKR-2.7 启动
Day 5 (4-26 Sat): mock_v4 target 3.55
Day 6-7 (4-27/28 Sun-Mon): #3-EA OKR-2.7/8 cross-bench attempt
Day 8 (4-29 Tue): mock_v5 target 3.80
Day 9-10 (4-30/5-01): #2a-PW 终审 + OKR-2.9/10 / mock_v6 target 4.0
Day 11 (5-02 Fri): mock_v7 stability confirm + Phase 3.0 trigger
```

---

## 6. 文件位置索引

| 文件 | 用途 |
|---|---|
| 本文件 `docs/plans/2026-04-22-phase2-master-plan.md` | Phase 2.0 master plan（agents 引用源） |
| `docs/decision_log.md` D-2026-04-21-16 | Phase 2.0 战略决议 + 6 OKR + budget |
| `docs/todo/agent_1_chief.md` Phase 2.0 § | #1-CS 协调（不执行）TODO |
| `docs/todo/agent_2a_writer.md` Phase 2.0 § | #2a-PW 触发驱动抄数字 workflow |
| `docs/todo/agent_3_experiment.md` Phase 2.0 § | #3-EA OKR-2.5/6/7/8/9/10 spec |
| `docs/todo/agent_4_baselines.md` | #4-EB OKR-2.1/2/3/4 spec（新建） |
| `docs/todo/agent_5_reviewer.md` Phase 2.0 § | #5-RR 主动 8h 自检 + mock v3-v7 + weakness 反馈 |
| `invocation_prompts/prompt_2a_phase2.md` | #2a-PW plan mode 启动 prompt |
| `invocation_prompts/prompt_3_phase2.md` | #3-EA plan mode 启动 prompt |
| `invocation_prompts/prompt_4_phase2.md` | #4-EB plan mode 启动 prompt |
| `invocation_prompts/prompt_5_phase2.md` | #5-RR plan mode 启动 prompt |

---

## 7. Phase 2.0 → 3.0 切换条件（D-16.5）

- mock_v6 + mock_v7 连续 2 次 Overall ≥ 4.0 stable
- 10 OKR 全 done OR 8 done + 2 documented defer with explicit contingency
- 4 datasets all touched (LongMemEval / LoCoMo / LaMP-QA / MuSiQue)
- 主稿锁 `v2.0-PHASE2-STABLE` → 进 Phase 3.0（W3-W4 EMNLP 投稿前 narrative 精修 + 第二 backbone Llama-3.1-8B + 终审）

---

## 8. 风险登记 + contingency（D-16.6）

| 风险 | 概率 | 影响 | 应急 |
|---|---|---|---|
| OKR-2.1 HDMM < Mem0 infer=True | 中 (30%) | 高 (-0.30 Overall) | claim 缩水 + hyperparameter sweep |
| OKR-2.7 LoCoMo cross-bench 失败 | 高 (50%) | 中 | 转 PersonaMem pilot OR claim 收紧 |
| MemoryOS install ≥ 4h | 高 (50%) | 低 | defer 到 W3 |
| LLM API quota 周末耗尽 | 低 (10%) | 中 | page 用户 |
| mock_v4 (4-26) Overall < 3.55 | 中 (30%) | 高 | 紧急加 P0g (Llama-3.1-8B 一行) |

---

## 9. 版本

- v1 (2026-04-21 by #1-CS)：Phase 2.0 master plan 落项目，配 D-16；agents 引用此文件作为 Phase 2.0 唯一源

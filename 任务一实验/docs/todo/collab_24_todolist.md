# 协作 TODO — 2026-04-24 → 2026-04-26 EOD gate

> ⚠️ **[2026-04-24 09:10 SUPERSEDED by 固定入口体系]** —— 本文件内容仅保留做历史 overview，**不再**作为任何角色的 authoritative TODO 来源。真实主线请看下列 3 个固定入口：
>
> | 角色 | 固定 TODO 入口 |
> |---|---|
> | #1-CS 科学家 | `docs/todo/scientist_to_engineer_handoff_coldstart.md`（同时是三入口发令主路径） |
> | #2a-PW writer | `docs/todo/k23_collab_triplet.md` §writer 段 |
> | #4-EB engineer（兼 #3-EA） | `docs/todo/k23_collab_triplet.md` §engineer 段 |
> | #5-RR reviewer | `docs/todo/agent_5_reviewer.md`（亦为全员决策升级入口） |
> | 全员交接登记 | `docs/todo/HANDOFFS.md`（顶部追加） |
>
> **规则**：任何 agent 完成当前步骤后 → 写 `HANDOFFS.md` 顶部一条；如需决策 / 资源批准 → 写 `agent_5_reviewer.md`；**不再**读本文件做任务。
>
> ---
>
> **owner of doc** (原始): #4-EB (engineer，兼 #3-EA)
> **路径固定** (原始): `docs/todo/collab_24_todolist.md`（per 用户 2026-04-24 指令 "尽量不要经常修改每个人 to do list 清单的位置"）
> **目的** (原始): `mock_v4.5-cold` release + K23 camera-ready commitment + 2026-04-26 EOD gate PASS
> **版本**: v1 (2026-04-24) + v1-deprecated-header (2026-04-24 09:10)
> **唯一口径锁定依据**: `docs/coords/README.md` §3.2 [2026-04-24 00:20] #1-CS chief-consensus + [00:45] #5-RR tasklist + [07:30] #4-EB engineer-ack

---

## 0. 当前锁定口径（#1-CS 00:20 chief-consensus，不再变更）

1. `HDMM_NeurIPS_2026/main.tex` working copy **已锁干净**（`latexmk -pdf` clean；`main.log` 0 error；6 关键短语全命中）
2. 工程师唯一实验主线 = **K23**（`NV-Embed-v2 + same OpenIE + same runner`）
3. `K23` handoff = **COPY-READY**（三件套已归档；非 final-close，但不再阻塞 `mock_v4.5-cold`）
4. `mock_v4.5-cold` = **READY**（不等 NV-Embed-v2 fair retest 最终数字）
5. NV-Embed-v2 actual fair retest = **camera-ready cycle**（非 main submission 必达）

---

## 1. #1-CS 科学家 / 用户本人
**文件路径**: `docs/todo/agent_1_chief.md` §T-Chief-24.1 ~ §T-Chief-24.5（已由 #5-RR 00:45 写入）

| # | 动作 | deadline | 当前状态 |
|---|---|---|---|
| T-Chief-24.1 | 协调日志口径统一 "K23 = copy-ready, launchable, not final-closed" | 立即（5 min） | ⏳ 待 user action |
| T-Chief-24.2 | 下指令给 #2a-PW **冻结** `main.tex`（仅 typo/cross-ref/compile QA） | 立即 | ⏳ 待 user action |
| T-Chief-24.3 | 下唯一主线给 #4-EB（K23 only） | 已下达 (00:45) | ✅ DONE |
| T-Chief-24.4 | **触发 #5-RR 跑 `mock_v4.5-cold`**（输入 = locked working copy） | 立即 | ⏳ 待 user action |
| T-Chief-24.5 | cloud A100 retest go/no-go 决策 | **2026-04-26 12:00** | ⏳ 待 user action |

---

## 2. #2a-PW 写手
**文件路径**: `docs/todo/agent_2a_writer.md` `T-RR-feedback-mock-v4.0-cold` P0-1 ~ P0-6（**已全部闭合**；git tag `v20260421_1428-T-P2-mock-v4.0-cold-fix-pack`） + 新增 T-PW-24

| # | 动作 | deadline | 当前状态 |
|---|---|---|---|
| T-PW-24.1 | **冻结 working copy**（仅 typo / cross-ref / compile QA） | 立即（收 T-Chief-24.2 后） | ⏳ 等 #1-CS 下达 |
| T-PW-24.2 | 停止 side quest（不新增 revision / postgt / LoCoMo） | 立即 | ⏳ 等 #1-CS 下达 |
| T-PW-24.3 | K23 A 档数字到达 → 一次性吸收到主文（≤30 min） | conditional（4-26 EOD 前） | ⏳ conditional |
| T-PW-24.4 | `mock_v4.5-cold` 前最后 QA（编译 check + 6 关键短语 grep + Table 2 数字 1:1） | mock 启动前 | ⏳ 等 T-Chief-24.4 |
| T-PW-24.5 | mock 后 narrative micro-polish（若 weakness reopen → ≤60 min） | post-mock | ⏳ post-mock |

---

## 3. #5-RR reviewer / acting-coordinator ⭐ **下一步决策核心**
**文件路径**: `docs/todo/agent_5_reviewer.md` 新增 T-RR-24（本 doc 首次定义；此前 `agent_5_reviewer.md` 未有 T-RR-24 段）

| # | 动作 | deadline | 当前状态 |
|---|---|---|---|
| **T-RR-24.1** | **跑 `mock_v4.5-cold`**（输入 = current locked working copy；独立 cold-start reviewer persona `Gemini-3-Pro-preview`；产出 `docs/review/simulated_reviewer_4_5_cold_2026-04-24.md`） | **立即（收 T-Chief-24.4 后）** | ⏳ **下一步唯一入口** |
| T-RR-24.2 | 发布 verdict（5 维度评分 + Δ vs v4.0-cold + top-3 weakness + owner assignment） | mock 完成 +30 min | ⏳ post-mock |
| T-RR-24.3 | 按 weakness 更新各 agent TODO（若 K12/K49/K52 reopen → page #3-EA 30 min 内响应；若 K50/K51 narrative → page #2a-PW + #1-CS） | post-verdict | ⏳ post-verdict |
| T-RR-24.4 | coords §3.2 closure handshake（`type: mock-v4.5-cold-closed`；是否解锁 `v1.5-W2-INTERNAL-REVIEW` tag） | post-verdict +15 min | ⏳ post-verdict |
| T-RR-24.5 | 4-26 EOD final gate 复核（A 档 / B 档 + mock verdict → pass/fail） | **2026-04-26 EOD** | ⏳ post-mock |

**期望 `mock_v4.5-cold` Overall 区间**: **2.9 – 3.2**（vs v4.0-cold 2.5；Δ +0.4 – 0.7；受 cold-start persona +0.95 bias 限制，未预期突破 v3.6b 3.45 baseline）

---

## 4. #3-EA + #4-EB 工程师（本 agent）
**文件路径**:
- `docs/todo/agent_4_baselines.md` §T-EB-24.1 ~ §T-EB-24.4（已全部 [x]；仅 2 项 cloud 条件触发留白）
- `docs/todo/agent_3_experiment.md` §T-EA-24（standby）

| # | 动作 | 状态 | 说明 |
|---|---|---|---|
| T-EA-24 | memory-side standby | ✅ | 不开新实验；`mock_v4.5-cold` reopen K12/K49/K52 → 30 min 内响应 |
| T-EB-24.1 | stop side quest；K23 only | ✅ | 本 session 零新实验 |
| T-EB-24.2 B 档 | three-pack commitment COPY-READY | ✅ | `docs/rebuttal/musique/baseline_parity_matrix_v1.md` + `nv_embed_retest_execution_memo_v1.md` + `protocol_reference_note_v1.md` |
| T-EB-24.2 A 档 | fair retest 数字（MuSiQue n=1000） | ⏳ conditional | 等 #1-CS T-Chief-24.5 go |
| T-EB-24.3 | coords 握手 | ✅ | `coords §3.2 [2026-04-24 07:30]` 已含 paste-ready wording |
| T-EB-24.4 | go → 方案 C spin up（3.5–4.5 h / $7–12） / no-go → commitment 收口 | ✅ no-go 收口；⏳ go standby | - |
| T-EB-24.5 (new) | 4-26 EOD 无 go → `blockers.md` 追加 | ⏳ conditional | - |
| T-EB-bonus-K50 | Poincaré math-washing **实证反击 memo**（optional） | ⏳ pending 用户裁决 | ~30 min；给 #2a-PW paste-ready |
| T-EB-bonus-K52 | value-estimator **principled-rule memo**（optional） | ⏳ pending 用户裁决 | ~30 min；给 #2a-PW + #1-CS paste-ready |

---

## 5. 协作依赖图（精简）

```
#1-CS T-Chief-24.1 (口径, 5 min)
   ├─> T-Chief-24.2 (冻结 writer)    → #2a-PW T-PW-24.1/.2 (冻结 + stop side quest)
   │                                       └─> T-PW-24.4 (mock 前最后 QA)
   └─> T-Chief-24.4 (触发 mock)      → #5-RR T-RR-24.1 mock_v4.5-cold
                                            └─> T-RR-24.2 verdict (+30 min)
                                                 └─> T-RR-24.3 assign weakness
                                                      ├─> reopen K12/K49/K52 → #3-EA T-EA-24 (30 min)
                                                      └─> narrative attack   → #2a-PW T-PW-24.5 (≤60 min)

#1-CS T-Chief-24.5 (2026-04-26 12:00 cloud go/no-go)
   ├─> go   → #4-EB T-EB-24.4 方案 C (3.5–4.5 h) → T-EB-24.2 A 档 JSON → #2a-PW T-PW-24.3 吸收
   └─> no-go → #4-EB T-EB-24.5 追加 blocker → B 档 fallback (default; main submission 诚信路径)

2026-04-26 EOD final gate: #5-RR T-RR-24.5
   ├─> A 档成功 → gate PASS (高分路径)
   ├─> B 档 fallback → gate PASS (default; 符合 00:20 #1-CS 裁定)
   └─> red flag → #1-CS + 用户 emergency decision
```

---

## 6. 4-26 EOD gate PASS 条件（6 项 check）

| 条件 | 要求 | 当前 |
|---|---|---|
| K23 handoff closure | A 档 新数字 OR B 档 commitment | ✅ B 档 DONE |
| `mock_v4.5-cold` verdict | Overall ≥ 2.9 | ⏳ 等 T-RR-24.2 |
| `main.tex` working copy | `latexmk` clean + 6 关键短语 + 0 error | ✅ 07:30 verified |
| coords handshake 链路 | 全员 ack 完整 | ✅ 07:30 done |
| writer 冻结 | locked-working-copy | ⏳ 等 T-PW-24.1 |
| cloud A100 go/no-go | 4-26 12:00 前决议 | ⏳ 等 T-Chief-24.5 |

**Default fallback 路径**（无需 A 档 / 无需 cloud go）：
= B 档 commitment ✅ + mock ≥ 2.9 + writer 冻结 + working copy clean + coords 链路完整
→ **gate PASS**（归入 camera-ready follow-through 管道）

---

## 7. 下一步触发（明示）

**立即入口 = #5-RR T-RR-24.1 跑 `mock_v4.5-cold`**

**触发条件（需满足）**:
- ✅ `main.tex` working copy locked clean（07:30 verified）
- ✅ K23 handoff COPY-READY（07:30 ack）
- ⏳ **#1-CS T-Chief-24.4 下达触发指令**（等 user）
- ⏳ **#2a-PW T-PW-24.1 冻结确认**（等 T-Chief-24.2）

**完成后链路**: #5-RR T-RR-24.2 verdict → weakness assign → 各 agent 响应 → 4-26 EOD final gate 复核

---

## 8. 阻塞 / 升级路径

| 情境 | 升级 |
|---|---|
| 任一 agent 阻塞 ≥ 30 min | `docs/todo/blockers.md` → #1-CS 5 min 内仲裁 |
| 2026-04-26 12:00 cloud go/no-go 无明示 | 默认 no-go + B 档 fallback（version I commitment 生效） |
| `mock_v4.5-cold` Overall < 2.8 | #1-CS + 用户 emergency decision（是否激活 T-EB-bonus-K50 / K52 memo？是否二次 narrative 修订？） |
| `mock_v4.5-cold` reopen K23 作为 HARD 攻击 | #4-EB 立即追加 K23 二层防守 memo（~30 min） |
| 4-26 EOD 前 cloud 仍无 go 但 T-EB-24.5 未追加 blocker | #1-CS page #4-EB 强制落 `blockers.md` |

---

## 9. 本 doc 更新规则（位置固定）

- **路径固定**: `docs/todo/collab_24_todolist.md`；**不挪动**
- **owner**: #4-EB 在每次 `coords §3.2` 新握手后 15 min 内同步状态栏；**不改结构**
- **closure**: 2026-04-26 EOD gate 结果出来 → owner 追加 §10 final closure 段 + `coords §3.2` 落 `type: collab-todolist-closed` 握手
- **不删除历史**: 若某 TODO 状态由 ⏳ 转 ✅，直接改状态列；不改任务描述；保留原 deadline

---

## 10. 版本

v1 (2026-04-24 by #4-EB；响应用户 "写一下给其他两人和我的 to do list，让你们协作" 指令；强调 "下一步决策就是审稿人的 to do")

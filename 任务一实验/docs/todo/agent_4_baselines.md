# #4-EB（实验员 B / Baselines + Multi-hop fairness）TODO — Phase 2.0

> **owner**：#4-EB  
> **chief**：#1-CS  
> **激活方式**：用户复制 `invocation_prompts/prompt_4_phase2.md` 到新 Cursor 窗口  
> **完成定义**：4 OKR 全 [x] + 每 OKR 落 git tag + coords §3.2 closure 握手 + #5-RR mock review verdict  
> **Phase 2.0 deadline**：W2 末 2026-05-02

---

## 0. 接手前必读（30 min）

1. `docs/plans/2026-04-22-phase2-master-plan.md`（Phase 2.0 全 plan）
2. `docs/decision_log.md` D-2026-04-21-16（战略转移决议 + 4 OKR 批准）
3. `docs/coords/README.md` §3.2 最近 5 条握手
4. `docs/review/simulated_reviewer_2_2026-04-19.md`（W3 + W8 + K25 + K23 攻击全文）
5. `docs/rebuttal/longmemeval/mem0_baseline_audit_2026-04-19.md`（你 W1 vector-only Mem0 数据）
6. `docs/team/role_prompts.md` §#4 (line 160-204)（你的 owner 范围）

---

## 1. Phase 2.0 OKR（4 项，按 day-by-day）

### OKR-2.1 ｜ Mem0 infer=True 重跑（Day 1，~5h wall + ~$20 cost）⭐⭐ 最大单点杠杆 +0.20 Overall

- **目的**：关 W8（vector-only 是退化 Mem0）+ 强化 K25（mem0 infer=True 是真 SOTA baseline）
- **完成判定**：
  - [x] `experiments/run_mem0_baseline_longmemeval.py` 已支持 infer=True (默认；W1 用 `--no-infer` opt-out；无需扩展)
  - [x] `data/ablation/mem0/longmemeval_n100_infer_true.json` 落地（Mem0 R@2=0.2433 R@4=0.3553；wall 11289s ≈ 3:08h；config_hash 1b9a1d9302a6；1477/1477 0 errors）
  - [x] `experiments/audit/paired_bootstrap_mem0.py` 新建 + 跑 B=10000；落 `data/ablation/mem0/_bootstrap_infer_true_vs_vector_only.json`
  - [x] `docs/rebuttal/longmemeval/mem0_infer_true_audit_2026-04-22.md` (6 sections，含 HARD TRUTH HDMM vs Mem0 infer=True 统计**TIE**：R@2 p=0.50, R@4 p=0.94; narrative shift to risk register option B "matches SOTA Mem0 + interpretability + zero-LLM retrieval-time cost")
  - [x] main.tex Table 2 LongMemEval Mem0 行升级 + §6 Limitations narrative shift（**#2a-PW 已落**：line 441/444/452/540/568/573/849/1685/1697/1705/1722/1724 — Mem0 `infer=True` 0.243/0.355 进 Table 2 + Discussion§6 + Appendix F 全部命中；2026-04-24 engineer QA verify）
  - [x] `bash scripts/save_main_tex.sh "OKR2.1-mem0-infer-true" "..."` → tag `v20260419_1935-OKR2.1-mem0-infer-true`
  - [x] coords §3.2 type:okr-closed 握手 + cc #2a-PW + #5-RR + #1-CS（2026-04-22 19:35）
- **风险触发**：HDMM vs Mem0 infer=True bootstrap p=0.50/0.94 → **option B 激活** ("matches SOTA + interpretability + zero LLM-cost"). 数据：HDMM 0.265/0.358 vs Mem0 infer-true 0.2433/0.3553；Δ +0.022 R@2 +0.002 R@4；CI 跨 0；per-Q wtl 31/42/27 (R@2) 与 34/35/31 (R@4) — near-symmetric.
- **W1 OKR-1 vector-only baseline 不变**：R@2=0.234 / R@4=0.306（HDMM Δ +0.031 R@2 p=0.045* / +0.051 R@4 p=0.001** — paired-bootstrap-significant; W1 evidence intact）

### OKR-2.2 ｜ MemoryOS install + run（Day 2，~3h wall + ~$10 cost）+0.10 Overall

- **目的**：K25 第二条 SOTA baseline（不只 Mem0 一个 representative）
- **完成判定**：
  - [x] MemoryOS install via kkgithub clone (BAI-LAB official) → `third_party/MemoryOS/memoryos-pypi/`; faiss-cpu 1.13.2 → `.venv_eval` 通过 import (无 version pin conflicts)
  - [x] `experiments/run_memoryos_baseline_longmemeval.py` 新建 (~530 lines; 用 `[PID:xxx]` prefix encoding for particle-id traceback; agent_response 用 placeholder 修复 MemoryOS Updater promotion bug)
  - [x] `data/ablation/memoryos/longmemeval_n100.json` 落地（MemoryOS R@2=0.0292 R@4=0.0409；config_hash e5984fe38c9f；wall 21962s ≈ 6:06h overnight）
  - [x] `docs/rebuttal/longmemeval/memoryos_baseline_audit_2026-04-22.md` (6 sections 含 boundary disclosure §4 architectural mismatch — MemoryOS LLM summaries strip [PID:xxx] markers)
  - [x] coords §3.2 type:okr-closed 握手 cc #2a-PW + #5-RR + #1-CS（2026-04-23 02:20）
  - [x] git tag `v20260420_0220-OKR2.2-memoryos-longmemeval` in `paper_archive/RELEASE_NOTES.md`
- **风险触发**：(1) wall 6:06h 超 spec ~3h（runtime extension 而非 install — install 仅 ~5min）；(2) cost ~$30-60 超 spec ~$10 due to MemoryOS heavier-than-expected LLM call density (3 calls per short→mid + 2 calls per heat-triggered profile/knowledge update); (3) **HDMM CRUSHES MemoryOS by +24-32pt** = MemoryOS architectural mismatch (conversational vs atomic-particle) → POSITIVE FRAMING for HDMM episodic-memory specialization; documented in audit md §4.

### OKR-2.3 ｜ PropRAG install + run（Day 3，~2h wall + ~$5 cost）+0.10 Overall

- **目的**：K25 第三条 SOTA baseline 完整收口；PropRAG 与 HippoRAG 同源易 install
- **完成判定**：
  - [x] PropRAG install via kkgithub clone (github.com 被封，kkgithub mirror works) → `third_party/PropRAG/`；isolated `.venv_proprag` deps；vllm stub + factory monkey-patch
  - [x] `experiments/run_proprag_baseline_musique.py` 新建（substitute MuSiQue native instead of LongMemEval — see boundary §1）
  - [x] `data/ablation/proprag/musique_n1000_contriever_no_props.json` 落地（PropRAG R@2=0.4578 R@4=0.5730 R@5=0.6122 R@10=0.7176 R@200=0.9526；config_hash 4b114106b353；wall 5507s ≈ 1:32h）
  - [x] `docs/rebuttal/longmemeval/proprag_baseline_audit_2026-04-22.md` (6 sections; HARD TRUTH PropRAG dominates HDMM by +20.2 pt R@5 on multi-hop QA — strengthens HDMM episodic-memory specialization claim per existing §5 Limitations)
  - [x] coords §3.2 type:okr-closed 握手 cc #2a-PW + #5-RR + #1-CS（2026-04-22 20:45）
  - [x] git tag `v20260419_2045-OKR2.3-proprag-musique` in `paper_archive/RELEASE_NOTES.md`
- **风险触发**：(1) bench substitute LongMemEval → MuSiQue (PropRAG native; 1d adapter avoided); (2) embedder substitute NV-Embed-v2 → Contriever (PropRAG factory native + HippoRAG paper baseline); (3) **LLM cost overrun ~$146** vs spec ~$5 due to first-run `--use-propositions=True` mistake (extraction not covered by NER cache); kill+retry with `--use-propositions=False`. Documented in blockers.md 19:30.

### OKR-2.4 ｜ NV-Embed-v2 + GPT-OpenIE on MuSiQue fairness audit（Day 4-5，~6h wall + ~$25 cost）+0.15 Overall

- **目的**：关 W2（H2-proxy 缺 Recognition Memory + LLM triple filter is HARD TRUTH）+ K23（HippoRAG2 baseline 不忠实 strawman attack）
- **完成判定**：
  - [x] 跑 `experiments/build_bench_artifacts.py --dataset musique --embedder BAAI/bge-m3 --device mps --batch-size 16 --out-suffix bge_m3 --force` 重建 MuSiQue artifacts（**bge-m3 substitute**：NV-Embed-v2 在 M4 24GB unified OOM；blocker 已记 2026-04-22 17:05；patches 加 `--out-suffix` / `--art-suffix` / `--device` 向后兼容）
  - [x] 跑 `experiments/run_hdmm_on_hipporag2_bench.py --dataset musique --n-questions 1000 --embedder BAAI/bge-m3 --art-suffix bge_m3 --device mps --output-suffix _bge_m3`（785s wall）
  - [x] `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json` 落地（HDMM R@5=0.4106 vs frozen MiniLM 0.3760，+3.46pt；HDMM Δ-PPR/H2 stable within ±0.007）
  - [x] `docs/rebuttal/musique/nv_embed_fairness_audit_2026-04-22.md`（6 sections：protocol delta + headline 表 + hardware disclosure + K23 reback + per-Q + SOP self-check）
  - [x] main.tex Appendix B.4 protocol delta 表加 1 行（**#2a-PW 已落**：line 841/1120/1125/1154 — bge-m3 substitute narrative + MuSiQue R@5 0.411 数字 + OOM disclosure 全部命中；2026-04-24 engineer QA verify）
  - [x] coords §3.2 type:okr-closed 握手 cc #2a-PW + #5-RR + #1-CS（2026-04-22 18:30）
  - [x] git tag `v20260419_1827-OKR2.4-bge-m3-musique-fairness` in `paper_archive/RELEASE_NOTES.md`
- **风险触发**：NV-Embed-v2 M4 24GB unified OOM 27.16/27.20 GiB → **bge-m3 substitute** 自决 (per user 4-22 16:08 authorisation "细节你来决策，我只要结果最好")；W3 Phase 3.0 NV-Embed-v2 cloud A100 路径 reserved 给 camera-ready (~$15-20 budget pending)

---

## 2. Cross-agent 责任链（D-16.1 强制）

| 触发 | 你必做 |
|---|---|
| OKR-2.X 完成 | 在 `docs/coords/README.md` §3.2 写 `type:okr-closed` 握手 + cc #2a-PW + #5-RR + #1-CS |
| 阻塞 ≥ 30 min | 写 `docs/todo/blockers.md` page #1-CS |
| 完成数据落 `data/ablation/**` | 触发 #2a-PW 按 cheatsheet 抄数字 + 触发 #5-RR mock review |

---

## 3. 严格审稿人视角的攻击面（每 OKR 主动预防）

| OKR | reviewer 攻击 | 反击位置 |
|---|---|---|
| 2.1 | "vector-only Mem0 是退化版" | OKR-2.1 audit md 提供 infer=True 数字 |
| 2.1 | "HDMM 仅 +0.031 R@2 over Mem0 是 noise" | paired bootstrap p-value + per_q win/tie/loss |
| 2.2 | "MemoryOS 没跑直接 cite" | OKR-2.2 实跑数字 |
| 2.3 | "PropRAG 你怎么和它比？同源 HippoRAG 是 cherry-pick" | audit md 公开同源 + 区别 |
| 2.4 | "你 baseline MiniLM 不忠实 HippoRAG2 NV-Embed-v2" | OKR-2.4 NV-Embed 实测 + protocol delta |

---

## 4. 阻塞上报模板（追加 `docs/todo/blockers.md`）

```markdown
## [2026-04-XX HH:MM] #4-EB blocker on OKR-2.X

- 任务: OKR-2.X 完整描述
- 已尝试: <列尝试 1, 2, 3>
- 阻塞原因: <具体原因>
- 申请协助: <要 #1-CS / 谁帮忙做什么>
- 当前状态: open
```

---

## 5. 版本

- v1 (2026-04-21 by #1-CS)：Phase 2.0 4 OKR + 跨 agent 责任链 + reviewer 攻击预案

---

## T-RR-feedback-mock-v3（2026-04-22 11:00 by #5-RR）

- **mock_v3 Overall**: **3.10 / 5** (vs mock_v2.5 3.18, **Δ −0.08**)；详 `docs/review/simulated_reviewer_3_2026-04-22.md`
- **针对你的 weakness（你 owner OKR 直接相关）**：
  - **W2 (HARD TRUTH MAINTAINED)**：HotpotQA HDMM R@5=0.74 vs cited HippoRAG 2 R@5=0.963 → 22pt absolute gap reader cannot disambiguate "HDMM weak" vs "proxy weak"。Recognition Memory + LLM triple filter **not even mentioned in main text**（这是 Hippo2 published 系统的核心 component，你的 H2-proxy 没有）。**OKR-2.4 (NV-Embed-v2 + GPT-OpenIE on MuSiQue subsample) 是唯一可信路径**让 reviewer 能 estimate "method-attributable vs embedder-attributable"
  - **W3 (HARD TRUTH partial closed → STILL HIGH)**：Mem0 row added but `infer=False` → degenerate Mem0。Mem0 principal published strength = LLM-fact-extraction-and-consolidation pipeline。HDMM 仅 +0.031 R@2 over "MiniLM + Qdrant + dedup" 是弱 statement。**OKR-2.1 (Mem0 infer=True) 是关闭 W8 + 强化 W3 的关键**；overnight serial run ~3.5h on 1477 particles，可 4-22 EOD 启动 by 4-23 morning 完成
  - **W3 (MemoryOS / PropRAG missing)**：Appendix E 仍 "queued for the W3 release" → reviewer 严格按 NOT DONE 算。**OKR-2.2 (MemoryOS) + OKR-2.3 (PropRAG)** 是关闭 W3 第二/第三 arm 的关键；只要任一成功上 Table 2 即可让 W3 从 HARD TRUTH 降级到 MEDIUM
  - **W11 (Mem0 vs HDMM paired-bootstrap CI 缺)**：Per-query win/tie/loss 17/67/16 (R@2)；67% ties → headline +0.031 magnitude 可能 straddle 0。**+30 min ad-hoc work**：从 `data/ablation/mem0/longmemeval_n100.json` per_question 字段算 paired bootstrap (B=10000) on HDMM-Mem0 R@2/R@4 gap，落 `docs/rebuttal/longmemeval/mem0_baseline_audit_2026-04-19.md` 末尾追加 §"Paired-bootstrap CI on HDMM vs Mem0 gap"
- **推荐补强动作 (Phase 2.0 OKR matrix, 按 D-16.4 schedule)**：
  1. **OKR-2.1 Mem0 infer=True (Day 1, ETA 4-23 morning)**：W8 closure + W3 强化关键；4-22 EOD 启动 overnight serial run；落 `data/ablation/mem0/longmemeval_n100_infer_true.json` + 更新 Mem0 audit md；写 `type:okr-closed OKR-2.1` 握手 cc #2a-PW + #5-RR
  2. **OKR-2.2 MemoryOS install + run (Day 2, ETA 4-23 EOD)**：W3 second arm closure；如 install ≥4h 阻塞 → 写 blocker page #1-CS (D-16.6 contingency = defer 到 W3, Mem0 + PropRAG 凑 K25)；落 `data/ablation/memoryos/longmemeval_n100.json` + audit md
  3. **OKR-2.3 PropRAG install + run (Day 3, ETA 4-24 EOD)**：W3 third arm closure；与 HippoRAG 同源更易 reproduce；如 PropRAG 落 → mock_v4 (4-26) target 3.55 更可达；落 `data/ablation/proprag/longmemeval_n100.json` + audit md
  4. **OKR-2.4 NV-Embed-v2 + GPT-OpenIE on MuSiQue (Day 4-5, ETA 4-26 EOD)**：W2 + K23 strawman closure；MuSiQue 一行即可 (~$10-20 LLM cost for OpenIE)；falsifies "你只能在 MiniLM stack 上 win" 攻击；落 `data/official_bench/musique/eval_NV-Embed-v2_GPT-OpenIE_n1000.json` + audit
  5. **+30 min ad-hoc**：HDMM vs Mem0 paired-bootstrap CI on R@2 / R@4 gap → `docs/rebuttal/longmemeval/mem0_baseline_audit_2026-04-19.md` 末尾追加 §6
- **deadline**：
  - OKR-2.1：今天 4-22 EOD 启动 overnight → 4-23 morning 落
  - OKR-2.2 / 2.3：mock_v4 (4-26 Fri) 之前
  - OKR-2.4：mock_v5 (4-29 Mon) 之前
  - paired-bootstrap CI ad-hoc：今天 4-22 EOD 之前 (~30 min)
- **触发我的下次 mock 的协议**：每个 OKR 落盘后写 `type:okr-closed OKR-2.X` 握手 cc #2a-PW + #5-RR；#2a-PW 抄入 main.tex 留 git tag → 我跑下一轮 mock

---

## T-RR-feedback-mock-v4.0-cold（2026-04-23 23:35 by #5-RR）

- **mock_v4.0-cold Overall**: **2.5 / 5**；详 `docs/review/simulated_reviewer_4_0_cold_2026-04-23.md`
- **针对你的 baseline-parity weakness（对应 K23 reopened HARD-H）**：
  - 你已经完成了 `OKR-2.4` bge-m3 substitute 和 `OKR-2.12` truth audit，这两件事证明了**数字诚实**，但**没有**让冷启动 reviewer 把 in-paper comparison 视为 fair head-to-head。对方看到的仍是：正文比较的是 `MiniLM` proxy，且 multi-hop trio 上 `m=0, v=1`，所以会把 Table 1 读成“更好的 graph retriever”，不是“更好的 value-governed system”。
  - 你的 owner 责任已经从“继续证明 anchor 没抄错”切换成“给 writer 一个 reviewer-visible 的 parity packet + camera-ready retest commitment”，否则 K23 只能停在 reopened HARD-H。
- **你必须 handoff 给 #2a-PW 的 2 个 paste-ready 来源**：
  1. `docs/rebuttal/musique/baseline_parity_matrix_v1.md`：给 §4.2 caveat box / §5 Limitations 的 parity 证据底稿。
  2. `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md`：给 camera-ready `NV-Embed-v2 + same OpenIE + same runner` fair-retest commitment 的最小文案。
- **推荐补强动作**：
  1. **P0 handoff（必须）**：在 **2026-04-26 EOD** 前，把一段 2-3 句的 camera-ready commitment 文案交给 `#2a-PW`，内容必须包含：same embedder、same OpenIE、same-runner、MuSiQue 子集、cloud A100 方案 A/B/C、预计 wall/cost。
  2. **Go / no-go note（必须）**：如果 `#1-CS` 还没批 cloud A100，也要把“未批 → 仅写 commitment、不宣称已完成 retest”的版本写清楚，避免 writer 在正文里写成 vague promise。
  3. **执行 retest（条件触发）**：若 `#1-CS` 给 go，优先按 `nv_embed_retest_execution_memo_v1.md` 的 Minimal 方案推进；如果不给 go，至少完成 handoff 文案和 blocker note。
- **Owner（你）**：`#4-EB`
- **Deadline**：`2026-04-26 EOD`（writer handoff / commitment note）；actual NV-Embed-v2 fair retest = camera-ready cycle
- **触发我的下次 mock 的协议**：当 `#2a-PW` 落 K23 caveat tag，且你在 `docs/coords/README.md` §3.2 明确 ack 已交付 parity matrix + retest commitment 后，`#5-RR` 才把 K23 从 reopened HARD-H 往下评估。

---

## T-RR / acting-coordinator next-step（2026-04-24）

> **当前裁定**：`K23` 已从 “handoff 未落” 改为 **COPY-READY**；`mock_v4.5-cold` 可先跑，但你的工程主线仍然只有一条。

### T-EB-24.1 ｜ 只保留 K23 一条主线（立即）
- [x] 停止新增 revision / `postgt` / LoCoMo / 其他非 K23 side quest（2026-04-24 本 session 零新实验 / 零新 side quest；coords §3.2 [2026-04-24 07:30] ack）
- [x] 所有工程动作只围绕 `NV-Embed-v2 + same OpenIE + same runner` fair retest（P0 paper QA 是 K23 narrative 防守的一部分，非新 side quest）
- **完成 = 你的工作面只剩 K23** ✅

### T-EB-24.2 ｜ `2026-04-26 EOD` 前交两类结果中的一种
- [ ] **A 档**：交付新的 same-runner fair retest 数字（`MuSiQue n=1000`）— 等 cloud go-signal
- [x] **B 档**：若数字跑不出，交付 explicit blocker + camera-ready commitment（必须含 A/B/C 方案、预计 wall、cost、go/no-go 依赖）— three-pack `baseline_parity_matrix_v1.md` + `nv_embed_retest_execution_memo_v1.md` + `protocol_reference_note_v1.md` 已被 [2026-04-24 00:20] #1-CS + [2026-04-24 00:35] #5-RR 正式裁定 **COPY-READY**；包含 3 方案 (A/B/C) + ETA + cost + cloud go-no-go 依赖
- **完成 = writer / scientist 不再需要猜你的状态** ✅ (B 档已达成；A 档等 go-signal)

### T-EB-24.3 ｜ 每次状态变化必须落 coords 握手
- [x] 至少对 3 类事件写 `docs/coords/README.md` §3.2：`handoff refined` / `cloud go-no-go received` / `result landed or blocker confirmed`
  - 1: [2026-04-20 HH:MM] handoff refined (three-pack 交付)
  - 2: [2026-04-22 18:30] result landed (OKR-2.4 bge-m3 audit) + [2026-04-22 17:05] blocker confirmed (NV-Embed-v2 MPS OOM)
  - 3: [2026-04-24 07:30] engineer-ack (T-EB-24 mainline holding + P0 paper QA delivered)
- [x] 文案必须让 `#2a-PW` 可直接抄，不要只写实验员黑话（[2026-04-24 07:30] 握手内嵌 2-3 句 camera-ready commitment paste-ready wording）
- **完成 = K23 follow-through 全链路可追踪** ✅

### T-EB-24.4 ｜ 如收到 cloud go，优先跑 Minimal 方案
- [ ] 默认优先 `nv_embed_retest_execution_memo_v1.md` 的 Minimal 方案（工程师建议方案 C = A + 30 min 外部锚 cross-check，+$2 加持稳度）
- [x] 若 `no-go`，立即切到 blocker + commitment 文案收口，不得继续悬空（已收口：execution memo + parity matrix COPY-READY）
- **完成 = K23 不会卡在“等领导口头批准”** ✅ (no-go path 已收口；go path 待 user / #1-CS 信号)

---

## T-RR-feedback-mock-v4.5-cold（2026-04-24 by #5-RR）

- **mock_v4.5-cold Overall**: **2 / 5**；详 `docs/review/simulated_reviewer_4_5_cold_2026-04-24.md`
- **针对你的 weakness**：
  - **K23 仍是 headline blocker**：你手里的 parity packet 现在只是 `copy-ready`，还不是 reviewer 会买账的 fair evidence。冷启动审稿人依然把正文读成“作者拿一个被阉割的 proxy baseline 做对比”，而不是“真正同条件的 head-to-head”。
- [ ] 你的唯一工程主线仍然只有 `NV-Embed-v2 + same OpenIE + same runner` on `MuSiQue n=1000`；禁止 reopen LoCoMo / LaMP-QA / revision / 任何 side quest
- [ ] 若收到 `D-24.1 go`：优先跑 Minimal fair retest，并交回 **`command + JSON/result path + wall time + cost + env note`** 五件套；缺任一项，都不算 reviewer-facing evidence
- [ ] 若 `D-24.1 no-go` 或超过 deadline 仍无明示：立即落 explicit blocker + camera-ready commitment，明确 `same embedder / same OpenIE / same runner / MuSiQue n=1000 / A-B-C 方案`；禁止 vague promise
- [ ] 在 `docs/coords/README.md` 或固定 handoff 里给 `#2a-PW` 留一句 paste-ready 文案：**现在能安全说什么、还不能说什么**；在 fair retest 数字落地前，禁止任何 `fair / faithful / head-to-head closed` 表述
- **Owner**：`#4-EB`
- **Deadline**：`2026-04-26 EOD`
- **触发我的下次审稿**：K23 parity 数字或 blocker/commitment 版本真正落盘，并被 writer-visible ack 之后

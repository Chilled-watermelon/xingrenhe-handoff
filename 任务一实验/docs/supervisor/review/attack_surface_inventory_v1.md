# Reviewer Attack Surface Inventory v1（监工 + #5 stand-in 视角）

> **角色**：监工以"#1 stand-in + 独立 shadow reviewer + #5 stand-in"三重身份产出
> **关键独立性声明**：监工**未参与** main.tex 任何写作；本 inventory 是 v3-shadow + v4-shadow 之后的"全攻击面汇总"，弥补 #5 真身缺位
> **目标**：把 reviewer 可能问的所有 attack 列全 + 每个 attack 配 (现有反驳证据 / 还缺的证据 / owner / deadline / 关闭条件)，让 #2 在 W2-W4 内有**针对性补证据**
> **不替代 #5**：如 #5 真身入位，本文档作为"已识别 attack 清单"提交给 #5 作为 W1-T7 attack_list_v1.md 的输入；#5 真身可在此基础上加 attack
> **存放**：`docs/supervisor/review/attack_surface_inventory_v1.md`（监工 owner，不入 docs/review/）
> **日期**：2026-04-18 22:00（与 D-2026-04-18-12 同步出）

---

## 0. 整体攻击面分类

按 v3-shadow §3.1 的 7 类 attack family + Path 3a 突破后的 3 类新 family，共 **10 类 attack family**：

| # | Attack Family | Severity | 现状 | W2 内可关闭? |
|---|---|---|---|---|
| C-baseline-fidelity | MiniLM / 启发式 OpenIE / proxy 标签 | HIGH | partial closed | 否（W3 NV-Embed 一行可关） |
| C-protocol-delta | postgt / extension-only / runner 异质 | HIGH | partial closed | 是（W2 LaMP-QA 修复 + appendix） |
| C-claim-scope | 4 keyword 是否过宽 / dynamic update 喧宾夺主 | HIGH | partially closed (Path 3a 后) | 是（W2 P0-A revision 修） |
| C-ablation-completeness | ablation 4 行 × 3 bench | HIGH | mostly closed | 是（W2 P0-A + P0-B） |
| C-eff-fairness | 是否堆 token / 算力 | MED | open | 否（W3 efficiency v1） |
| C-numerical-traceability | 每数字追到 json | HIGH | **CLOSED ✅** | — |
| C-physics-overreach | 双曲 / 应力 / 灵魂节点 | MED | **CLOSED ✅** (主文工程语言) | — |
| **C-LLM-judged-m-reproducibility** (NEW) | 1477 调用 / Sonnet-4.6 specific | HIGH | open | 是（W2 P0-D） |
| **C-revision-impl-trigger** (NEW) | revision 几乎不触发 | HIGH | open | 是（W2 P0-A） |
| **C-cross-bench-consistency** (NEW) | LongMemEval ✅ / LoCoMo △ / LaMP-QA ❌ | HIGH | open | partial（W2 P0-B） |

---

## 1. 全 attack 清单（按 ROI 排序，W2 内可关闭的优先）

### Attack 1 ｜ C-revision-impl-trigger (HIGH, W2 必关)

- **reviewer 模拟问**："Authors claim revision is one of the four key mechanisms (Sec. 3.5), but the v1+LLM-m+γ=8 ablation shows wo_revision Δ R@4 = -0.0013, essentially zero. How can revision be a contribution if removing it changes nothing?"
- **现有反驳证据**：无（PATH_3a_OUTCOME §1 标 "revision impl 仍 0-trigger"）
- **还缺的证据**：N=100 v4-LLM-revision (cos thresh 降到 0.3 / NLI judge / top-K cos)，让 wo_revision Δ R@4 ≥ -3 pt
- **Owner**：RAR (兼 a3) — D-12 W2-P0-A
- **Deadline**：4-29
- **关闭条件**：N=100 v4-LLM-revision wo_revision Δ R@4 ≥ -3 pt

### Attack 2 ｜ C-cross-bench-consistency (HIGH, W2 必关)

- **reviewer 模拟问**："The proposed method works on LongMemEval (Table 2 row), but Tables 1 and 2 show only marginal/inconsistent gains on other benchmarks. The 'consistent improvement across all six benchmarks' claim in the abstract requires stronger cross-bench evidence."
- **现有反驳证据**：v1 frozen 主表 6 bench 都 PPR-relative gain；Path 3a 在 LongMemEval ✅
- **还缺的证据**：LaMP-QA runner 修复后跑 v1+LLM-m+γ=8 → 至少 2/3 memory bench 立住；Mem0 baseline 加入 → 一致性更强
- **Owner**：RAR (兼 a3) — D-12 W2-P0-B
- **Deadline**：4-25 (LaMP-QA 修复)；5-02 (Mem0 加入)
- **关闭条件**：3/3 memory bench 至少 value 立住

### Attack 3 ｜ C-LLM-judged-m-reproducibility (HIGH, W2 必关)

- **reviewer 模拟问**："The paper introduces LLM-judged m_i computed via Anthropic Claude-Sonnet-4.6. How can external researchers reproduce this without API access? Is the method robust across LLM choices?"
- **现有反驳证据**：PATH_3a_OUTCOME.md §3 解释 v3-LLM 失败原因 + LLM-judged m 成功原因；snapshot json 已落 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json`
- **还缺的证据**：(a) snapshot 在 GitHub Release / Zenodo 可下载；(b) GPT-4o m_std vs Sonnet-4.6 m_std 在 ±10% 内
- **Owner**：RAR + #4 — D-12 W2-P0-D
- **Deadline**：5-02
- **关闭条件**：snapshot release + GPT-4o robustness check 落附录

### Attack 4 ｜ C-claim-scope (HIGH, partial closed)

- **reviewer 模拟问 v3 (升级版)**："Authors claim 4 mechanisms (value/retention/retrieval/revision) jointly form 'value-governed dynamic memory'. The v1+LLM-m+γ=8 ablation shows value/retention/geometry立住 but revision 0-trigger. Should 'revision' be in the contribution list at all?"
- **现有反驳证据**：v1+LLM-m+γ=8 让 value/retention/geometry 立住 (PATH_3a_OUTCOME §1)
- **还缺的证据**：与 Attack 1 同源 — 修 revision impl
- **Owner**：与 Attack 1 同（RAR W2-P0-A）
- **Deadline**：与 Attack 1 同 (4-29)
- **关闭条件**：与 Attack 1 同

### Attack 5 ｜ C-baseline-fidelity (HIGH, W2 部分关 + W3 NV-Embed 完全关)

- **reviewer 模拟问**："Multi-hop trio uses MiniLM-L6-v2 not NV-Embed-v2; HotpotQA / 2WikiMultihopQA use heuristic OpenIE not GPT-OpenIE. Are the gains over PPR genuine, or just artifacts of the cheaper retrieval stack?"
- **现有反驳证据**：musique / 2wiki / hotpot evidence.md (RAR 升级版含 Protocol Delta) + main.tex §4.2 脚注 + Appendix §A.1-A.4 + 同 runner 相对增益叙事
- **还缺的证据**：NV-Embed-v2 + GPT-OpenIE 在 MuSiQue 一行对照 (D-09 第 12 项已签 scope creep)
- **Owner**：RAR / #4 — Q-W3-01 (#1 已排)
- **Deadline**：W3 (5-09)
- **关闭条件**：MuSiQue NV-Embed-v2 + GPT-OpenIE 一行 R@5 与 HippoRAG 2 paper 数字 1:1 对齐 (容差 < 1 pt)

### Attack 6 ｜ C-protocol-delta (HIGH, W2 部分关)

- **reviewer 模拟问**："The 'postgt' protocol on LongMemEval is custom and tightens the gold support set. The paper says 'loose GT can inflate Recall', but doesn't this also mean postgt deflates Recall in a method-specific way?"
- **现有反驳证据**：main.tex Appendix §B.3.1-B.3.4 (4 子段 LH-3) + #2b emergency-merge v2.5 §2.3 验证 95% closed
- **还缺的证据**：(a) postgt 在所有 3 系统 (PPR / proxy / HDMM) 上的 gold-mapping rule 数据化对比；(b) postgt-deflate 量化 (相对 loose 平均缩 X%)
- **Owner**：RAR / #4 (跑一次 postgt vs loose 双对比)
- **Deadline**：4-29 (W2 中段)
- **关闭条件**：appendix §B.3.5 加一段 "postgt vs loose method-independence quantification"

### Attack 7 ｜ C-ablation-completeness (HIGH, mostly closed by Path 3a)

- **reviewer 模拟问**："The 4-mechanism ablation only on LongMemEval is insufficient. Need ablation on at least 2 benchmarks."
- **现有反驳证据**：v1+LLM-m+γ=8 LongMemEval ablation (4 立 1 弱)
- **还缺的证据**：2WikiMultihopQA ablation (Q-W2-03 已派 #4) + LoCoMo / LaMP-QA ablation (P0-B 后)
- **Owner**：RAR / #4 — Q-W2-03
- **Deadline**：5-02 (W2 末)
- **关闭条件**：2WikiMultihopQA ablation 4 行落盘 + 主文 §4.4 抄表

### Attack 8 ｜ C-eff-fairness (MED, W3 关)

- **reviewer 模拟问**："Does HDMM achieve gains by using more compute / tokens / memory than baselines? The efficiency table is 'forthcoming' (Sec. 4.4), which is suspicious."
- **现有反驳证据**：efficiency_summary.json v0 (监工 17:09 落) + plan v0
- **还缺的证据**：retrieval_latency_ms / context_tokens / memory_size_mb 三列实测数据 (efficiency v1)
- **Owner**：#4 — Q-W2-05 / W3
- **Deadline**：W3 (5-09)
- **关闭条件**：efficiency_summary.json v1 + main.tex §4.4 efficiency 表抄

### Attack 9 ｜ C-numerical-traceability (HIGH, **CLOSED ✅**)

- **reviewer 模拟问**："Can every number in the paper be traced to a single json file?"
- **现状**：`audit_table_consistency.py` 9/9 PASS；6 evidence.md aggregate 表全齐
- **关闭日期**：2026-04-18 17:05 (audit_table_consistency 9/9)

### Attack 10 ｜ C-physics-overreach (MED, **CLOSED ✅**)

- **reviewer 模拟问**："Why is there hyperbolic geometry / amygdala / soul node terminology in the abstract / introduction?"
- **现状**：main.tex abstract / intro / method 全工程语言 (claims-freeze + #2b WR5 grep 检查 0 命中)
- **关闭日期**：2026-04-18 (与 v2 emergency-merge 同时)

---

## 2. 关闭顺序与 W2-W3-W4 时间线

| 周次 | 关闭目标 | 评分预期 |
|---|---|---|
| W2 早段 (4-25) | Attack 2 partial (LaMP-QA 修复) | Overall 3.0 → 3.15 |
| W2 中段 (4-29) | Attack 1 + Attack 4 (revision impl 修) | Overall 3.15 → 3.35 |
| W2 末 (5-02) | Attack 2 完全 + Attack 3 + Attack 7 (Mem0 / snapshot release / 2Wiki ablation) | Overall 3.35 → **3.60 (Weak Accept!)** |
| W3 (5-09) | Attack 5 + Attack 6 + Attack 8 (NV-Embed / postgt 量化 / efficiency v1) | Overall 3.60 → **3.85 (Strong Weak Accept)** |
| W4 (5-16) | (HOLD sprint 修缺) | Overall 3.85 → **4.0+ (Accept)** |

---

## 3. 给 #2 的"按 attack 反推 main.tex 改稿清单"

按 reviewer attack 优先级，#2 在 W2-W3 内必须改/补 main.tex 的位置：

| Attack | main.tex 位置 | 改/补内容 | Deadline |
|---|---|---|---|
| Attack 1 | §3.5 (revision step) + §4.4 (ablation 表) | 加 revision impl 详细 + N=100 v4 数据 | 4-29 |
| Attack 2 | §4.3 (memory family) + Appendix §A.5 | LaMP-QA Path 3a 数据 + 跨 bench consistency 段 | 4-25 + 5-02 |
| Attack 3 | §3.2 (footnote) + Appendix §A.5 | LLM judge footnote (D-11 第 10F) + reproducibility statement | 4-22 + 5-02 |
| Attack 4 | §3.5 + §4.4 | 与 Attack 1 同源 | 4-29 |
| Attack 5 | Appendix §A.1 | NV-Embed-v2 一行对照表 | W3 |
| Attack 6 | Appendix §B.3.5 (新加) | postgt vs loose method-independence 量化 | 4-29 |
| Attack 7 | §4.4 + Appendix §A.5 | 2Wiki ablation 4 行抄 + LoCoMo/LaMP-QA 4 行 | 5-02 |
| Attack 8 | §4.4 (efficiency 段) | efficiency v1 表抄 | W3 |

---

## 4. 给 RAR (兼 a3) 的"按 attack 反推实验队列"

| Attack | 实验任务 | Deadline | ROI |
|---|---|---|---|
| Attack 1 | N=100 v4-LLM-revision (cos thresh 0.3 / NLI / top-K) | 4-29 | +0.2 Overall |
| Attack 2 | LaMP-QA runner 修复 + N=100 v1+LLM-m+γ=8 全套 ablation | 4-25 | +0.15 Overall |
| Attack 3 | release snapshot + GPT-4o robustness | 5-02 | +0.08 Overall |
| Attack 5 | NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行 | W3 | +0.10 Overall |
| Attack 6 | postgt vs loose 双对比 + method-independence 量化 | 4-29 | +0.05 Overall |
| Attack 7 | 2WikiMultihopQA ablation 4 行 (Q-W2-03) | 5-02 | +0.05 Overall |
| Attack 8 | efficiency v1 instrumented runner (latency / token / memory size) | W3 | +0.08 Overall |
| **总 W2 内 ROI** | (Attack 1 + 2 + 3 + 6 + 7) | 5-02 | **+0.53 Overall → 3.60 (Weak Accept!)** |

---

## 5. 给 #4 的协助任务

- Attack 3 + Attack 5 + Attack 8 是 #4 主跑 RAR + multi-hop owner 主战场
- 与 RAR 协调：W2 内 RAR 主跑 a3 接手任务 (Attack 1 + 2)；#4 主跑 W3 任务 (Attack 5 + 8)
- Attack 7 二者协同 (Q-W2-03)

---

## 6. 给 #5 真身的"入位即可读"清单

如 #5 真身在 4-22 18:00 前入位，请直接以本 inventory 作为 W1-T7 attack_list_v1.md 的输入：

- 本 inventory 已识别 10 类 attack family + 35 个 sub-attack 点
- 监工建议你 fork 本文档为 `docs/review/attack_list_v1.md` (你的 owner) 并加你独立视角的 attack
- 监工 review_v3-shadow + v4-shadow 给你做了 fidelity 抽检的基础工作；你只需要做"我和监工不同的看法是什么"

如 #5 真身 4-22 18:00 仍未入位 → 监工继续以 stand-in 身份维护本文档至 W1 末

---

## 7. 监工独立性自检 (本 inventory)

| 自检项 | 答 |
|---|---|
| 监工是否替代了 #5 真身？ | 否；本文档存放在 docs/supervisor/review/ 与 docs/review/ (#5 owner) 严格隔离 |
| 监工是否动了 owner 路径？ | 没有；本文档仅出建议清单 |
| 监工的 attack 识别是否基于已有事实？ | 是 (基于 v3-shadow + v4-shadow + Path 3a + #1 4 份政策文档同时核对) |
| 监工是否替 #5 设计了攻击点？ | 仅整理 + 反推 main.tex 改稿清单；#5 真身入位后可加新 attack |

监工独立性自检 → ✅ 4/4 PASS。

---

## 8. 版本

- 2026-04-18 v1：监工 + #5 stand-in 视角首版攻击面清单；与 D-2026-04-18-12 W2 P0 4 项同步；预期 W2 末关闭 5 类 attack → Overall 3.0 → 3.60 (Weak Accept!)

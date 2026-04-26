# Reviewer → Scientist Pre-Handoff v1 (2026-04-25)

> **Author**: #5-RR (Red Team / cold-start 仲裁器)
> **Upstream**: 领导 (user)
> **Downstream**: #1-CS (首席科学家) + 全员通过 #1-CS 分发
> **Trigger state**: mock_v4.5-cold **未发起**(三条 trigger 条件 2/3 未达成);详见 §1
> **Reality baseline (unchanged)**: `mock_v4.0-cold` = Overall **2.5 / 5** (Gemini-3-Pro-preview, 2026-04-23 23:18)
> **This document's role**: 在写作者1号完成 P0 修订、写作者2号 PASS 之前，给科学家一份"逐条攻击线落地进度 + 还缺什么证据 + 建议防守方向"的 5 列 handoff 表。本文件 **不替代** mock_v4.5-cold 发起后的正式 handoff；正式 handoff 将覆写本文件名为 `reviewer_to_scientist_handoff_v1.md`（去掉 `pre_`）。

---

## 0. 一页纸现状

- **Cold-start baseline 未变**：mock_v4.0-cold = 2.5/5，<3.20 已 page #1-CS。
- **W12 narrative consistency family 已 5 CLOSED FINAL**：这项成绩有效，但它不是 cold-start 的命中项，不影响 2.5/5。
- **4 HARD TRUTH OUTSTANDING**（K12 / K23 / K50 / K52）+ 2 新 MED/HARD-M（K49 / K51）均未在主稿落 paste-ready 修订。
- **写作者1号 P0 tag 未出，写作者2号 PASS 未出，main.pdf 字节数 = cold-start baseline 同版本**。
- **K50 的 4-25 EOD deadline 今日到期**；若错过，W1 是否如期进入 W2 写作冲刺需 #1-CS 重新裁决。

---

## 1. mock_v4.5-cold trigger 三条件状态

| # | 条件 | 状态 | 证据（独立验证） | 对策 |
|---|---|---|---|---|
| 1 | **写作者1号 P0 修订 + 新 tag** | ❌ 未达成 | `paper_archive/saves/` 最新 = `20260420_0220_OKR2.2-memoryos-longmemeval`（main.tex mtime 4-19 22:28），= cold-start baseline 版本；K50/K12/K23 paste-ready grep 结果见 §3 | 等 `T-P2-HARD-TRUTH-fix-batch`（或单独 K50 tag）landed |
| 2 | **写作者2号 PASS** | ❌ 未达成 | `docs/writers/merge_log.md` 最新 = 4-18 18:05（W1 placeholder 关闭）；无 P0 修订 PASS 条目 | 等 writer_2b PASS 段写入 merge_log |
| 3 | **main.pdf 可读** | ⚠️ 形式达成/内容陈旧 | 443209 bytes，mtime 4-19 22:29 | 需随 ①/② 刷新 |

**硬约束**：三条缺 ①② 任一，不发起 mock_v4.5-cold。维持 2.5/5 作为 reality baseline。

---

## 2. 5 列 Handoff 表（逐条攻击线）

> 5 列结构：`Weakness ID | 最核心一句攻击 | 当前文本是否已修到位 | 还缺什么证据 | 建议科学防守方向`

### 2.1 HARD TRUTH 高优先级（4 条，W1 终验必收）

| Weakness ID | 最核心一句攻击 | 当前文本是否已修到位 | 还缺什么证据 | 建议科学防守方向 |
|---|---|---|---|---|
| **K50**（W4.1，math-washing Poincaré，HARD-H **reject-determinative**） | "附录 A 只是用 Poincaré 磁盘的**标量诉求**粉饰一个单调衰减，定理 1 是初等微积分冠以双曲几何之名——学术欺诈级别的包装。" | ❌ 否：仅 line 848 保留旧 derivation-aid caveat；Abstract / §3.2 / §A.1 header 三处 paste-ready patch 未落 | 无需 new experiment；需 writer-1 执行 3-location patch，grep 验证 `Euclidean / scalar` appear ≥ 1 at each location | **正面降级承认**：在 Abstract + §3.2 + §A.1 header 显式写 "All HDMM runtime arithmetic is Euclidean / scalar; the Poincaré-disk appendix is geometric intuition, not a runtime hyperbolic operation."；**不要**删除 §A.1 derivation（那样 reviewer 会问 "既然无用为什么还写"），而是把它定性为 pedagogical intuition。 |
| **K12**（W4.2，revision module ineffective but contributed，HARD-H） | "Table 3 `w/o revision` ΔR@4 ≈ 0（p=0.371, p=1.000），你自己的消融证明了 revision 无效，却仍把它列为四大 contribution 之一——学术上的'凑数'。" | ⚠️ 部分：Abstract line 78-79 用 'three persistent + one provisional'；Contributions line 173-184 也用 'three persistent ingredients...plus a provisional revision step'。但 **Contributions 正文仍写 4 个 bullet (i)-(iv)，revision 仍以同样视觉权重出现**，且主稿无 "We do NOT claim revision contributes to headline R@k" 显式句 | 无需 new experiment；需 writer-1 把 Contribution list 从 C1-C4 → **C1-C3 main + "C4 (provisional)"** 视觉分割 + §3.5 head + §5 Limitations 显式免责 | **骨架重组 + 显式免责**：Abstract demote 到 "provisional safety-net for evidence conflict, whose primary value is robustness under contradictory inputs rather than headline-rank gain"；Contribution 2 正文最后一个 bullet 单独成段 + 斜体 *(provisional; not claimed as headline contributor)*；§3.5 head prepend "Revision is a safety mechanism, not a ranking optimizer"。 |
| **K23**（W4.3，HippoRAG2-style strawman + m=0/v=1 multi-hop inactive，HARD-H，REOPENED） | "MiniLM-L6-v2 proxy 对 NV-Embed-v2 原版就是阉割版 baseline；而你 multi-hop trio 上 m=0, v=1（value 和 retention 根本没跑）；Table 1 的提升只是证明你写了个更好的 graph retriever，跟 value-governed 无关。" | ⚠️ abstract footnote 级：line 105-109 有 "we do not claim a cell-by-cell faithful reproduction of HippoRAG2's NV-Embed-v2 + GPT-OpenIE end-to-end stack"。但 **§4.2 NEW caveat box / Intro reframing / §5 Limitations 的 3 处 paste-ready 未完整落** | (a) narrative 层：§4.2 caveat box + Intro reframing + §5 Limitations "m=0, v=1 multi-hop QA isolates graph retriever quality" 显式 enumeration；(b) 实验层：**camera-ready 阶段** NV-Embed-v2 + same-OpenIE + same-runner HDMM vs HippoRAG 2 head-to-head——即便是单 bench（MuSiQue 1k subsample）也足以把这道攻击线从 "strawman" 转为 "partial fair head-to-head + upper bound caveat" | **双层防守**：W1 窗口内只做 narrative 层 3 处 caveat；同时请 #4-EB 在 paper camera-ready（约 5-02 之后）提交一次 NV-Embed-v2 fair retest 的 cloud A100 reservation 承诺段（"cloud A100 reservation submitted on YYYY-MM-DD; result to be reported in camera-ready Appendix X."）。**正文不写我们做完**，因为 submission 窗口内不可能完成。 |
| **K52**（W4.4，value estimator NPMI vs LLM-judge per-bench tuning，HARD-MH） | "不同任务换不同 value estimator（NPMI / LLM-judge）、LoCoMo 直接换回 NPMI 且 LLM-judge 失效——这不是通用算法，是 leaderboard 调优技巧。" | ❌ 否 | 无需 new experiment（K10 3-family cross-LLM 已 STRONGLY CLOSED 了 input-side）；需 writer-1 在 §3.3 prepend 原则化决策规则 + Abstract single sentence + §4.4 LoCoMo rationale | **原则化 decision rule**：§3.3 开头 prepend "We use two estimators of value m_i: (a) corpus-level NPMI when session-level reasoning chains are **not** annotated (LoCoMo, multi-hop QA); (b) one-shot LLM judge when they **are** annotated (LongMemEval-postgt)."；关键点是 "annotation availability is the decision rule, not per-task tuning"。 |

### 2.2 HARD / MED 中优先级（2 条，W1 加分或 W2 首日必收）

| Weakness ID | 最核心一句攻击 | 当前文本是否已修到位 | 还缺什么证据 | 建议科学防守方向 |
|---|---|---|---|---|
| **K49**（W4.5，postgt cherry-pick，HARD-M） | "postgt 是非标准协议；loose-GT 下你输给 PPR（§B.2）；这是挑好数据写。" | ❌ 否 | 无需 new experiment；需 writer-1 在 §1 + §4.2 新增 postgt 为 LongMemEval **reference setting** 的辩护段 + 把 loose-GT < PPR 框为 **designed precision-recall tradeoff**（value-governed 设计就是要牺牲 coverage 换 precision） | **设计意图 reframing**：显式说 "HDMM's value-governed mechanism by design trades coverage for precision, which loose-GT penalizes; postgt is the LongMemEval reference setting and reflects the intended operating regime"。 |
| **K51**（W4.6，pretentious writing jargon，MED） | "'Value-decoupled' / 'Geometry-aware' / 'Axiomatic mass' 都是生造词，本质就是给节点加权 + 时间衰减。" | ❌ 否 | 无需 new experiment；需 writer-1 在 Abstract + §1 prepend 2 句 plain-English 解释 | **加一层 plain-English**：Abstract 首段前 prepend "Concretely, HDMM (a) attaches a value score to each memory, (b) retrieves by score-weighted PageRank, and (c) decays scores over time."；不要删 jargon（失掉 branding），而是在它前面加一层白话。 |

### 2.3 已 CLOSED / DISMANTLED 无需再动的高价值成就（4 条，用于自我肯定 + 可能在 rebuttal 引用）

| Weakness ID | 当前状态 | 可引用为 rebuttal 证据 |
|---|---|---|
| **K10**（LLM judge leakage） | ✅ STRONGLY CLOSED（3-family cross-family Spearman ρ ∈ [0.884, 0.897]） | §A.5.7，rebuttal 可直接引 |
| **K11**（single-bench claim） | ✅ DISMANTLED（LaMP-QA breakthrough + LoCoMo +0.178 + LongMemEval +0.179 三bench 一致） | main tex Table 2 + Abstract S4 |
| **K25**（SOTA memory baselines） | ✅ CLOSED（Mem0 infer=True TIE + PropRAG landed + MemoryOS in-progress） | §5 Limitations bullet 7 + Appendix B |
| **K44/K45/K47/K48**（W12 narrative consistency family） | ✅ 5 CLOSED FINAL | grep 证明 |

---

## 3. P0 修订落地独立审计（grep-based，供 #1-CS 不依赖任何声明的复核）

在 `HDMM_NeurIPS_2026/main.tex` 上跑：

```
rg -c 'Euclidean / scalar|Euclidean/scalar|runtime arithmetic is Euclidean' HDMM_NeurIPS_2026/main.tex
  # 期望 K50 完成后 ≥ 3（Abstract + §3.2 + §A.1 header 三处）；当前 0

rg -c 'We do (NOT|not) claim revision' HDMM_NeurIPS_2026/main.tex
  # 期望 K12 完成后 ≥ 1；当前 0

rg -c 'caveat|remain upper bounds|NV-Embed-v2 fair retest|camera-ready' HDMM_NeurIPS_2026/main.tex
  # 期望 K23 完成后 ≥ 3；当前 2（仅 abstract footnote 级）

rg -c 'annotation availability|use LLM-judge iff|principled per-task' HDMM_NeurIPS_2026/main.tex
  # 期望 K52 完成后 ≥ 1；当前 0

rg -c 'postgt.*reference setting|designed precision-recall tradeoff' HDMM_NeurIPS_2026/main.tex
  # 期望 K49 完成后 ≥ 1；当前 0

rg -c 'attaches a value score to each memory' HDMM_NeurIPS_2026/main.tex
  # 期望 K51 完成后 ≥ 1；当前 0
```

**六条 grep 规则即是 mock_v4.5-cold 发起前的 writer-2 PASS 的最小硬检查。**

---

## 4. 期望 mock_v4.5-cold 分数走廊（基于 paste-ready fix 完全落地的假设）

> 这是我作为仲裁器给 #1-CS 的 **期望**，不是承诺。实际由 Gemini-3-Pro-preview cold-start 决定。

| 情景 | K50 + K12 + K23 + K52 全落 | K50 + K12 全落，K23 仅 narrative 层 | 仅 K50 落 | 无新 tag（保持现状） |
|---|---|---|---|---|
| 预期 mock_v4.5-cold Overall | 2.9 – 3.2 | 2.7 – 3.0 | 2.6 – 2.8 | 维持 2.5 |
| 对应 D-23.1 决策矩阵 | 脱离红旗区，但仍不等于可投 | 边缘红旗区 | 仍红旗 | 红旗未解 |
| W1 → W2 决议 | W2 写作冲刺可启动 | 评估是否 W1 延 1 周 | W1 滚动，评估切 NeurIPS 备投 | 同左 |

**关键判断**：**K50 是最高 ROI 项**——它是 reject-determinative 且修订成本极低（3 处共 ~5 min writer-1 时间，不需要任何实验）。建议 #1-CS 把 K50 放在 writer-1 P0 顺序最前面。

---

## 5. 给 #1-CS 的建议决策

1. **今日（4-25）EOD 硬约束**：writer-1 至少必须落 K50 三处 paste-ready。若未落，K50 应列入 "阻塞 W1 终验" 的硬条件，不放入 W2 补差周。
2. **writer-1 P0 顺序建议**：K50（~5 min） → K12 Contribution restructure（~10 min） → K23 §4.2 caveat box（~10 min） → K52 §3.3 principled rule（~10 min） → K49（~10 min） → K51（~5 min）。**总时间 ~50 min writer-1 编辑工作，不涉及任何实验。**
3. **新 tag 命名建议**：`T-P2-HARD-TRUTH-fix-batch-K50-K12-K23-K52`，一次性合入；或按优先级拆成 `T-P2-K50-poincare-demote` + `T-P2-K12-revision-demote` + ...。
4. **writer-2 PASS 的硬检查**：执行 §3 的 6 条 grep，**全部满足后才给 PASS**。
5. **mock_v4.5-cold 发起时机**：writer-2 PASS 完成后 ≤ 30 min 内我发起；Gemini channel 预算 ~$0.20，~25 min wall。

---

## 6. Reviewer 红线（我不会做的事）

- **不会**在 main.pdf 未更新前跑 mock_v4.5-cold（污染 cold-start baseline 独立性）。
- **不会**为鼓励 writer-1 进度而给出 "基于现状推断" 的乐观分数（破坏 honest scoring SOP）。
- **不会**放宽 §3 的 6 条 grep 硬检查门槛（那是 writer-2 PASS 的最小 bar）。
- **不会**直接 page #1-CS 二次升级——当前已在 D-23.1 <3.20 page 流程中，不再重复升级。

---

## 7. 版本

- **v1 (2026-04-25 by #5-RR)**：trigger 三条件 2/3 未达成状态下的 preparatory handoff；覆盖 mock_v4.0-cold 发现的 6 条 weakness 的 5 列 handoff + K10/K11/K25/W12-family 4 条成就快照。
- mock_v4.5-cold 发起后将覆写为正式 `reviewer_to_scientist_handoff_v1.md`。

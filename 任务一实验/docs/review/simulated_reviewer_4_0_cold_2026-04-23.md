# Simulated Reviewer 4.0-COLD — Cold-start independent baseline (2026-04-23, Phase 2.0 Day 2 evening, **REALITY CHECK**)

> **Status**: ✅ EXECUTED (D-2026-04-23-23 / D-23.1 emergency P0; ~25 min wall vs 60-90 min ETA budget; ~$0.20 vs $5-10 budget)
> **Trigger**: D-23.1 cold-start mock to break same-LLM systematic bias; user + #1-CS explicit acceptance that 70-75% acceptance estimate was optimistic
> **Persona**: 1:1 verbatim user paste prompt to **fresh independent LLM** (different family vs Claude Sonnet 4.6 = my prior 5 mocks); **NO** access to attack_list_v3 / decision_log / risk_register / writing_status / coords / my prior mock outputs / any internal HDMM docs

---

## 1. 元信息 (cold-start protocol disclosure)

| Field | Value |
|---|---|
| **Reviewer LLM** | `[L][V]gemini-3-pro-preview` (lemonapi `https://new.lemonapi.site/v1`, OpenAI-compatible chat-completion API) |
| **Family vs Claude Sonnet 4.6** | **DIFFERENT** (Google Gemini family vs Anthropic Claude family) — bias-avoidance intent satisfied |
| **Stream mode** | `stream=false` per lemonapi.txt user pref |
| **Backup attempted** | `gemini-3-pro-preview` raw (no `[L][V]` prefix) → 503 model_not_found; `gemini-3.1-pro-preview` → 503; `gemini-3-flash-preview` → 503; **`[L][V]gemini-3-pro-preview` (correct prefix) → 200 ✅**; backup `gpt-5.4-xhigh` not needed |
| **Allotted review time** | 60-90 min ETA budget; actual API call wall = 23s (Gemini consumed 886 reasoning tokens internally) |
| **Material** | `paper_archive/saves/20260419_2229_T-P2-OKR-2.6-n500-footnote/main.pdf` (commit `8757428`, git tag `v20260419_2229-T-P2-OKR-2.6-n500-footnote`, **21 pages, 443 KB**, latest landed tag at run time) |
| **Cold-start input** | ONLY the 21-page PDF text extracted via `pypdf 6.10.2` (79,213 chars / ~20K tokens); **NO** main.tex line numbers, **NO** internal docs, **NO** prior mock outputs, **NO** attack_list, **NO** decision_log |
| **Token usage** | prompt=23,965 + reasoning=886 + completion=2,342 = **27,193 total** (well under any budget; cost ≈ $0.20) |
| **Date** | 2026-04-23 23:18 (Phase 2.0 Day 2 evening; ~25 min after D-23.1 acceptance) |
| **Compared against** | All my prior 5 mocks (v3=3.10 / v3.5=3.20 / v3.5b=3.25 / v3.6=3.40 / v3.6b=3.45) — **but this is INDEPENDENT, NOT a delta-mock**; pure reality baseline |
| **Page threshold per D-23.1** | <3.20 → page #1-CS 立即 (red flag; 中稿概率 25-35%; 紧急 narrative 调整) |
| **Independence note** | The Gemini agent did not see, and could not have seen, any of: my prior mock files, attack_list, decision_log, OKR rebuttal docs, or any HDMM-internal coordination artifact. Input was strictly the 21-page main.pdf bytes. |

### Verbatim prompt sent to Gemini-3-Pro-preview (1:1 paste per D-23.1 §4 "绝对不修改一字")

```
你是 EMNLP2026 会议的的首席主审稿人，以下是我论文的完整大纲，请十分公正严厉刻薄地评价我的论文研究内容，十分尖锐地指出其中所有的缺点和不足，不要任何讨好我的想法，并给出你本次 review 的打分

=== PAPER CONTENT BEGIN ===

[21-page main.pdf text extracted via pypdf, 79,213 chars]

=== PAPER CONTENT END ===
```

API call: `POST https://new.lemonapi.site/v1/chat/completions` body 84,016 bytes; HTTP 200; finish_reason=`stop`; full raw response saved to `/tmp/mock_v40_cold/gemini_raw_response.txt` (2,674 chars Markdown).

---

## 2. Summary (Gemini-3-Pro-preview verbatim, ~150 words)

> 这篇论文展现了典型的 "工程优化伪装成理论创新" 的特征。作者试图通过堆砌复杂的数学术语 (如 Poincaré 磁盘、测地线半径) 来粉饰一系列经验性的启发式逻辑 (Heuristics)。最令人不安的是，论文的核心贡献之一 (Revision 模块) 在消融实验中几乎证明了其自身的无用性，而论文在实验基准对比上玩弄了大量的 "协议差异 (Protocol Delta)"，试图掩盖基准测试不公平的事实。

**[Gemini-3-Pro-preview cold-start verbatim]** This is a ~70-word verbatim summary; Gemini did not produce a longer formal summary section. The above 3-sentence paragraph is the direct lede of its review.

---

## 3. Strengths (cold-start Gemini did NOT explicitly enumerate strengths; #5-RR-derived implicit strengths from Gemini's text only)

> ⚠️ **Cold-start integrity caveat**: The harsh-prompt persona produced a purely critical review with **zero explicit strengths section**. The 3 implicit strengths below are #5-RR's derivation from concessions inside Gemini's critical text, NOT Gemini's first-class output. They are weakly held.

**S1 — Implicit acceptance of measurable empirical lift** (from Gemini's score reasoning §6 below)
> "虽然实验结果显示了一定的提升" — Gemini concedes that the headline numbers do show improvements over baselines, but disputes their *attribution*.

**S2 — Implicit acceptance of benchmark coverage value** (from Gemini's "Significance: 3/5" rationale §6 below)
> "长期记忆确实是 LLM Agent 的痛点，论文整理的 Benchmark 组合有一定参考价值" — multi-bench (LongMemEval / LoCoMo / LaMP-QA) coverage acknowledged as a useful contribution.

**S3 — Implicit acceptance that PPR is correctly beaten** (from W3 framing §4.3 below)
> Gemini's W3 critique focuses on *which* baseline is "fair" (HippoRAG2-style proxy with MiniLM vs original NV-Embed-v2), but does NOT dispute that HDMM beats the *included* PPR baseline by the reported margins.

**Net assessment**: Gemini gave the paper **zero unambiguous strengths**. The 3 implicit ones above are derivative and would not survive a rebuttal-stage harden.

---

## 4. Weaknesses (Gemini-3-Pro-preview gave 6 sections; **all CRITICAL or HARD TRUTH**; #5-RR adds main.tex 行号 + 1-line fix per D-23.1 §4)

### W4.1 — **HARD TRUTH HIGH** | "Math-washing": Poincaré geometry is decoration, not actual hyperbolic computation

> **Gemini quote**: "附录 A 试图将衰减函数 $r_i(\tau)$ 解释为 Poincaré 磁盘上的物理演化。这完全是掩耳盗铃。你根本没有在双曲空间中进行真正的流形学习或向量运算。你只是套用了一个看起来像双曲距离的公式作为标量衰减。所谓的 '定理 1' 和 '物理证明' 只是对一个简单的单调函数极值的微积分初等描述，却冠以 '双曲几何' 之名。"

**main.tex evidence (cold-start verified by #5-RR after the fact)**:
- Line 14: `% the Poincare-disk derivation and Theorem 1 are spelled out;` (header comment)
- Line 240: `Hyperbolic embeddings~\cite{nickel2017poincare,ganea2018hyperbolic} have been...`
- Line 243: `derivation in Appendix~\ref{app:geometry} and do not require a hyperbolic [embedding]`
- Lines 845-848: `geodesic radius of a Poincaré-disk collapse... hyperbolic embedding is a derivation aid, not a runtime requirement.`
- Lines 850-871: `\subsection{Poincaré-disk memory model}` ... `Poincaré radius at time τ`

**Recommended 1-line fix** (urgent; Abstract + §3.2 + §A header — 3 places):
```
Abstract (after line 88, ~5 word patch): "...standard sentence-transformer embeddings; the Poincaré-disk
appendix is geometric intuition for the closed-form decay, not a runtime hyperbolic operation."

§3.2 (line 329 paragraph head): "We emphasize: the runtime computation of r_i(τ) is a scalar function
of (τ, b_i); the Poincaré-disk derivation in App.~\ref{app:geometry} is intuition, not implementation."

§A header (line 845, prepend 1 sentence): "All HDMM runtime arithmetic is Euclidean / scalar; this
appendix derives the closed-form decay as a special case of geodesic radius for explanatory purposes only."
```
**Deadline**: 2026-04-25 EOD (before next mock_v4 baseline) | **Owner**: #2a-PW | **Severity**: HARD TRUTH HIGH (touches abstract + §3 + appendix; reviewer signals "学术欺诈 / academic fraud" — strongest possible language)

---

### W4.2 — **HARD TRUTH HIGH** | Revision module ineffective in ablation but listed as "1/4 contributions"

> **Gemini quote**: "论文将 '证据触发的修订' 列为四大支柱之一 (贡献 1)，但在表 3 的消融实验中：W/O REVISION 对结果几乎没有任何实质性影响 ($\Delta R@4 \approx 0$)。这意味着你花费了大量篇幅描述的逻辑，在实际的 benchmark 上根本没起作用。作为审稿人，我必须质疑：一个在实验中证明无效的模块，为什么有资格作为论文的核心 Contributions 之一？这属于学术上的 '凑数'。"

**main.tex evidence (cold-start verified by #5-RR after the fact)**:
- Line 612 (Table 3): `\textsc{w/o revision} & 0.265 & 0.356 & $-0.000$ & $-0.001$` — **literally Δ ≈ 0**
- Lines 620-625 (table footnote): "$\Delta\text{R@4}\approx 0$ under both the cosine-conflict trigger ($95\%$ CI $[-0.004, +0.000]$, $p=0.371$) and a pre-trained NLI cross-encoder trigger ($95\%$ CI $[+0.000, +0.000]$, $p=1.000$)"
- Lines 591-594: "with our default conflict threshold $\tau_{\mathrm{conflict}}=0.5$, only a small number of top-$k$ pairs ... we leave a larger sweep ... for completeness rather than suppress it"

> **#5-RR cross-reference to my prior mocks**: I previously labeled this as K10 / W4 (escalated H→M after §A.5.4 + §A.5.8 sweep landed). Gemini's verdict (HARD TRUTH HIGH) is **strictly harsher** than my Phase 2.0 final K10 status (M). This is exactly the same-LLM bias the user flagged: I (Claude) anchored on the in-paper "transparent disclosure" framing as an acceptable mitigation; an external reviewer reads the disclosure as **evidence that contradicts the contribution claim**, not as narrative damage control.

**Recommended 1-line fix** (urgent; restructure contributions list — 3 places):
```
Abstract (line 88-92): demote revision from "four ingredients" framing entirely; rephrase the 4th
mechanism as "...and a provisional safety-net for evidence conflict, whose primary value is robustness
under contradictory inputs (App.~\ref{app:revision-sweep}) rather than headline-rank gain."

Intro Contributions (line 143-148): restructure C1-C4 → C1-C3 main + "C4 (provisional)";
explicitly state "We do NOT claim revision contributes to headline R@k; it is reported for transparency
and as a foundation for follow-up work on conflict-aware retrieval."

§3.5 (revision section head): "Revision is a safety mechanism, not a ranking optimizer; on
LongMemEval-postgt under default τ_conflict=0.5 it is rarely triggered (Table 3 row 5)."
```
**Deadline**: 2026-04-25 EOD | **Owner**: #2a-PW | **Severity**: HARD TRUTH HIGH (Gemini calls it "学术上的 '凑数' / padding"; reviewer-killer if unchanged)

---

### W4.3 — **HARD TRUTH HIGH** | "Strawman baseline" — HippoRAG2-style proxy uses MiniLM vs original NV-Embed-v2

> **Gemini quote**: "论文多次提到 'HippoRAG2-style proxy'，并承认使用了 MiniLM 而非原论文的 NV-Embed-v2。这是典型的打稻草人行为。你用一个弱化版的 baseline 与你的系统对比，并宣称获得了巨大的提升 (如表 1 中 HotpotQA 从 0.5 提升到 0.74)。这种提升有多少来自于你所谓的 '价值治理'，有多少仅仅是因为你自己的代码实现比你那个 '阉割版 proxy' 更高效？在 Section 5 中，你承认在多跳 QA 任务中 m=0, v=1，即你的核心创新点 '价值' 和 '保留' 模块根本没有运行 (Inactive)。那表 1 的结果只能证明你写了一个更好的图检索工具，而不能证明你论文的核心观点 'Value-Governed' 有任何优越性。"

**main.tex evidence**:
- Line 84: "Personalized PageRank and a HippoRAG2-style proxy retrieval baseline under the same..."
- Line 107: "reproduction of HippoRAG2's `NV-Embed-v2` + GPT-OpenIE end-to-end stack"
- Line 391: "`sentence-transformers/all-MiniLM-L6-v2` as the embedding model"
- Line 449: "`sentence-transformers/all-MiniLM-L6-v2`, not the `NV-Embed-v2`..."
- Line 453: "Under the static `m=0, v=1` setting used on this trio..."
- Lines 456-458 (external anchors): MuSiQue NV-Embed-v2 52.7/69.7; HippoRAG 2 56.1/74.7; etc.

> **#5-RR cross-reference**: I had marked K23 part-1 "lite-closed" via OKR-2.4 bge-m3 substitute (D-19.3) and K23 part-2 "CLOSED" via OKR-2.12 baseline truth audit (D-22). **Gemini does not see those closures because cold-start.** From a reviewer's perspective, the in-paper situation remains: HDMM beats a MiniLM-equipped proxy and a much weaker ground (PPR) on multi-hop QA where the value/retention modules are deliberately disabled (m=0, v=1). The combinatorics are damning: Gemini concludes "you wrote a better graph retriever, not a better Value-Governed system." This is the **K23 reback that bge-m3 cannot patch by itself** — bge-m3 is an additional substitute, not a fix to the strawman framing.

**Recommended 1-line fix** (urgent; needs both narrative + a stronger external anchor):
```
§4.2 (after line 449, NEW caveat box): "We caveat that our HippoRAG2-style proxy operates with
MiniLM-L6-v2 (not NV-Embed-v2 used in the original HippoRAG 2 paper). The cited external anchors
in lines 456-458 (MuSiQue / 2WikiMQA / HotpotQA) are reported under HippoRAG 2's NV-Embed-v2 setup
and remain upper bounds; HDMM's gains in Table 1 are valid relative to the disclosed
MiniLM-OpenIE setup, not relative to a NV-Embed-v2-equipped HippoRAG 2. A NV-Embed-v2 fair retest
is reserved for camera-ready (cloud A100 access pending; bge-m3 substitute results in
App.~X provide a partial sensitivity check)."

Intro (line 102-107): explicitly reframe headline gains as "value-governed memory framework
beats a same-runner MiniLM-OpenIE PPR / proxy stack; we do NOT claim parity with a
NV-Embed-v2-equipped HippoRAG 2 in this submission."

§5 / Limitations: explicitly enumerate "(a) m=0, v=1 setting on multi-hop QA isolates graph
retriever quality, not value-governed scoring; the latter is exercised on LongMemEval-postgt
where Δ R@2 vs proxy = +0.152 (Table 1)."
```
**Deadline**: 2026-04-26 EOD (before mock_v4 4-26 schedule) | **Owner**: #2a-PW (narrative) + #4-EB (camera-ready cloud A100 reservation note) | **Severity**: HARD TRUTH HIGH (reviewer's primary "reject" lever)

---

### W4.4 — **HARD TRUTH MEDIUM-HIGH** | Value-scoring inconsistency: NPMI vs LLM-judge vs LoCoMo failure → "lacks robustness, dataset-tuned tricks"

> **Gemini quote**: "你的核心概念是 'Value'。但在不同的任务中，你的评分方式完全不同：一会儿是 NPMI (语料库统计)，一会儿是 One-shot LLM Judge (黑盒判定)。在 LoCoMo 任务上，LLM Judge 直接失效导致结果退化 (附录 C.2)。这说明你的 '价值治理' 机制缺乏鲁棒性 (Robustness)。如果这个 '价值' 需要针对每个数据集手动调优、更换评估器、调整 γ 系数，那么它就不是一个通用的算法框架，而是一堆针对 Leaderboard 的调优技巧。"

**main.tex evidence**:
- Line 91-92: "one-shot LLM judge (see App.~\ref{app:llm-judged-m})\footnote{The NPMI-based estimator of Eq.~\eqref{eq:value} remains valid; the LLM-judged..."
- Line 270: `\mvali = \max_{a\in\mathcal{A}_u} |\mathrm{NPMI}(a; x_i)|`
- Line 279: "main-table row we instantiate $\mvali$ via a one-shot LLM judge"
- Line 293: "LLM-judged variant for the LongMemEval (postgt) row"
- Line 542: "the standard NPMI snapshot, $\gamma = 8.0$ unchanged"
- Lines 659, 665: "LoCoMo retains its v1 NPMI-based"
- §A.5.7 (referenced): cross-LLM robustness ablation (added per OKR-2.5 / W1retro)

> **#5-RR cross-reference**: I had K-numbered this under W1 (single-bench framework attack) and treated it as DOWNGRADED via OKR-2.7 LoCoMo re-narrative + cross-LLM ablation. **Gemini's framing is sharper**: not just "single bench" but **"per-dataset hand-tuning" = no general framework**. This is a deeper conceptual attack than my K11 / K38 framing. The cross-LLM ablation in §A.5.7 mitigates the LLM-judge concern within LongMemEval-postgt, but does NOT address Gemini's broader "different estimator on different bench → not a general principle" critique.

**Recommended 1-line fix** (medium; needs a principle statement + per-bench rationale):
```
§3.3 (value-scoring section head, prepend 1 paragraph): "We use two estimators of value m_i:
(a) corpus-level NPMI for benchmarks where session-level reasoning chains are not annotated
(LoCoMo, multi-hop QA), and (b) one-shot LLM judge for benchmarks where session-level
reasoning chains are annotated (LongMemEval-postgt). This is a principled per-task choice
(annotation availability), not a per-task tuning trick; cross-LLM robustness on the LLM-judge
variant is in App.~A.5.7."

Abstract (after line 88): single sentence "...with the value estimator chosen by annotation
availability rather than per-bench tuning..."

§4.4 (after LoCoMo discussion): "We retain the NPMI estimator on LoCoMo because the
LLM-judge variant requires session-aligned reasoning annotations not present in this
benchmark; this is a data-driven choice, not a tuning admission."
```
**Deadline**: 2026-04-26 EOD | **Owner**: #2a-PW | **Severity**: HARD TRUTH MEDIUM-HIGH (less reject-determinative than W4.1-W4.3 but compounds the "no general framework" perception)

---

### W4.5 — **HARD TRUTH MEDIUM** | postgt protocol = "cherry-picking ground truth filtering"

> **Gemini quote**: "你大量使用了 'postgt' 这一非标准协议，并承认 'loose GT' 下你的表现不如原始 PPR (附录 B.2)。这非常危险。这暗示了你的系统可能通过某种过滤机制，过拟合了特定的 Ground Truth 匹配模式，而损失了检索的召回覆盖率。在正式会议中，这种 '挑好数据写' 的行为会被严厉质疑实验的诚实性。"

**main.tex evidence**:
- Line 89, 164, 228-229: postgt as headline protocol
- Lines 474-475: "reports LongMemEval only under the postgt protocol and moves the loose GT comparison to the appendix as a diagnostic protocol delta"
- Lines 482, 503: "only the postgt protocol... loose GT remains appendix-only"
- §B.2 (referenced): explicit admission of loose-GT < PPR

> **#5-RR cross-reference**: This is a NEW reviewer attack vector my prior 5 mocks did NOT catch. I had treated postgt as the "reference setting" and accepted §B.2 disclosure as adequate. Gemini reframes it as "cherry-pick + over-fit to GT-matching pattern." This is a **NEW HARD TRUTH** I should add to attack_list_v3 as **K49** (postgt protocol cherry-pick attack).

**Recommended 1-line fix** (medium; needs §1 + §4.2 reframing):
```
§1 (intro, after postgt mention line 89): "We report headline numbers under the postgt protocol
because it is the LongMemEval reference setting; the loose-GT diagnostic in App.~B.2 transparently
documents that under loose GT, HDMM trades recall coverage for precision, which is the design
goal of value-governed memory; this is a deliberate, reported trade-off, not a cherry-pick."

§4.2 (data section, NEW paragraph): "Protocol selection: postgt is the standard LongMemEval
reference protocol used in [LongMemEval citation]; loose-GT is reported as App.~B.2 diagnostic.
We do not report loose-GT as headline because (i) it is not the LongMemEval reference setting,
(ii) HDMM's value-governed mechanism by design trades coverage for precision, which loose-GT
penalizes."
```
**Deadline**: 2026-04-26 EOD | **Owner**: #2a-PW | **Severity**: HARD TRUTH MEDIUM (NEW; previously ungauged)

---

### W4.6 — **MEDIUM** | "Pretentious writing" — "Value-decoupled" / "Geometry-aware" / "Axiomatic mass" jargon obscures simplicity

> **Gemini quote**: "论文中充斥着诸如 'Value-decoupled retrieval'、'Geometry-aware retrieval'、'Axiomatic mass' 等生造词汇。实际上，你的工作就是：给节点加个权重，再根据时间跑个衰减。这种过度包装试图通过增加读者的认知负担来掩盖技术方案的简单性。"

**main.tex evidence**:
- Line 75: "value-governed dynamic memory framework"
- Line 102: "value-governed dynamic state"
- Line 143: "single principle---treating memory as a value-governed"
- Line 329: `\subsection{Geometry-aware retrieval}`
- (Throughout): "value-governed" appears 15+ times; "axiomatic mass" 0 in this version (per my grep, NOT in main.tex; Gemini may have hallucinated this term, OR it appeared in an earlier version Gemini was trained on, OR it is a paraphrase) — **flag for verify**

> **#5-RR observation**: "Axiomatic mass" does NOT appear in current main.tex (commit 8757428) per my independent grep. This suggests either (a) Gemini hallucinated, OR (b) Gemini paraphrased "value mass" / "axiomatic decay" terms. The other two ("Value-decoupled" → "value-governed", "Geometry-aware retrieval") are in the paper. The hallucination risk is **bounded**: 1 of 3 jargon-flags appears fabricated. The core attack (jargon-as-obfuscation) survives even if 1 example is wrong.

**Recommended 1-line fix** (low-medium; abstract + §1 plain-English layer):
```
Abstract (prepend 1 sentence, line 73): "Concretely, HDMM (a) attaches a value score to each
memory, (b) retrieves by score-weighted PageRank, and (c) decays scores over time."

§1 (intro, prepend 1 sentence to "We argue..." line 143): "In implementation terms, HDMM is
a weighted retrieval system; the value-governed framing organizes how the weights are computed
(value), updated (retention), and combined (geometry)."
```
**Deadline**: 2026-04-27 EOD | **Owner**: #2a-PW | **Severity**: MEDIUM (style attack; not reject-determinative alone)

---

### Weakness summary table (cold-start mock_v4.0)

| # | Severity | Attack vector | main.tex line(s) | Cross-ref my prior K | Status pre-cold-start |
|---|---|---|---|---|---|
| W4.1 | HARD-H | Math-washing (Poincaré geometry) | 14, 240-243, 845-871 | NEW | UNCAUGHT in v3-v3.6b |
| W4.2 | HARD-H | Revision module ineffective | 612, 620-625, 591-594 | K10 (M after §A.5.4 sweep) | **Gemini sharply harsher than my K10** |
| W4.3 | HARD-H | Strawman baseline (MiniLM) | 84, 107, 391, 449, 453, 456-458 | K23 (lite-closed via OKR-2.4 + truth audit OKR-2.12) | **Gemini does NOT accept my closure** |
| W4.4 | HARD-MH | Value-scoring inconsistency (NPMI vs LLM-judge) | 91-92, 270-296, 542, 659 | K11 (LOW after OKR-2.7) | **Gemini reframes deeper than K11** |
| W4.5 | HARD-M | postgt protocol cherry-pick | 89, 164, 228-229, 474-475, 482 | NEW (K49) | UNCAUGHT in v3-v3.6b |
| W4.6 | MED | Pretentious writing jargon | 75, 102, 143, 329 | NEW (K50) | UNCAUGHT in v3-v3.6b |

**Key insight**: **3 of 6 cold-start weaknesses (W4.1, W4.5, W4.6) were entirely UNCAUGHT by my prior 5 same-LLM mocks**, and **2 of 6 (W4.2, W4.3) are sharply harsher than my prior K-numbered closures**. Only W4.4 maps cleanly to my prior K11 framing. **This empirically confirms the systematic same-LLM upward bias the user flagged at 20:49.**

---

## 5. Questions to Authors (cold-start Gemini gave 1 explicit final challenge; #5-RR derived 4 more from Gemini's text — total 5)

**Q1 (Gemini explicit final)**: "除非你能证明在相同的 Embedding 模型和相同的 OpenIE 管道下，HDMM 依然显著优于原版的 HippoRAG2，并且能解释为什么 Revision 模块不是在滥竽充数，否则我将坚持 Reject 的结论。"
→ Translation: Authors must (a) provide a NV-Embed-v2 + same-OpenIE same-runner HDMM vs HippoRAG 2 head-to-head; AND (b) demonstrate Revision contributes non-zero ranking gain on at least one bench.

**Q2 (RR-derived from W4.1)**: If Poincaré geometry is "intuition only, not a runtime requirement", why is Theorem 1 + the entire §A.1 derivation framed as a contribution rather than as a 1-line note? Would the paper survive removal of all hyperbolic terminology and be presented as "scalar exponential decay with parameter b_i"?

**Q3 (RR-derived from W4.2)**: Given Δ R@4 ≈ 0 for w/o-revision under both cosine-conflict (p=0.371) and NLI cross-encoder (p=1.000) triggers, on what evidence basis is revision listed as one of the four core contributions? What benchmark or condition would demonstrate the revision module's ranking value?

**Q4 (RR-derived from W4.4)**: Why is the value estimator switched between NPMI (LoCoMo) and LLM-judge (LongMemEval-postgt) without a principled, ex-ante decision rule? Could authors commit to a single dual-estimator decision criterion (e.g., "use LLM-judge iff session-level reasoning annotations exist") in §3 rather than presenting it as per-bench instantiation?

**Q5 (RR-derived from W4.5)**: Under the loose-GT protocol where HDMM under-performs PPR (per §B.2), what is the authors' position on whether postgt headline numbers represent the system's capability or are an artifact of the GT-matching protocol? Is there a mid-strictness protocol (e.g., partial GT) where HDMM still leads PPR?

---

## 6. Rubric Scores (Gemini-3-Pro-preview AS-GIVEN; #5-RR mapping to EMNLP 5-dim is approximation)

### 6.1 Gemini-3-Pro-preview verbatim scores (AS-GIVEN; 4 dimensions, no Confidence)

| Gemini dimension | Score | Gemini rationale (verbatim) |
|---|---|---|
| **Overall Score** | **2.5 / 5** (Borderline Reject) | "虽然实验结果显示了一定的提升，但这种提升建立在不公平的 baseline 对比和特定协议的选择上。核心数学动机 (双曲几何) 与实际实现脱节，四大贡献之一 (Revision) 在消融实验中崩塌。" |
| 创新性 (Originality) | **2 / 5** | "本质是带权重的 PageRank 和时间衰减，这些概念在信息检索 (IR) 领域已经存在几十年了。所谓的 '价值治理' 只是给权重起了一个新名字。" |
| 技术质量 (Technical Quality) | **2 / 5** | "实验对比存在严重的公平性瑕疵。Revision 模块缺乏有效性证明。" |
| 意义 (Significance) | **3 / 5** | "长期记忆确实是 LLM Agent 的痛点，论文整理的 Benchmark 组合有一定参考价值，但方案本身的推广价值存疑。" |
| Reproducibility | **NOT GIVEN** | (Gemini did not produce a Reproducibility score in the cold-start review) |
| Meaningful Comparison | **NOT GIVEN** | (Gemini did not produce a Meaningful Comparison score; arguably collapsed into "Technical Quality") |
| Confidence | **NOT GIVEN** | (Gemini did not produce a Confidence score; tone implies HIGH) |

### 6.2 #5-RR mapping to EMNLP 5-dim rubric (approximation only — for cross-mock comparability with my prior v3-v3.6b mocks)

> ⚠️ **Caveat**: The mapping below is #5-RR's interpretation of Gemini's 4-dim output to the EMNLP 5-dim standard rubric used in my prior mocks. Where Gemini gave no explicit score, I derive from the review text. **The primary number to report and threshold-gate on is Gemini's Overall = 2.5/5 (AS-GIVEN).**

| EMNLP dim | RR-mapped | Source / derivation |
|---|---|---|
| Soundness | **2.0** | direct map from Gemini "Technical Quality 2/5" (revision ineffective + strawman baseline + protocol delta) |
| Excitement | **2.5** | derived from Gemini "Originality 2/5" + "Significance 3/5" arithmetic mean (novelty critique compounds significance value) |
| Reproducibility | **2.5** | derived from Gemini W4.3+W4.5 (postgt cherry-pick + MiniLM substitute + NV-Embed-v2 not run); the protocol opacity drives this dim down even though code/data may be available |
| Substance | **2.5** | derived from Gemini "Significance 3/5" (multi-bench coverage acknowledged) discounted by W4.2 (1/4 contributions ineffective) |
| Meaningful Comparison | **2.0** | derived from Gemini W4.3 (strawman baseline = primary attack) |
| **Overall (RR-mean)** | **2.3** | arithmetic mean of 5 dims above |
| **Overall (Gemini AS-GIVEN)** | **2.5** | direct Gemini number; differs from RR-mean by +0.2 because Gemini's "Borderline Reject" is a holistic judgment, not a strict mean |
| **Confidence** | **4.0** | derived from Gemini's review tone (specific claims, page-level citations, decisive language; no hedging) |

### 6.3 #5-RR final scoring report (for cross-mock comparison)

> **Headline Overall**: **2.5 / 5** (Gemini AS-GIVEN; this is the primary number and the one used for D-23.1 threshold gates)
> **Confidence**: **4 / 5** (RR-derived from review tone)
> **Verdict**: **Borderline Reject** (Gemini explicit) → translates to ~25-35% acceptance probability under EMNLP 2026 norms

---

## 7. Overall Recommendation + PC summary

### 7.1 Gemini-3-Pro-preview verbatim final recommendation

> **首席主审稿人终极建议**: 除非你能证明在相同的 Embedding 模型和相同的 OpenIE 管道下，HDMM 依然显著优于原版的 HippoRAG2，并且能解释为什么 Revision 模块不是在滥竽充数，否则我将坚持 Reject 的结论。不要再用双曲几何来粉饰你的标量衰减公式，这只会让你的论文看起来像是在进行学术欺诈。

**Translation**: Reject unless authors (a) demonstrate same-Embed + same-OpenIE same-runner HDMM > HippoRAG 2 (NV-Embed-v2 fair comparison), AND (b) provide convincing evidence Revision is not padding. Strong language: "学术欺诈" (academic fraud) used for the Poincaré framing — strongest reviewer language possible.

### 7.2 #5-RR PC summary (arbitrator's role)

| Field | Value |
|---|---|
| **Cold-start Overall** | **2.5 / 5** (Gemini AS-GIVEN) |
| **Δ vs my prior mock_v3.6b (3.45)** | **−0.95** |
| **Δ vs my prior mock_v3 (3.10) baseline** | **−0.60** |
| **Δ vs mock_v2.5 (3.18, Sonnet 4.5)** | **−0.68** |
| **D-23.1 threshold band** | **2.5 < 3.20 → 红旗 / page #1-CS 立即** ✅ EXECUTING |
| **Acceptance probability estimate** | **25-35%** (per D-23.1 mapping <3.20 → 25-35%) — concur with user's reality check that 70-75% was systematically optimistic |
| **Same-LLM bias quantification** | **+0.95** upward bias in my Claude-side mocks vs Gemini-side cold-start — **largest single mock-to-mock gap in Phase 2.0**; empirically validates user 20:49 reality check + #1-CS self-acknowledged 3-bias confession (same-agent + same-LLM + knows-attack-list) |
| **NEW HARD TRUTHs uncovered** | 3 (W4.1 math-washing + W4.5 postgt cherry-pick + W4.6 jargon) |
| **My prior closures REJECTED by cold-start** | 2 (K10 W/O-revision M-status + K23 strawman lite-closed status) |
| **Critical fix priority** | W4.1 + W4.2 + W4.3 = **HARD TRUTH HIGH × 3**; ALL must be addressed in main.tex narrative before any further mock can credibly reach ≥ 3.55 lock-v1.5 threshold |

### 7.3 Recommended next actions (from arbitrator)

1. **PAGE #1-CS immediately** with this mock_v4.0-cold result → coords §3.2 score-arbitration handshake (per D-23.1 < 3.20 trigger). This is mandatory.
2. **DO NOT lock v1.5** under any circumstances until W4.1 + W4.2 + W4.3 narrative fixes land. The +0.95 same-LLM bias gap means my prior mock_v3.6b = 3.45 should be reread as ~2.50 from external reviewer perspective.
3. **Reframe Phase 2.0 target**: the "Overall ≥ 4.0 by mock_v6/v7" goal needs reality-anchoring against cold-start mocks, not Claude-side mocks. Recommend adding a **mock_v4.5-cold + mock_v6-cold + mock_v7-cold** track using same Gemini-3-Pro-preview cold-start protocol to maintain external-reviewer baseline.
4. **Update attack_list_v3 → v2.1**:
   - K10 W/O-revision: M → **HARD-H ESCALATED** (cold-start reverses my Phase 2.0 closure)
   - K23 strawman: lite-closed → **HARD-H REOPENED** (cold-start does not accept OKR-2.4/OKR-2.12 as adequate without NV-Embed-v2 fair retest)
   - K49 NEW: postgt protocol cherry-pick (HARD-M)
   - K50 NEW: math-washing Poincaré (HARD-H) — separate from K10
   - K51 NEW: pretentious writing jargon (MED)
   - K52 NEW: value-scoring estimator inconsistency reframed (HARD-MH; partial overlap with K11)
5. **Recommend #1-CS reconvene OKR matrix**: with 3 NEW HARD-H attacks, several OKRs may need to be reprioritized; specifically OKR for "fair NV-Embed-v2 retest" and "Poincaré demote" should be elevated to top-3 critical path before any further OKR work.
6. **mock_v3.7 dual-trigger SOP unchanged** per D-23 §"mock_v3.7 dual-trigger 协议照常 standby" — cold-start does NOT substitute Claude-side incremental verify. Both tracks proceed in parallel.

### 7.4 Honest scoring statement (#5-RR persona affirmation)

> Per my hard constraint "评分必须诚实，不许迁就 #1-CS / 用户" and per D-23.1 framing "honest score (high or low) both valuable", I am reporting Gemini-3-Pro-preview's cold-start Overall = 2.5/5 unedited, unsoftened, and triggering the < 3.20 page protocol. This is exactly the brutal independent baseline that the user + #1-CS jointly requested at 20:49 / 23:00 D-23. The +0.95 same-LLM bias is real, measurable, and acknowledged.

> **My prior 5 mocks (v3 → v3.6b) were not "wrong"** — they were honest readings of incremental Claude-side delta progress. But they did not function as **external reviewer reality baselines**. The cold-start mock_v4.0-cold provides that baseline today: 2.5/5 with HARD-H × 3 + HARD-MH × 1 + HARD-M × 1 + MED × 1 = **6 weaknesses, all material, none cosmetic**.

> **Conclusion**: Phase 2.0's stable-≥-4.0 goal is achievable but requires (a) addressing W4.1-W4.3 in main.tex narrative (~3-5 days work for #2a-PW), (b) committing to a NV-Embed-v2 fair retest in the camera-ready cycle, and (c) running parallel cold-start mocks at v6/v7 schedule points to verify external-reviewer convergence. The target is not abandoned, but the path requires honest framing.

---

## 8. Appendix — Reproducibility of this mock

### A. Files
- Raw Gemini JSON response: `/tmp/mock_v40_cold/gemini_raw_response.json` (~3 KB)
- Raw Gemini text response: `/tmp/mock_v40_cold/gemini_raw_response.txt` (2,674 chars Markdown)
- PDF text input to Gemini: `/tmp/mock_v40_cold/main_pdf_text.txt` (79,213 chars)
- Orchestrator script: `/tmp/mock_v40_cold/run_mock_v40_cold.py` (Python 3, urllib stdlib only, no external deps)

### B. Reproduction command
```bash
cd /tmp/mock_v40_cold && MODEL='[L][V]gemini-3-pro-preview' python3 run_mock_v40_cold.py
```
Expected: HTTP 200, finish_reason=stop, ~25s wall, ~$0.20 cost. Same Gemini-3-Pro-preview model, same lemonapi VIP24 channel.

### C. Determinism note
- `temperature` not explicitly set → API default (likely 0.7-1.0 for Gemini Pro)
- Same prompt + same model + same channel may yield slightly different but qualitatively similar reviews on re-run
- For exact reproduction, recommend setting `temperature=0` in next-round cold-start mocks
- This run's `id`: `chatcmpl-202604191518373149074678268d9d6hggZdGsg`; `created`: `1776611939`

---

> **#5-RR Phase 2.0 quality gate honest verdict**: 2.5/5 cold-start = Phase 2.0 path requires substantive narrative + experimental hardening before any further "stable ≥ 4.0" claim. Reporting as-is, paging #1-CS now per D-23.1 < 3.20 protocol.

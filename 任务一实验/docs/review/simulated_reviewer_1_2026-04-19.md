# Simulated Reviewer 1 — HDMM v1.0-EOD-2026-04-19

## 1. 元信息

- **Reviewer profile**：Senior researcher, 5+ years experience in NLP / IR / long-term memory benchmarks
- **Allotted review time**：90 min (mock)
- **Material**：`HDMM_NeurIPS_2026/main.pdf` v1.0-EOD-2026-04-19 (16 pages, 364 KB) + Appendices A–F
- **Snapshot**：`paper_archive/saves/20260419_1316_T2.11-eod-final/main.pdf`
- **Date**：2026-04-19
- **Note**：I have **not** seen internal project documents (PATH_3a_OUTCOME, decision_log, attack_list, risk_register). Judgment based solely on the paper PDF and its cited Appendices.

## 2. Summary (147 words)

The paper introduces HDMM, a value-governed dynamic memory framework for long-term LLM agents that unifies four ingredients: user-relevant value scoring, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision. HDMM is evaluated on six public benchmarks across multi-hop retrieval (MuSiQue / 2WikiMultihopQA / HotpotQA), long-term interactive memory (LongMemEval under a postgt support-set protocol), and personalized question answering (LoCoMo / LaMP-QA). The headline LongMemEval result shows HDMM Recall@2 = 0.265 (vs. PPR 0.086 / HippoRAG2-proxy 0.113) under a v1 + LLM-judged value scorer with γ=8.0; module ablations confirm three of four mechanisms contribute with paired-bootstrap p<0.001 on Recall@4. The paper deliberately scopes its value-governed claim to LongMemEval(postgt), uses the multi-hop trio as a drop-in retrieval-fidelity check, and openly acknowledges (Appendix D) that the same LLM-judged pipeline degrades LoCoMo Recall@4 by 0.120.

## 3. Strengths (5)

- **S1 — Crisp framing.** The "value-decoupled retrieval" failure mode (line 111-122) and the four-ingredient cure (line 134-144) are introduced with unusual clarity; the writing reads like a textbook framework introduction rather than a marketing piece.
- **S2 — Statistically rigorous ablation.** Table 4 (line 533-557) reports paired-bootstrap CIs at B=10,000 with significance markers (*, ***) and an explicit p<0.001 threshold for three mechanisms on R@4. This level of statistical disclosure is uncommon in retrieval papers at this venue.
- **S3 — Defensive scope disclosure.** The Discussion (line 597-651) explicitly states that multi-hop trio gains do **not** testify to value-governance (m=0, v=1 by design); only LongMemEval(postgt) is the real value-governed benchmark. This pre-empts the obvious reviewer attack and is rare honesty.
- **S4 — Negative result is published, not hidden.** Appendix D (line 1219-1232) reports that the same LLM-judged pipeline degrades LoCoMo Recall@4 from 0.360 to 0.240 with a structural diagnosis (8% of LoCoMo particles get $m_i \ge 0.95$, saturating the value boost); the v1 NPMI scorer is retained for LoCoMo and the contrast is used to characterize the framework's applicability boundary.
- **S5 — Reproducibility instrumentation.** The full LLM-judge prompt is reproduced verbatim (Appendix A.5.5, line 1054-1084), the SHA-1 prompt hash is metadata-stored, the snapshot is releasable, a machine-verifiable leakage audit is documented (Appendix A.5.6), and the released snapshot lets external readers reproduce the headline number without API access (Appendix A.5.3).

## 4. Weaknesses (7)

- **W1 (HARD TRUTH; HIGH) — Value-governed claim is one bench × one protocol × one LLM judge.** The framework's central claim hinges on the LongMemEval(postgt) row of Table 2 (line 459), which combines (a) a custom postgt support-set protocol (Appendix B), (b) a paper-default γ=8.0 (§3.3 line 302), and (c) a one-shot LLM-judge value scorer (Appendix A.5/D). The companion benchmark with the same LLM-judge pipeline (LoCoMo) loses 0.120 R@4 (Appendix D line 1222-1228), which is acknowledged but not framed as the framework's principal blind spot. After 16 pages, an external reader walks away with **one** piece of value-governance evidence on **one** benchmark under a **custom** protocol with **one** LLM judge.
- **W2 (HARD TRUTH; HIGH) — "HippoRAG2-style proxy" is not a faithful HippoRAG2 baseline.** Appendix A.1/A.2 (line 940-955) admit MiniLM ≠ NV-Embed-v2 and heuristic OpenIE on 2 of 3 multi-hop datasets. The published HippoRAG 2 system additionally includes a Recognition Memory + LLM triple-filter step that this proxy lacks (not mentioned in main.tex). The "HippoRAG2-style proxy" label and the "external reference anchors" framing are honest, but a reader noting that the paper's Hotpot Recall@5 (0.74) is far below the cited HippoRAG 2 Hotpot Recall@5 (0.963, Table 1 footnote line 426) will conclude the absolute Tables 1–2 numbers are not interpretable as SOTA evidence.
- **W3 (HIGH) — SOTA memory baselines are deferred to a "Forthcoming" appendix.** Appendix E (line 1234-1244) is titled *Memory-Augmented Agent Baselines (Forthcoming)* and states Mem0 / MemoryOS / PropRAG numbers will appear "as part of the W2 update of this manuscript". For a paper positioning itself as a long-term LLM agent memory framework (intro line 124-128) and discussing exactly these systems as natural comparators (Related Work line 182-191), an "Forthcoming" appendix at submission is unusual and weakens the central comparison story significantly.
- **W4 (MEDIUM-HIGH) — Revision contribution is essentially null but is in the contribution list.** Table 4 line 549 shows wo_revision Δ R@4 = $-0.001$ (p=0.375, not significant). The §4.4 narrative (line 526-531) acknowledges this and points to a future-work threshold sweep (Appendix A.5.4 line 1028-1038). However, the abstract (line 75-78) and Contribution 1 (line 158-165) still list "evidence-triggered revision" as one of the four ingredients, and §3.5 (line 341-358) describes a three-step revision algorithm in detail. At submission, the paper has demonstrated **three** measurable mechanisms, not **four**.
- **W5 (MEDIUM) — Value-scorer disclosure is buried.** §3.2 introduces $m_i$ via the NPMI formula (Eq. 1, line 254-256) and discloses the LLM judge only in a footnote (line 263-267) and a follow-up paragraph (line 271-283). The abstract avoids the term "LLM judge" entirely (line 67-100). A reader cannot tell from the abstract or the Table 2 dagger note alone that the headline Recall@2 = 0.265 depends on a one-shot Anthropic Sonnet-4.6 API call; this is borderline misleading regardless of the (excellent) leakage audit in Appendix A.5.6.
- **W6 (MEDIUM) — γ sensitivity is single-row.** γ=8.0 is declared as paper-default at §3.3 line 302 and §A.5.2 provides one sensitivity row at γ=1.0 (line 1001-1002). For a hyperparameter that controls how strongly value resists drift (the central knob of the framework), a 5-point sweep over {1, 2, 4, 8, 16} on at least LongMemEval(postgt) is expected; without it, γ=8.0 looks calibrated to the headline number rather than principled.
- **W7 (MEDIUM) — postgt vs loose-GT swing undermines headline magnitude.** Appendix B.2 (line 1116-1124) honestly reports HDMM lags PPR by Δ R@2 = $-0.060$ on loose GT. The B.3 four-sub-paragraph defense of postgt as "discrimination vs coverage" is well-argued. But a reader looking at Tables 2 and B.2 side-by-side sees the headline Recall lift (HDMM beats PPR by +0.179) reverse direction (HDMM trails PPR by $-0.060$) when the protocol changes — a 0.24-absolute swing on the same benchmark is hard to defend purely on protocol-philosophy grounds.

**Coverage check**: weaknesses cover the four required attack categories — (W2,W3) baseline-fidelity / (W1) claim-scope / (W4) ablation-completeness / (W5) llm-judge-leakage. Two HARD TRUTH items (W1, W2) are non-rebuttable without new evidence.

## 5. Questions to Authors (7)

- **Q1.** §3.2 introduces $m_i$ via NPMI (Eq. 1), but Table 2's headline number uses a one-shot LLM judge (Appendix A.5/D). Could the authors provide a counter-experiment that isolates the +0.029 R@2 gain to value scoring per se, ruling out incidental effects of LLM prior knowledge of LongMemEval queries (Sonnet-4.6 was released 2025-06; LongMemEval was released 2024-10)?
- **Q2.** Appendix E is titled "Forthcoming". Could the authors commit to a specific subset (e.g., Mem0 alone) being available in the camera-ready, and clarify what evidence would substantiate the "long-term LLM agent memory framework" framing without comparison against any 2024-2025 memory-augmented agent baseline?
- **Q3.** Table 4 wo_revision row Δ R@4 = $-0.001$, p=0.375. Could the authors either (a) provide an ablation under a sweep of the revision threshold that raises the contribution above significance, or (b) propose a justified rewriting of the contribution list as "three persistent + one provisional" mechanism set?
- **Q4.** γ=8.0 is declared paper-default but only one γ=1.0 sensitivity row is provided (Appendix A.5.2). Could the authors provide a γ ∈ {1, 2, 4, 8, 16} sweep on LongMemEval(postgt) under the LLM-judged $m_i$, demonstrating the headline 3-mechanism attribution is robust to γ choice?
- **Q5.** Appendix B.2 reports HDMM lagging PPR by $-0.060$ on loose GT. Could the authors quantify what fraction of the postgt-vs-loose swing is attributable to method-independent gold mapping (the B.3 argument) vs method-specific HDMM advantage under tighter ground truth?
- **Q6.** The "HippoRAG2-style proxy" lacks Recognition Memory + LLM triple filter. Could the authors estimate (or provide a partial reproduction of) the Recall delta if these were included? Without this, the gap between the paper's "ours" Hotpot R@5 (0.74) and the cited HippoRAG 2 R@5 (0.963) leaves the reader uncertain how much room for closure remains.
- **Q7.** The LoCoMo negative result (Appendix D, $-0.120$ R@4 with LLM judge) suggests the framework is tuned to first-person episodic recall. What corroborating evidence (a third bench where LLM-judged $m_i$ succeeds; a LongMemEval-loose ablation under v1 NPMI; or N=500 robustness on LongMemEval) would the authors propose to argue value-governed dynamic memory is a general framework rather than a LongMemEval(postgt)-specific instantiation?

## 6. Rubric Scores (5 dimensions)

| Dimension | Score (1–5) | One-line justification |
|---|---|---|
| **Soundness** | **3.0** | Ablation has paired-bootstrap CI (B=10,000) — strong; but value-governed claim rests on one bench × one protocol × one LLM judge; revision contribution is essentially null; γ sensitivity is single-row. |
| **Excitement** | **3.0** | "Value-decoupled retrieval" naming and four-ingredient framing are crisp; but the unified framework appears unified only on one benchmark, and the central LLM-judge dependency is buried in a footnote. |
| **Reproducibility** | **3.5** | Snapshot + LLM prompt verbatim + SHA-1 hash + reproducibility script all released; bootstrap CIs in dedicated file (Appendix F); minor gaps = γ sensitivity, multi-seed, N=500 not in paper. |
| **Substance** | **2.5** | Six-benchmark evaluation looks broad, but only one benchmark exercises the headline mechanism; H2-proxy lacks Recognition Memory; Mem0 / MemoryOS / PropRAG are forthcoming; revision is essentially null. |
| **Meaningful Comparison** | **2.5** | Main table compares only PPR (2003) and an unfaithful HippoRAG2 proxy. Mem0, MemoryOS, PropRAG (the natural 2024-2025 comparators discussed in Related Work) are deferred to a "Forthcoming" appendix. |

**Mean** = (3.0 + 3.0 + 3.5 + 2.5 + 2.5) / 5 = **2.9**

## 7. Overall Recommendation + Confidence

- **Overall**: **3.0 / 5** (Borderline; lean Reject)
- **Confidence**: **4 / 5** (read all 16 pages and Appendices A–F; one round of CI / prompt verification done; no access to internal project documents)
- **PC summary**: Honest, well-written paper on a real problem (value-decoupled retrieval) with a clean four-ingredient framework. The ablation is statistically rigorous (paired bootstrap, B=10,000) and the negative-result disclosure (LoCoMo $-0.120$ R@4 with LLM judge; loose-GT $-0.060$ R@2 vs PPR) is admirable. **However**, the value-governed claim is supported by one benchmark (LongMemEval) under one custom protocol (postgt) using a one-shot LLM judge whose details are buried in a footnote; the headline baselines are an unfaithful HippoRAG2 proxy and PPR; SOTA memory systems (Mem0 / MemoryOS / PropRAG) are deferred to a "Forthcoming" appendix; and one of the four advertised "ingredients" (revision) contributes Δ R@4 ≈ 0. Either claim retraction (3 ingredients, not 4) or substantial new evidence (γ sweep + Mem0 baseline + revision sweep + corroborating bench) is needed before this clears Weak Accept.

### 7.1 W2 优先 3 件事（given Overall < 3.5 → main.tex HOLD）

1. **Mem0 baseline on LongMemEval(postgt)** as a real row in Table 2 (closes W3; lifts Meaningful Comparison 2.5 → 3.0+); Appendix E "Forthcoming" → real numbers + paired-bootstrap CI.
2. **γ ∈ {1, 2, 4, 8, 16} sensitivity sweep on LongMemEval(postgt)** with the LLM-judged $m_i$, in a 5-row appendix table demonstrating headline 3-mechanism attribution remains stable (closes W6; lifts Soundness 3.0 → 3.3+).
3. **Revision-impl sweep** (cosine_conflict_threshold ∈ {0.30, 0.50, 0.65, 0.85} or NLI judge) until wo_revision Δ R@4 ≥ $-0.005$ with paired-bootstrap p<0.05 (closes W4; restores 4-ingredient claim or justifies retraction to 3).

If these three items land in W2 with positive results, the paper is plausibly Weak Accept (Overall 3.5–3.7); without them, the paper is at risk of Borderline Reject under a typical EMNLP / NeurIPS senior reviewer.

---

**Verdict for #1-CS**: main.tex v1.0-EOD-2026-04-19 status = **⚠ HOLD-FOR-W2-SPRINT**. Do not lock as final yet; W2 头 sprint 3 件事 (Mem0 baseline / γ sweep / revision sweep) all needed before re-submitting for internal review v3-shadow.

---

## Version

- **2026-04-19 v1.0** by #5-RR (mock senior reviewer): 7-section report; Overall 3.0 / Confidence 4; verdict HOLD-FOR-W2-SPRINT; 3 W2 sprint items required.

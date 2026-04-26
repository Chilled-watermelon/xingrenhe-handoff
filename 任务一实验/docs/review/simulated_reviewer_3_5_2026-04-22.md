# Simulated Reviewer 3.5 — HDMM W1retro+OKR-2.5+OKR-2.4 (2026-04-22, Phase 2.0 Day 1 PM, AB+ combined delta-mock)

> **Status**: ✅ EXECUTED (3-section delta-mock per plan v2 §4 SOP)
> **Trigger**: mock_v3.5 multi-trigger **AB+ combined** (W1retro 3 tags + OKR-2.5 narrative retract + bonus OKR-2.4 bge-m3 fairness, all landed within 18:12-18:33 in #2a-PW 4-commit burst)
> **Persona**: 刻薄 reviewer (per `prompt_5_phase2.md`); not a 90-min full re-read; only delta vs `v20260419_1449-OKR1-mem0-mainrow` (mock_v3 baseline)

## 1. 元信息

- **Reviewer profile**: same harsh-prompt EMNLP 2026 PC chief reviewer persona as mock_v3
- **Allotted review time**: 30 min (delta-mock; focus on 8-件套 changes since mock_v3)
- **Material**: `paper_archive/saves/20260419_1833_T-P2-OKR-2.4-bge-m3-fairness/main.tex` (commit `d0098b1`, git tag `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness`, 19 pages, 401 KB)
- **Compared against**: mock_v3 baseline tag `v20260419_1449-OKR1-mem0-mainrow` (Overall 3.10), and mock_v2.5 (Overall 3.18, threshold for "page #1-CS if no improvement" per agent_5 TODO 紧急关注点)
- **Date**: 2026-04-22 19:00 (Phase 2.0 Day 1 PM; 4h cadence active; ≤45 min after 18:33 latest tag)
- **8-件套 covered in this mock**:
  1. T-P2-W1retro-1-gamma-sweep (commit ba93389, 18:12) — §A.5.2 5-row plateau
  2. T-P2-W1retro-2-cross-llm (commit 8d93d34, 18:14) — §A.5.7 NEW cross-LLM
  3. T-P2-W1retro-3-revision-sweep (commit b21d18b, 18:17) — §A.5.8 15-cell + paired CI
  4. T-P2-OKR-2.5-narrative-retract (commit 3a7e1a6, 18:24) — abstract / Table 4 footnote / §A.5.8.1 / §5 Limitations bullet (4 micro-edits)
  5. T-P2-OKR-2.4-bge-m3-fairness (commit d0098b1, 18:33) — §A.1.1 bge-m3 substitute MuSiQue audit (BONUS, not in original mock_v3.5 trigger spec but surfaced during delta read)
- **Independence note**: I did **not** read attack_list_v3 v1, T-RR-feedback-mock-v3 sections, or the audit md files when scoring; I read main.tex line-by-line to verify each change actually landed AND surfaced new issues independently.

## 2. Delta Summary

### 2.1 Verified positive changes (per harsh-prompt assessment)

- **§A.5.2 γ ∈ {1,2,4,8,16} plateau (line 1090-1099)** — STRONG closure of mock_v3 W5 (γ p-value targeting):
  - 5-row table with paired-bootstrap CI; γ=2 numerically peaks R@4=0.371 but γ=8 vs γ=2 paired CI cannot reject equality (p=0.86)
  - Three reasons given for γ=8 default: (i) plateau membership (ii) paper §3.3 default unchanged across benchmarks (iii) under γ=8 all 3 mechanisms clear p<0.001
  - **Reviewer assessment**: this is a **textbook plateau argument** — defuses "for-recall vs for-significance" attack; γ=8 is now defensible as "integer largest-still-in-plateau". K37 **DOWNGRADED M → L-M**.

- **§A.5.7 cross-LLM ρ=0.897 (line 1201-1214)** — STRONG partial closure of mock_v3 W6 / Q5 (cross-LLM judge ablation):
  - Sonnet-4.6 mean 0.174 σ=0.328 vs GPT-5.4 mean 0.172 σ=0.322; ρ=0.897 (p<10⁻³⁰⁰)
  - Both ~25× NPMI baseline σ; cross-family agreement makes "judge-specific memorization" attack implausible
  - **Reviewer assessment**: this is a real cross-family Spearman replication, well executed. K10 **DOWNGRADED H → M-L**; K39 part a CLOSED.
  - **Caveat (still attackable)**: only Spearman on $m_i$, not full cross-LLM ablation rerun (K39 part b). A reviewer with high statistical expectations will still ask "show me the Recall under GPT-5.4 m". Marked as residual K39 part b open.

- **§A.5.8 15-cell sweep + paired-bootstrap CI on (0.30, 0.10) (line 1216-1271)** — Honest disclosure:
  - The (0.30, 0.10) cell explicitly published with 95% CI [-0.0296, +0.0037] **p=0.0663 marginal**, 9.3× frozen-baseline reference
  - Three reasons given for not promoting to main table: (i) CI marginal at n=100 (ii) post-hoc selection from small grid (iii) frozen baseline consistency
  - **Reviewer assessment**: K36 stage 2 closure DONE. "Knows AND chose not to verify" → "Knows AND publishes marginal CI with honest reasons". Downgrade is real.
  - **But marginal p=0.066 is still below the conventional p<0.05 bar** — does not "save" revision step.

- **§A.5.8.1 NLI cross-encoder (line 1273-1284)** — OKR-2.5 stage 3 closure DONE:
  - cross-encoder/nli-deberta-v3-base; trigger 5.5% top-K=8 pairs (vs ~30% cosine τ=0.30)
  - wo_revision Δ R@4 paired-bootstrap 95% CI [+0.000, +0.000] **p=1.000** under v_boost only; [-0.006, +0.007] **p=0.461** under +reset=0.10; both fail p<0.05 at n=100
  - **Reviewer assessment**: this is a **real principled fix attempt**, with honest negative result. The framing "the W1 +0.012 R@4 lift was geometric reranking by topical similarity, not contradiction detection" is a **damning admission** that strengthens W4 (the lift wasn't from revision after all).
  - Cost note (~0 $ via local cross-encoder, T=0 deterministic) — strong reproducibility credit.

- **Table 4 caption footnote (line 572-581)** — OKR-2.5 §4.1 (b) DONE:
  - Both cosine (p=0.371) + NLI (p=1.000) null findings now in Table 4 caption itself
  - Reader who only reads Table 4 will see the negative result without needing Appendix
  - **Reviewer assessment**: 大幅 transparency 升级; this is what claim hygiene looks like. K12/K36 stage 4 (b) DONE.

- **§5 Limitations new bullet (line 722-727)** — OKR-2.5 §4.1 (d) DONE:
  - "Revision step is provisional. Our paired-bootstrap analysis (...A.5.8.1) shows the [...]"
  - **Reviewer assessment**: structurally complete; honest documentation. K36 stage 4 (d) DONE.

- **§A.1.1 bge-m3 substitute MuSiQue fairness audit (line 976+)** — BONUS OKR-2.4 partial closure:
  - 3-system uniform R@5 lift +3-4pt under bge-m3 substitute
  - Δ HDMM-PPR 0.228→0.221 / Δ HDMM-H2 0.058→0.056 within ±0.007 across K∈{2,4,5,10}
  - NV-Embed-v2 (7.85B) deferred to Phase 3.0 cloud A100 (OOM on M4)
  - **Reviewer assessment**: bge-m3 is SOTA-tier dense retrieval (within 1pt of NV-Embed-v2 per audit). HDMM Δ stable across embedder swap = real partial closure of K23 strawman. **K23 H → M-H** (partial; full NV-Embed deferred but bge-m3 anchor counts as "we showed cross-embedder stability under a SOTA-tier alternate").
  - **Caveat**: NV-Embed-v2 was the *cited* embedder; reviewer can still say "you showed bge-m3 stability but not the actual one cited in the comparison". Residual K23 partial open.

- **Abstract S1-S2 retract (line 75-78)** — OKR-2.5 §4.1 (a) DONE:
  - "We present HDMM, a value-governed dynamic memory framework that unifies **three persistent ranking mechanisms** (...) with a provisional **evidence-triggered revision** step in a single retrieval pipeline."
  - **Reviewer assessment**: the retract IS in the abstract — surface-level claim is now consistent with paired-bootstrap evidence. **STAGE 4 (a) DONE in form**.
  - **HOWEVER** — see W12 below for execution problem.

### 2.2 NEW WEAKNESSES discovered in this delta-mock (independent harsh re-read)

- **W12 (NEW HARD TRUTH; HIGH) — Narrative retract is incomplete; abstract says "three persistent + provisional" but Intro / Contributions / Discussion / §A.5.3 still say "four ingredients" (6 places of internal contradiction).**

  Specifically — abstract was retracted to 3+1, but the following **6 places** in main.tex still claim 4-ingredient framing:

  | Loc | Line | Surviving "four" claim |
  |---|---|---|
  | §1 Intro | line 134 | "no single system unifies the **four required ingredients** (...evidence-triggered revision...) within one retrieval pipeline" |
  | §1 Intro | line 141 | "We instantiate this principle as HDMM, with **four explicit components**" |
  | §1 Contribution 1 | line 168 | "yields **four ingredients**---value scoring, time-aware retention, geometry-aware retrieval, and evidence-triggered revision" |
  | §1 Contribution 2 | line 173 | "whose **four ingredients** can be ablated independently under a same-runner protocol" |
  | §5 Discussion | line 645 | "where each of **the four mechanisms** is shown to contribute attributably" |
  | §A.5.3 Reproducibility | line 1116 | "the **four-mechanism attribution** reported in the main text is reproducible" |

  A reader who reads abstract → intro → contributions in **30 seconds** will see:
  - Abstract: 3 persistent + 1 provisional
  - Intro: "four required ingredients" / "four explicit components"
  - Contributions: "four ingredients" / "four ingredients"
  - Discussion: "four mechanisms"

  **This is the worst kind of paper bug.** The retract is hollow because the rest of the paper still claims 4. Reviewer will likely conclude:
  - Either the authors did not commit to the retract (and abstract was changed under last-minute pressure)
  - Or the authors did not proofread their own retract

  Both readings damage trust. **W12 is a new HARD TRUTH attack and partially negates the OKR-2.5 §4.1 (a) closure benefit.**

  **Required fix**: 6 line-level edits to align with abstract:
  - line 134: "...unifies the **three persistent ingredients (with a provisional evidence-triggered revision step)** within one retrieval pipeline"
  - line 141: "with **three persistent components plus a provisional revision step**:"
  - line 168: "yields **three persistent ingredients (with a provisional evidence-triggered revision step)**---value scoring, time-aware retention, geometry-aware retrieval"
  - line 173: "whose **three persistent ingredients** can be ablated independently under a same-runner protocol; the **provisional revision step** is documented separately (Appendix~\ref{app:revision-sweep},~A.5.8.1)"
  - line 645: "where each of **the three persistent mechanisms** is shown to contribute attributably (revision is reported separately as a provisional mechanism)"
  - line 1116: "the **three-mechanism attribution + provisional revision sensitivity** reported in the main text is reproducible"

- **W13 (NEW MEDIUM) — Internal inconsistency on revision threshold default ($0.85$ in §A.5.4 vs $0.50$ in Table 4 + §A.5.8).**

  - §A.5.4 line 1120-1131: "Under the cosine-conflict trigger (**threshold $0.85$**), the revision step fires on a small fraction..."
  - Table 4 caption line 596: "...the conservative default conflict threshold $\tau_{\mathrm{conflict}}=\mathbf{0.5}$ used throughout the paper..."
  - §A.5.8 line 1221-1222: "$(\tau_{\mathrm{conflict}}, r_{\mathrm{new\_reset}}) = (\mathbf{0.50}, \texttt{none})$, which preserves the originally frozen revision behavior"

  §A.5.4 contradicts both Table 4 and §A.5.8 on the **default threshold value**. A reviewer who notices this will ask "is the default 0.85 (per §A.5.4) or 0.50 (per Table 4 / §A.5.8)? If 0.85, why does Table 4 use 0.5?" — this introduces unnecessary ambiguity.

  **Required fix** (~1 min by #2a-PW): line 1120 改 "**threshold $0.50$**" or rewrite §A.5.4 to point to §A.5.8 for the actual default.

### 2.3 Carry-over status check

| mock_v3 weakness | Status post-AB+ combined | Reasoning |
|---|---|---|
| W1 (single-bench claim) | UNCHANGED HARD TRUTH | bge-m3 is on multi-hop trio (where m=0,v=1 inactive); does not address LongMemEval-only value-governance evidence |
| W2 (H2-proxy unfaithful) | DOWNGRADED H → M-H | bge-m3 fairness shows HDMM Δ stable across embedder swap (within ±0.007); but NV-Embed-v2 still deferred + Recognition Memory still missing |
| W3 (Mem0 degenerate / MemoryOS+PropRAG forthcoming) | UNCHANGED PARTIAL | OKR-2.1 not done yet (mock_v3.6 trigger); MemoryOS/PropRAG still queued |
| W4 (revision dead) | DOWNGRADED HARD TRUTH (escalated) → M-H | 4-stage closure path executed (W1retro-3 + OKR-2.5 NLI 情景 C + Table 4 footnote + §5 bullet); cosine marginal p=0.066 published, NLI null published; but W12 negates abstract retract benefit; net: mostly closed but with new W12 HARD TRUTH |
| W5 (γ p-value targeting) | DOWNGRADED M → L | γ plateau properly justified with 3 reasons + p=0.86 evidence |
| W6 (single backbone / single LLM judge) | DOWNGRADED M → M-L | cross-LLM ρ=0.897 partial closure; bge-m3 cross-embedder partial closure; NV-Embed-v2 + multi-seed still open |
| W7 (Theorem 1 over-claim) | UNCHANGED MEDIUM | not addressed in this batch |
| W8 (postgt swing) | UNCHANGED MEDIUM | not addressed |
| W11 (Mem0 paired CI) | UNCHANGED MEDIUM | #4-EB-RAR ad-hoc not yet done |

**Net carry-over weakness count**: same as mock_v3 (8 carry-over: W1-W8/W11) — **but quality of remaining hard truths reduced** (W4 + W2 partially closed); **2 new W12-W13 introduced.**

## 3. Δ Rubric Table

| Dimension | mock_v2.5 | mock_v3 | **mock_v3.5** | Δ vs v3 | Δ vs v2.5 | Justification |
|---|---|---|---|---|---|---|
| Soundness | 3.0 | 2.9 | **3.0** | **+0.1** | 0 | γ plateau strongly closes W5 (+0.10); W4 honest publication of marginal CI + NLI null (+0.05); but W12 internal inconsistency (-0.05) + W13 §A.5.4 stale (-0.02) net offset |
| Excitement | 3.1 | 3.0 | **3.0** | **0** | -0.1 | OKR-2.5 honest negative + claim hygiene (+0.05); but W12 incomplete retract negates most of it (-0.07) net flat; "honest negative published" reviewer credit small here |
| Reproducibility | 3.6 | 3.6 | **3.75** | **+0.15** | +0.15 | Cross-LLM ρ=0.897 (+0.05); NLI cross-encoder T=0 deterministic + 0$ release (+0.05); bge-m3 reproducibility script audit md (+0.05) |
| Substance | 3.0 | 2.9 | **3.0** | **+0.1** | 0 | bge-m3 cross-embedder fairness (+0.05); NLI cross-encoder tested (+0.05); but W12 reduces overall claim coherence (-0.05) net +0.05 |
| Meaningful Comparison | 3.2 | 3.0 | **3.1** | **+0.1** | -0.1 | bge-m3 anchor for HippoRAG2 fairness adds +0.10; MemoryOS/PropRAG/Mem0 infer=True still open |
| **Mean** | 3.18 | 3.08 | **3.17** | **+0.09** | -0.01 | |
| **Overall** | **3.18** | **3.10** | **3.20** | **+0.10** | **+0.02** | Borderline; lean Reject → Borderline |
| **Confidence** | 4 | 4 | **4** | 0 | 0 | Read main.tex line-by-line; verified 8-件套 changes + grep-confirmed 6 places of W12 inconsistency + §A.5.4 W13 stale |

### 3.1 Threshold check

- **mock_v3.5 vs mock_v2.5 (3.18) page-#1-CS threshold**: ✅ **3.20 ≥ 3.18 (margin +0.02)** — **NO PAGE** required, but margin is **uncomfortably small**
- **mock_v3 4-24 D-16.4 schedule target (≥ 3.30)**: ❌ **3.20 < 3.30 (-0.10 short)** — original D-16.4 mock_v3 4-24 target also missed (but that's the schedule target, not the page threshold)
- **W2-INTERNAL-REVIEW threshold (≥ 3.5)**: ❌ NOT MET (-0.30)
- **Phase 2.0 PASS threshold (≥ 4.0)**: ❌ NOT MET (-0.80)

### 3.2 Verdict

**main.tex `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness` status: ⚠ HOLD-FOR-W2-SPRINT 维持; +0.10 over mock_v3 confirms #2a-PW 8-件套 has real impact, but +0.02 over mock_v2.5 means we are essentially back to the *post-OKR-1* baseline rather than meaningfully ahead.**

**Three stress signals**:

1. **W12 negates ~50% of OKR-2.5 narrative-retract benefit.** #3-EA expected +0.05 from claim hygiene; I gave +0.07 with honest-negative-published credit; W12 incomplete retract subtracts -0.07 → net ~0. The 4 micro-edits work was structurally complete (a+b+c+d all landed) but the abstract retract requires consequential edits in Intro / Contributions / Discussion that #2a-PW skipped.

2. **bge-m3 fairness was an unexpected positive (+0.10) but partially offset W2 only.** OKR-2.4 fairness audit shows HDMM Δ stable across embedder swap — this is genuinely good evidence. But it doesn't close NV-Embed-v2 fairness fully (deferred to Phase 3.0 cloud A100 per blocker).

3. **W4 marginal p=0.066 + NLI null** mean revision step is now *honestly* documented as provisional, but the underlying mechanism still does not work at this scale. Without a substantive W2 W3 fix (e.g., advanced NLI judge OR per-pair human annotation), revision-as-mechanism remains a published failure.

**Net assessment**: this delta-mock confirms the +0.07 ROI prediction is mostly accurate (#3-EA +0.05 + my +0.02 = +0.07), but **W12 is a self-inflicted wound that subtracts ~0.05 to ~0.07 directly**. If #2a-PW does the 6 line-level edits (~10 min), expected Overall would lift to **3.25-3.30**, finally matching the mock_v3 4-24 target.

### 3.3 Required follow-up actions (passed via T-RR-feedback-mock-v3.5 to agent TODOs)

**P0 (urgent, ~10 min #2a-PW work tonight)**:
- Fix W12: 6 line-level edits to Intro line 134/141 + Contribution 1 line 168 + Contribution 2 line 173 + Discussion line 645 + §A.5.3 line 1116 to align with abstract "three persistent + provisional"
- Fix W13: §A.5.4 line 1120 threshold `0.85` → `0.50` (~1 min) OR rewrite §A.5.4 to forward-reference §A.5.8

**P1 (within Day 2-3, awaits other agents)**:
- K11 closure: #4-EB-RAR Mem0 vs HDMM paired-bootstrap CI (~30 min; before OKR-2.1)
- K36 stage 5: #3-EA Phase 2.0 W3 advanced NLI judge OR per-pair human annotation if mock_v6 < 4.0

### 3.4 Trigger for next mock

- **mock_v3.5b (this same file appended OR new file) trigger**: #2a-PW lands `T-P2-W12-W13-fix-*` tag → ≤30 min mini-mock to verify W12+W13 closure → expected Overall lift +0.05-0.07 → **target 3.25-3.30**
- **mock_v3.6 trigger**: #4-EB OKR-2.1 (Mem0 infer=True) closure → ≤45 min delta-mock → expected Overall 3.30-3.45

---

## Version

- **2026-04-22 v3.5** by #5-RR (delta-mock, 30 min, 3-section per plan v2 §4 SOP, AB+ combined): Overall **3.20 / 5** (+0.10 vs mock_v3 / +0.02 vs mock_v2.5; **NOT page #1-CS** but margin uncomfortably small); 8-件套 verified landing (W1retro 3 + OKR-2.5 4 + bonus OKR-2.4 1); **W12 NEW HARD TRUTH** (incomplete narrative retract — abstract retracts but Intro/Contrib/Discussion still claim 4 ingredients in 6 places) + **W13 NEW MEDIUM** (§A.5.4 stale threshold 0.85 vs default 0.50); K23/K10/K37 partially or strongly downgraded; weakness feedback v2 协议 strict (含 main.tex 行号 + 推荐 1 行 fix + deadline) passed to agent TODOs

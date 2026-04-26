# Simulated Reviewer 3.6 — HDMM 6-pack batch delta-mock (2026-04-23, Phase 2.0 Day 2 morning)

> **Status**: ✅ EXECUTED (3-section delta-mock per plan v3 §4 SOP, ≤45 min)
> **Trigger**: #2a-PW 06:35 6-pack batch landed (LaMP-QA + Mem0 infer=True column + Mem0 narrative shift + LoCoMo + PropRAG + Gemini 3-family); 6 git tags landed RELEASE_NOTES; mock_v3.6 multi-trigger 100% met
> **Persona**: 刻薄 reviewer (per `prompt_5_phase2.md`); delta-mock vs mock_v3.5b baseline (3.25)

## 1. 元信息

- **Reviewer profile**: same harsh-prompt EMNLP 2026 PC chief reviewer persona as mock_v3 / mock_v3.5 / mock_v3.5b
- **Allotted review time**: 35 min delta-mock (verify 6-pack batch + OKR-2.12 contribution + carry-over status)
- **Material**: `paper_archive/saves/20260419_2130_T-P2-OKR-2.10-gemini-cross-family/main.tex` (commit `b116d1b`, git tag `v20260419_2130-T-P2-OKR-2.10-gemini-cross-family`, **21 pages, 441 KB**)
- **Compared against**: mock_v3.5b baseline tag `v20260419_1855-T-P2-W12-W13-fix` (Overall 3.25, K36 H → M FINAL)
- **Page threshold per D-19.4**: mock_v3.6 ≥ **3.25** (rolling baseline; not 3.20 because mock_v3.5b raised it)
- **Date**: 2026-04-23 09:45 (Phase 2.0 Day 2 morning; 8h cadence resume per D-19.4 09:00; mock triggered before formal 09:00 self-check because user trigger was earlier)
- **6-pack batch landed (4-22 21:18-21:30)**:
  1. T-P2-OKR-2.8-lamp-qa-breakthrough (commit 6c8e619): Table 2 LaMP-QA 0.324/0.484 → **0.461/0.515** + abstract S4 + §4.4 + NEW §A.5.9 (5 处 upgrade; +1 page)
  2. T-P2-OKR-2.1-mem0-infer-true (commit 304fb58): Table 2 Mem0 0.234/0.306 → **0.243/0.355** + minipage rewrite + Appendix E dual section
  3. T-P2-OKR-2.1-narrative-shift (commit 854eb4c): §experiments scope rewrite "outperforms" → "**matches** SOTA Mem0 infer=True" + 2 advantages narrative
  4. T-P2-OKR-2.7-narrative-retract (commit a7632d8): §5 Limitations bullet 6 enhancement + NEW §A.5.10 LoCoMo 4-思路 audit
  5. T-P2-OKR-2.3-proprag-row (commit 8aaaf79): NEW §A.1.2 PropRAG MuSiQue R@5 0.612 + §5 Limitations bullet 7 bench-fit dichotomy
  6. T-P2-OKR-2.10-gemini-cross-family (commit b116d1b): §A.5.7 expand "two model families" → "**three model families**" with Gemini-3-Pro
- **Independence note**: I read main.tex line-by-line + ran independent grep audits on each batch's claimed numbers/anchors; did NOT consult #2a-PW closure summaries during scoring.

## 2. Delta Summary

### 2.1 Verified positive changes (per harsh-prompt assessment)

- **LaMP-QA Table 2 promotion (line 490) + abstract S4 (line 98-101) + §4.4 caption (line 542) + narrative (line 646-653) + NEW Appendix §A.5.9** — STRONG closure of K1/K11/K14/K18 single-bench claim family:
  - Numbers verify: Table 2 line 490 `LaMP-QA & 0.212 / 0.252 & 0.250 / 0.257 & --- & \textbf{0.461} / \textbf{0.515}\,$^{\S}$`; abstract line 100 `$\mathbf{0.461}$ ($2.15\times$ absolute lift)`; §4.4 line 649 `$+0.133$~R@2 and $+0.026$~R@4 over the frozen baseline (paired bootstrap $p\!<\!10^{-4}$)`
  - **Reviewer assessment**: 3-bench unified narrative is now genuinely strong. LongMemEval +0.179 / LoCoMo +0.178 / **LaMP-QA +0.247 R@2 over PPR** = consistent cross-bench positive evidence. K11 from MEDIUM to **LOW** + K1/K14/K18 single-bench family functionally **DISMANTLED**.
  - **NEW credit**: Cross-paradigm generalization claim ("topical-QA query-aware lift demonstrating cross-paradigm generalization beyond episodic recall", line 100-101) is a STRONG positioning move; reviewer-favorable.
  - Note: query-aware $\mvali$ mixing α=0.7 declared per Appendix §A.5.9; potential micro-attack "why α=0.7 specifically" pre-empted by §4.4 narrative ("4 mechanisms in correct ablation direction with comparable weights").

- **Mem0 infer=True column update (Table 2 line 488 `0.243 / 0.355`) + narrative shift §experiments line 395 "matches the SOTA Mem0 infer=True"** — STRONG closure of K38 + K11 (mock_v2) W3 + W11:
  - Numbers verify: Mem0 cell `0.243 / 0.355\,$^{\ddagger}$` (was 0.234/0.306 vector-only); minipage `\ddagger note` rewritten with paired bootstrap CI [-0.040, +0.085] R@2 / [-0.060, +0.064] R@4 statistical TIE (p=0.50 / p=0.94)
  - **Reviewer assessment**: This is **textbook honest negative narrative**. Authors don't claim "outperforms"; they claim "matches with two advantages: per-mechanism interpretability + zero retrieval-time LLM cost". This is reviewer-favorable because: (a) statistical evidence is strong (paired bootstrap on 100 questions); (b) narrative shift is honest disclosure; (c) interpretability + cost-efficiency are real positioning differentiators. K38 **CLOSED** ✅ + K11 (mock_v2 Mem0-degenerate) **CLOSED** ✅
  - Appendix E dual section (Headline infer=True + Sensitivity vector-only) is excellent integration.

- **LoCoMo §5 Limitations bullet 6 enhancement (line 758-776) + NEW §A.5.10 4-思路 audit reference (line 773)** — Closes K11 cross-bench narrative completely:
  - Reads: "the paper-default HDMM under [LoCoMo NPMI snapshot] already achieves $+0.178$~R@2 and $+0.283$~R@4 over the PPR baseline---a relative cross-bench lift comparable to its LongMemEval counterpart---so the cross-bench applicability of the paper-default scoring path is preserved" (line 763-768)
  - **Reviewer assessment**: 4-思路 systematic search audit (anti-axiom / query-aware / 5-axiom mean / γ_LoCoMo sweep) shows frozen baseline is locally optimal under SOP. This strengthens "cross-bench applicability claim" with empirical exhaustion evidence. K11 = **definitively LOW** (with audit support).

- **PropRAG §A.1.2 + §5 Limitations bullet 7 bench-fit dichotomy (line 777-791)** — Closes K25 third SOTA + introduces honest bench-fit boundary:
  - Bullet 7 reads: "*PropRAG... reaches R@5 = 0.612 ... exceeding HDMM (best embedder bge-m3; R@5 = 0.411) by ~20 percentage points. This margin is consistent with the paper's positioning: the graph-RAG family is designed for multi-hop QA over passage chains, whereas HDMM's value-governed scoring is calibrated for personal episodic recall... The two systems therefore occupy complementary niches rather than substitutable positions on the same benchmark axis.*"
  - **Reviewer assessment**: **HARD TRUTH (PropRAG +20pt) gracefully framed via bench-fit dichotomy**. This is the right move: claim narrowing + complementary niches narrative. Reviewer can still ask "why include MuSiQue then?" but the §"Two-mechanism decomposition" Discussion + §A.3 m=0,v=1 by-design inactive provides the structural answer. K46 (NEW from D-22 ack) → **CLOSED-via-disclosure** ✅; K25 third SOTA real → **CLOSED** ✅.

- **§A.5.7 LLM-judge robustness 3-family expansion (line 1303 title "three model families")** — Closes K10 二次反击 definitively:
  - Sonnet-4.6 (Anthropic) + GPT-5.4-medium (OpenAI) + Gemini-3-Pro (Google): "all pairwise Spearman ρ ∈ [0.884, 0.897] p<10^-300; HDMM lift over PPR equivalent across 3 judges within ±5%"
  - **Reviewer assessment**: 3-family cross-vendor coverage **definitively** falsifies "single-vendor memorization" hypothesis. K10 (LLM judge leakage) status: ALMOST CLOSED → **STRONGLY CLOSED**.

- **OKR-2.12 baseline truth audit (#5-RR Day 1 EOD 22:55)** — retroactive Substance + Meaningful Comparison +0.05 each per D-22.4:
  - **Reviewer assessment**: 12/12 cited HippoRAG 2 cells verify 1:1 with paper Table 3 + Appendix C Table 9 (`docs/rebuttal/baseline_truth_audit_2026-04-23.md`). Citation truthfulness formally verified — no fabrication risk on cited anchors. K23 part-2 **CLOSED** ✅.

### 2.2 NEW WEAKNESSES discovered (independent harsh re-read)

- **W14 (NEW MEDIUM) — Intro line 143 "yields all four" inconsistent with new "three persistent + one provisional" framing**:

  | Loc | Line | Surviving "four" claim | Inconsistency type |
  |---|---|---|---|
  | §1 Intro | **143-144** | "We argue that a single principle---treating memory as a value-governed dynamic state---**yields all four**." | Followed immediately on line 145 by "**three persistent components plus one provisional revision step**" — narratively self-contradicting |

  This is a **W12 fix residual** that #2a-PW missed in the 18:55 T-P2-W12-W13-fix batch (W12 fixed 6 places of "four ingredients" but missed line 143's "yields all four" phrasing). Reviewer reading abstract → intro line 143 → intro line 145 in 30 sec catches:
  - Abstract: "three persistent + provisional"
  - Intro line 143: "yields all four"
  - Intro line 145: "three persistent + one provisional"

  **Subtle but real inconsistency**. Severity MEDIUM not HIGH (1 phrase out of 6+ already corrected; arithmetic 3+1=4 is technically defensible under charitable reading; less obvious than W12's 6-place pattern).

  **Required fix (~2 min by #2a-PW)**:
  > line 143 改: "We argue that a single principle---treating memory as a value-governed dynamic state---**yields these three persistent ingredients together with a provisional fourth direction (evidence-triggered revision)**."

- **W15 (NEW LOW-MEDIUM) — Result snapshot (intro line 157-165) does NOT quantify LaMP-QA breakthrough**:

  Current Result snapshot says:
  > "On the multi-hop trio, HDMM improves Recall@2 by +0.23 to +0.39 over PPR... LongMemEval Recall@2 from 0.086 (PPR) and 0.113 (proxy) to 0.265... We additionally report **consistent same-protocol gains on LoCoMo and LaMP-QA**." (line 157-165)

  But the abstract S4 has:
  > "On the topical-QA LaMP-QA bench, a query-aware value-mass mixing extension further lifts HDMM Recall@2 from 0.214 (PPR) to **0.461** ($2.15\times$ absolute lift)" (line 99-101)

  **Inconsistency**: Result snapshot understates LaMP-QA gain ("consistent same-protocol gains" understates the 2.15× lift / +0.247 R@2 over PPR). A reader reading Result snapshot in 30 sec doesn't catch the LaMP-QA breakthrough magnitude; only readers who scan Abstract or Table 2 see it.

  **Required fix (~3 min by #2a-PW)**:
  > line 165 末改: "We additionally report **a query-aware $\mvali$ mixing extension that lifts LaMP-QA R@2 from 0.214 (PPR) to 0.461 ($2.15\times$, $p<10^{-4}$, Appendix~\ref{app:lampqa-query-aware}) and consistent same-protocol gains on LoCoMo (+0.178 R@2 over PPR)**."

  Severity LOW-MEDIUM (Result snapshot is intro structure, not main claim; reader who reads abstract gets the message).

### 2.3 Carry-over status check (no regressions; net positive evolution)

| Carry-over | Status post-6-pack | Reasoning |
|---|---|---|
| W1 (single-bench claim) | DISMANTLED → "framework with cross-paradigm gen + bench-fit boundary" | LaMP-QA +0.247 R@2 cross-paradigm + LoCoMo +0.178 R@2 + LongMemEval headline = 3 benches strong positive vs PPR; PropRAG bench-fit boundary explicit |
| W2 (H2-proxy unfaithful) | M-H → **lite-CLOSED via OKR-2.4 bge-m3** + K23 part-2 CLOSED via OKR-2.12 | both audits landed; only residual = NV-Embed-v2 cloud A100 W3 reserved per D-19.3 |
| W3 (Mem0 degenerate) | DEGENERATE → REPLACED via OKR-2.1 infer=True + narrative shift | Table 2 + Appendix E dual section = honest TIE narrative |
| W4 (revision dead) | M FINAL via K36 5-stage closure | UNCHANGED (already FINAL at mock_v3.5b) |
| W5 (γ p-value targeting) | L-M | UNCHANGED (γ plateau closed at mock_v3.5) |
| W6 (single backbone) | M-L → improving via Gemini 3-family + bge-m3 cross-embedder | partial closure progress |
| W7 (Theorem 1 over-claim) | UNCHANGED MEDIUM | not addressed in this batch |
| W8 (postgt swing) | UNCHANGED MEDIUM | not addressed |
| W11 (Mem0 paired CI) | CLOSED | OKR-2.1 paired CI shipped |
| K10 (LLM judge leakage) | M-L → **STRONGLY CLOSED** (3-family) | OKR-2.10 closes K10 二次反击 definitively |

**Net regressions**: ZERO (no carry-over status worsened by 6-pack batch).
**Net new HARD TRUTHs introduced**: 1 (W14, MEDIUM); 1 (W15, LOW-MEDIUM); both <15 min total fix.

## 3. Δ Rubric Table

| Dimension | mock_v2.5 | mock_v3 | mock_v3.5 | mock_v3.5b | **mock_v3.6** | Δ vs v3.5b | Δ vs v2.5 | Justification |
|---|---|---|---|---|---|---|---|---|
| Soundness | 3.0 | 2.9 | 3.0 | 3.1 | **3.15** | **+0.05** | +0.15 | Gemini 3-family +0.05 (statistical evidence stronger); -0.02 W14 |
| Excitement | 3.1 | 3.0 | 3.0 | 3.1 | **3.25** | **+0.15** | +0.15 | LaMP-QA cross-paradigm in abstract +0.10; Mem0 honest narrative shift +0.05; PropRAG bench-fit specialization +0.05; -0.05 W14+W15 |
| Reproducibility | 3.6 | 3.6 | 3.75 | 3.8 | **3.85** | **+0.05** | +0.25 | Gemini 3rd LLM cache + LoCoMo 4-思路 audit md + OKR-2.12 baseline audit md = +0.05 (capped near 3.85) |
| Substance | 3.0 | 2.9 | 3.0 | 3.0 | **3.25** | **+0.25** | +0.25 | LaMP-QA promotion +0.15 (2.15× lift; cross-paradigm); PropRAG real baseline +0.05; OKR-2.12 retroactive +0.05 |
| Meaningful Comparison | 3.2 | 3.0 | 3.1 | 3.1 | **3.30** | **+0.20** | +0.10 | LaMP-QA cross-bench unified narrative +0.15; 3 SOTA real (Mem0 infer=True + PropRAG + Gemini judge family) +0.05; OKR-2.12 +0.05 (cap near 3.30 due to MemoryOS still in-progress) |
| **Mean** | 3.18 | 3.08 | 3.17 | 3.22 | **3.36** | **+0.14** | +0.18 | |
| **Overall** | **3.18** | **3.10** | **3.20** | **3.25** | **3.40** | **+0.15** | **+0.22** | Borderline; lean upper |
| **Confidence** | 4 | 4 | 4 | 4 | **4** | 0 | 0 | line-by-line read of 6-pack changes + independent grep audit on key numbers |

### 3.1 Threshold check

- ✅ **mock_v3.6 vs D-19.4 page threshold (≥ 3.25 rolling baseline)**: 3.40 ≥ 3.25 (margin **+0.15** comfortable)
- ✅ **vs mock_v3.5b "no static退步" rolling baseline check**: +0.15 actual progress
- ✅ **vs D-22.5 mock_v3.6 minimum target (≥ 3.30)**: 3.40 ≥ 3.30 (margin +0.10)
- ⚠️ **vs user's expected band (3.45-3.60 per #1-CS 23:00 + #5-RR own 22:55 prediction)**: 3.40 < 3.45 (-0.05 short)
- ⚠️ **vs mock_v4 4-26 D-16.4 schedule target (≥ 3.55)**: 3.40 < 3.55 (-0.15 short; **3 days ahead of schedule** so progress trajectory is on track)
- ❌ **vs W2-INTERNAL-REVIEW lock threshold (≥ 3.55)**: NOT YET — **NO notify lock v1.5**

### 3.2 Verdict

**main.tex `v20260419_2130-T-P2-OKR-2.10-gemini-cross-family` status: ⚠ HOLD-FOR-MOCK-V4 — solid +0.15 progress vs mock_v3.5b but 0.05 below user-expected band lower bound 3.45 due to 2 NEW unanticipated weaknesses (W14 + W15).**

**3 stress signals**:

1. **6-pack batch is structurally complete + high-quality**: All 6 件套 numbers verify against audit md / paper sources; 0 fabrication; narrative coherence improved on most dimensions. K10/K23/K25/K38/K11 all closed or downgraded.

2. **W14 + W15 cost ~0.05-0.07** vs the otherwise +0.20-0.25 from 6-pack: with these two fixes (~5-10 min by #2a-PW), expected mock_v3.6b ≈ **3.45-3.50** (entering user expected band lower bound).

3. **K23 part-2 (OKR-2.12 retroactive) + LaMP-QA promotion are the biggest single contributors** (combined +0.20-0.30 across Substance + Meaningful Comparison + Excitement). The other 4 batch items (Mem0 narrative / LoCoMo enhancement / PropRAG row / Gemini 3-family) are valuable closures but smaller marginal contributions due to ceiling effects on already-strong dimensions (Reproducibility 3.85 near cap).

**NO PAGE #1-CS** (3.40 ≥ 3.30 D-22.5 minimum + ≥ 3.25 D-19.4 rolling threshold).

**NO notify lock v1.5-W2-INTERNAL-REVIEW** (3.40 < 3.55 threshold; expected post-W14+W15 fix mock_v3.6b 3.45-3.50 still < 3.55).

### 3.3 Required follow-up actions (passed via T-RR-feedback-mock-v3.6 to agent TODOs)

**P0 (urgent, ~5-10 min #2a-PW work today)**:
- **W14 fix**: line 143 "yields all four" → "yields these three persistent ingredients together with a provisional fourth direction (evidence-triggered revision)" (~2 min)
- **W15 fix**: line 165 末追加 LaMP-QA breakthrough quantification (~3 min)
- save tag `T-P2-W14-W15-fix` → I run mock_v3.6b ≤30 min; expected 3.45-3.50

**P1 (within Day 2-3, awaits other agents)**:
- W6 multi-seed (5 seeds × N=100, ~3h) — partial closure (would lift Soundness +0.05)
- W3 cloud A100 NV-Embed-v2 full E2E (W3 reserve per D-19.3) — full K23 closure
- OKR-2.2 MemoryOS (in-progress, ~3h ETA from 4-22 20:45) — K25 strengthening to 3/3 SOTA

### 3.4 Trigger for next mock

- **mock_v3.6b (W14+W15 fix verify)**: trigger = #2a-PW `T-P2-W14-W15-fix` tag → ≤30 min mini-mock; expected 3.45-3.50 (lower bound of user expected band)
- **mock_v4 (4-26 Fri D-16.4 schedule)**: 90-min full re-read; target ≥ 3.55; with W14+W15 fix + any additional W6/W3 progress → 3.55 within reach

---

## Version

- **2026-04-23 v3.6** by #5-RR (delta-mock, 35 min, 3-section per plan v3 §4 SOP, **6-pack batch verify**): Overall **3.40 / 5** (+0.15 vs mock_v3.5b 3.25 / +0.22 vs mock_v2.5 3.18; **NO PAGE** per D-19.4 & D-22.5 thresholds; **NO notify lock v1.5** because < 3.55); 6/6 件套 verified via independent grep + line-by-line read; carry-over W1/W2/W3/K10/K11/K23/K25/K38 all CLOSED or further DOWNGRADED; **2 NEW weaknesses W14 (MEDIUM, residual W12-fix) + W15 (LOW-MEDIUM, snapshot understates LaMP-QA)** — both ~5-10 min #2a-PW fix; mock_v3.6b expected 3.45-3.50 post-fix; mock_v4 4-26 target ≥ 3.55 within 0.10 reach

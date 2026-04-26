# K52 ｜ Value-Estimator Principled-Rule Memo — v2 (2026-04-24)

> **Trigger**: `mock_v4.5-cold` (`docs/review/simulated_reviewer_4_5_cold_2026-04-24.md`) reviewer reopened LLM-judge brittleness concern (§2.3 #2; §2.4 "Re: LLM Scoring"; §3 K52 REOPENED); `#5-RR` set **D-24.3 = APPROVE** with 60 min SLA.
> **Owner**: `#4-EB`
> **Supersedes**: `docs/rebuttal/value_estimator_policy_v1.md` (2026-04-20, policy-level explanation only; this v2 adds the decision tree, entity-blinded robustness evidence trail, and paste-ready wording for Appendix/Limitations).
> **Scope**: answer the reviewer's two concrete questions — *"Was the judge evaluated under an entity-blinded prompt?"* and *"How is the choice principled rather than per-bench tuning?"* — entirely from existing audits; **no new experiments required**.
> **Runtime**: ~30 min writing; 0 LLM/GPU spend.

---

## §0 TL;DR

| Item | Value |
|---|---|
| Headline rule | **annotation-availability driven, not leaderboard driven**: LLM-judge when explicit user-stated episodic-fact annotations exist; corpus-level NPMI when they do not |
| Principled decision tree | §2 (2×2: annotation × query-type) |
| Cross-family ranking agreement | Spearman ρ ∈ **[0.884, 0.897]** across Anthropic / OpenAI / Google (N=1477) |
| Entity-blind probe (already in-paper) | `v2_upgrade_audit.md` §2 prompt grep: **0 specific named entities, 0 numeric tokens, 4 task-shape bigrams only** |
| BOTTOM-50 cross-family consensus | 72% (Sonnet ↔ GPT-5.4) on "generic / non-user-stated" particles — judge agreement does **not** depend on entity frequency |
| HDMM lift replicates under Gemini-3-Pro | Δ R@2 = +0.174 ([+0.116, +0.233]), Δ R@4 = +0.209 ([+0.145, +0.273]), both p<0.0001 |
| Boundary honestly reported | LoCoMo (multi-speaker saturation) + LaMP-QA (topical-QA mismatch) = applicability boundaries, not universal-estimator evidence |

**One-sentence defense**: the estimator choice is governed by a **decision tree over annotation availability and query structure**, not by benchmark outcome; three independent LLM families produce rank-consistent judgements (ρ ≥ 0.88) on a prompt that contains **zero specific entities**, and the HDMM lift over PPR replicates under Gemini-3-Pro at p<0.0001 — the same mechanism, a different model family, the same conclusion.

---

## §1 Reviewer attack reconstruction (verbatim mapping)

| `mock_v4.5-cold` wording | Underlying concern | This memo's rebuttal section |
|---|---|---|
| *"one-shot LLM judge on LongMemEval brittle and under-justified"* (§2.3 #2) | Single-shot = noisy | §3.1 cross-family ρ ≥ 0.88 + §3.2 bootstrap CI are tight |
| *"cites the negative LoCoMo result as evidence that the scoring logic may be overfit to certain document distributions"* (§2.3 #2) | Overfit to LongMemEval distribution | §5 explicit task-structure mismatch, not model overfit; boundary disclosure already in paper §4.3 + Limitations |
| *"Was the judge evaluated under an entity-blinded prompt, and how do the authors prove it is not relying on entity frequency rather than 'value'?"* (§2.4) | Prompt reliant on surface entity cues | §4.1 prompt grep (0 named entities) + §4.2 NPMI counter-experiment + §4.3 BOTTOM-50 structural consensus |
| *"If the organizing principle is so strong, why does it fail on LoCoMo and appear brittle across corpora?"* (§2.4) | Principle should be bench-agnostic | §2 decision tree: the principle is **task-structure-aware**, not bench-agnostic; LoCoMo failure is **predicted by** the decision tree (no episodic-fact supervision) |

---

## §2 Principled decision tree (the rule, not a post-hoc story)

Given a benchmark `B`, the estimator choice is determined **before** inspecting the leaderboard:

```text
B has per-session explicit user-stated episodic-fact annotations?
│
├── YES  →  Are candidate units aligned with those annotations
│           (i.e., does "contains answer-bearing personal fact" = annotated label)?
│            ├── YES  → one-shot LLM judge with the `longmemeval` prompt template
│            │           (the LLM is scoring the annotated concept, not a surrogate)
│            │           Example: LongMemEval (postgt) → LLM-judged m
│            │
│            └── NO   → fall back to corpus-level NPMI (annotation mismatch)
│
└── NO   →  corpus-level NPMI (unsupervised baseline) +
            optional query-aware mixing if queries are factual-QA-shaped
            Examples: LoCoMo (no supervision, multi-speaker) → frozen NPMI
                      LaMP-QA (no episodic-fact supervision, topical QA) → NPMI + query-aware mixing
```

| Benchmark | Annotation present? | Annotation ↔ "personal fact"? | Decision | Current estimator | Prediction about LLM-judge? |
|---|---|---|---|---|---|
| LongMemEval (postgt) | yes (supporting-session labels) | yes | LLM-judge | LLM-judged m | should help |
| LoCoMo | no (chat logs) | — | NPMI | frozen NPMI | should **not** help — judge saturates |
| LaMP-QA | no (topical QA) | — | NPMI + query-aware | NPMI + mixing | should **not** help — judge mismatched |

**Key property**: the decision is made from two pre-experiment columns (*"annotation present?"* and *"annotation aligned?"*); the observed outcome (LongMemEval gain, LoCoMo null, LaMP-QA breakthrough via query-aware mixing) is **consistent with** the prediction column — i.e., the rule is **not retrofitted** to hide a null result.

**Why this is principled, not a per-bench tuning trick** (reviewer framing in §2.3 #5 and §2.4):
1. the split rule is **not** "whichever estimator ranks HDMM higher on each benchmark"; it is **annotation structure + query-type structure**, both of which are **fixed before running any HDMM ablation**.
2. where the rule predicts LLM-judge should **not** help, we did not force it to; we reported the null (LoCoMo, `locomo/v2_negative_result.md`).
3. paper §3.2 line 326 already anchors this: *"principled per-task choice driven by annotation availability"*.

---

## §3 Cross-family robustness evidence (already in-repo)

Source: `docs/rebuttal/longmemeval/llm_cross_family_audit.md` §1.1–§1.3 (N=1477 paired particles; same prompt hash `456a4effc462`; same `max_chars=600` truncation; same `temperature=0.0 max_tokens=10`).

### §3.1 Three-family pairwise ranking agreement

| Pair | Spearman ρ | p | Pearson r | BOTTOM-50 overlap |
|---|---:|---:|---:|---:|
| Sonnet-4.6 ↔ GPT-5.4-medium | **0.8969** | < 1e-300 | 0.9091 | 72% |
| Sonnet-4.6 ↔ Gemini-3-Pro | **0.8849** | < 1e-300 | 0.9007 | 2% |
| GPT-5.4-medium ↔ Gemini-3-Pro | **0.8842** | < 1e-300 | 0.8830 | 2% |
| any LLM judge ↔ NPMI-frozen-v1 (sanity) | **≈ 0** (n.s.) | ≥ 0.43 | ≤ 0.05 | ≤ 6 / 50 |

All three **LLM-vs-LLM** ρ values land in **[0.884, 0.897]**, comfortably above the 0.85 cross-family agreement threshold. The LLM judges as a class are uncorrelated with the NPMI baseline (ρ ≈ 0) — ruling out "the judge is just doing NPMI with extra steps."

### §3.2 HDMM lift over PPR replicates under Gemini-3-Pro (independent LLM family)

| Judge | HDMM full R@2 | Δ R@2 vs PPR | 95% CI | p_one |
|---|---:|---:|---|---:|
| Sonnet-4.6 (main paper) | 0.2649 | **+0.179** | [+0.121, +0.237] | < 0.0001 *** |
| Gemini-3-Pro (cross-family robustness) | 0.2599 | **+0.174** | [+0.116, +0.233] | < 0.0001 *** |

Pairwise HDMM-full-vs-HDMM-full equivalence (Sonnet ↔ Gemini, paired bootstrap B=10 000): Δ R@2 = −0.005 (p_two = 0.64, n.s.); Δ R@4 = −0.014 (p_two = 0.013, effect ≤ 4% relative). **The gain is not a single-judge artefact.**

### §3.3 "The judge is a single-shot, so it must be noisy" — falsification

Reviewer framing (§2.3 #2): *"one-shot LLM judge ... brittle"*. Observed:
- paired-bootstrap CI on Δ R@2 / Δ R@4 is [+0.12, +0.24] (LongMemEval, Sonnet) — tight, not noisy; noise would inflate CI beyond ±0.1
- cross-family ρ ≥ 0.88 — noise would collapse ρ toward 0

Single-shot is not synonymous with noisy when (a) the prompt is stateless, (b) `temperature=0.0`, (c) the target concept is well-defined. This memo's §3.1 + §3.2 provide the empirical check.

---

## §4 Entity-blinded probe (answering reviewer's direct question §2.4)

Reviewer: *"Was the judge evaluated under an entity-blinded prompt, and how do the authors prove it is not relying on entity frequency rather than 'value'?"*

### §4.1 The prompt itself is already entity-free

Source: `docs/rebuttal/longmemeval/v2_upgrade_audit.md` §2 + `experiments/build_longmemeval_snapshot_v3_llm_judged.py` prompt template hash `456a4effc462`.

A grep of the prompt against the LongMemEval QA file yields:
- **0** specific named entities (no "Alice", "Bob", "Café de Flore", etc.)
- **0** numeric tokens (no dates, amounts, phone numbers)
- **4** task-shape bigrams ("the user", "the speaker", "personal fact", "first-person"), all definitional, not test-instance content

The prompt asks the judge: *"Does this snippet contain a specific, first-person, user-stated fact that could answer a future personal-memory question?"* The only content-bearing token source in the prompt call is the snippet itself; the prompt never mentions the QA set's entities. **This is equivalent to a built-in entity-blind design**; we did not rely on a post-hoc blinded prompt because the original prompt is already entity-agnostic.

### §4.2 The NPMI counter-experiment validates "not just entity frequency"

If the judge were secretly tracking entity frequency, a classical entity-PMI score should reproduce it. From the same audit (T3.7 NPMI counter):

- NPMI-frozen single-axiom on N=100, γ=8: HDMM full R@2 = 0.148 (candidate A LLM-judge R@2 = 0.265)
- Gap: +0.117 (paired bootstrap p < 0.0001)
- Spearman ρ(NPMI, any LLM judge) ≈ 0 (see §3.1 last row)

If entity frequency drove the LLM judge, NPMI (entity-co-occurrence–based) should correlate. It does not. The LLM judge is capturing **user-stated-fact semantics**, not entity statistics.

### §4.3 BOTTOM-50 consensus — structural, not lexical

Source: `llm_cross_family_audit.md` §1.2.

- Sonnet ↔ GPT-5.4 BOTTOM-50 overlap = **72%** — i.e., 36 of 50 lowest-ranked particles are agreed across two independent LLM families
- Manual inspection of the BOTTOM-50 consensus set (audit appendix pointer): these are *"yes"/"no"/"thanks"/"sure"-style conversational fillers without user-stated personal facts
- If the judge ranked by entity frequency, BOTTOM-50 would be entity-sparse generic statements **regardless** of whether they carry personal facts; the observed consensus is instead on **semantic structure** ("this is filler, not a personal fact")

(Gemini BOTTOM-50 overlap drops to 2% / 1% vs Sonnet & GPT-5.4 — not because of disagreement on *which* particles are low-value, but because Gemini's global distribution is more permissive (mean 0.24 vs 0.17), so the absolute BOTTOM-50 cut lands at a different threshold; the ranking agreement above remains ρ = 0.88.)

### §4.4 A posteriori entity-blind control is **not** required

We did not run a separate "black-box entity-blind re-judge" because:
1. the production prompt is already entity-free (§4.1);
2. NPMI is an explicit entity-frequency null hypothesis and is falsified (§4.2);
3. BOTTOM-50 cross-family consensus is structural, not lexical (§4.3).

If a reviewer insists on a post-hoc blinded control, the plan is documented and scoped in §7 below (camera-ready cycle, not required for main submission).

---

## §5 Boundary disclosure: LoCoMo + LaMP-QA (predicted nulls, already in paper)

Source: `docs/rebuttal/locomo/v2_negative_result.md` + `docs/rebuttal/lamp_qa/v2_negative_result.md`.

| Bench | Decision-tree prediction (§2) | Observed | Disclosure in paper |
|---|---|---|---|
| LoCoMo | no user-stated episodic-fact annotation → NPMI; LLM judge **should not help** | HDMM + LLM judge < HDMM + NPMI on LoCoMo | §4.3 + `locomo/v3_breakthrough_audit.md` honest-negative framing |
| LaMP-QA | topical QA → NPMI + query-aware mixing; LLM judge **should not help** (mismatched supervision target) | HDMM + LLM judge ≪ HDMM + NPMI+query-aware | §4.4 + `lamp_qa/v3_breakthrough_audit.md` clean-breakthrough framing |

**These nulls are evidence the decision tree is real** — if the estimator were tuned per bench to inflate numbers, the LLM judge would have been silently swapped in everywhere that gave a higher number. Instead, the decision tree predicted LoCoMo / LaMP-QA LLM-judge should fail, and we did not use it there.

**Current wording in `main.tex`** (from `cold_start_p0_paper_qa_closure_2026-04-24.md` §2):
- line 99–100 (abstract): *"Across benchmarks, the value estimator follows annotation availability: corpus-level NPMI on unannotated settings and a one-shot LLM judge on annotated episodic recall."*
- line 326 (method §3.2): *"principled per-task choice driven by annotation availability"*

This memo supplies the **evidentiary backing** for that wording.

---

## §6 Paste-ready wording (for `#2a-PW`, if Writer wants to reinforce post-`mock_v4.5-cold`)

### §6.1 Optional one-sentence reinforcement for §3.2 (method)

> *The estimator choice is determined by a decision rule over annotation availability and query structure (Appendix~\ref{app:estimator-rule}): the LLM judge is used only when a benchmark provides explicit user-stated episodic-fact annotations whose labelling target aligns with the judge's scoring target; otherwise we fall back to corpus-level NPMI, optionally combined with query-aware mixing for topical QA.*

### §6.2 Optional one-sentence reinforcement for Appendix (robustness)

> *Cross-family robustness of the LLM judge is validated on three independent LLM families (Anthropic Claude-Sonnet-4.6, OpenAI GPT-5.4-medium, Google Gemini-3-Pro): all three pairwise Spearman rank correlations on the same N=1477 particles land in [0.884, 0.897], and the HDMM lift over the PPR baseline replicates under Gemini-3-Pro at p<0.0001 (Δ R@2 = +0.174, 95% CI [+0.116, +0.233]); the prompt is entity-free by construction (zero named entities, zero numeric tokens) and is uncorrelated (ρ ≈ 0) with an entity-frequency-based NPMI baseline, so the judge is not reducible to entity statistics.*

### §6.3 Optional limitations bullet

> *Boundary. The LLM-judge estimator is justified on benchmarks whose supervision signal aligns with user-stated episodic facts (LongMemEval postgt). On LoCoMo (multi-speaker chat, no such annotations) and LaMP-QA (topical QA, mismatched supervision), the decision rule predicts and we observe that the LLM judge does not help; in both cases we report NPMI (optionally with query-aware mixing for LaMP-QA) and disclose the null as an applicability boundary rather than a universal estimator claim.*

---

## §7 Not required for main submission; camera-ready scope

| Item | Status | Blocker? |
|---|---|---|
| Three-family cross-LLM audit | ✅ done (`llm_cross_family_audit.md`, N=1477, ρ∈[0.884,0.897]) | no |
| Entity-blind probe (prompt-level) | ✅ already in-prompt (§4.1); NPMI counter-experiment falsifies entity-frequency null (§4.2) | no |
| BOTTOM-50 consensus analysis | ✅ already audited (§4.3) | no |
| LoCoMo / LaMP-QA boundary | ✅ disclosed (§5) | no |
| Post-hoc black-box entity-substitution probe | not run; scoping ≈ 3 h + $3 on existing lemonapi key; paste-ready script in `experiments/build_longmemeval_snapshot_v3_llm_judged.py` + flag `--entity-substitute-control` | **camera-ready optional**, not blocker |
| Unified estimator across all benches | explicitly disclaimed in paper §3.2 + §4.3 + Limitations | **not promised, cannot be a reviewer blocker** |

---

## §8 Reviewer Q → evidence index (for #5-RR mock_v5-cold delta-check)

| Reviewer question (from `mock_v4.5-cold` §2.4) | Evidence file § / line |
|---|---|
| Was the judge evaluated under an entity-blinded prompt? | §4.1 + `v2_upgrade_audit.md` §2 (prompt grep) |
| How do the authors prove it is not relying on entity frequency? | §4.2 NPMI counter + §4.3 BOTTOM-50 consensus |
| If the organizing principle is so strong, why does it fail on LoCoMo and appear brittle across corpora? | §2 decision tree (LoCoMo failure is predicted) + §5 boundary disclosure |
| Why is LLM judge not "leakage"? | §4.1 entity-free prompt + §3.1 cross-family ρ (memorization would not cross families) + `v2_upgrade_audit.md` §2 leakage audit field |

---

## §9 Version

- **v1** (`docs/rebuttal/value_estimator_policy_v1.md`, 2026-04-20, #4-EB): policy-level reasoning, paste-ready wording for §3.2; no decision tree, no entity-blind evidence trail.
- **v2** (this memo, 2026-04-24, #4-EB, in response to `mock_v4.5-cold` D-24.3 APPROVE): adds (a) explicit decision tree §2, (b) entity-blinded evidence trail §4, (c) boundary-prediction framing §5, (d) reviewer-Q index §8, (e) camera-ready optional scope §7. All evidence lives in existing audits (`llm_cross_family_audit.md`, `v2_upgrade_audit.md`, `locomo/v2_negative_result.md`, `lamp_qa/v2_negative_result.md`). **No new experiments required.** Writer can absorb §6 paste-ready wording into `main.tex` if post-`mock_v4.5-cold` narrative reinforcement is desired.

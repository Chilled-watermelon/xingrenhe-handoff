# Simulated Reviewer 5 — STANDBY-PENDING-TRIGGER (target date 2026-04-29 Mon, Phase 2.0 Day 8)

> **STATUS**: ⏳ **STANDBY** — file is a structural placeholder + expected-outcome map; not an executed mock.
> **Required action**: at trigger date, #5-RR re-runs harsh prompt against new main.tex git tag and **overwrites this file in-place** with a 7-section executed mock report.

## 0. Hard-constraint compliance

This file does **not** contain any fabricated rubric scores. Per [`prompt_5_phase2.md`](../../invocation_prompts/prompt_5_phase2.md) hard-constraints #2 + #3, mock_v5 cannot be scored until (a) D-16.4 trigger conditions are met AND (b) a new main.tex git tag exists post-trigger.

## 1. Trigger Conditions (D-16.4 + Phase 2.0 master plan §4)

- **Date**: 2026-04-29 Mon (Phase 2.0 Day 8)
- **Required OKR closure (cumulative on top of mock_v4 baseline)**:
  - OKR-2.5 (NLI replacement for revision detector) — owner #3-EA, ETA Day 1-2 (4-22/23)
  - OKR-2.6 (N=500 corpus build + 重跑) — owner #3-EA, ETA Day 2-3 (4-23/24); pending #1-CS budget decision (~$15 lemonapi)
  - OKR-2.7 (LoCoMo anti-axiom + query-aware m breakthrough) — owner #3-EA, ETA Day 4-5 (4-25/26); high risk per D-16.6 (50% probability fail)
- **Required #2a-PW state**: paste OKR-2.5/2.6/2.7 numbers into §A.5.x / Table 4 / Table 2 LoCoMo row + new git tag `T-P2-W2-cross-bench-paste` (suggested) by 4-29 EOD
- **Required #5-RR action**: ≤45 min after new git tag → execute mock_v5 against the new tag

## 2. Target & Stop Conditions

- **Overall target**: ≥ **3.80** (per D-16.4)
- **Stop conditions**:
  - If Overall ≥ 3.80 → 通知 #2a-PW launch final sprint preparation (Llama-3.1-8B Day 9-10 + last-minute narrative consistency)
  - If Overall ≥ 3.55 < 3.80 → continue to mock_v6 schedule; advise #1-CS to verify OKR-2.8 (LaMP-QA) + 2.9 (Wilcoxon) + 2.10 (cross-family) on track
  - If Overall < 3.55 → page #1-CS contingency (recall mock_v4 was supposed to hit 3.55; missing v4 + v5 → 紧急加 P0g per D-16.6)
  - If OKR-2.7 (LoCoMo breakthrough) fails → trigger D-16.6 fallback "narrative 收紧到 'Episodic recall is HDMM principal applicability domain'"

## 3. Carry-over Weakness Expectations (from mock_v3 + mock_v4)

| Carry from v3/v4 | Status if OKR-2.5+2.6+2.7 done | Status if any NOT done |
|---|---|---|
| W1 (single-bench claim) | DOWNGRADED if OKR-2.7 LoCoMo breakthrough succeeds (R@4 ≥ 0.40) | UNCHANGED HARD TRUTH |
| W4 (revision dead) | CLOSED if OKR-2.5 NLI replacement Δ R@4 ≤ -0.020 p<0.05 | UNCHANGED ESCALATED |
| W6 (single backbone) | UNCHANGED — needs OKR-2.4 (NV-Embed v4) or W2 P0-D multi-seed | UNCHANGED |
| W11 (Mem0 paired CI) | CLOSED if #4-EB-RAR ad-hoc landed by Day 5 | UNCHANGED |
| K13/K21 (N=100 power) | DOWNGRADED if OKR-2.6 N=500 lands (Δ in noise band) | UNCHANGED |

## 4. Expected New Weaknesses (post-OKR-2.5-2.7)

- **K46 (predicted, post OKR-2.5)**: NLI judge model identity — which NLI model? RoBERTa-MNLI? DeBERTa-v3-large-mnli? Reviewer asks "FPR / FNR of the NLI judge"; if FPR > 5% → revision triggered on non-contradictions
- **K47 (predicted, post OKR-2.7 SUCCESS)**: LoCoMo breakthrough config — if `query-aware m` requires bench-specific prompts, reviewer asks "is HDMM now a *family* of bench-specific systems rather than a *unified* framework?"
- **K47b (predicted, post OKR-2.7 FAIL)**: explicit narrative retreat — if main.tex now says "Episodic recall is HDMM principal applicability domain", reviewer says "the abstract claim 'unified value-governed framework on six benchmarks' is then false advertising"
- **K48 (predicted, post OKR-2.6 if approved)**: N=500 result distribution — if R@2/R@4 mean stays in ±0.02 of N=100, reviewer says "good"; if drift ≥ 0.05 → "your N=100 was lucky"

## 5. Expected Score Band (predicted; replace with real scores at trigger)

If OKR-2.5+2.6+2.7 all land cleanly + #2a-PW pastes:

| Dim | mock_v4 expected | **mock_v5 expected band** | Δ rationale |
|---|---|---|---|
| Soundness | 3.0-3.2 | 3.3 – 3.5 | NLI replacement (+0.1 if Δ R@4 ≤ -0.02 p<0.05); N=500 if approved (+0.1) |
| Excitement | 3.0-3.1 | 3.2 – 3.5 | LoCoMo breakthrough (+0.2 if R@4 ≥ 0.40); revision finally working (+0.1) |
| Reproducibility | 3.7-3.8 | 3.7 – 3.8 | NLI prompt + model release (+0.05); N=500 build script (+0.05) |
| Substance | 3.3-3.5 | 3.5 – 3.8 | LoCoMo cross-bench (+0.2-0.3); N=500 robustness (+0.05) |
| Meaningful Comparison | 3.5-3.8 | 3.6 – 3.9 | mostly carry-over from v4 |
| **Mean** | 3.30-3.48 | **3.46 – 3.70** | |
| **Overall (predicted)** | 3.40-3.55 | **3.55 – 3.80** | hits target on upper band; misses on lower band if OKR-2.7 partial |

**Risk**: if OKR-2.7 (LoCoMo) fails (D-16.6 50% probability) → mock_v5 stays at ~3.40-3.55 = no reach to 3.80. Triggers D-16.6 contingency.

## 6. Execution SOP at Trigger (≤ 45 min)

1. Verify trigger met
2. Read latest tag main.tex (post `T-P2-W2-cross-bench-paste`)
3. Run [刻薄 reviewer prompt](../../invocation_prompts/prompt_5_phase2.md) independently
4. Replace this file with executed 7-section mock
5. Update transparency table §7.2 with v3 → v4 → v5 row
6. coords §3.2 `type:score-arbitration` handshake
7. **If Overall ≥ 3.80**: notify #2a-PW launch final sprint (Llama-3.1-8B Day 9-10 + narrative consistency)
8. **If Overall < 3.80 but ≥ 3.55**: notify #1-CS verify OKR-2.8/2.9/2.10 on track
9. **If Overall < 3.55**: page #1-CS contingency (D-16.6 emergency P0g)
10. Update agent TODOs with `T-RR-feedback-mock-v5` sections (append, don't replace v3/v4)
11. Update `attack_list_v3.md` v2 with K46-K48 from new findings

## 7. Version

- **v0 (2026-04-22 by #5-RR, Phase 2.0 Day 1)**: STANDBY placeholder
- v1 (待 trigger 2026-04-29 by #5-RR): executed mock report

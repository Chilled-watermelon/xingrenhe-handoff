# Simulated Reviewer 7 — STANDBY-PENDING-TRIGGER (target date 2026-05-02 Fri, Phase 2.0 Day 11) — Stability Confirm

> **STATUS**: ⏳ **STANDBY** — file is a structural placeholder + expected-outcome map; not an executed mock.
> **Required action**: at trigger date, #5-RR re-runs harsh prompt against (same) main.tex git tag and **overwrites this file in-place** with a 7-section executed mock report.
> **Criticality**: this is the **stability re-confirm mock**. mock_v6 + mock_v7 both ≥ 4.0 → Phase 2.0 final PASS → Phase 3.0 trigger. mock_v6 PASS but mock_v7 < 4.0 → page #1-CS contingency.

## 0. Hard-constraint compliance

This file does **not** contain any fabricated rubric scores. mock_v7 cannot be scored until (a) mock_v6 has executed AND PASSED (Overall ≥ 4.0) AND (b) main.tex tag has not regressed since mock_v6.

## 1. Trigger Conditions (D-16.4 + Phase 2.0 master plan §4)

- **Date**: 2026-05-02 Fri (Phase 2.0 Day 11)
- **Required precondition**:
  - mock_v6 executed at 2026-05-01 with Overall ≥ 4.0
  - main.tex git tag = same as mock_v6 read tag (no new commit, OR if new commits exist, they should be **doc-only** with no aggregate-changing impact)
  - 主稿 git tag should be `v2.0-PHASE2-STABLE` if mock_v6 PASS verdict was applied
- **Required #5-RR action**: 4-30 8h 自检 cycle wakes 5-02 09:00 → execute mock_v7 against same v6 tag (NOT a new tag) for stability re-test
- **No new OKR closure required**: this is a re-test for variance check on the same paper state

## 2. Target & Stop Conditions

- **Overall target**: ≥ **4.0** (stability re-confirm threshold)
- **Acceptable variance from mock_v6**: ±0.10 (e.g., mock_v6=4.05, mock_v7 ∈ [3.95, 4.15] = stable)
- **Stop conditions**:
  - **If both v6 + v7 ≥ 4.0**: ⭐⭐⭐ **Phase 2.0 stable PASS confirmed** → Phase 3.0 trigger; notify #1-CS lock `v2.0-PHASE2-STABLE` (if not already locked from v6); EMNLP 2026 submission preparation begins
  - **If v6 = 4.05 but v7 = 3.85**: variance > 0.10 = unstable; page #1-CS to decide between (a) accept the v6 PASS as final ("the v6 was the real read; v7 is harsh-prompt drift"), (b) average v6+v7 = 3.95 → just below PASS, defer 1 week, (c) re-run v7 with explicit re-grounding (read main.pdf fresh + ignore v6 report)
  - **If v6 = 4.05 but v7 < 3.80**: large drift indicates v6 may have been generous; page #1-CS for contingency
  - **If v6 was already < 4.0**: this file is not triggered; instead D-16.6 contingency applies and mock_v7 may be **re-purposed** as "post-contingency 1-week extension mock" with new schedule

## 3. Why Stability Confirm Matters

The Phase 2.0 PASS verdict at mock_v6 (5-01 Thu) is a single-evaluation reading. A harsh reviewer's score has natural variance — even with the same paper, the same persona prompt, and the same evaluator, scores can drift ±0.05-0.15 due to:

- **Prompt-instantiation effects**: which weakness gets emphasized first anchors subsequent judgment
- **Time-of-day cognitive variance**: morning vs evening review may surface different weakness clusters
- **Anchoring drift from prior scores**: knowing v6 was 4.05 may bias v7 to revisit hard truths more skeptically (regression to mean) or less skeptically (confirmation bias)

The stability re-confirm protocol (mock_v6 + mock_v7 both ≥ 4.0) controls for this single-reading variance and provides a **2-of-2 evidence basis** for the Phase 2.0 → Phase 3.0 transition.

## 4. Carry-over Weakness Expectations (from mock_v6)

| Carry from v6 | Status if v7 stable | Status if v7 drifts |
|---|---|---|
| Whatever v6 had as remaining HARD TRUTHs | UNCHANGED (same paper) | UNCHANGED (same paper); BUT reviewer may emphasize differently |
| K49/K50/K51 (v6 new weaknesses) | UNCHANGED — paper hasn't changed | possibly +/- in justification |
| Predicted K52+ (v7 might surface NEW weaknesses on re-read) | placeholder | placeholder |

## 5. Expected Score (predicted; replace at trigger)

If mock_v6 = 4.05 (representative PASS):

| Dim | mock_v6 | **mock_v7 expected band** | Δ rationale |
|---|---|---|---|
| Soundness | 3.6-3.9 | ±0.05 of v6 | regression to mean / variance |
| Excitement | 3.6-4.0 | ±0.05 of v6 | same |
| Reproducibility | 3.8-4.0 | ±0.05 of v6 | objective metric, less variance |
| Substance | 3.8-4.2 | ±0.05 of v6 | same |
| Meaningful Comparison | 3.7-4.1 | ±0.05 of v6 | same |
| **Overall (predicted)** | 3.85-4.10 | **v6 ± 0.10** | stability target |

**If 2-of-2 ≥ 4.0**: 70-80% likelihood given v6 ≥ 4.0 baseline.
**If v6 in 3.85-4.00 borderline**: 30-40% likelihood v7 lands ≥ 4.0; high variance scenario.

## 6. Execution SOP at Trigger (≤ 30 min — re-read is faster than first read)

1. **Pre-check**: confirm mock_v6 was executed with Overall ≥ 4.0 (read `simulated_reviewer_6_2026-05-01.md` v1)
2. **Pre-check 2**: confirm main.tex git tag has not changed since mock_v6 (or only doc-only commits)
3. Read main.tex **fresh** (do NOT consult mock_v6 report contents to maintain independence; only check that tag matches)
4. Run [刻薄 reviewer prompt](../../invocation_prompts/prompt_5_phase2.md) independently
5. Replace this file with executed 7-section mock
6. Update transparency table §7.2 with v3 → v4 → v5 → v6 → v7 row
7. coords §3.2 `type:score-arbitration-PHASE2-STABILITY-CONFIRM` handshake (special type)
8. **If both v6 + v7 ≥ 4.0**:
   - Notify #1-CS in coords + decision_log entry: "**Phase 2.0 stable PASS confirmed** at mock_v7 Overall X.XX (within ±0.10 of mock_v6 Y.YY); Phase 3.0 transition approved"
   - Trigger #1-CS Phase 3.0 master plan creation
   - Final attack_list_v3 v4 release with W2-末 final closure rate audit
9. **If v6 ≥ 4.0 but v7 drifts > 0.10**:
   - Page #1-CS for variance decision (3 options listed in §2)
10. Update agent TODOs with `T-RR-feedback-mock-v7` final sections (mostly thank-you + Phase 3.0 transition)
11. Update `attack_list_v3.md` v4 final with W2-末 closure rate audit (target ≥ 30/45 CLOSED+ALMOST per attack_list_v3 §5)

## 7. Phase 3.0 Trigger Checklist (if mock_v7 PASS)

- [ ] mock_v6 + mock_v7 both ≥ 4.0 stable
- [ ] 10 OKR all done OR 8 done + 2 documented defer with explicit contingency
- [ ] 4 datasets all touched (LongMemEval / LoCoMo / LaMP-QA / MuSiQue)
- [ ] 主稿锁 `v2.0-PHASE2-STABLE` git tag
- [ ] attack_list_v3 final ≥ 45 conditions, ≥ 30 CLOSED+ALMOST, ≤ 5 OPEN HARD TRUTH
- [ ] No open blockers in `docs/todo/blockers.md`
- [ ] Phase 3.0 plan template ready (W3-W4 EMNLP submission narrative + 第二 backbone Llama-3.1-8B + 终审)

## 8. Version

- **v0 (2026-04-22 by #5-RR, Phase 2.0 Day 1)**: STANDBY placeholder; stability protocol documented
- v1 (待 trigger 2026-05-02 by #5-RR): executed mock report + Phase 3.0 verdict

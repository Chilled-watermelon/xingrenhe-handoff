# Simulated Reviewer 6 — STANDBY-PENDING-TRIGGER (target date 2026-05-01 Thu, Phase 2.0 Day 10) ⭐⭐ PASS Verdict

> **STATUS**: ⏳ **STANDBY** — file is a structural placeholder + expected-outcome map; not an executed mock.
> **Required action**: at trigger date, #5-RR re-runs harsh prompt against new main.tex git tag and **overwrites this file in-place** with a 7-section executed mock report.
> **Criticality**: this is the **Phase 2.0 PASS verdict mock**. Overall ≥ 4.0 → 通知 #1-CS lock `v2.0-PHASE2-STABLE`; Overall < 4.0 → page #1-CS contingency (defer v7 / 加紧 final sprint / 接受 3.X 投稿).

## 0. Hard-constraint compliance

This file does **not** contain any fabricated rubric scores. Per [`prompt_5_phase2.md`](../../invocation_prompts/prompt_5_phase2.md) hard-constraints #2 + #3, mock_v6 cannot be scored until (a) D-16.4 trigger conditions are met AND (b) a new main.tex git tag exists post-trigger.

## 1. Trigger Conditions (D-16.4 + Phase 2.0 master plan §4)

- **Date**: 2026-05-01 Thu (Phase 2.0 Day 10)
- **Required OKR closure (cumulative on top of mock_v5 baseline)**:
  - OKR-2.8 (LaMP-QA query-aware m attempt) — owner #3-EA, ETA Day 6-7 (4-27/28)
  - OKR-2.9 (Wilcoxon signed-rank) — owner #5-RR + #3-EA, ETA Day 6-7 (4-27/28); ~30 min from existing per_question
  - OKR-2.10 (LLM judge cross-family stability, 加 1 个 open-weight 3rd judge) — owner #3-EA, ETA Day 8 (4-29)
- **Required #2a-PW state**: **抄完所有 P0 (Phase 2.0 Day 9-10 final sprint)**：包含 LaMP-QA breakthrough row (or fallback retreat), Wilcoxon footnote, third LLM judge cross-family table, 任何 narrative 收紧 / claim retraction (per #1-CS W4 fallback decision if applicable). new git tag `T-P2-W2-final-sprint-pre-mock-v6` (suggested) by 4-30 EOD or 5-01 morning
- **Required #5-RR action**: ≤45 min after new git tag → execute mock_v6 against the new tag

## 2. Target & Stop Conditions

- **Overall target**: **≥ 4.0** (Phase 2.0 PASS threshold)
- **Stop conditions**:
  - **If Overall ≥ 4.0**: ⭐⭐ **Phase 2.0 PASS verdict** → 通知 #1-CS "Phase 2.0 PASS, 锁 `v2.0-PHASE2-STABLE`; Phase 3.0 trigger pending mock_v7 stability"
  - **If Overall ≥ 3.85 < 4.0**: notify #1-CS borderline; recommend mock_v7 (5-02) re-run after additional micro-edits; do NOT lock yet
  - **If Overall < 3.85**: page #1-CS contingency (D-16.6); 3 options:
    - (a) defer v7 schedule + emergency P0g (Llama-3.1-8B 一行)
    - (b) accept 3.X for EMNLP submission with explicit "Borderline" framing
    - (c) shift to NeurIPS 2026 backup per D-2026-04-18-04
  - **If OKR-2.8 (LaMP-QA) fails AND OKR-2.7 (LoCoMo) failed in v5**: trigger D-16.6 narrative contingency ("Episodic recall is HDMM principal applicability domain")

## 3. Carry-over Weakness Expectations (from mock_v3 + v4 + v5)

| Carry from earlier mocks | Status if all v6 OKRs done | Status if any NOT done |
|---|---|---|
| W1 (single-bench claim) | DOWNGRADED to MEDIUM if BOTH OKR-2.7 AND 2.8 succeed (cross-bench triple立) | UNCHANGED HARD TRUTH |
| W4 (revision dead) | CLOSED if mock_v5 OKR-2.5 NLI succeeded | UNCHANGED ESCALATED |
| W6 (single backbone) | DOWNGRADED if final sprint includes Llama-3.1-8B 一行 + cross-LLM 3rd judge | UNCHANGED |
| W7 (Theorem 1 over-claim) | UNCHANGED if no #2b-PW micro-edit by Day 10 | DOWNGRADED if micro-edit done |
| K10/K39 (LLM leakage) | DOWNGRADED to LOW if 3-LLM judge cross-family agreement ≥ 0.85 ρ all pairs | UNCHANGED |

## 4. Expected New Weaknesses (post-OKR-2.8-2.10)

- **K49 (predicted, post OKR-2.10 third judge)**: open-weight third judge cost vs accuracy tradeoff. If third judge ρ vs Sonnet < 0.80 → reviewer says "your effect depends on judge family choice"; if ρ ≥ 0.85 → CLOSE K10 strongly.
- **K50 (predicted, post final sprint Llama-3.1-8B if added)**: Llama-3.1-8B as second backbone — does HDMM still beat Mem0 + PPR + H2-proxy under Llama? If yes → strong cross-backbone evidence; if no → "your method is GLM-4-Plus / Sonnet-4.6 dependent".
- **K51 (predicted, narrative consistency)**: with 5-7 new commits between mock_v3 → v6, does the abstract still claim "all six benchmarks" coherently? Reviewer scans for inconsistencies between abstract / intro / Discussion / Limitations / Appendix.

## 5. Expected Score Band (predicted; replace with real scores at trigger)

If Phase 2.0 progresses optimally (8/10 OKRs done with positive results + final sprint clean):

| Dim | mock_v5 expected | **mock_v6 expected band (optimistic)** | Δ rationale |
|---|---|---|---|
| Soundness | 3.3-3.5 | 3.6 – 3.9 | Wilcoxon (+0.05); third LLM judge (+0.10); narrative consistency cleanup (+0.10) |
| Excitement | 3.2-3.5 | 3.6 – 4.0 | LaMP-QA breakthrough (+0.2 if R@4 +); narrative coherence + final sprint figures (+0.1) |
| Reproducibility | 3.7-3.8 | 3.8 – 4.0 | Final sprint anonymized URL release (+0.1); Llama-3.1-8B added (+0.05) |
| Substance | 3.5-3.8 | 3.8 – 4.2 | LaMP-QA cross-bench (+0.2-0.3); third LLM judge (+0.05) |
| Meaningful Comparison | 3.6-3.9 | 3.7 – 4.1 | mostly carry-over; some +0.1 from cleaner narrative |
| **Mean** | 3.46-3.70 | **3.70 – 4.04** | |
| **Overall (predicted, optimistic)** | 3.55-3.80 | **3.85 – 4.10** | hits ≥4.0 PASS on upper band |

**Realistic risk factors** (per D-16.6):
- 30% probability OKR-2.7 (LoCoMo) fails → mock_v5 stayed at 3.55, mock_v6 reach 3.80-3.95 max
- 50% probability OKR-2.7 + 2.8 both fail → mock_v6 stays at 3.40-3.60 → fail PASS verdict; trigger D-16.6 (a)/(b)/(c)
- 30% probability OKR-2.1 HDMM < Mem0 infer=True → mock_v4 already failed → 累积失败 → mock_v6 < 3.5

**Realistic mock_v6 expected band**: **3.60 - 4.00** (40% chance ≥ 4.0; 60% chance trigger contingency)

## 6. Execution SOP at Trigger (≤ 45 min) — verdict-critical, 仔细执行

1. Verify trigger met: latest tag `T-P2-W2-final-sprint-pre-mock-v6` OR equivalent
2. Read latest tag main.tex 全文 (assume ~17-20 pages by now); spot-check Tables 1/2/4 for cross-section consistency
3. Run [刻薄 reviewer prompt](../../invocation_prompts/prompt_5_phase2.md) **with extra harshness on narrative consistency** (this is the verdict mock)
4. Replace this file with executed 7-section mock
5. Update transparency table §7.2 with v3 → v4 → v5 → v6 row
6. coords §3.2 `type:score-arbitration-PHASE2-VERDICT` handshake (special type)
7. **If Overall ≥ 4.0**:
   - Notify #1-CS in coords + decision_log entry: "**Phase 2.0 PASS verdict** at mock_v6 Overall X.XX, 4-week dev cycle approved; lock `v2.0-PHASE2-STABLE`"
   - Trigger #2a-PW final lock + tag `v2.0-PHASE2-STABLE`
   - mock_v7 (5-02) stability confirm scheduled
8. **If Overall ≥ 3.85 < 4.0**: borderline write-up; recommend additional 24h micro-edits (narrative / footnote tightening) before mock_v7 retry
9. **If Overall < 3.85**: page #1-CS contingency; D-16.6 decision among (a)/(b)/(c)
10. Update agent TODOs with `T-RR-feedback-mock-v6` sections
11. Update `attack_list_v3.md` v3 with K49-K51 from new findings

## 7. Version

- **v0 (2026-04-22 by #5-RR, Phase 2.0 Day 1)**: STANDBY placeholder
- v1 (待 trigger 2026-05-01 by #5-RR): executed verdict mock report

# Simulated Reviewer 4 — STANDBY-PENDING-TRIGGER (target date 2026-04-26 Fri, Phase 2.0 Day 5)

> **STATUS**: ⏳ **STANDBY** — file is a structural placeholder + expected-outcome map; not an executed mock.
> **Required action**: at trigger date, #5-RR re-runs harsh prompt against new main.tex git tag and **overwrites this file in-place** with a 7-section executed mock report.

## 0. Hard-constraint compliance

This file does **not** contain any fabricated rubric scores, fabricated PC summary, or fabricated weakness justification. Per [`prompt_5_phase2.md`](../../invocation_prompts/prompt_5_phase2.md) hard-constraints #2 + #3:

> 2. 每个 mock review 必须看实际 main.tex 最新 git tag (不能只看 commit msg)
> 3. 不接受 "we plan to" / "Forthcoming" 作为完成证据

Mock_v4 cannot be scored until (a) D-16.4 trigger conditions are met AND (b) a new main.tex git tag exists post-trigger. As of mock_v3 (2026-04-22 11:00) the latest tag is `v20260419_1449-OKR1-mem0-mainrow` (3 days stale).

## 1. Trigger Conditions (D-16.4 + Phase 2.0 master plan §4)

- **Date**: 2026-04-26 Fri (Phase 2.0 Day 5)
- **Required OKR closure**:
  - OKR-2.1 (Mem0 infer=True) — owner #4-EB-RAR, ETA Day 1 overnight (4-22 → 4-23)
  - OKR-2.2 (MemoryOS install + run) — owner #4-EB-RAR, ETA Day 2 (4-23)
  - OKR-2.3 (PropRAG install + run) — owner #4-EB-RAR, ETA Day 3 (4-24)
  - OKR-2.4 (NV-Embed-v2 + GPT-OpenIE on MuSiQue subsample) — owner #4-EB-RAR, ETA Day 4-5 (4-25/26)
- **Required #2a-PW state**: paste OKR-2.1-2.4 numbers into Table 2 / Appendix E + new git tag `T-P2-W2-baselines-paste` (suggested) by 4-26 EOD
- **Required #5-RR action**: ≤45 min after new git tag → execute mock_v4 against the new tag

## 2. Target & Stop Conditions

- **Overall target**: ≥ **3.55** (per D-16.4)
- **Stop conditions**:
  - If Overall ≥ 3.50 → notify #1-CS "main.tex 可锁 v1.5-W2-INTERNAL-REVIEW"
  - If Overall < 3.50 but ≥ 3.30 → continue to mock_v5 schedule; advise #1-CS to verify OKR-2.5/2.6 schedule
  - If Overall < 3.30 → page #1-CS contingency (emergency P0g per D-16.6: Llama-3.1-8B 一行)

## 3. Carry-over Weakness Expectations (from mock_v3)

These weakness items will likely persist if the corresponding OKRs are not closed:

| Carry from v3 | Status if OKR-2.1-2.4 done | Status if any OKR-2.X NOT done |
|---|---|---|
| W1 (single-bench value-governance) | UNCHANGED — OKR-2.7/2.8 (cross-bench) not in v4 trigger | UNCHANGED |
| W2 (H2-proxy unfaithful) | DOWNGRADED if OKR-2.4 done with NV-Embed-v2 fairness row | UNCHANGED HARD TRUTH |
| W3 (Mem0 degenerate + MemoryOS/PropRAG forthcoming) | CLOSED if OKR-2.1+2.2+2.3 all done | PARTIAL if 1-2 of 3 done |
| W4 (revision dead) | UNCHANGED — OKR-2.5 NLI not in v4 trigger | UNCHANGED ESCALATED |
| W5 (γ=8 selected for p-value) | DOWNGRADED to MEDIUM if 5-row plateau pasted (per K6 closure) | UNCHANGED |
| W6 (single backbone) | DOWNGRADED if NV-Embed-v2 row landed (cross-embedder) | UNCHANGED |
| W7 (Theorem 1 over-claim) | UNCHANGED — needs micro-edit not OKR | UNCHANGED |
| W8 (postgt swing 部分循环) | UNCHANGED | UNCHANGED |
| W11 (Mem0 vs HDMM no paired CI) | CLOSED if #4-EB-RAR ad-hoc paired-bootstrap landed | UNCHANGED |

## 4. Expected New Weaknesses (post-OKR-2.1-2.4)

These are the **predicted** new attack surfaces a harsh reviewer will likely raise after OKR-2.1-2.4 close. They will **only** become real if the corresponding OKR closure introduces them; they are NOT scored.

- **K43 (predicted, post OKR-2.1)**: Mem0 infer=True still uses `MiniLM` not Mem0's default OpenAI embedder → Mem0 in our paper is `MiniLM-fact-extraction-Mem0`, which is yet another *non-canonical* Mem0. Reviewer may say "infer=True closes one weakness but introduces another".
- **K44 (predicted, post OKR-2.2/2.3)**: MemoryOS / PropRAG configurations — if either differs from their published defaults (e.g., different chunk size, different retriever), reviewer says "you ran a *modified* baseline".
- **K45 (predicted, post OKR-2.4)**: NV-Embed-v2 only on a MuSiQue *subsample* — reviewer says "1 dataset 1 subsample 不能 generalize 全 trio". Need full-N or 3-bench.

## 5. Expected Score Band (predicted; replace with real scores at trigger)

If all 4 OKR-2.1-2.4 land cleanly + #2a-PW pastes:

| Dim | mock_v3 | **mock_v4 expected band** | Δ rationale |
|---|---|---|---|
| Soundness | 2.9 | 3.0 – 3.2 | γ plateau pasted (+0.1); revision NLI not yet (0); single-seed still (0) |
| Excitement | 3.0 | 3.0 – 3.1 | 4-ingredient claim still fragile pending NLI; new baselines mostly Substance not Excitement |
| Reproducibility | 3.6 | 3.7 – 3.8 | cross-LLM pasted (+0.1); MemoryOS / PropRAG audit md (+0.1) |
| Substance | 2.9 | 3.3 – 3.5 | 4 systems → 6+ systems in Table 2 (+0.4-0.6 if 2/3 of 2.2/2.3 land) |
| Meaningful Comparison | 3.0 | 3.5 – 3.8 | Mem0 infer=True + MemoryOS/PropRAG + NV-Embed = real SOTA-tier (+0.5-0.8) |
| **Mean** | 3.08 | **3.30 – 3.48** | |
| **Overall (predicted)** | 3.10 | **3.40 – 3.55** | hits target on upper band; misses target on lower band |

**Risk**: if only OKR-2.1 done (Mem0 infer=True alone, without MemoryOS / PropRAG / NV-Embed), expect Overall ~3.20-3.30 → fall short of 3.55 target by 0.25-0.35.

## 6. Execution SOP at Trigger (≤ 45 min)

1. Verify trigger met: `cat paper_archive/RELEASE_NOTES.md | tail -20` for new tag matching `T-P2-W2-*` after 4-26 morning
2. Read latest tag main.tex: `paper_archive/saves/<latest_tag>/main.tex`
3. Run [刻薄 reviewer prompt](../../invocation_prompts/prompt_5_phase2.md) §"刻薄 reviewer prompt" independently
4. Replace this file's content with executed 7-section mock (see `simulated_reviewer_3_2026-04-22.md` for canonical structure)
5. Update transparency table §7.2 with v3 vs v4 row
6. Land coords §3.2 `type:score-arbitration` handshake (template = mock_v3 entry)
7. If Overall ≥ 3.50 → write coords entry trigger to #1-CS for `v1.5-W2-INTERNAL-REVIEW` lock
8. Update agent TODOs with `T-RR-feedback-mock-v4` sections (replace v3 sections OR append; recommend append for traceability)
9. Update `attack_list_v3.md` v1 with K43-K45 from new findings (replace predicted entries with real)

## 7. Version

- **v0 (2026-04-22 by #5-RR, Phase 2.0 Day 1)**: STANDBY placeholder; expected outcome map; trigger conditions documented
- v1 (待 trigger 2026-04-26 by #5-RR): executed mock report (overwrites this file)

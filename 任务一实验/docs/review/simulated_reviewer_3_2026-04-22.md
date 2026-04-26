# Simulated Reviewer 3 — HDMM v1.1-OKR1-mem0 (2026-04-22, Phase 2.0 Day 1 launch mock, harsh full re-read)

## 1. 元信息

- **Reviewer profile**: EMNLP 2026 PC chief reviewer (acting persona), senior NLP / IR / long-term-memory researcher, 7+ years
- **Allotted review time**: 90 min (full re-read, no internal-doc access; persona = "harsh / no flattery" per `prompt_5_phase2.md`)
- **Material**: `paper_archive/saves/20260419_1449_OKR1-mem0-mainrow/main.tex` (commit `53d3a3d`, git tag `v20260419_1449-OKR1-mem0-mainrow`, 17 pages, 372 KB) + Appendices A–F
- **Snapshot**: same as latest tag in [`paper_archive/RELEASE_NOTES.md`](../../paper_archive/RELEASE_NOTES.md) (no main.tex commit since 2026-04-19 14:49 → 3-day stale at this Day 1 launch)
- **Date**: 2026-04-22 11:00 (Phase 2.0 Day 1 Mon morning; ahead-of-schedule mock_v3 — original `D-2026-04-21-16` §D-16.4 schedule was 4-24 Wed; user-triggered immediate launch per `prompt_5_phase2.md` Step 5)
- **Persona note**: this is the **harsh-prompt** mock per [`invocation_prompts/prompt_5_phase2.md`](../../invocation_prompts/prompt_5_phase2.md) §"刻薄 reviewer prompt". I have **not** consulted `attack_list_*`, `risk_register`, `decision_log`, or `writing_status_*`. I have **not** consulted `simulated_reviewer_1` or `simulated_reviewer_2` while drafting weaknesses; observed convergence with prior mocks is evidence the weaknesses are real, not parroted. I treat any "we plan to" / "Forthcoming" / "queued for W3" sentence in the PDF as **not done**.

## 2. Summary (149 words)

The paper proposes HDMM, a value-governed dynamic memory framework for long-term LLM agents that combines four ingredients: a value scorer over user-stated principles ($\mvali$), time-aware retention dynamics derived from a Poincaré-disk geodesic collapse, geometry-biased Personalized PageRank, and an evidence-triggered revision step. Six benchmarks span multi-hop retrieval (MuSiQue / 2WikiMultihopQA / HotpotQA), long-term interactive memory (LongMemEval under a postgt support-set protocol), and personalized question answering (LoCoMo, LaMP-QA). The headline result places HDMM at LongMemEval(postgt) Recall@2 = 0.265 (vs. PPR 0.086, HippoRAG2-style proxy 0.113, Mem0-vector-only 0.234) using a one-shot Anthropic Claude Sonnet-4.6 LLM judge with $\gamma=8.0$; module ablations confirm three of four mechanisms with paired-bootstrap $p<0.001$ on Recall@4 (B=10,000). The same LLM-judge pipeline is reported as degrading LoCoMo Recall@4 from 0.360 to 0.240 (Appendix D), framed as a bench-specific applicability boundary.

## 3. Strengths (5)

- **S1 — Naming and intellectual honesty.** "Value-decoupled retrieval" (§1, line 116) and the four-ingredient framing (§1, lines 134–148) are crisp and pedagogically clear. The Discussion's two-mechanism decomposition (§5, lines 614–650) explicitly disclaims that the multi-hop trio rows do **not** constitute evidence for value-governance, which is rare honesty.

- **S2 — Statistically defensible internal ablation.** Table 4 (line 559+) reports paired-bootstrap CIs at $B=10{,}000$ (paired by query index) with $p<0.001$ markers for three mechanisms on R@4. The artifact pointer (`data/ablation/longmemeval_bootstrap_ci_v2.md`, line 537+) is named, not just promised. This statistical disclosure standard is uncommon at this venue.

- **S3 — Negative result published, not buried.** Appendix D (line 1316–1325) reports that the same LLM-judged pipeline degrades LoCoMo Recall@4 by 0.120 absolute, with a structural diagnosis ($\sim$8% of LoCoMo particles get $\mvali \ge 0.95$, saturating value boost). LoCoMo retains its v1 NPMI scoring in Table 2 rather than being silently dropped or upgraded.

- **S4 — Reproducibility instrumentation is unusually deep.** §A.5.5 (line 1073–1104) reproduces the LLM-judge prompt verbatim with a SHA-1 hash (`456a4effc462`); §A.5.6 (line 1106+) documents a machine-verifiable lexical-leakage audit; the released snapshot enables external reproduction without API access (§A.5.3, line 1036+); the reproduction CLI is named (`run_hdmm_ablation_longmemeval.py --score-version v1 --gamma 8.0 ...`, line 1304).

- **S5 — Honest about a configuration that *would* have worked.** §A.5.7 (line 1127+) is unusual: the authors release a 9-cell revision-trigger sweep, identify that one configuration ($\tau_{\mathrm{conflict}}{=}0.30$, $r_{\mathrm{new\_reset}}{=}0.10$) lifts R@4 by ~0.012 attributable to revision, then explain why they choose **not** to promote it (single-run noise band, post hoc selection from a small grid, frozen-baseline consistency). The disclosure itself is admirable; the consequences are mixed (see W4).

## 4. Weaknesses (8)

- **W1 (HARD TRUTH; HIGH) — Six-benchmark unified-framework claim is one-bench in disguise.** The abstract (line 85-86) writes *"Across all six benchmarks, HDMM consistently improves Recall over both baselines"*, but the Discussion (lines 615–657) admits that on the multi-hop trio (3 of 6) value scoring is by-design inactive ($\mvali=0$, $\vvali=1$ static), and Appendix D (lines 1316–1325) admits that on LoCoMo (1 of remaining 3) the LLM-judged variant *degrades* R@4 by 0.120. Of the 6 benchmarks, exactly **one** — LongMemEval(postgt) under a custom support-set protocol with a one-shot Anthropic Sonnet-4.6 judge at a single $\gamma=8.0$ — actually exercises the headline value-governance mechanism with a non-static $\mvali$. After 17 pages, an external reader walks away with a single value-governance datapoint. The "unified framework" framing is therefore not supported by the experimental evidence at the level of generality the abstract implies. **Asking the obvious question**: if you ran the headline LongMemEval row under the *paper-original* protocol (loose GT) instead of postgt, what would Table 2 say? Appendix B.2 (line 1187–1192) admits HDMM lags PPR by $-0.060$ R@2 / $-0.119$ R@4 on loose GT — i.e., on the only point of comparison to the benchmark's published evaluation, HDMM *loses*.

- **W2 (HARD TRUTH; HIGH) — Tables 1–2 absolute numbers are uninterpretable as SOTA evidence.** Table 1 reports HDMM HotpotQA R@5 = 0.74; the same table's notes (line 433) cite HippoRAG 2 as reporting **0.963** R@5 — a 0.223 absolute gap. The footnote (line 100–104) tells the reader to read the table as "same-runner reproduction" rather than as SOTA. This is honest, but it leaves the reader with no way to disambiguate "HDMM is truly weaker than HippoRAG 2" vs "HDMM proxy is weaker than HDMM real". The "HippoRAG2-style proxy" baseline lacks the published HippoRAG 2 system's Recognition Memory + LLM triple filter (this is **not** mentioned in the main text); the MiniLM-L6-v2 vs NV-Embed-v2 swap (App. A.1, lines 958–965) compounds the ambiguity. A reviewer who knows the published HippoRAG 2 system has zero way to back out the HDMM-vs-real-HippoRAG-2 comparison from this paper.

- **W3 (HARD TRUTH; MEDIUM-HIGH) — The Mem0 row evaluates a degenerate Mem0.** Table 2 (line 469) places Mem0 at R@2 = 0.234 / R@4 = 0.306. Appendix E (lines 1334–1335) honestly discloses that this is Mem0 v2.0.0 *in vector-only mode* (`infer=False`), with the same MiniLM-L6-v2 embedder as PPR / H2-proxy / HDMM. Mem0's *principal published strength* — the LLM-fact-extraction-and-consolidation pipeline — is therefore disabled. This Mem0 row is essentially "MiniLM + Qdrant + dedup". HDMM's claimed +0.031 R@2 lead over this stripped Mem0 is a much weaker statement than "HDMM beats Mem0 as conventionally evaluated". MemoryOS and PropRAG remain unevaluated (Appendix E lines 1361–1364: *"queued for the W3 release"*); a strict reading gives this paper **zero** baselines from the 2024–2025 memory-augmented agent literature in their published configurations. Per-query win/tie/loss is 17/67/16 on R@2 (line 1353), so the headline +0.031 magnitude is concentrated in the 33 contested queries; without a paired-bootstrap CI on the HDMM-vs-Mem0 gap (Appendix F, line 1372+, discloses CIs only on *internal* HDMM ablations), the +0.031 may not be statistically distinguishable from zero.

- **W4 (HARD TRUTH; MEDIUM-HIGH) — §A.5.7 sweep release reveals the four-ingredient claim is fragile, and the authors know it.** Table 4 reports wo_revision $\Delta$ R@4 = $-0.001$, $p{=}0.375$ — i.e., revision is essentially inert in the headline configuration. §A.5.7 (line 1127+) then releases a 9-cell sweep showing one configuration, $(0.30, 0.10)$, lifts R@4 by ~0.012 attributable to revision. The authors give three honest reasons for **not** promoting this cell (single-run noise, post-hoc selection, frozen-baseline consistency). All three are individually defensible but, taken together, they describe a paper that explicitly knows revision *can* contribute, has identified a non-trivial configuration that achieves it, and chose not to obtain a paired-bootstrap CI on it. A harsh reviewer concludes either (a) the four-ingredient claim should be reduced to "three persistent + one provisional" and the abstract / Contribution 1 (line 162–169) revised accordingly, or (b) a paired-bootstrap CI on $(0.30, 0.10)$ in isolation must be presented to either confirm or refute revision. The current state — knowing AND choosing not to verify — is the worst position.

- **W5 (MEDIUM) — $\gamma=8.0$ paper default is selected for p-values, not for Recall.** §A.5.2 (line 1016–1027) reports a $\gamma=1.0$ sensitivity row giving HDMM R@2 = 0.241 and R@4 = **0.380**, vs. the headline $\gamma=8.0$ giving R@2 = 0.265 and R@4 = 0.358. So $\gamma=1.0$ produces a *higher* R@4 (+0.022 absolute over the headline), and the only reason given for choosing $\gamma=8.0$ is that *"under it all three persistent mechanisms (...) clear the paired-bootstrap $p<0.001$ bar on R@4, whereas under $\gamma=1.0$ only the value channel produces a statistically significant degradation"* (line 1022–1025). Optimizing for p-value structure rather than for the metric being reported is exactly the kind of choice a careful reviewer notices. A 5-row $\gamma \in \{1, 2, 4, 8, 16\}$ sweep on the headline benchmark — with per-mechanism $\Delta$ R@4 + paired CI for each $\gamma$ — is the minimum needed to defuse the suspicion of cherry-picked $\gamma$.

- **W6 (MEDIUM) — Single backbone, single LLM, single embedding, apparently single seed.** The paper depends on `sentence-transformers/all-MiniLM-L6-v2` for all retrieval (§A.1), Anthropic Claude Sonnet-4.6 for the LLM judge (§A.5.1, line 1297), and what appears to be a single-seed evaluation throughout (no multi-seed mean ± std reported in any main-table cell). The bootstrap seed is named ($B{=}10{,}000$, seed=42) for the *bootstrap resampling*, but the underlying retrieval evaluation does not vary. Cross-LLM-judge robustness (e.g., GPT-4o or open-weight judge), cross-embedder robustness (NV-Embed-v2), and cross-seed retrieval robustness are absent. For a paper claiming a "unified framework", this is a single configuration probed once.

- **W7 (MEDIUM) — Theorem 1 / Corollary 1 are technically correct but operationally vacuous for the headline number.** Theorem 1 (line 781) bounds $\rvali$ for high-value memories; Corollary 1 (line 849+) says memories satisfying $\mvali \ge \gamma^{-1}\vvali$ retain $\ge 90\%$ edge mass and *"remain in the top-$k$ ranking whenever their entities are seeded by the query $q$"* (line 856). This is **only** an "if-seeded-then-stays" statement. The binding step that determines whether retrieval succeeds is the seeding step — governed by query-side similarity threshold $\mathrm{sq}=0.6$ — which Theorem 1 does not analyze. The corollary's claim that *"the row in Table 2 is therefore a direct empirical instantiation of Theorem 1"* (lines 858–860) over-reads what was actually proved. The theorem proves a property of the retention update, not of retrieval performance.

- **W8 (MEDIUM) — postgt vs. loose-GT defense rests on a one-party arithmetic decomposition.** Appendix B.3.5 (line 1245–1267) decomposes the +0.239 R@2 swing as $\le|0.026|$ method-independent and $\ge+0.213$ method-specific by comparing the same baselines under both protocols and attributing the residual to HDMM. This is the right *shape* of analysis, but the decomposition assumes that PPR-loose ↔ PPR-postgt and proxy-loose ↔ proxy-postgt are method-fair. If the postgt gold-mapping rule itself (entity-set intersection + sentence-level overlap, B.3.1) systematically favors retrievers that return concentrated-around-gold rankings — and HDMM's value-biased graph walk *is* exactly this — then the "method-specific" attribution is partially circular. A simpler defense (publishing both rows in the main table) was not chosen. Because the Recall direction *reverses* between the two protocols ($+0.179$ on postgt vs $-0.060$ on loose), the choice of which protocol to headline is itself the largest single source of the paper's claimed gain.

## 5. Questions to Authors (7)

- **Q1.** Could you provide a 5-row $\gamma \in \{1, 2, 4, 8, 16\}$ sensitivity sweep on LongMemEval(postgt) under the LLM-judged $\mvali$, with per-row R@2, R@4, and per-mechanism paired-bootstrap CI? Without this, the choice of $\gamma=8.0$ over $\gamma=1.0$ (which gives higher R@4) cannot be justified other than as p-value targeting.

- **Q2.** Could you provide a paired-bootstrap CI (matched per-question, $B \ge 10{,}000$) on the HDMM-vs-Mem0 R@2 and R@4 gaps in Table 2 / Appendix E? Given 67/100 R@2 ties, the +0.031 magnitude may straddle zero.

- **Q3.** Could you provide a paired-bootstrap CI on the $(\tau_{\mathrm{conflict}}=0.30, r_{\mathrm{new\_reset}}=0.10)$ configuration from §A.5.7 in isolation, so that revision's contribution can be either confirmed or formally disclaimed? If you cannot, please consider revising the abstract's "evidence-triggered revision" component to a future-work footnote.

- **Q4.** Mem0 in Table 2 is evaluated in `infer=False` mode. Could you commit, for camera-ready, either to an `infer=True` (LLM-fact-extraction) run on the same 100-question slice, or to a clear abstract-level qualification along the lines of "HDMM beats vector-only Mem0 by +0.031 R@2; LLM-fact-extraction Mem0 not yet evaluated"?

- **Q5.** §A.5.6 documents a lexical-overlap leakage audit between the LLM-judge prompt and LongMemEval surface tokens. Anthropic Sonnet-4.6 (released circa mid-2025 per public timeline) post-dates the LongMemEval release (Wu et al., arXiv:2410.10813, October 2024). Lexical match alone cannot rule out training-corpus inclusion. Could you (a) provide a held-out cross-LLM (GPT-4o or open-weight) replication of $\mvali$ on the same 1,477-particle snapshot, with Spearman $\rho$ vs Sonnet-4.6, and (b) re-run the headline ablation with that judge to demonstrate the Recall lift is not LLM-specific?

- **Q6.** Tables 1–2 use MiniLM-L6-v2 while the cited HippoRAG 2 paper uses NV-Embed-v2. The HotpotQA R@5 gap (0.74 vs cited 0.963) is large. Can you commit to even a partial NV-Embed-v2 row in the camera-ready (e.g., HDMM on a MuSiQue subsample) as a calibration anchor, so the reader can estimate how much of the 22-pt gap is method-attributable vs embedder-attributable?

- **Q7.** The Discussion's two-mechanism decomposition (lines 614–650) implies that of six benchmarks, only LongMemEval(postgt) is the "intended exercising benchmark" for value-governance. Why are LoCoMo and LaMP-QA still in the main Table 2 rather than the appendix? Either the main text should specify what each contributes that the LongMemEval row does not, or both rows should be moved to a "protocol-delta diagnostics" appendix.

## 6. Rubric Scores (5 dimensions)

| Dimension | Score (1–5) | One-line justification |
|---|---|---|
| **Soundness** | **2.9** | Paired-bootstrap CI ($B{=}10{,}000$) on internal ablations is a real strength; $\gamma=8.0$ chosen for p-value rather than R@4 (W5); Theorem 1 ↔ Table 2 link is overstated (W7); single-seed retrieval throughout (W6). |
| **Excitement** | **3.0** | Naming and framing are crisp (S1); but value-governance evidence is one bench × one protocol × one LLM judge × one $\gamma$ (W1), and the four-ingredient claim is fragile per the authors' own §A.5.7 release (W4). |
| **Reproducibility** | **3.6** | Snapshot + verbatim prompt + SHA-1 hash + leakage audit + revision sweep grid + Mem0 audit md all released with named CLIs; minor gaps = no cross-judge / no cross-embedder / no multi-seed sensitivity. |
| **Substance** | **2.9** | Mem0 row is real (vs. pre-OKR1 Forthcoming) but in degenerate `infer=False` mode (W3); 5/6 benchmarks do not exercise the headline value-governance mechanism (W1); MemoryOS / PropRAG queued for W3 (no submission-time evidence). |
| **Meaningful Comparison** | **3.0** | Mem0 row is a methodologically transparent addition (S+); but it's the *only* memory-augmented baseline in the paper, in a degenerate configuration (W3); no NV-Embed-v2 anchor for HippoRAG 2 fairness (W2); MemoryOS / PropRAG (the natural 2024–2025 comparators discussed in §2) absent. |

**Mean** = $(2.9 + 3.0 + 3.6 + 2.9 + 3.0) / 5 = $ **3.08**

## 7. Overall Recommendation + Confidence

- **Overall**: **3.10 / 5** (Borderline; lean Reject)
- **Confidence**: **4 / 5** (full re-read of 17p PDF + Appendices A–F over 90 min; no internal-document access; one round of cross-section number consistency check)
- **PC summary**: An honest, well-written paper on a real problem ("value-decoupled retrieval") with a clean four-ingredient framework. Statistical rigor on internal ablations (paired-bootstrap $B{=}10{,}000$) and unusual transparency in negative-result disclosure (LoCoMo $-0.120$ R@4 with the LLM judge in Appendix D; revision sweep grid in §A.5.7; postgt-vs-loose decomposition in §B.3.5; Mem0 `infer=False` audit in Appendix E) deserve recognition. **However**, the value-governance claim — central to the paper's identity — rests on a single benchmark under a custom protocol with a one-shot proprietary LLM judge at a $\gamma$ chosen for its p-value structure rather than its Recall. Of the four advertised ingredients, three are confirmed at $p<0.001$ (good); the fourth (revision) is essentially null in the main table, while a footnote-level grid sweep reveals a configuration that *would have made it work* — this is honest in a way that creates a worse problem. The Mem0 row evaluates a stripped-down vector-only Mem0; MemoryOS and PropRAG (the natural 2024–2025 comparators) are deferred to a "W3 release". Tables 1–2 absolute numbers are explicitly disclaimed as same-runner only, and the HotpotQA R@5 gap to the cited HippoRAG 2 (0.74 vs 0.963) is left for the reader to interpret. With current evidence the paper is at **Borderline lean Reject** under typical EMNLP / NeurIPS senior-reviewer assessment.

### 7.1 W2 priorities derived from this mock (deferred to action by other agents)

- **P0 (zero-cost, ~30 min each)** — paste already-released artifacts into main.tex:
  - 5-row $\gamma$ plateau (data exists at `data/ablation/gamma_sweep_okr3/`, per [`docs/coords/README.md` 15:30 entry](../coords/README.md)) → §A.5.2 → closes Q1 / W5.
  - Cross-LLM (GPT-5.4-medium $\rho{=}0.897$) (data exists at `data/longmemeval_s_100k_snapshot_v3_llm_judged_gpt54med.json`) → Appendix C / §A.5.6 → closes Q5 / leakage attack.
  - Paired-bootstrap on $(0.30, 0.10)$ revision sweep cell (data exists at `data/ablation/v1_llm_revision_sweep/`) → §A.5.7 / Table 4 footnote → closes Q3 / W4.
- **P1 (real new experiments)** — Mem0 `infer=True` (overnight serial run; closes W3 / Q4 — owner #4-EB-RAR per OKR-2.1); MemoryOS or PropRAG (closes W3 second arm — owner #4-EB-RAR per OKR-2.2/2.3).
- **P2** — NV-Embed-v2 + GPT-OpenIE on a MuSiQue subsample (closes Q6 / W2 — owner #4-EB-RAR per OKR-2.4); NLI replacement for revision detector (closes W4 final — owner #3-EA per OKR-2.5).
- **P3** — LoCoMo / LaMP-QA value-governance variant under per-bench prompts (closes W1 cross-bench — owner #3-EA per OKR-2.7 / 2.8).

### 7.2 Δ vs prior mocks (transparency table)

| Dim | mock_v1 (4-19 13:38) | mock_v2 (4-19 14:05) | mock_v2.5 (4-19 14:49) | **mock_v3 (4-22 11:00)** | Δ vs v2.5 |
|---|---|---|---|---|---|
| Soundness | 3.0 | 3.10 | 3.0 | **2.9** | $-0.1$ |
| Excitement | 3.0 | 3.00 | 3.1 | **3.0** | $-0.1$ |
| Reproducibility | 3.5 | 3.55 | 3.6 | **3.6** | $0$ |
| Substance | 2.5 | 2.50 | 3.0 | **2.9** | $-0.1$ |
| Meaningful Comparison | 2.5 | 2.50 | 3.2 | **3.0** | $-0.2$ |
| **Mean** | 2.9 | 2.93 | 3.18 | **3.08** | $-0.10$ |
| **Overall** | **3.0** | **3.10** | **3.18** | **3.10** | **$-0.08$** |

**Net change interpretation**: harsh-prompt persona effect ($\sim -0.05$) + W4 escalation from "essentially null" to "essentially null AND author knows it" ($-0.10$) + W5 newly elevated ($\gamma=1$ gives higher R@4 than $\gamma=8$, $-0.05$) = $-0.20$, partially offset by §A.5.7 honesty (+0.05), abstract LLM disclosure improvement (+0.02), and §B.3.5 quantification (+0.05) = $-0.08$ net.

### 7.3 Verdict for #1-CS

**main.tex `v20260419_1449-OKR1-mem0-mainrow` status: ⚠ HOLD (no change vs v2.5 verdict)**.

- Distance to W2-INTERNAL-REVIEW threshold ($\ge 3.5$): **$-0.40$**.
- Distance to Phase 2.0 PASS threshold ($\ge 4.0$): **$-0.90$**.
- **Coordination gap observed**: per [`docs/coords/README.md` 15:30 entry](../coords/README.md), #3-EA released the OKR-2 / OKR-3 / OKR-5 three-pack data at 15:30; #2a-PW per [`docs/standup/w2_main_tex_update_cheatsheet.md`](../standup/w2_main_tex_update_cheatsheet.md) plans to paste W2 Monday. **Estimated immediate uplift if #2a pastes the three-pack** (~5–30 min wall time): $\gamma$ sweep (~+0.05 Soundness), cross-LLM $\rho$ (~+0.05 Reproducibility), revision sweep paired-bootstrap (~+0.05 Soundness if $(0.30, 0.10)$ becomes significant). **Mock_v3.5 (post-paste) expected ~3.20–3.25**, still well short of mock_v4 (4-26) target 3.55.
- Real gain to mock_v4 (3.55) target requires real new baselines: Mem0 `infer=True` + MemoryOS or PropRAG + NV-Embed audit. These cannot be faked or pasted; only the OKR matrix can deliver them.

---

## Version

- **2026-04-22 v3.0** by #5-RR (mock chief reviewer, harsh-prompt persona, Phase 2.0 Day 1 launch): full re-read mock against `v20260419_1449-OKR1-mem0-mainrow` (3-day stale tag — no main.tex change since 2026-04-19 14:49 OKR-1 closure); Overall **3.10 / 5** / Confidence **4 / 5**; **$-0.08$ vs v2.5**; verdict ⚠ HOLD-FOR-W2-SPRINT (3.10 < 3.5 internal-review threshold; 3.10 < 3.30 mock_v3 4-24 target); 2 new HARD TRUTHS (W4 escalation + W5 $\gamma$ choice); W2 sprint priorities passed to #2a-PW / #3-EA / #4-EB-RAR / #1-CS via T-RR-feedback-mock-v3 sections appended to their respective `docs/todo/agent_X.md`.

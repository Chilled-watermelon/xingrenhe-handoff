# 2026-05-18 Overnight 8h Acceptance TODO

Date: 2026-05-18

Window: 00:15--08:15 UTC+8

Goal: use the night to remove the last high-variance reviewer risks for the
Amygdala / HDMM EMNLP package. Do not spend time on broad new experiments or
decorative figure churn. The night is for auditable evidence, concise writing,
strict review, and final package QA.

Success criteria for morning acceptance:

- A fresh reviewer can see why Amygdala matters even when Mem0 is statistically
  tied on headline R@4.
- The mechanism casebook is human-readable, not only JSON-auditable.
- The score-margin certificate is either numerically instantiated from real
  artifacts or explicitly marked as not safely instantiable without faking.
- The first two pages read confidently and are not defensive.
- A final three-persona cold review reports remaining objections and scores.
- `main.pdf` / `main_review.pdf` compile cleanly, page 9 still starts with
  `Limitations`, and active Figure 1 remains page-safe.

## Global Guardrails

- No heavy local experiment sweeps.
- No invented numbers.
- No weakening claims just to avoid criticism; either add evidence or scope
  precisely.
- No more AI-figure generation unless a reviewer-visible defect appears in the
  active V28 figure.
- Every manuscript edit must be followed by compile/page-limit QA.
- If an artifact does not contain exact components needed for a claim, record
  that limitation rather than approximating it.

## 0. Preflight Snapshot (00:15--00:35, 20 min)

Deliverable:

- Append a short preflight block to this file with:
  - current active Figure 1 path;
  - current review PDF page count;
  - compile warning status;
  - changed files touched tonight.

Commands:

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/01_当前论文项目/杏仁核/任务一实验/paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error main_review.tex
```

Acceptance:

- Clean compile before substantive edits.
- `main_review.pdf` page 9 begins with `Limitations`.

## 1. Mem0 Qualitative Failure-Mode Comparison (00:35--02:00, 85 min)

Reviewer attack:

> If Mem0 is statistically tied on R@4, why should I care about Amygdala?

Files to inspect:

- `data/ablation/mem0/_bootstrap_infer_true_vs_vector_only.json`
- `docs/rebuttal/longmemeval/mem0_infer_true_audit_2026-04-22.md`
- `experiments/run_mem0_baseline_longmemeval.py`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- `paper/main.tex`

Tasks:

- [ ] Locate per-query Mem0 outputs, if present.
- [ ] Identify three qualitative cases:
  - Amygdala hit / Mem0 miss;
  - Mem0 hit / Amygdala miss;
  - both hit or both miss with different failure interpretation.
- [ ] If per-query Mem0 outputs are unavailable, write an honest artifact note
      saying only aggregate/bootstrap Mem0 evidence is available tonight.
- [ ] Add an appendix-only table or paragraph if and only if the cases are
      directly auditable.
- [ ] Ensure wording says statistically tied, not Mem0 defeated.

Deliverables:

- `docs/rebuttal/longmemeval/mem0_qualitative_failure_modes_2026-05-18.md`
- Optional `main.tex` appendix insertion if evidence is strong enough.

Acceptance:

- The comparison strengthens auditability / interpretability framing.
- It does not overclaim raw metric superiority.

## 2. Score-Margin Certificate Instantiation Audit (02:00--03:10, 70 min)

Reviewer attack:

> The score-margin certificate is formal but may feel decorative unless it can be
> tied to real cases.

Files to inspect:

- `paper/main.tex`
- `data/ablation/longmemeval_mechanism_case_candidates_2026-05-17.json`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- relevant experiment outputs containing ranking components, if any.

Tasks:

- [ ] Determine whether exact `s_i(q)`, `pi_i(q)`, and `d_geom` components exist
      for the three casebook examples.
- [ ] If exact components exist, compute a small margin table for support vs.
      distractor.
- [ ] If exact components do not exist, write a short audit note explaining which
      components are missing and why the paper should not fabricate margins.
- [ ] Decide whether `main.tex` should keep the certificate theoretical or add a
      numerical appendix table.

Deliverables:

- `docs/rebuttal/longmemeval/score_margin_instantiation_audit_2026-05-18.md`
- Optional `main.tex` appendix table only if exact components are recoverable.

Acceptance:

- No fake or approximate certificate numbers.
- The reviewer-facing story becomes stronger even if the result is "not safely
  instantiable from current artifacts."

## 3. Human-Readable Mechanism Casebook Page (03:10--04:20, 70 min)

Reviewer attack:

> The JSON artifact is auditable, but reviewers may not read it.

Files:

- `docs/rebuttal/longmemeval_mechanism_casebook_2026-05-17.md`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- `paper/main.tex`

Tasks:

- [ ] Write three short tracelets:
  - Samsung TV size: value signature.
  - Fence vs. goat hooves: temporal-order signature.
  - French-press ratio: knowledge-update signature.
- [ ] For each tracelet, include:
  - what PPR retrieves;
  - what Amygdala retrieves;
  - which ablations reduce recovery.
- [ ] Keep the appendix addition under 180 words total if inserted into
      `main.tex`.
- [ ] Preserve page safety.

Deliverables:

- Updated `docs/rebuttal/longmemeval_mechanism_casebook_2026-05-17.md`
- Optional short appendix text in `main.tex`.

Acceptance:

- A reviewer can understand mechanism evidence without opening JSON.
- No new main-text bloat.

## 4. First Two Pages Final Prose Polish (04:20--05:30, 70 min)

Reviewer attack:

> The first impression still sounds too defensive or too benchmark-accounting
> driven.

Files:

- `paper/main.tex`
- rendered `main_review.pdf` page 1 and page 2 images.

Tasks:

- [ ] Polish Abstract, first Introduction page, Figure 1 caption, and Result
      snapshot.
- [ ] Remove repeated caveats before the reviewer has asked the question.
- [ ] Preserve exact boundaries for:
  - same-runner vs. reproduction;
  - postgt vs. loose GT;
  - Mem0 tie;
  - low absolute EM/F1.
- [ ] Compile and visually inspect pages 1--2.

Deliverables:

- `reviews/page_by_page_visual_review_round25.md`
- Updated `paper/main.tex` only if prose improves without overclaiming.

Acceptance:

- Page 1 reads like a confident mechanism paper.
- Page 2 keeps the result snapshot dense but not defensive.

## 5. Cold Three-Persona Review Round 25 (05:30--06:50, 80 min)

Reviewer personas:

- Mechanism / theory reviewer.
- Benchmark / systems reviewer.
- LLM-as-judge skeptical reviewer.

Tasks:

- [ ] Read the current abstract, intro, method, results, limitations, and relevant
      appendix snippets.
- [ ] For each persona, write:
  - score out of 10;
  - top 3 objections;
  - what evidence in the paper answers each objection;
  - one remaining irreducible risk.
- [ ] Give a final AC-style meta-review and accept/reject risk estimate.

Deliverable:

- `reviews/mock_reviews/mock_round_25_2026_05_18_overnight_final_cold_review.md`

Acceptance:

- Mechanism/theory reviewer score `>=9.7`.
- All three personas score `>=9.5`, or any lower score creates a concrete fix
  before final QA.

## 6. Final Package QA and Diff Ledger (06:50--07:45, 55 min)

Files:

- `paper/main.tex`
- `paper/main.pdf`
- `paper/main_review.pdf`
- `reviews/reviewer_dashboard.md`
- `reviews/figure_table_audit_round24.md`
- this TODO file.

Tasks:

- [ ] Compile both PDFs.
- [ ] Check logs for undefined references / overfull hboxes.
- [ ] Confirm page counts and `Limitations` starts on review page 9.
- [ ] Render page 1, 2, and 9 after final edits.
- [ ] Update reviewer dashboard with Round 25.
- [ ] Add a morning handoff summary: changed files, final status, remaining human
      portal tasks.

Deliverables:

- `reviews/overnight_qa_2026-05-18.md`
- Updated `reviews/reviewer_dashboard.md`
- Updated checklist block at the bottom of this file.

Acceptance:

- Clean build.
- Page constraint preserved.
- Morning user can verify work from one QA file.

## 7. Buffer / Triage (07:45--08:15, 30 min)

Use only for:

- fixing compile/page issues;
- resolving one concrete objection from Round 25;
- writing the final morning handoff.

Do not use this buffer for:

- new figure generation;
- broad experiment runs;
- speculative rewriting.

## Morning Handoff Template

Fill this after the 8-hour run:

```markdown
## Morning Handoff — 2026-05-18

Completed:

- [ ] Mem0 qualitative comparison
- [ ] Score-margin instantiation audit
- [ ] Human-readable casebook page
- [ ] First two pages polish
- [ ] Round 25 cold review
- [ ] Final compile/page QA

Final PDFs:

- `paper/main.pdf`
- `paper/main_review.pdf`

Most important remaining risk:

- ...

Human-only portal checks:

- venue / track
- anonymity
- appendix / supplement fields
- code/artifact links
```


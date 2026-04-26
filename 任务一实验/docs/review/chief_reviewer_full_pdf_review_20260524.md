# Chief Reviewer Full-PDF Review

Date: 2026-05-24

Reviewed file:
`/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`

Review assets:
`docs/review/full_pdf_review_20260524/`

Desktop page images:
`/Users/ginger/Desktop/Amygdala_full_pdf_review_pages_20260524/`

Stance:
This review intentionally ignores prior internal scores and evaluates the current PDF as an external EMNLP 2026 main-conference submission.

## Official Submission Requirements Checked

Source: EMNLP 2026 official call for main conference papers and paper integrity policy.

- ARR May 2026 submission deadline: 2026-05-25 AoE.
- All authors must register as reviewers by 2026-05-27 AoE unless exempt.
- EMNLP 2026 must be explicitly selected at ARR May submission time; this choice is binding for EMNLP 2026.
- Review remains double blind.
- No anonymity-period requirement.
- Dual submissions are not allowed.
- Submissions follow ARR submission requirements.
- EMNLP 2026 paper integrity policy explicitly warns against hallucinated/unverifiable citations and thinly sliced contributions.
- GPTZero reference classification will be applied to bibliography entries; any unverifiable reference can lead to desk rejection and author sanctions.

I did not perform a live OpenReview submission trial because that is a side-effectful action and may require author account/authorship decisions. The submission package should be prepared offline and then entered manually.

## Executive Verdict

Overall score: **2.5 / 5, Weak Reject leaning Reject**.

Confidence: **4 / 5**.

The paper is no longer an obviously incoherent AI draft. It has a real research direction, a narrow claim, and serious attempts to constrain overclaiming. However, as a current EMNLP main-conference submission, it is not yet clean enough or convincing enough. The main reasons are:

1. The central contribution is hard to separate from a complex bundle of scoring choices, benchmark-specific protocols, and post-hoc boundary explanations.
2. The baseline story is still fragile: HippoRAG2/PropRAG/Mem0 comparisons are heavily caveated, and the reader must trust many appendix-only protocol distinctions.
3. The PDF has visible production defects: a nearly blank page 9, tiny figures/tables, dense notes, and appendix material that looks like a defensive audit dump.
4. The reference policy risk is high because many bibliography entries are 2025 arXiv or recent ACL Anthology items that must be verified exactly.
5. The abstract and introduction are scoped, but the paper remains hard to parse: too many moving parts are introduced before the reader has a simple mental model.

My recommendation as a strict reviewer: reject in current form, but not because the idea is worthless. It is rejectable because the submission has not yet made the scientific claim simple, auditable, and clean enough for a main-conference reviewer under time pressure.

## Summary of the Paper

The paper proposes Amygdala, a value-governed memory retriever for long-term LLM agents. Each memory has a dynamic state including content, embedding, time, value, and retention. The method uses value to modulate retention and availability, then ranks memories through a geodesic distance. The primary empirical claim is intentionally narrow: on LongMemEval postgt, this value-retention-geometry mechanism improves Recall@2 and Recall@4 over PPR/proxy baselines. The paper additionally reports LaMP-QA, LoCoMo, multi-hop, Mem0, and ablation diagnostics as supporting or boundary evidence.

## Strengths

1. **The paper has a real failure mode.** Value-decoupled retrieval is plausible and relevant for long-term agent memory. The framing is more interesting than another generic RAG variant.

2. **The current abstract is honest about scope.** It states that LongMemEval postgt is the central claim and that multi-hop, LoCoMo, and LaMP-QA are diagnostics. This is much better than overclaiming SOTA.

3. **The paper tries to audit its own weaknesses.** Mem0 boundary, LoCoMo negative result for LLM-judged value, loose-vs-postgt analysis, and no-leakage audit are good reviewer-facing instincts.

4. **The main numerical result is clear enough.** Recall@2 and Recall@4 gains on LongMemEval are repeatedly stated and ablated.

5. **Anonymity banner is correct.** The PDF shows `Anonymous EMNLP submission`, not ACL.

## Major Weaknesses

### 1. The main contribution is too hard to isolate

The paper says the headline rule is geodesic ranking and value changes state before ranking. But the method stack contains:

- value scoring;
- time-aware retention;
- graph attenuation;
- geodesic availability penalty;
- optional revision;
- benchmark-specific value estimator choices;
- postgt support-set protocol;
- same-runner baselines;
- several appendix-only sensitivity and boundary analyses.

This makes the method feel engineered until it works, even if the authors provide ablations. A skeptical reviewer will ask: is Amygdala a simple principle, or a collection of knobs and safeguards fitted to one benchmark?

### 2. Baseline fairness remains the core scientific risk

The paper repeatedly says that public multi-hop comparisons are not the main claim, that HippoRAG2 published numbers are external anchors, and that same-runner comparisons are not faithful reproductions. That honesty helps, but it also weakens the evidential force of the comparisons.

The strongest table notes are hard to parse and too defensive. A reviewer may conclude: the authors know the comparisons are not clean, so the main claim depends almost entirely on LongMemEval postgt.

### 3. LongMemEval postgt may look too protocol-dependent

The paper argues postgt is the correct protocol and includes loose-GT only as a diagnostic. This is defensible, but also risky. If a reviewer believes loose GT measures practical retrieval coverage, the headline can look like it depends on a narrow support-matching rule.

The appendix explanation is detailed, but main-text trust is still fragile.

### 4. The paper has visible PDF production problems

Page-level issues:

- Page 9 is almost entirely blank except for three residual lines from the conclusion. This is a severe polish issue.
- Figure 1 on page 2 is visually dense and too small to fully read.
- Figure 2 on page 5 is very small; internal text is likely unreadable in reviewer PDF view.
- Figure 3 on page 12 looks like a presentation slide / dashboard more than a paper figure.
- Figure 4 on page 21 is too small to be useful, though appendix placement makes this less harmful.
- Tables 1, 3, and 5 are dense; Table 1 notes are especially hard to read.
- Page 23 contains many tiny tables in one area; it looks like compressed audit material rather than a curated appendix.

These issues matter. EMNLP reviewers are not obligated to reward a visually exhausting PDF.

### 5. Appendix is too defensive and too long relative to the main claim

The paper is 25 pages, with a short main paper and a very large appendix. The appendix has many protocol deltas, audits, and sensitivity arguments. This creates a "lawyered submission" feeling: every possible objection is answered somewhere, but the main paper does not make the core story feel inevitable.

The appendix should support the main paper; here it often feels like the main paper depends on the appendix to survive.

### 6. Reference integrity risk is nontrivial

The bibliography has 38 entries. That number is not excessive. The risk is not quantity; it is verifiability.

High-risk classes:

- 2025 arXiv preprints used as important baselines or systems, e.g. Mem0 and HippoRAG2.
- 2025 EMNLP / Findings entries that must exactly match ACL Anthology metadata, e.g. MemoryOS, PropRAG, ReGraphRAG, LaMP-QA.
- URLs without DOI fields are common. This is not automatically wrong, but under EMNLP 2026 integrity policy, every reference should be verified against ACL Anthology, OpenReview, arXiv, DOI, or official proceedings.

I did not see obvious fake references from the visual review, but this is not enough. A mechanical reference verification pass is mandatory before submission.

### 7. Some language still sounds AI-polished rather than reviewer-simple

Phrases like "value-governed dynamic state", "auditable state retrieval", "bounded-geometric interpretation", "score-margin certificate", and "state available" are conceptually coherent but accumulate quickly. The paper risks sounding more complex than the underlying idea.

This is especially damaging in the abstract/introduction because a reviewer must understand the claim before deciding whether the experiments are enough.

## Low-Level / AI-Error Audit

### Confirmed or likely issues

- Page 9 near-blank page is a visible production defect.
- Figure 2 is too small in the PDF.
- Figure 1 internal labels are too small.
- Figure 3 and Figure 4 do not match the sober visual style of top EMNLP papers.
- Table notes are overloaded with caveats and may be skipped by reviewers.
- Many LaTeX underfull hbox warnings remain; no undefined citation/reference warnings were found in the log scan.
- LaTeX log reports font warning: `T1/cmr/m/scit undefined`.
- Hyperref bookmark warnings remain.
- Float specifiers were changed from `h` to `ht` in several appendix locations.

### Possible but not confirmed

- Ghostscript text extraction showed some word-boundary artifacts such as missing spaces around LaMP-QA/Amygdala/Mem0. In the page images, the visual PDF is mostly readable, so these may be extraction artifacts rather than real rendered errors.
- Some reference metadata may be incomplete or mismatched; needs automated verification.

## Figure Review

### Figure 1

Role: necessary main figure.

Assessment: conceptually necessary but too small/dense. The top-stage labels and internal boxes are hard to read. The figure does not yet have the clean authority of an EMNLP best-paper method figure.

Action: redraw or enlarge. Keep only the four-stage method spine and remove nonessential microtext.

### Figure 2

Role: useful failure-regime figure.

Assessment: in current PDF it is too small. The caption is readable, the image is not. This undercuts its purpose.

Action: either enlarge to full column width or simplify drastically. If it remains this small, it is better removed than included.

### Figure 3

Role: appendix evidence boundary.

Assessment: useful idea, but visually still presentation-like. It should not be promoted to main text unless redrawn in a much simpler, paper-native style.

Action: keep appendix unless new version is far better.

### Figure 4

Role: appendix no-leakage audit.

Assessment: useful for transparency but too small. Appendix placement is fine. Do not move to main text.

Action: keep as appendix only after simplifying/enlarging.

## Table Review

### Table 1

Public multi-hop table is scientifically risky. It is overburdened with caveats and external anchors. The notes are too dense. This table can easily irritate reviewers because it asks them to parse what is and is not comparable.

Action: simplify the visible table or move more caveats into a clearer protocol paragraph. Make the table less like a legal disclaimer.

### Table 2

This is the strongest empirical table. It clearly centers LongMemEval and the memory-family block. It should remain prominent.

Action: make Table 2 the undeniable core. Consider strengthening main-text explanation around it.

### Table 3

Useful ablation table, but too small and dense. It is important enough to deserve better readability.

Action: enlarge or split if page budget allows.

### Appendix tables

Useful for audit, but many are tiny. Page 23 is visually overloaded.

Action: keep only the audit tables that directly answer likely reviewer objections; move remaining trace-level tables to supplementary files if allowed.

## Submission Preparedness

Required / likely OpenReview fields to prepare:

- Title: Amygdala: Value-Governed Geodesic Memory for Long-Term LLM Agents.
- Abstract: use current abstract only after final proofreading.
- Track / venue intent: ARR May 2026, explicitly select EMNLP 2026.
- Submission type: long paper.
- Subject areas likely: LLM Agents; Information Retrieval and Text Mining; Question Answering; Resources and Evaluation; Machine Learning for NLP.
- PDF: latest compiled anonymized PDF.
- Supplementary material: only if artifact or anonymized concurrent related work is required; do not overload.
- Author reviewer registration: all authors by May 27 AoE.
- Integrity confirmation: verify originality, no thin slicing, no unverifiable references.
- AI assistance policy: be prepared to disclose according to ACL/ARR guidance if asked.

## Reviewer Questions I Would Ask

1. Why is LongMemEval postgt the only appropriate headline protocol, rather than a protocol that rewards broader retrieval coverage?
2. How much of the gain comes from value scoring versus benchmark-specific value-estimator selection?
3. Can the method be described in one invariant rule that does not depend on many appendix-specific exceptions?
4. Why should I trust multi-hop comparisons if the authors repeatedly say they are not faithful HippoRAG2 reproductions?
5. Is the geometry actually necessary, or is it a monotonic transformation of a retention/scoring heuristic?
6. How robust is the method under new users/domains where value scoring is noisy?
7. Is the no-leakage protocol independently reproducible from released code and artifacts?

## Required Fixes Before Submission

1. Fix the page 9 near-blank page.
2. Enlarge or simplify Figure 1 and Figure 2.
3. Keep Figure 3/4 in the appendix unless redrawn.
4. Run an exact reference verification pass against ACL Anthology/arXiv/OpenReview/DOI.
5. Reduce table-note density, especially Table 1.
6. Make the main-paper claim even simpler: "LongMemEval postgt demonstrates X; everything else is diagnostic."
7. Reduce appendix defensiveness or clearly label it as reproducibility/audit support.
8. Check all float/page layout after inserting any new figures.

## Final Recommendation

As an EMNLP 2026 main-conference reviewer, I would currently submit:

- Overall: 2.5 / 5
- Soundness: 2.5 / 5
- Excitement: 3 / 5
- Reproducibility: 3 / 5 if artifacts are available, 2 / 5 if not
- Presentation: 2 / 5
- Confidence: 4 / 5

Decision: Weak Reject leaning Reject.

The work has a legitimate idea and is close enough to be worth salvaging. But the current PDF is not yet submission-clean. The biggest difference between this and an accept-facing EMNLP paper is not one more experiment; it is clarity, visual discipline, baseline credibility, and reference/integrity hygiene.

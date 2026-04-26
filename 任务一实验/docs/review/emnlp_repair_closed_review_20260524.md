# EMNLP Repair Closed Review, 2026-05-24

## Artifacts Checked

- Source: `paper/main.tex`
- PDF: `paper/main.pdf`
- Desktop copy: `/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`
- Rendered pages: `/Users/ginger/Desktop/Amygdala_repair_pages_20260524/page_*.png`
- Reference audit: `docs/review/reference_verification_20260524.md`

## Build and Visual QA

- `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` completed
  successfully.
- Final PDF has 24 pages and is 977 KB.
- No undefined references/citations were reported.
- No overfull boxes were reported in the final diagnostic scan.
- Remaining diagnostics: one `T1/cmr/m/scit` font substitution warning, several
  hyperref PDF-string warnings, and four appendix float-placement changes from
  `h` to `ht`. These are not currently submission-blocking.
- Page 9 near-blank defect is closed: the rendered page now contains Limitations
  continuation, Table 3, and References rather than a mostly empty page.

## Closed / Partial / Open Matrix

| Review Issue | Status | Evidence |
|---|---|---|
| Conclusion-to-Limitations forced page break creates near-empty page | Closed | Removed `\clearpage`; rendered page 9 is no longer blank. |
| Figure 1 too small / visually dense | Closed | Switched to `figure*` and vector PDF (`figure1_architecture_v33_vector.pdf`). Rendered page 3 is readable at 140 dpi. |
| Figure 2 appears like a small thumbnail | Closed | Changed width to `\linewidth` and switched to vector PDF (`figure2_failure_regime_mechanism_v34_vector.pdf`). |
| Figure 3/4 feel like presentation/dashboard material | Closed | Kept them in appendix and switched to vector audit/evidence figures. |
| Table 1 note is too legalistic and long | Closed | Moved protocol caveat into the surrounding paragraph and shortened the table note to one compact statement. |
| Table 3 is too small / noisy | Closed | Changed Table 3 to a two-column `table*`, shortened the note, and moved robustness details into prose. |
| Abstract and Introduction over-claim / diffuse core contribution | Closed | Rewrote abstract and result snapshot around one claim: LongMemEval postgt demonstrates value -> retention -> geodesic reachability. |
| Reader may treat multi-hop, LoCoMo, LaMP-QA, Mem0 as leaderboard claims | Closed | Added explicit "What is claimed / What is not claimed / Boundary evidence" discussion and rewrote baseline framing. |
| LongMemEval postgt protocol may look arbitrary | Closed | Main text now explains it as the benchmark-reference support-set protocol and positions loose-GT as diagnostic. |
| Multi-hop baseline fairness unclear | Closed | Same-runner vs published-reference anchors are separated in prose and Table 1 caption. |
| References may violate integrity policy | Closed | All 38 bibliography entries have URL/DOI-verifiable targets; 37 direct HTTP 200, 1 stable ACM DOI with scripted 403. |
| Submission package checklist missing | Closed | Added OpenReview/ARR checklist to `reference_verification_20260524.md`. |

## Remaining Scientific Risks

- The work is now better scoped, but it remains a narrow mechanism paper rather
  than a broad memory-system replacement paper. This is intentional and should be
  preserved in rebuttal and submission metadata.
- The strongest score improvement depends on reviewers accepting
  `LongMemEval(postgt)` as the main protocol. The text now explains this, but the
  protocol still deserves careful handling in the abstract and author response.
- Figure quality is materially improved through vector replacements and layout,
  but final visual taste can still be improved if the user generates a stronger
  Figure 2 candidate later.

## Estimated Score Movement

- Before repair: Weak Reject leaning Reject, approximately 2.5/5.
- After closing layout, readability, scoping, baseline, and reference issues:
  realistic target is Borderline to low Weak Accept, approximately 3.3--3.5/5.
- The paper is no longer vulnerable to the original "production-hardship /
  overclaim / unverifiable references" rejection package.

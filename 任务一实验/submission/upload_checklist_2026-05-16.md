# Upload Checklist — 2026-05-16

Purpose: prevent last-mile ARR / EMNLP submission mistakes. This checklist is
logistics-only; it does not add scientific claims.

## Current Candidate Files

- Full PDF with appendix:
  `paper/main.pdf`
- Review-only inspection PDF:
  `paper/main_review.pdf`
- Source:
  `paper/main.tex`
- Bibliography:
  `paper/references.bib`
- Final QA snapshot:
  `evidence/audits/final_submission_qa.md`

## Must Confirm In Portal

- [ ] ARR May 2026 cycle selected.
- [ ] EMNLP 2026 main conference selected / declared as intended venue. For the
  ARR 2026 May cycle, EMNLP says this choice is binding: May submissions that do
  not select EMNLP cannot later commit to EMNLP 2026.
- [ ] Long-paper route selected.
- [ ] Deadline tracked correctly: ARR submission due 2026-05-25 AoE; all-author
  reviewer registration due 2026-05-27 AoE; EMNLP commitment due 2026-08-02 AoE.
- [ ] Upload uses the official ARR/OpenReview PDF field: a single PDF containing
  paper, references, and appendices.
- [ ] Do not upload appendix as a separate PDF. Software and Data fields are
  separate `.zip` / `.tgz` uploads only if needed, max 200MB each.
- [ ] All author names / affiliations remain hidden in uploaded PDF metadata and
  visible pages.
- [ ] Supplementary material / code availability fields do not expose identity.
- [ ] Any mandatory ethics / limitations / responsible NLP fields are completed
  consistently with the Limitations section.
- [ ] All authors have OpenReview profiles and understand reviewer-registration
  obligations.
- [ ] No acknowledgments section is included in the review version.
- [ ] No links to non-anonymous repositories, Dropbox, or tracking services.

## Must Check Before Upload

- [x] Main LaTeX build passes.
- [x] Official ACL review style is restored; no local edit to rename the anonymous
  review header.
- [x] PDF page size is A4 (`595.276 x 841.89` pts).
- [x] `main_review.pdf` is 10 pages.
- [x] `main.pdf` is 22 pages.
- [x] Conclusion begins and ends on page 8; page 9 starts with Limitations.
- [x] Limitations and References begin on page 9.
- [x] Appendices are after References in the full PDF.
- [x] No overfull hbox, undefined citations, or undefined references in the latest
  logs.
- [x] Published HippoRAG2 cells are described as external anchors, not local
  reproductions.
- [x] Strict NV-Embed-v2 is described as a same-runner retest, not a full
  implementation reproduction.
- [x] Revision is described as optional / provisional, not the headline ranking
  contributor.
- [x] Figure 1 is inserted and page-compliant; the active version is the V28
  Banana-generated architecture figure selected after multi-candidate screening.

## Official Rules Checked

- EMNLP 2026 CFP:
  `https://2026.emnlp.org/calls/main_conference_papers/`
- ARR dates:
  `https://aclrollingreview.org/dates`
- ARR submission form fields:
  `https://aclrollingreview.org/submissionform`
- ARR common submission problems:
  `https://aclrollingreview.org/authorchecklist`
- ACLPUB formatting:
  `https://acl-org.github.io/ACLPUB/formatting.html`

Confirmed rules from these pages:

- Long review papers: 8 pages of content plus unlimited references; limitations,
  optional ethics, references, and appendices do not count toward content pages.
- Limitations must be titled `Limitations`, placed after Conclusion and before
  References, and contain no new experiments, figures, or analysis.
- Appendices come after References, are included in the paper PDF, follow
  anonymity rules, and should be two-column except math-heavy sections when
  needed for readability.
- Review submissions use ACL templates with `[review]` enabled; modifying style
  files can create desk-reject risk.
- Figures/tables in main text must fit within content pages and remain readable
  at print/PDF scale.
- Software and data can be uploaded as separate `.zip` / `.tgz` archives, max
  200MB each.
- All authors must register as reviewers within 48 hours after the ARR
  submission deadline.

## Figure 1 Final QA

- [x] Insert Figure 1 only if it improves orientation and does not push Conclusion past
  page 8.
- [x] Caption must include: dynamic memory states, value/retention, graph
  diffusion, geodesic ranking, optional revision.
- [x] Caption must not imply biological modeling or hyperbolic encoder training.
- [x] Rebuild both PDFs.
- [x] Re-run page-boundary check and visual QA.
- [x] Refresh Desktop PDFs.
- [ ] Before upload, manually inspect Figure 1 at normal reviewer zoom; do not
  enlarge it to full width unless main-text compression keeps Conclusion fully on
  page 8.

## Human Final Pass

- [ ] Open the final PDF from the exact file to upload, not a stale viewer tab.
- [ ] Scan pages 1--9 at normal reviewer zoom.
- [ ] Confirm no placeholder text, `TODO`, `TBD`, `??`, or author identity.
- [ ] Confirm tables are readable without relying on appendix.
- [ ] Confirm the abstract does not mention unsupported claims.
- [ ] Confirm file naming is clear before upload.


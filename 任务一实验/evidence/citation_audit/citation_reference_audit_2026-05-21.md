# Citation and Reference Audit — 2026-05-21

## Official Requirements Checked

- ARR long papers allow up to 8 pages of content, plus unlimited references.
- ARR requires a dedicated `Limitations` section before references.
- Appendices/supplementary material must follow the official double-column format and come after references.
- Two-way anonymized review requires no author names/affiliations and anonymized supplementary links.
- ACL policy permits literature-search assistance, but citation accuracy and literature-review thoroughness remain the authors' responsibility.

Sources checked: ARR CFP and ARR author guidelines.

## Local Consistency Result

- Citation commands in `paper/main.tex`: 59 occurrences.
- Unique cited keys: 38.
- BibTeX entries in `paper/references.bib`: 38.
- Missing citation keys: 0.
- Duplicate BibTeX keys: 0.
- Unused BibTeX entries: 0.
- Stale visible/source terms checked: no `HDMM`, `hdmm`, or `NeurIPS 2026` remains in `references.bib`.
- Field-level issues checked: all entries have `title`, `author`, `year`, and `url`; no `@inproceedings` with only `journal`; no `@article` with `booktitle`.

## Corrections Made

- Replaced stale source comment `HDMM EMNLP 2026 / NeurIPS 2026` with `Amygdala EMNLP 2026`.
- Converted arXiv-only or article-like entries to appropriate BibTeX types where needed.
- Fixed `GraphRAG` from an `@inproceedings`/`journal` mismatch to `@article`.
- Added missing canonical URLs for Poincare and hyperbolic neural network references.
- Expanded the bibliography with verified, directly relevant retrieval, long-context, agent-memory, personalization, OpenIE, PageRank, and LLM-judge references.
- Removed a LaTeX formula-size warning pattern in `main.tex`.
- Shortened one reference journal label (`JMLR`) to avoid bibliography overfull output.

## Authenticity Checks

The following new or previously risky references were checked against ACL Anthology, arXiv, OpenReview, ACM, JMLR, or official pages before use:

- `memoryos`, `proprag`, `regraphrag`, `locomo`, `musique`, `twowiki`, `hotpotqa`
- `memgpt`, `memorybank`, `mem0`, `longmemeval`, `lampqa`, `graphrag`
- `karpukhin2020dpr`, `lewis2020rag`, `guu2020realm`, `izacard2021fid`, `izacard2023atlas`
- `asai2024selfrag`, `khattab2020colbert`, `izacard2022contriever`, `borgeaud2022retro`
- `dai2019transformerxl`, `beltagy2020longformer`, `khandelwal2020knnlm`, `wu2022memorizing`, `liu2024lostmiddle`
- `park2023generativeagents`, `lamp`, `pagerank`, `angeli2015openie`, `zheng2023llmjudge`

No obviously fabricated, anonymous-placeholder, local-PDF-only, or AI-hallucinated reference remains in the active bibliography.

## Quantity Benchmark

Reference-count comparison used extracted PDFs/pages from recent EMNLP/ACL-style papers:

- EMNLP 2024 Outstanding Paper `SUPER`: approximately 46 references.
- EMNLP 2025 sample `INFINI-GRAM MINI`: approximately 54 references.
- EMNLP 2025 sample `LMUNIT`: approximately 75 references.
- Current Amygdala manuscript after audit: 38 cited references.

Conclusion: the manuscript is still leaner than the sampled award/high-profile papers, but it is no longer abnormally sparse. It now sits near the lower end of the same broad ACL/EMNLP long-paper range while avoiding filler citations.

## Build Check

- `latexmk -g -pdf -interaction=nonstopmode -halt-on-error main.tex` completed successfully.
- Output: `paper/main.pdf`, 24 pages.
- Page-boundary check: `Conclusion` is on page 8; `Limitations` and `References` start on page 9, so the 8-page long-paper content boundary is preserved.
- Citation/reference failures: none.
- Undefined citations/references: none found.
- BibTeX warnings: none found.
- Overfull boxes: none found in final log query.
- Remaining log note: one non-blocking font-shape substitution warning from the ACL style stack.

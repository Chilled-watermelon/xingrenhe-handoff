# V17 Final Package

Date: 2026-05-13

## PDFs

- `HDMM_EMNLP2026_V17_ReviewOnly_10p_Content8_FinalPackage_2026-05-13.pdf`
  - Main text + references inspection build.
  - 10 pages.
  - Use this for page-limit and main-paper reading.
- `HDMM_EMNLP2026_V17_FullWithAppendix_21p_Content8_FinalPackage_2026-05-13.pdf`
  - Full evidence packet with appendices.
  - 21 pages.
  - Use this for traceability, appendix tables, and evidence audits.

## Current Readiness

- Latest mock review: `../../reviews/mock_reviews/mock_round_12_v17_final_package_review.md`.
- Current internal score estimate before human figure insertion: about `9.0/10`.
- Missing core experiment: none identified in the latest cold review.
- Remaining non-scientific checks: final figure/caption visual QA and upload-specific packaging.

## Evidence Chain

- Strong baselines: MiniLM, bge-m3, strict NV-Embed-v2, PropRAG boundary, Mem0, MemoryOS.
- Main mechanism evidence: LongMemEval postgt with value, retention, and geometry ablations.
- Downstream transfer: fixed-generator LongMemEval answer audit, N=100, sanitized EM/F1 positive for HDMM.
- Reproducibility: strict-NV commands, checksums, table verifiers, mechanism-case audit, answer sanitizer, and traceability map.


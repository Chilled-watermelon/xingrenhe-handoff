# EMNLP Submission Workspace Migration Index

Date: 2026-05-12

This file maps the legacy project layout to the submission-facing workspace. Legacy files are preserved; submission work should use the new paths below.

## Active Paper Assets

| Legacy Path | Submission Path | Status |
|---|---|---|
| `HDMM_NeurIPS_2026/main.tex` | `paper/main.tex` | copied; active editing target |
| `HDMM_NeurIPS_2026/references.bib` | `paper/references.bib` | copied; active bibliography target; `Anonymous` placeholders removed |
| `HDMM_NeurIPS_2026/neurips_2024.sty` | `paper/acl_latex/` | replaced with ACL/EMNLP style files |

## Evidence And Review Assets

| Legacy Path | Submission Path | Status |
|---|---|---|
| `docs/review/simulated_reviewer_4_5_cold_2026-04-24.md` | `reviews/mock_reviews/legacy_mock_v4_5_cold.md` | reference source; not copied yet |
| `docs/review/attack_list_v3.md` | `reviews/attack_list.md` | to be distilled to still-open attacks |
| `docs/rebuttal/musique/k23_writer_packet_v1.md` | `evidence/audits/k23_baseline_fairness.md` | source evidence |
| `docs/rebuttal/k50_poincare_empirical_memo_v1.md` | `evidence/audits/k50_geometry_runtime.md` | source evidence |
| `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md` | `evidence/audits/k52_estimator_rule.md` | source evidence |
| `data/` | `evidence/raw_results/` | raw artifact migration deferred; do not duplicate large files blindly |
| `docs/rebuttal/longmemeval/n500_robustness_audit.md` | `docs/rebuttal/longmemeval/n500_robustness_audit.md` | still in legacy memo tree; linked from `evidence/audits/traceability_round_1.md` |

## New Submission Workspace

| Path | Purpose |
|---|---|
| `README_EMNLP_WORKSPACE.md` | first entry point for the whole submission workspace |
| `paper/` | LaTeX manuscript, references, submission-local figures |
| `evidence/` | audits, raw results, citation verification |
| `reviews/` | mock reviews, distilled attack list, rebuttal packs |
| `figures/prompts/` | prompts for Gemini/GPT image generation |
| `submission/` | ARR/EMNLP checklist, metadata, final PDF staging |
| `archive/` | legacy snapshots if later moved |

## Rules

- Do not delete or rename legacy evidence during the migration.
- Do not copy API keys, SSH credentials, or local secret files into the submission workspace.
- Every manuscript number must point to either `evidence/` or an existing legacy raw artifact listed here.
- Do not move `data/` or `experiments/` until reproduction commands have been
  rewritten and tested.
- Do not promote N=500 LongMemEval mechanism ablations to the main table; they
  are documented as a coarse-snapshot caveat.

# EMNLP 2026 Workspace Map

Date: 2026-05-13

This directory is the active submission-facing workspace for the Amygdala paper.
Use this map as the first entry point; legacy directories are preserved, but
new submission work should flow through the paths below.

## Start Here

| Need | File / Directory |
|---|---|
| Active manuscript | `paper/main.tex` |
| Current PDF | `paper/main.pdf` |
| Submission checklist | `submission/checklist.md` |
| Final QA snapshot | `evidence/audits/final_submission_qa.md` |
| Claim-to-evidence map | `evidence/audits/traceability_round_1.md` |
| Remaining blocker map | `evidence/audits/current_state_blocker_map.md` |
| Reviewer dashboard | `reviews/reviewer_dashboard.md` |
| Open attack list | `reviews/attack_list.md` |

## Directory Roles

| Directory | Role | Notes |
|---|---|---|
| `paper/` | ACL/EMNLP LaTeX source, bibliography, compiled PDF | Build from here with `latexmk -pdf -interaction=nonstopmode main.tex`. |
| `submission/` | ARR metadata, checklist, final-PDF staging | `final_pdf/` is reserved for the final packaged PDF. |
| `evidence/` | Submission-facing audits and traceability | Do not duplicate large raw artifacts unless needed for final packaging. |
| `reviews/` | Mock reviews, page-image QA, attack lists, rebuttal packs | Use this to decide the next highest-ROI revision. |
| `figures/` | Figure prompts, source data, generated assets | Generate figures only after experiment/table claims are frozen. |
| `data/` | Raw experiment outputs used by scripts and audits | Keep paths stable; many scripts refer to this tree directly. |
| `experiments/` | Experiment and audit scripts | Keep code paths stable unless you also update every reproduction command. |
| `docs/` | Legacy and detailed rebuttal memos | Still the source of several evidence packets. |
| `archive/` | Legacy snapshots and older material | Do not delete unless explicitly audited. |

## Current Scientific Status

- K23 baseline fairness is now materially closed: MiniLM/OpenIE same-runner
  claims are valid, bge-m3 and PropRAG define strong-support/boundary rows, and
  the strict NV-Embed-v2 full MuSiQue / 2Wiki / Hotpot same-runner retest is
  complete, gate-checked, and backed by positive secondary bootstrap CIs.
- K50 geometry framing is repaired: retention is scalar, while runtime dense
  ranking uses a closed-form Poincare-disk geodesic.
- K52 estimator choice is framed by annotation availability and query structure.
- K12 revision is demoted to a provisional safety mechanism, not a headline
  ranking contributor.
- K13 sample-size noise is addressed for the overall LongMemEval Amygdala-vs-PPR
  lift; N=500 mechanism ablations remain a coarse-snapshot caveat.
- K14 retrieval-to-answer transfer is supported by a fixed-generator N=100
  LongMemEval audit under frozen top-4 contexts and sanitized scoring.
- V16/V17 readiness is near final: mock round 11 estimates 4.62/5 (~8.8/10)
  before final packaging; the remaining score lever is presentation quality,
  figure/caption clarity, and scope-drift hygiene, not a missing core experiment.

## Do Not Break

- Do not move `data/` or `experiments/` files casually; reproduction commands
  and audits use their current paths.
- Do not copy API keys, SSH credentials, local PDF paths, or local machine
  secrets into any submission-facing file.
- Do not claim strict NV-Embed-v2 parity unless a real same-runner JSON artifact
  exists and is entered in `evidence/audits/traceability_round_1.md`.
- Do not promote N=500 LongMemEval mechanism rows to the main ablation table;
  they are documented as a coarse-snapshot caveat.

## Current Highest-ROI Work

1. Use `submission/final_pdf/` and the Desktop V17 final-package folder as the
   review entry point.
2. Keep `figures/prompts/figure_prompt_package.md` as the figure-generation
   source of truth; it already includes strict-NV and generated-answer transfer.
3. Do one final human visual pass before upload, especially figures/captions and
   page-limit packaging.
4. Do not add new heavy experiments unless a fresh reviewer objection survives
   the current evidence-boundary matrix.

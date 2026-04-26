# Amygdala Paper Handoff

This repository is the clean handoff bundle for the Amygdala / HDMM paper.

## Send To Collaborator

Send these two things:

1. GitHub repository: `https://github.com/Chilled-watermelon/xingrenhe-handoff`
2. Local quick package: `handoff_packages/amygdala_final_handoff_20260615.zip`

The GitHub repository is the main source of truth. The zip is only a quick-open
package for the final PDF, LaTeX source, key notes, and scripts.

## Main Entry Points

- Workspace map: `任务一实验/README_EMNLP_WORKSPACE.md`
- Active full paper PDF: `任务一实验/paper/main.pdf`
- Active review-only PDF: `任务一实验/paper/main_review.pdf`
- Active LaTeX source: `任务一实验/paper/main.tex`
- Bibliography: `任务一实验/paper/references.bib`
- Submission materials: `任务一实验/submission/`
- Reproduction / audit scripts: `任务一实验/experiments/`
- Evidence and QA notes: `任务一实验/evidence/`
- Figure assets and prompts: `任务一实验/figures/`
- Review and attack-list notes: `任务一实验/reviews/`

## Intentionally Excluded

The following are intentionally excluded from GitHub and from the quick zip:

- Local API keys and `.env` files.
- Python virtual environments.
- HuggingFace / model caches.
- Large raw data under `任务一实验/data/`.
- Large generated runtime outputs under `任务一实验/outputs/`.
- Local IDE and machine state.

If the collaborator needs the raw data or model cache, share those separately
through a storage service rather than GitHub.

## Rebuild Paper

From the paper directory:

```bash
cd 任务一实验/paper
latexmk -pdf -interaction=nonstopmode main.tex
latexmk -pdf -interaction=nonstopmode main_review.tex
```

## Security Note

Use `任务一实验/experiments/.env.example` as the template for local credentials.
Never commit real API keys or local `.env` files.

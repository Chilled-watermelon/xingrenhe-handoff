#!/usr/bin/env bash
# scripts/save_main_tex.sh
# ============================================================
# Save main.tex snapshot + git tag in HDMM_NeurIPS_2026/.
# Anyone (#2a-PW / #2b-PW / #1-CS) can run this after editing main.tex.
#
# Usage:
#   bash scripts/save_main_tex.sh "tag-suffix" "commit message"
#   e.g.  bash scripts/save_main_tex.sh "candidate-A-merge" "merge candidate A into Table 2 + §4.4"
#
# Effect:
#   1. Verify latexmk compiles main.tex (PASS or warn-only mode)
#   2. Copy main.tex + main.pdf to paper_archive/saves/YYYYMMDD_HHMM_<tag-suffix>/
#   3. git add + commit + tag in HDMM_NeurIPS_2026/
#   4. Append entry to paper_archive/RELEASE_NOTES.md
# ============================================================

set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
PAPER_DIR="${REPO}/HDMM_NeurIPS_2026"
ARCHIVE="${REPO}/paper_archive/saves"
NOTES="${REPO}/paper_archive/RELEASE_NOTES.md"

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <tag-suffix> <commit message>"
  echo "Example: $0 candidate-A-merge 'merge candidate A: Table 2 + §4.4 + bootstrap CI'"
  exit 1
fi

TAG_SUFFIX="$1"
MSG="$2"
TS="$(date +%Y%m%d_%H%M)"
SAVE_DIR="${ARCHIVE}/${TS}_${TAG_SUFFIX}"
TAG="v$(date +%Y%m%d_%H%M)-${TAG_SUFFIX}"

echo "============================================================"
echo " save_main_tex.sh"
echo "  paper dir : ${PAPER_DIR}"
echo "  save dir  : ${SAVE_DIR}"
echo "  git tag   : ${TAG}"
echo "============================================================"

# 1. compile (best effort)
cd "${PAPER_DIR}"
if command -v latexmk >/dev/null 2>&1; then
  echo "[save] running latexmk..."
  latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex 2>&1 | tail -3 || \
    echo "[save] WARN: latexmk failed; saving .tex anyway"
else
  echo "[save] WARN: latexmk not installed; .tex saved without PDF compile check"
fi

# 2. copy to archive
mkdir -p "${SAVE_DIR}"
cp -p main.tex "${SAVE_DIR}/main.tex"
[[ -f main.pdf ]] && cp -p main.pdf "${SAVE_DIR}/main.pdf"
[[ -f references.bib ]] && cp -p references.bib "${SAVE_DIR}/references.bib"

# 3. git
cd "${PAPER_DIR}"
git add -A
git -c user.name='HDMM-Workflow' -c user.email='hdmm@local' commit -m "${MSG}" || echo "[save] no changes to commit (paper unchanged since last save)"
git tag -a "${TAG}" -m "${MSG}" 2>/dev/null || echo "[save] tag exists; skipped"

# 4. append release notes
mkdir -p "$(dirname "${NOTES}")"
{
  echo ""
  echo "## ${TAG}  (${TS})"
  echo ""
  echo "**Message**: ${MSG}"
  echo ""
  echo "**Save dir**: \`paper_archive/saves/${TS}_${TAG_SUFFIX}/\`"
  echo ""
  echo "**Git tag**: \`${TAG}\`"
  echo ""
  echo "**Commit**: $(git rev-parse --short HEAD)"
  echo ""
  echo "---"
} >> "${NOTES}"

echo ""
echo "[save] DONE."
echo "[save]   archive: ${SAVE_DIR}"
echo "[save]   tag:     ${TAG}"
echo "[save]   notes:   ${NOTES}"

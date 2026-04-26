#!/usr/bin/env bash
# ============================================================
# run_e7_second_backbone.sh
#
# Agent 2 (HDMM) — E7 第二基座泛化测试 (MuSiQue 一行)
#
# 用途: 一键跑 OpenIE → build artifacts → re-eval (PPR/H2-proxy/HDMM)
#       证明 HDMM 提升不依赖 GPT-4o-mini OpenIE 这一具体 backbone.
#
# 使用方式:
#   # A) 本地 vLLM 跑 Llama-3.1-8B-Instruct (推荐)
#   ./run_e7_second_backbone.sh local-llama
#
#   # B) 外部 OpenAI-兼容 API (Together / Fireworks / Anyscale / OpenRouter / DeepInfra)
#   LLM_BASE_URL=https://api.together.xyz/v1 \
#   LLM_API_KEY=tgp_xxx \
#   LLM_NAME=meta-llama/Llama-3.1-8B-Instruct-Turbo \
#   LLM_TAG=llama31_8b_together \
#   ./run_e7_second_backbone.sh remote
#
#   # C) 备用: Paratera GLM-4-Flash (currently the only non-GPT family on the in-house API)
#   ./run_e7_second_backbone.sh paratera-glm
#
# 环境变量 (可覆盖):
#   N_PASSAGES   要做 OpenIE 的 musique passage 数量 (默认 11656 全量)
#   N_QUESTIONS  要做 retrieval 评测的 musique 题数 (默认 1000 全量)
#   EMBEDDER     检索阶段嵌入模型 (默认 sentence-transformers/all-MiniLM-L6-v2)
#   GAMMA / SQ   HDMM 物理参数 (默认 1.0 / 0.6, 与官方 trio 一致)
# ============================================================
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
VENV="${VENV:-${REPO}/.venv_eval}"
PY="${VENV}/bin/python"

PRESET="${1:-local-llama}"
shift || true

N_PASSAGES="${N_PASSAGES:-11656}"
N_QUESTIONS="${N_QUESTIONS:-1000}"
EMBEDDER="${EMBEDDER:-sentence-transformers/all-MiniLM-L6-v2}"
GAMMA="${GAMMA:-1.0}"
SQ="${SQ:-0.6}"

case "${PRESET}" in
  local-llama)
    LLM_NAME="${LLM_NAME:-meta-llama/Llama-3.1-8B-Instruct}"
    LLM_BASE_URL="${LLM_BASE_URL:-http://localhost:6578/v1}"
    LLM_TAG="${LLM_TAG:-llama31_8b_local}"
    LLM_API_KEY="${LLM_API_KEY:-EMPTY}"
    JSON_MODE_FLAG="--json-mode"
    ;;
  remote)
    : "${LLM_NAME:?LLM_NAME required for remote}"
    : "${LLM_BASE_URL:?LLM_BASE_URL required for remote}"
    : "${LLM_API_KEY:?LLM_API_KEY required for remote}"
    LLM_TAG="${LLM_TAG:-$(echo "${LLM_NAME}" | tr '/.:' '___' | tr 'A-Z' 'a-z')}"
    JSON_MODE_FLAG="${JSON_MODE_FLAG:---json-mode}"
    ;;
  paratera-glm)
    LLM_NAME="${LLM_NAME:-GLM-4-Flash}"
    LLM_BASE_URL="${LLM_BASE_URL:-https://llmapi.paratera.com/v1/}"
    LLM_TAG="${LLM_TAG:-glm4_flash_paratera}"
    if [[ -z "${LLM_API_KEY:-}" ]]; then
      # 复用 .env 里的 API_KEY
      LLM_API_KEY="$(awk -F= '/^API_KEY=/ {print $2; exit}' "${REPO}/.env" 2>/dev/null || true)"
    fi
    : "${LLM_API_KEY:?Paratera API key not found in .env (API_KEY=...)}"
    JSON_MODE_FLAG=""  # GLM 不一定支持 OpenAI json_mode
    ;;
  *)
    echo "Unknown preset: ${PRESET}" >&2
    echo "  Valid: local-llama | remote | paratera-glm" >&2
    exit 2
    ;;
esac

echo "════════════════════════════════════════════════════════════════════"
echo " HDMM E7 Second-Backbone Run — preset=${PRESET}"
echo "   LLM_NAME      = ${LLM_NAME}"
echo "   LLM_BASE_URL  = ${LLM_BASE_URL}"
echo "   LLM_TAG       = ${LLM_TAG}"
echo "   N_PASSAGES    = ${N_PASSAGES}"
echo "   N_QUESTIONS   = ${N_QUESTIONS}"
echo "   EMBEDDER      = ${EMBEDDER}"
echo "   gamma / sq    = ${GAMMA} / ${SQ}"
echo "════════════════════════════════════════════════════════════════════"

LOG_DIR="${REPO}/data/official_bench/logs"
mkdir -p "${LOG_DIR}"
LOG_FILE="${LOG_DIR}/e7_${LLM_TAG}_$(date +%Y%m%dT%H%M%S).log"

# OpenAI client 在 step_openie 里读 OPENAI_API_KEY
export OPENAI_API_KEY="${LLM_API_KEY}"
export OPENAI_BASE_URL="${LLM_BASE_URL}"

cd "${REPO}"

"${PY}" -u experiments/run_second_backbone_musique.py all \
  --llm-name "${LLM_NAME}" \
  --llm-base-url "${LLM_BASE_URL}" \
  --llm-tag "${LLM_TAG}" \
  --embedder "${EMBEDDER}" \
  --n-passages "${N_PASSAGES}" \
  --n-questions "${N_QUESTIONS}" \
  --gamma "${GAMMA}" \
  --sq "${SQ}" \
  ${JSON_MODE_FLAG} \
  2>&1 | tee "${LOG_FILE}"

echo ""
echo "════════════════════════════════════════════════════════════════════"
echo " E7 done. Output:"
echo "   data/official_bench/musique/eval_${LLM_TAG}_gamma${GAMMA}_sq${SQ}_n${N_QUESTIONS}.json"
echo " Log:"
echo "   ${LOG_FILE}"
echo "════════════════════════════════════════════════════════════════════"

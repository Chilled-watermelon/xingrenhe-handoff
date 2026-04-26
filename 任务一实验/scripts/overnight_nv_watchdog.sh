#!/usr/bin/env bash
# Overnight strict NV watchdog.
# Runs on the remote server from the project root. It waits for the current
# MuSiQue NV run, gate-checks it, and launches the next strict-NV rows only if
# MuSiQue passes.

set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
cd "${REPO}"

LOG_DIR="${REPO}/data/official_bench/logs"
WATCH_LOG="${LOG_DIR}/overnight_nv_watchdog_$(date +%Y%m%d_%H%M%S).log"
STATE_DIR="${REPO}/data/official_bench/watchdog_state"
mkdir -p "${LOG_DIR}"
mkdir -p "${STATE_DIR}"

VENV="${VENV:-/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117}"
PY="${VENV}/bin/python"
EMBEDDER="${EMBEDDER:-nvidia/NV-Embed-v2}"

MUSIQUE_SUFFIX="${MUSIQUE_SUFFIX:-_NV-Embed-v2_full_musique}"
NEXT_SUFFIX="${NEXT_SUFFIX:-_NV-Embed-v2_overnight}"
NEXT_ART_SUFFIX="${NEXT_ART_SUFFIX:-NV-Embed-v2_overnight}"
NEXT_DATASETS="${NEXT_DATASETS:-2wikimultihopqa hotpotqa}"
NEXT_FORCE_BUILD="${NEXT_FORCE_BUILD:-}"

export CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES:-1,4,6,7}"
export HF_HOME="${HF_HOME:-/home/jiangh/hf_cache_nv_embed_v2}"
export HF_ENDPOINT="${HF_ENDPOINT:-https://hf-mirror.com}"
export PYTORCH_CUDA_ALLOC_CONF="${PYTORCH_CUDA_ALLOC_CONF:-max_split_size_mb:128}"
export NV_MAX_MEMORY_CUDA="${NV_MAX_MEMORY_CUDA:-20GiB}"
export NV_MAX_MEMORY_CPU="${NV_MAX_MEMORY_CPU:-160GiB}"
export NV_MAX_LENGTH="${NV_MAX_LENGTH:-256}"

exec > >(tee -a "${WATCH_LOG}") 2>&1

echo "[watchdog] started $(date)"
echo "[watchdog] repo=${REPO}"
echo "[watchdog] py=${PY}"
echo "[watchdog] cuda=${CUDA_VISIBLE_DEVICES}"
echo "[watchdog] musique_suffix=${MUSIQUE_SUFFIX}"
echo "[watchdog] next_suffix=${NEXT_SUFFIX}"
echo "[watchdog] next_datasets=${NEXT_DATASETS}"
echo "[watchdog] state_dir=${STATE_DIR}"

mu_eval="${REPO}/data/official_bench/musique/eval_gamma1.0_sq0.6_n1000${MUSIQUE_SUFFIX}.json"
mu_gate_ok="${STATE_DIR}/musique_gate_ok${MUSIQUE_SUFFIX}.stamp"
mu_gate_fail="${STATE_DIR}/musique_gate_fail${MUSIQUE_SUFFIX}.stamp"
next_launch="${STATE_DIR}/next_rows_launched${NEXT_SUFFIX}.stamp"

for i in $(seq 1 96); do
  if [[ -f "${mu_eval}" ]]; then
    echo "[watchdog] MuSiQue eval found: ${mu_eval}"
    break
  fi
  latest_log="$(ls -t "${LOG_DIR}"/nv_embed_v2_full_musique_*.log 2>/dev/null | head -1 || true)"
  echo "[watchdog] $(date) waiting for MuSiQue eval (${i}/96): ${mu_eval}"
  if [[ -n "${latest_log}" ]]; then
    tail -20 "${latest_log}" || true
  fi
  sleep 300
done

if [[ ! -f "${mu_eval}" ]]; then
  echo "[watchdog] ERROR: MuSiQue eval did not appear within 8h."
  exit 2
fi

echo "[watchdog] Gate-checking MuSiQue strict NV..."
if [[ -f "${mu_gate_ok}" ]]; then
  echo "[watchdog] MuSiQue gate already passed earlier: ${mu_gate_ok}"
elif [[ -f "${mu_gate_fail}" ]]; then
  echo "[watchdog] MuSiQue gate failed earlier; not launching next rows: ${mu_gate_fail}"
  exit 1
else
  if "${PY}" experiments/summarize_official_bench.py \
    --gate-deltas \
    --datasets musique \
    --eval-suffix "${MUSIQUE_SUFFIX}" \
    --require-embedder "${EMBEDDER}" \
    --no-prefer-remote; then
    date > "${mu_gate_ok}"
    echo "[watchdog] wrote ${mu_gate_ok}"
  else
    date > "${mu_gate_fail}"
    echo "[watchdog] wrote ${mu_gate_fail}"
    echo "[watchdog] MuSiQue gate failed; not launching next rows."
    exit 1
  fi
fi

if [[ -f "${next_launch}" ]]; then
  echo "[watchdog] Next rows already launched earlier: ${next_launch}"
  exit 0
fi

echo "[watchdog] MuSiQue gate passed. Launching next strict-NV rows: ${NEXT_DATASETS}"
date > "${next_launch}.starting"
DATASETS="${NEXT_DATASETS}" \
N_QUESTIONS=1000 \
GAMMA=1.0 \
SQ=0.6 \
EMBEDDER="${EMBEDDER}" \
OUT_SUFFIX="${NEXT_SUFFIX}" \
ART_SUFFIX="${NEXT_ART_SUFFIX}" \
BUILD_BATCH=1 \
DEVICE=auto-map \
FORCE_BUILD="${NEXT_FORCE_BUILD}" \
VERIFY_BENCH=1 \
VENV="${VENV}" \
./run_all_bench.sh

mv "${next_launch}.starting" "${next_launch}"
echo "[watchdog] completed $(date)"

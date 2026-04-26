#!/usr/bin/env bash
# Launch K23 stronger-embedder retests on the remote GPU/CPU server.
# This script never runs benchmark work locally; it only syncs code and starts a remote nohup job.

set -euo pipefail

SSH_TARGET="${SSH_TARGET:-jiangh@10.103.16.22}"
REMOTE_DIR="${REMOTE_DIR:-/home/jiangh/杏仁核/任务一实验}"
REMOTE_VENV="${REMOTE_VENV:-}"
REMOTE_CUDA_VISIBLE_DEVICES="${REMOTE_CUDA_VISIBLE_DEVICES:-}"
MODE="${MODE:-bge_m3_trio}"
BUILD_BATCH="${BUILD_BATCH:-16}"
REMOTE_DEVICE="${REMOTE_DEVICE:-}"

LOCAL_REPO="$(cd "$(dirname "$0")/.." && pwd)"

case "${MODE}" in
  bge_m3_trio)
    DATASETS="${DATASETS:-2wikimultihopqa hotpotqa}"
    EMBEDDER="${EMBEDDER:-BAAI/bge-m3}"
    OUT_SUFFIX="${OUT_SUFFIX:-_bge_m3}"
    ART_SUFFIX="${ART_SUFFIX:-bge_m3}"
    ;;
  nv_embed_v2_trio)
    DATASETS="${DATASETS:-musique 2wikimultihopqa hotpotqa}"
    EMBEDDER="${EMBEDDER:-nvidia/NV-Embed-v2}"
    OUT_SUFFIX="${OUT_SUFFIX:-_NV-Embed-v2}"
    ART_SUFFIX="${ART_SUFFIX:-NV-Embed-v2}"
    BUILD_BATCH="${BUILD_BATCH:-4}"
    REMOTE_DEVICE="${REMOTE_DEVICE:-cuda}"
    ;;
  *)
    echo "Unknown MODE=${MODE}. Use bge_m3_trio or nv_embed_v2_trio." >&2
    exit 2
    ;;
esac

N_QUESTIONS="${N_QUESTIONS:-1000}"
GAMMA="${GAMMA:-1.0}"
SQ="${SQ:-0.6}"
JOB_ID="$(date +%Y%m%d_%H%M%S)_${MODE}"
REMOTE_LOG_DIR="${REMOTE_DIR}/data/official_bench/logs"
REMOTE_JOB="${REMOTE_LOG_DIR}/k23_${JOB_ID}.log"
REMOTE_PID="${REMOTE_LOG_DIR}/k23_${JOB_ID}.pid"

echo "Remote target : ${SSH_TARGET}"
echo "Remote repo   : ${REMOTE_DIR}"
echo "Remote venv   : ${REMOTE_VENV:-repo default .venv_eval}"
echo "Mode          : ${MODE}"
echo "Datasets      : ${DATASETS}"
echo "Embedder      : ${EMBEDDER}"
echo "Output suffix : ${OUT_SUFFIX}"
echo "Artifact suff.: ${ART_SUFFIX}"
echo "Build batch   : ${BUILD_BATCH}"
echo "Device        : ${REMOTE_DEVICE:-auto}"
echo "CUDA devices  : ${REMOTE_CUDA_VISIBLE_DEVICES:-default}"

echo
echo "[1/4] Checking SSH..."
ssh -o BatchMode=yes -o ConnectTimeout=10 "${SSH_TARGET}" "mkdir -p '${REMOTE_LOG_DIR}' && test -d '${REMOTE_DIR}'"

echo
echo "[2/4] Syncing benchmark scripts..."
rsync -az --relative \
  "${LOCAL_REPO}/./run_all_bench.sh" \
  "${LOCAL_REPO}/./experiments/build_bench_artifacts.py" \
  "${LOCAL_REPO}/./experiments/run_hdmm_on_hipporag2_bench.py" \
  "${LOCAL_REPO}/./experiments/summarize_official_bench.py" \
  "${SSH_TARGET}:${REMOTE_DIR}/"

echo
echo "[3/4] Remote dry run..."
ssh -o BatchMode=yes "${SSH_TARGET}" "cd '${REMOTE_DIR}' && \
  DATASETS='${DATASETS}' \
  VENV='${REMOTE_VENV}' \
  CUDA_VISIBLE_DEVICES='${REMOTE_CUDA_VISIBLE_DEVICES}' \
  N_QUESTIONS='${N_QUESTIONS}' \
  GAMMA='${GAMMA}' \
  SQ='${SQ}' \
  EMBEDDER='${EMBEDDER}' \
  OUT_SUFFIX='${OUT_SUFFIX}' \
  ART_SUFFIX='${ART_SUFFIX}' \
  BUILD_BATCH='${BUILD_BATCH}' \
  DEVICE='${REMOTE_DEVICE}' \
  FORCE_BUILD=1 \
  VERIFY_BENCH=1 \
  ./run_all_bench.sh --dry-run"

echo
echo "[4/4] Starting remote nohup job..."
ssh -o BatchMode=yes "${SSH_TARGET}" "cd '${REMOTE_DIR}' && \
  chmod +x ./run_all_bench.sh && \
  env \
    DATASETS='${DATASETS}' \
    VENV='${REMOTE_VENV}' \
    CUDA_VISIBLE_DEVICES='${REMOTE_CUDA_VISIBLE_DEVICES}' \
    N_QUESTIONS='${N_QUESTIONS}' \
    GAMMA='${GAMMA}' \
    SQ='${SQ}' \
    EMBEDDER='${EMBEDDER}' \
    OUT_SUFFIX='${OUT_SUFFIX}' \
    ART_SUFFIX='${ART_SUFFIX}' \
    BUILD_BATCH='${BUILD_BATCH}' \
    DEVICE='${REMOTE_DEVICE}' \
    FORCE_BUILD=1 \
    VERIFY_BENCH=1 \
    nohup ./run_all_bench.sh > '${REMOTE_JOB}' 2>&1 < /dev/null & \
  echo \$! > '${REMOTE_PID}' && \
  disown || true && \
  echo 'started pid='\"\$(cat '${REMOTE_PID}')\"' log=${REMOTE_JOB}'"

echo
echo "Remote job launched."
echo "Log: ${REMOTE_JOB}"
echo "PID: ${REMOTE_PID}"

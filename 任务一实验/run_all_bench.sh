#!/usr/bin/env bash
# ============================================================
# run_all_bench.sh
# 云服务器一键执行 HippoRAG2 benchmark 完整流程
#
# 用法：
#   chmod +x run_all_bench.sh
#   ./run_all_bench.sh              # 默认 full 1000 题；数据集 = musique + 已有 OpenIE 文件的 hotpot/2wiki
#   ./run_all_bench.sh --smoke      # 仅 20 题、仅 musique
#   DATASETS="musique" ./run_all_bench.sh   # 显式只跑 musique
#   OUT_SUFFIX=_NV-Embed-v2 EMBEDDER=nvidia/NV-Embed-v2 FORCE_BUILD=1 ./run_all_bench.sh  # 换嵌入（需 GPU）
#   VERIFY_BENCH=1 ./run_all_bench.sh   # 结束后跑 summarize --gate-deltas（HDMM 须全面正增益）
# ============================================================

set -euo pipefail

# ─── 可配置项 ────────────────────────────────────────────────
VENV="${VENV:-$(dirname "$0")/.venv_eval}"
PY="${VENV}/bin/python"
REPO="$(cd "$(dirname "$0")" && pwd)"        # 任务一实验/ 根目录
# 默认：musique + 任意已存在 OpenIE 缓存的数据集（官方预缓存或 heuristic 写入的同名 JSON）。
_DEFAULT_DS="musique"
for _ds in hotpotqa 2wikimultihopqa; do
  if [[ -f "${REPO}/third_party/HippoRAG/outputs/${_ds}/openie_results_ner_gpt-4o-mini.json" ]]; then
    _DEFAULT_DS="${_DEFAULT_DS} ${_ds}"
  fi
done
DATASETS="${DATASETS:-${_DEFAULT_DS}}"
# 显式覆盖示例：DATASETS="musique" ./run_all_bench.sh
N_QUESTIONS="${N_QUESTIONS:-1000}"
GAMMA="${GAMMA:-1.0}"
SQ="${SQ:-0.6}"
EMBEDDER="${EMBEDDER:-sentence-transformers/all-MiniLM-L6-v2}"
# 非空时传给 run_hdmm_on_hipporag2_bench.py --output-suffix（换嵌入模型时避免覆盖 JSON）
OUT_SUFFIX="${OUT_SUFFIX:-}"
ART_SUFFIX="${ART_SUFFIX:-${OUT_SUFFIX#_}}"
BUILD_BATCH="${BUILD_BATCH:-}"
DEVICE="${DEVICE:-}"
LIMIT_DOCS="${LIMIT_DOCS:-}"
LOG_DIR="${REPO}/data/official_bench/logs"
FORCE_BUILD="${FORCE_BUILD:-}"  # 设为非空则强制重建 artifacts
ALLOW_HEAVY_LOCAL="${ALLOW_HEAVY_LOCAL:-}"
DRY_RUN=""

# smoke 模式：只跑 20 题
if [[ "${1:-}" == "--smoke" ]]; then
  N_QUESTIONS=20
  DATASETS="musique"
  echo "[smoke] N=20, dataset=musique"
elif [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=1
fi
# ─────────────────────────────────────────────────────────────

mkdir -p "${LOG_DIR}"
cd "${REPO}"

_HOST="$(hostname 2>/dev/null || true)"
_IS_LOCAL_CURSOR=""
case "${REPO}" in
  /Users/ginger/Desktop/*) _IS_LOCAL_CURSOR=1 ;;
esac
if [[ -n "${_IS_LOCAL_CURSOR}" && -z "${ALLOW_HEAVY_LOCAL}" && -z "${DRY_RUN}" ]]; then
  if [[ "${EMBEDDER}" == *"bge-m3"* || "${EMBEDDER}" == *"NV-Embed"* ]]; then
    echo "Refusing heavy local embedder run on ${_HOST:-local machine}."
    echo "Set ALLOW_HEAVY_LOCAL=1 only for an explicit short smoke run, or run this on the cloud server."
    exit 2
  fi
fi

echo "========================================================"
echo " HippoRAG2 Benchmark Full Pipeline"
echo " Python  : ${PY}"
echo " Datasets: ${DATASETS}"
echo " N       : ${N_QUESTIONS}"
echo " gamma   : ${GAMMA}   sq: ${SQ}"
echo " Embedder: ${EMBEDDER}"
echo " OUT_SUFFIX: ${OUT_SUFFIX:-"(default none)"}"
echo " ART_SUFFIX: ${ART_SUFFIX:-"(default none)"}"
echo " BUILD_BATCH: ${BUILD_BATCH:-"(default script value)"}"
echo " DEVICE: ${DEVICE:-"(auto)"}"
echo " LIMIT_DOCS: ${LIMIT_DOCS:-"(full corpus)"}"
echo "========================================================"

# ── 步骤 1: 构建/复用 artifacts（幂等）────────────────────────
for DS in ${DATASETS}; do
  LOG_B="${LOG_DIR}/build_${DS}.log"
  echo ""
  echo ">>> [BUILD] ${DS}  (log: ${LOG_B})"

  BUILD_ARGS=(--dataset "${DS}" --embedder "${EMBEDDER}")
  [[ -n "${ART_SUFFIX}" ]] && BUILD_ARGS+=(--out-suffix "${ART_SUFFIX}")
  [[ -n "${BUILD_BATCH}" ]] && BUILD_ARGS+=(--batch-size "${BUILD_BATCH}")
  [[ -n "${DEVICE}" ]] && BUILD_ARGS+=(--device "${DEVICE}")
  [[ -n "${LIMIT_DOCS}" ]] && BUILD_ARGS+=(--limit-docs "${LIMIT_DOCS}")
  [[ -n "${FORCE_BUILD}" ]] && BUILD_ARGS+=(--force)

  if [[ -n "${DRY_RUN}" ]]; then
    printf '    [DRY-RUN] %q ' "${PY}" experiments/build_bench_artifacts.py "${BUILD_ARGS[@]}"
    printf '\n'
    continue
  fi

  "${PY}" experiments/build_bench_artifacts.py "${BUILD_ARGS[@]}" \
    2>&1 | tee "${LOG_B}"
  echo "    [BUILD done] ${DS}"
done

# ── 步骤 2: 评测（PPR / HippoRAG2-proxy / HDMM）───────────────
for DS in ${DATASETS}; do
  LOG_E="${LOG_DIR}/eval_${DS}_n${N_QUESTIONS}.log"
  echo ""
  echo ">>> [EVAL]  ${DS}  N=${N_QUESTIONS}  (log: ${LOG_E})"

  _EVAL_EXTRA=()
  [[ -n "${OUT_SUFFIX}" ]] && _EVAL_EXTRA+=(--output-suffix "${OUT_SUFFIX}")
  [[ -n "${ART_SUFFIX}" ]] && _EVAL_EXTRA+=(--art-suffix "${ART_SUFFIX}")
  [[ -n "${DEVICE}" ]] && _EVAL_EXTRA+=(--device "${DEVICE}")
  if [[ -n "${DRY_RUN}" ]]; then
    printf '    [DRY-RUN] %q ' "${PY}" experiments/run_hdmm_on_hipporag2_bench.py \
      --dataset "${DS}" \
      --n-questions "${N_QUESTIONS}" \
      --gamma "${GAMMA}" \
      --sq "${SQ}" \
      --embedder "${EMBEDDER}" \
      "${_EVAL_EXTRA[@]}"
    printf '\n'
    continue
  fi

  "${PY}" experiments/run_hdmm_on_hipporag2_bench.py \
    --dataset "${DS}" \
    --n-questions "${N_QUESTIONS}" \
    --gamma "${GAMMA}" \
    --sq "${SQ}" \
    --embedder "${EMBEDDER}" \
    "${_EVAL_EXTRA[@]}" \
    2>&1 | tee "${LOG_E}"

  echo "    [EVAL done] ${DS}"
done

# ── 步骤 3: 汇总 ──────────────────────────────────────────────
echo ""
echo "========================================================"
echo " Summary"
echo "========================================================"
for DS in ${DATASETS}; do
  RESULT="${REPO}/data/official_bench/${DS}/eval_gamma${GAMMA}_sq${SQ}_n${N_QUESTIONS}${OUT_SUFFIX}.json"
  if [[ -f "${RESULT}" ]]; then
    echo "  ${DS}:"
    "${PY}" - <<EOF
import json, sys
d = json.load(open("${RESULT}"))
a = d["aggregate"]
for k in [2, 4, 5, 10]:
    p  = a.get(f"ppr_recall{k}",   "?")
    x  = a.get(f"proxy_recall{k}", "?")
    h  = a.get(f"hdmm_recall{k}",  "?")
    d1 = a.get(f"delta_ppr_{k}",   "?")
    d2 = a.get(f"delta_proxy_{k}", "?")
    print(f"    Recall@{k:<3} PPR={p:.4f}  H2={x:.4f}  HDMM={h:.4f}  Δ_ppr={d1:+.4f}  Δ_h2={d2:+.4f}")
EOF
  else
    echo "  ${DS}: result file not found: ${RESULT}"
  fi
done

echo ""
echo "All done. Results in: ${REPO}/data/official_bench/"

# 可选：跑完后校验 HDMM 相对 PPR / H2-proxy 在 R@2,4,5,10 上均为正（CI / 回归）
if [[ -n "${VERIFY_BENCH:-}" ]]; then
  _VERIFY_EXTRA=()
  [[ -n "${OUT_SUFFIX}" ]] && _VERIFY_EXTRA+=(--eval-suffix "${OUT_SUFFIX}" --no-prefer-remote)
  [[ -n "${EMBEDDER}" ]] && _VERIFY_EXTRA+=(--require-embedder "${EMBEDDER}")
  if [[ -n "${DRY_RUN}" ]]; then
    printf '    [DRY-RUN] %q ' "${PY}" experiments/summarize_official_bench.py \
      --gate-deltas --datasets "${DATASETS// /,}" "${_VERIFY_EXTRA[@]}"
    printf '\n'
    exit 0
  fi
  echo ""
  echo ">>> [VERIFY_BENCH] summarize_official_bench.py --gate-deltas"
  _DS_COMMA="${DATASETS// /,}"
  "${PY}" experiments/summarize_official_bench.py --gate-deltas --datasets "${_DS_COMMA}" "${_VERIFY_EXTRA[@]}" 2>&1
fi

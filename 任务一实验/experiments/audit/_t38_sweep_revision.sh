#!/usr/bin/env bash
# T3.8 revision threshold sweep: tau ∈ {0.30, 0.40, 0.50, 0.60, 0.70} × r_new_reset ∈ {step1-only, 0.10, 0.50}
# Output: data/ablation/v1_llm_revision_sweep/tau_<tau>_<reset_tag>/
# 15 sweep cells × 2 variants (full, wo_revision) × N=100
set -e
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
TAUS="0.30 0.40 0.50 0.60 0.70"
RESETS="none 0.10 0.50"
mkdir -p data/ablation/v1_llm_revision_sweep
SUM_LOG="data/ablation/v1_llm_revision_sweep/_sweep_summary.tsv"
echo -e "tau\tr_new_reset\tvariant\thdmm_R2\thdmm_R4\tbaseline_R2\tbaseline_R4" > "$SUM_LOG"

CELL=0
for tau in $TAUS; do
  for reset in $RESETS; do
    CELL=$((CELL+1))
    if [ "$reset" = "none" ]; then
      reset_arg=""
      reset_tag="step1"
    else
      reset_arg="--revision-r-new-reset $reset"
      reset_tag="r${reset}"
    fi
    out_dir="data/ablation/v1_llm_revision_sweep/tau_${tau}_${reset_tag}"
    mkdir -p "$out_dir"
    echo "[T3.8 sweep ${CELL}/15] tau=${tau} reset=${reset} -> ${out_dir}"
    .venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
      --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
      --score-version v1 --gamma 8.0 --n-questions 100 \
      --variants full,wo_revision --baseline-mode ppr \
      --revision-tau-conflict $tau $reset_arg \
      --out-dir "$out_dir" 2>&1 | tail -5
    # extract aggregate to summary
    .venv_eval/bin/python -c "
import json
from pathlib import Path
for tag in ['full','wo_revision']:
    p = Path('${out_dir}') / f'longmemeval_s_100k_gamma_8_hdmm_ablation_{tag}_n100.json'
    if not p.exists():
        print(f'MISSING: {p}'); continue
    j = json.load(open(p))
    a = j['aggregate']
    print(f'${tau}\t${reset}\t{tag}\t{a[\"hdmm_mean_recall2\"]:.4f}\t{a[\"hdmm_mean_recall4\"]:.4f}\t{a[\"baseline_mean_recall2\"]:.4f}\t{a[\"baseline_mean_recall4\"]:.4f}')
" >> "$SUM_LOG"
  done
done

echo "[T3.8 sweep] DONE 15 cells."
echo "[T3.8 sweep] summary at $SUM_LOG"
cat "$SUM_LOG"

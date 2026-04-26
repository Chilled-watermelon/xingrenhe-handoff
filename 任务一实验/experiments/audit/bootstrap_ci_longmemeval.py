#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bootstrap_ci_longmemeval.py
─────────────────────────────
Paired bootstrap 95% CI for LongMemEval HDMM v2 vs (PPR / H2-proxy / 4 ablations).

For each per-question pair (HDMM_full[i], baseline[i]) over N=100 questions, we
draw B=10000 bootstrap samples with replacement and compute:
  - mean(HDMM_full)
  - mean(baseline)
  - mean(HDMM_full - baseline) with 2.5%/97.5% percentile CI
  - p-value (one-sided): fraction of bootstrap samples where mean(diff) <= 0

OKR-2.9 (Phase 2.0, #3-EA): also reports Wilcoxon signed-rank statistic + p-value
on the per-question paired differences (closes K20 statistical-rigor attack).

Prints a markdown table compatible with rebuttal evidence.md.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon


def per_q_recall(per_q: list, key: str) -> np.ndarray:
    return np.array([float(r.get(key, 0.0)) for r in per_q if r.get("gt_particle_ids")])


def boot_ci(diffs: np.ndarray, B: int = 10000, alpha: float = 0.05, seed: int = 42):
    rng = np.random.default_rng(seed)
    n = len(diffs)
    means = np.empty(B)
    for b in range(B):
        idx = rng.integers(0, n, n)
        means[b] = diffs[idx].mean()
    obs_mean = float(diffs.mean())
    lo, hi = np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)]).tolist()
    p_one = float((means <= 0).mean())
    return obs_mean, lo, hi, p_one


def wilcoxon_signed_rank(diffs: np.ndarray, alternative: str = "greater"):
    """Returns (W stat, p_value) of Wilcoxon signed-rank test on `diffs`.

    `alternative='greater'` tests H1: median(diffs) > 0 (i.e. method beats baseline).
    `alternative='less'`    tests H1: median(diffs) < 0 (i.e. ablation hurts).
    Returns (None, 1.0) when all diffs are zero (degenerate; nothing to test).
    """
    nz = diffs[diffs != 0.0]
    if len(nz) == 0:
        return None, 1.0
    try:
        stat, p = wilcoxon(diffs, alternative=alternative,
                           zero_method="wilcox", correction=False, mode="auto")
        return float(stat), float(p)
    except Exception:
        return None, 1.0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--full",
                   default="data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json")
    p.add_argument("--baselines-from",
                   default="data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json,"
                           "data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json",
                   help="comma-separated paths to baseline jsons")
    p.add_argument("--ablations-dir", default="data/ablation/v1_llm")
    p.add_argument("--ablation-tags",
                   default="wo_value,wo_retention,wo_graph,wo_revision")
    p.add_argument("--bench-tag", default="longmemeval_s_100k_gamma_8")
    p.add_argument("--n-questions", type=int, default=100)
    p.add_argument("--bootstrap-B", type=int, default=10000)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    # Load HDMM full per-question recalls
    full_obj = json.loads((PROJECT_ROOT / args.full).read_text())
    full_per_q = full_obj["per_question"]
    qid_to_full = {r["question"]: r for r in full_per_q if r.get("gt_particle_ids")}

    print(f"# Bootstrap 95% CI — LongMemEval HDMM v2 (LLM-judged m, γ=8.0)\n")
    print(f"- HDMM source: `{args.full}`")
    print(f"- N matched: {len(qid_to_full)}")
    print(f"- B = {args.bootstrap_B:,}, seed = {args.seed}\n")

    print("## HDMM full vs baselines\n")
    print("| Comparison | HDMM mean | Baseline mean | Δ mean | 95% CI | p_boot (Δ ≤ 0) | Wilcoxon W (one-sided p_greater) |")
    print("|---|---:|---:|---:|---|---:|---:|")
    baseline_paths = [s.strip() for s in args.baselines_from.split(",") if s.strip()]
    for bp in baseline_paths:
        bobj = json.loads((PROJECT_ROOT / bp).read_text())
        bper = bobj["per_question"]
        b_qid = {r["question"]: r for r in bper if r.get("gt_particle_ids")}
        common = sorted(set(qid_to_full.keys()) & set(b_qid.keys()))
        if not common:
            print(f"| {bp} | (no overlap) | | | | | |")
            continue
        for k in (2, 4):
            a_arr = np.array([qid_to_full[q][f"hdmm_recall{k}"] for q in common])
            b_arr = np.array([b_qid[q][f"baseline_recall{k}"] for q in common])
            diffs = a_arr - b_arr
            mu, lo, hi, p_one = boot_ci(diffs, B=args.bootstrap_B, seed=args.seed)
            w_stat, w_p = wilcoxon_signed_rank(diffs, alternative="greater")
            label = f"{Path(bp).stem.replace('_postgt','')} R@{k}"
            sig = "***" if p_one < 0.001 else ("**" if p_one < 0.01 else ("*" if p_one < 0.05 else ""))
            wsig = "***" if w_p < 0.001 else ("**" if w_p < 0.01 else ("*" if w_p < 0.05 else ""))
            w_str = f"W={w_stat:.1f}, p={w_p:.4f}{wsig}" if w_stat is not None else "n/a"
            print(f"| HDMM full vs {label} | {a_arr.mean():.4f} | {b_arr.mean():.4f} | "
                  f"**{mu:+.4f}** | [{lo:+.4f}, {hi:+.4f}] | "
                  f"{p_one:.4f}{sig} | {w_str} |")

    print("\n## HDMM full vs ablations (paired)\n")
    print("| Variant | Variant mean | HDMM full mean | Δ vs full | 95% CI | p_boot (Δ ≥ 0; ablation should be ≤ full) | Wilcoxon W (one-sided p_less) |")
    print("|---|---:|---:|---:|---|---:|---:|")
    for tag in args.ablation_tags.split(","):
        tag = tag.strip()
        f = PROJECT_ROOT / args.ablations_dir / f"{args.bench_tag.replace('gamma_8', 'gamma_8')}_hdmm_ablation_{tag}_n{args.n_questions}.json"
        if not f.exists():
            print(f"| {tag} | (file missing) | | | | | |")
            continue
        aobj = json.loads(f.read_text())["per_question"]
        a_qid = {r["question"]: r for r in aobj if r.get("gt_particle_ids")}
        common = sorted(set(qid_to_full.keys()) & set(a_qid.keys()))
        for k in (2, 4):
            v_arr = np.array([a_qid[q][f"hdmm_recall{k}"] for q in common])
            f_arr = np.array([qid_to_full[q][f"hdmm_recall{k}"] for q in common])
            diffs = v_arr - f_arr  # negative if ablation hurts
            mu, lo, hi, p_one = boot_ci(diffs, B=args.bootstrap_B, seed=args.seed)
            # one-sided: H1 is "ablation < full" → p(Δ >= 0) = P(boot mean diff >= 0)
            rng = np.random.default_rng(args.seed)
            n = len(diffs); means = np.array([diffs[rng.integers(0, n, n)].mean() for _ in range(args.bootstrap_B)])
            p_oneside_ablation_hurts = float((means >= 0).mean())
            # Wilcoxon: H1 ablation < full → alternative='less' on diffs = ablation - full
            w_stat, w_p = wilcoxon_signed_rank(diffs, alternative="less")
            sig = "***" if p_oneside_ablation_hurts < 0.001 else ("**" if p_oneside_ablation_hurts < 0.01 else ("*" if p_oneside_ablation_hurts < 0.05 else ""))
            wsig = "***" if w_p < 0.001 else ("**" if w_p < 0.01 else ("*" if w_p < 0.05 else ""))
            w_str = f"W={w_stat:.1f}, p={w_p:.4f}{wsig}" if w_stat is not None else "n/a (all diffs=0)"
            print(f"| {tag} R@{k} | {v_arr.mean():.4f} | {f_arr.mean():.4f} | "
                  f"**{mu:+.4f}** | [{lo:+.4f}, {hi:+.4f}] | "
                  f"{p_oneside_ablation_hurts:.4f}{sig} | {w_str} |")

    print("\nLegend: `***` p<0.001, `**` p<0.01, `*` p<0.05. ")
    print("`p_boot` = paired bootstrap one-sided p-value; `Wilcoxon W (p_less)` = scipy.stats.wilcoxon with alternative='less' for ablation rows / 'greater' for baselines (zero-handling: wilcox).")


if __name__ == "__main__":
    main()

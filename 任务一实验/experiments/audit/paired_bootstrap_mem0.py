#!/usr/bin/env python3
"""paired_bootstrap_mem0.py — Paired bootstrap CI for HDMM vs Mem0 on LongMemEval(postgt) N=100.

Owner       : #4-EB
Created     : 2026-04-22 (Phase 2.0 OKR-2.1 closure helper)
Spec        : docs/plans/2026-04-22-phase2-master-plan.md OKR-2.1 + agent_4_baselines.md
Reviewer    : closes mock_v2 W9 ("no paired-bootstrap CI on the Mem0 vs HDMM gap")

Pipeline
--------
1. Load 3 per-question JSONs:
     - Mem0 vector-only      (W1 OKR-1)        : data/ablation/mem0/longmemeval_n100.json
     - Mem0 infer=True        (W2 OKR-2.1)      : data/ablation/mem0/longmemeval_n100_infer_true.json
     - HDMM full (cand. A ref)                  : data/ablation/v1_llm/.../full_n100.json
2. Inner-join on `question` (must overlap ~100/100).
3. Build per-question score vectors {hdmm_R@k, mem0_vec_R@k, mem0_inf_R@k} for k in {2,4}.
4. Paired bootstrap (B=10000) over question indices with seed=42:
     - mean Δ + 95% CI (percentile)
     - two-sided p-value (proportion of bootstrap means crossing 0)
5. Win/tie/loss tabulation per pair (per-Q comparison).
6. Write summary JSON to --out + pretty stdout table.

CLI
---
    .venv_eval/bin/python experiments/audit/paired_bootstrap_mem0.py \
        --vector-only data/ablation/mem0/longmemeval_n100.json \
        --infer-true   data/ablation/mem0/longmemeval_n100_infer_true.json \
        --hdmm-ref     data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json \
        --out          data/ablation/mem0/_bootstrap_infer_true_vs_vector_only.json \
        --bootstrap-n  10000 --seed 42
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# IO
# ---------------------------------------------------------------------------

def _load_json(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _resolve_path(p: str) -> Path:
    return Path(p) if Path(p).is_absolute() else (PROJECT_ROOT / p)


# ---------------------------------------------------------------------------
# Per-question vector extraction
# ---------------------------------------------------------------------------

def per_q_index(data: Dict[str, Any], r2_key: str, r4_key: str) -> Dict[str, Tuple[float, float]]:
    """Returns {question_text: (R@2, R@4)} for every entry that has both keys."""
    out: Dict[str, Tuple[float, float]] = {}
    for rec in data.get("per_question", []):
        q = rec.get("question")
        r2 = rec.get(r2_key)
        r4 = rec.get(r4_key)
        if q is None or r2 is None or r4 is None:
            continue
        out[q] = (float(r2), float(r4))
    return out


# ---------------------------------------------------------------------------
# Bootstrap core
# ---------------------------------------------------------------------------

def paired_bootstrap(
    deltas: np.ndarray, B: int = 10000, seed: int = 42, ci: float = 0.95
) -> Dict[str, float]:
    """Percentile bootstrap on per-question delta vector (system_A - system_B)."""
    if deltas.size == 0:
        return {"mean": float("nan"), "ci_lo": float("nan"), "ci_hi": float("nan"),
                "p_two_sided": float("nan"), "n": 0, "B": B, "seed": seed}
    rng = np.random.default_rng(seed)
    n = deltas.size
    means = np.empty(B, dtype=np.float64)
    for b in range(B):
        idx = rng.integers(0, n, size=n)
        means[b] = deltas[idx].mean()
    lo = np.percentile(means, 100 * (1 - ci) / 2)
    hi = np.percentile(means, 100 * (1 + ci) / 2)
    obs = float(deltas.mean())
    p_two_sided = 2.0 * min((means >= 0).mean(), (means <= 0).mean())
    p_two_sided = float(min(1.0, p_two_sided))
    return {
        "mean": obs,
        "ci_lo": float(lo),
        "ci_hi": float(hi),
        "p_two_sided": p_two_sided,
        "n": int(n),
        "B": int(B),
        "seed": int(seed),
        "ci_level": ci,
    }


def win_tie_loss(a: np.ndarray, b: np.ndarray, atol: float = 1e-9) -> Dict[str, int]:
    """Per-question comparison a vs b."""
    diff = a - b
    win = int((diff > atol).sum())
    loss = int((diff < -atol).sum())
    tie = int(a.size - win - loss)
    return {"a_win": win, "tie": tie, "a_loss": loss, "n": int(a.size)}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(description="Paired bootstrap on Mem0 vector-only vs infer=True vs HDMM")
    ap.add_argument("--vector-only", required=True,
                    help="Mem0 vector-only JSON (per_question with mem0_recall2/4 + hdmm_recall2/4)")
    ap.add_argument("--infer-true", required=True,
                    help="Mem0 infer=True JSON (per_question with mem0_recall2/4 + hdmm_recall2/4)")
    ap.add_argument("--hdmm-ref", default="data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json",
                    help="HDMM full reference JSON (per_question with hdmm_recall2/4)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bootstrap-n", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    vec_path = _resolve_path(args.vector_only)
    inf_path = _resolve_path(args.infer_true)
    hdmm_path = _resolve_path(args.hdmm_ref)
    out_path = _resolve_path(args.out)

    vec = _load_json(vec_path)
    inf = _load_json(inf_path)
    hdmm = _load_json(hdmm_path)

    vec_idx = per_q_index(vec, "mem0_recall2", "mem0_recall4")
    inf_idx = per_q_index(inf, "mem0_recall2", "mem0_recall4")
    hdmm_idx_from_vec = per_q_index(vec, "hdmm_recall2", "hdmm_recall4")  # carried forward for sanity
    hdmm_idx = per_q_index(hdmm, "hdmm_recall2", "hdmm_recall4")

    common = sorted(set(vec_idx) & set(inf_idx) & set(hdmm_idx))
    print(f"[load] vec_only={len(vec_idx)} infer_true={len(inf_idx)} hdmm_ref={len(hdmm_idx)} → common={len(common)}")
    if not common:
        sys.exit("[FATAL] no common questions across the three JSONs")

    # sanity: hdmm scores carried in vec/inf JSONs should equal the ones from hdmm-ref
    sanity_diffs = []
    for q in common:
        if q in hdmm_idx_from_vec:
            ar = hdmm_idx_from_vec[q]
            br = hdmm_idx[q]
            sanity_diffs.append((ar[0] - br[0], ar[1] - br[1]))
    if sanity_diffs:
        max_drift_r2 = max(abs(d[0]) for d in sanity_diffs)
        max_drift_r4 = max(abs(d[1]) for d in sanity_diffs)
        print(f"[sanity] max HDMM R@2 drift across files = {max_drift_r2:.4g}; R@4 = {max_drift_r4:.4g}")

    h_r2 = np.array([hdmm_idx[q][0] for q in common])
    h_r4 = np.array([hdmm_idx[q][1] for q in common])
    v_r2 = np.array([vec_idx[q][0] for q in common])
    v_r4 = np.array([vec_idx[q][1] for q in common])
    i_r2 = np.array([inf_idx[q][0] for q in common])
    i_r4 = np.array([inf_idx[q][1] for q in common])

    pairs = [
        ("HDMM_vs_Mem0_infer_true",     h_r2, h_r4, i_r2, i_r4),
        ("HDMM_vs_Mem0_vector_only",    h_r2, h_r4, v_r2, v_r4),
        ("Mem0_infer_true_vs_vector",   i_r2, i_r4, v_r2, v_r4),
    ]

    summary: Dict[str, Any] = {
        "metadata": {
            "vector_only_source": str(vec_path),
            "infer_true_source":  str(inf_path),
            "hdmm_ref_source":    str(hdmm_path),
            "n_common_questions": len(common),
            "bootstrap_B": int(args.bootstrap_n),
            "seed": int(args.seed),
            "method": "paired bootstrap (percentile CI, two-sided p-value)",
        },
        "headline_means": {
            "hdmm_mean_recall2":            float(h_r2.mean()),
            "hdmm_mean_recall4":            float(h_r4.mean()),
            "mem0_vector_only_mean_recall2": float(v_r2.mean()),
            "mem0_vector_only_mean_recall4": float(v_r4.mean()),
            "mem0_infer_true_mean_recall2":  float(i_r2.mean()),
            "mem0_infer_true_mean_recall4":  float(i_r4.mean()),
        },
        "pairs": {},
    }

    print()
    print(f"{'Pair':40s} | {'metric':6s} | {'mean Δ':>8s} | {'95% CI':>22s} | {'p2-sided':>8s} | {'win/tie/loss':>14s}")
    print("-" * 110)
    for label, a2, a4, b2, b4 in pairs:
        d2 = a2 - b2
        d4 = a4 - b4
        bs2 = paired_bootstrap(d2, B=args.bootstrap_n, seed=args.seed)
        bs4 = paired_bootstrap(d4, B=args.bootstrap_n, seed=args.seed + 1)
        wtl2 = win_tie_loss(a2, b2)
        wtl4 = win_tie_loss(a4, b4)
        summary["pairs"][label] = {
            "R@2": {**bs2, "win_tie_loss": wtl2},
            "R@4": {**bs4, "win_tie_loss": wtl4},
        }
        for tag, bs, wtl in [("R@2", bs2, wtl2), ("R@4", bs4, wtl4)]:
            ci = f"[{bs['ci_lo']:+.4f}, {bs['ci_hi']:+.4f}]"
            wtl_str = f"{wtl['a_win']}/{wtl['tie']}/{wtl['a_loss']}"
            print(f"{label:40s} | {tag:6s} | {bs['mean']:+8.4f} | {ci:>22s} | {bs['p_two_sided']:8.4f} | {wtl_str:>14s}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2, default=str)
    print()
    print(f"[done] wrote {out_path}")


if __name__ == "__main__":
    main()

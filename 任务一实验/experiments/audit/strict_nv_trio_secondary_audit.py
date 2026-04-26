#!/usr/bin/env python3
"""Secondary audit for the strict NV-Embed-v2 multi-hop trio.

This lightweight, API-free audit uses the completed per-question JSONs to
compute paired bootstrap CIs and win/tie/loss counts. It is designed as the
"pilot before full expansion" step for K23: no model loading, no GPU use.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUTS = {
    "MuSiQue": PROJECT_ROOT / "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json",
    "2WikiMultihopQA": PROJECT_ROOT / "data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
    "HotpotQA": PROJECT_ROOT / "data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
}
DEFAULT_OUT_JSON = PROJECT_ROOT / "data/official_bench/strict_nv_trio_secondary_audit_2026-05-13.json"
DEFAULT_OUT_MD = PROJECT_ROOT / "docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md"


@dataclass(frozen=True)
class Comparison:
    name: str
    base_prefix: str


COMPARISONS = (
    Comparison("HDMM-PPR", "ppr"),
    Comparison("HDMM-H2", "proxy"),
)
KS = (2, 4, 5, 10)


def load_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def bootstrap_ci(arr: np.ndarray, n_resample: int, confidence: float, seed: int) -> Tuple[float, float, float, float]:
    """Return mean, low CI, high CI, and one-sided p(mean <= 0)."""
    rng = np.random.default_rng(seed)
    n = len(arr)
    if n == 0:
        return float("nan"), float("nan"), float("nan"), float("nan")
    if n == 1:
        val = float(arr[0])
        return val, val, val, 0.0 if val > 0 else 1.0
    idx = rng.integers(0, n, size=(n_resample, n))
    means = arr[idx].mean(axis=1)
    alpha = (1.0 - confidence) / 2.0
    lo = float(np.quantile(means, alpha))
    hi = float(np.quantile(means, 1.0 - alpha))
    p_le_zero = float((means <= 0).mean())
    return float(arr.mean()), lo, hi, p_le_zero


def win_tie_loss(diff: np.ndarray) -> Dict[str, int]:
    return {
        "win": int((diff > 0).sum()),
        "tie": int((diff == 0).sum()),
        "loss": int((diff < 0).sum()),
    }


def audit_dataset(name: str, path: Path, n_resample: int, confidence: float, seed: int) -> Dict:
    data = load_json(path)
    rows = data["per_question"]
    out = {
        "path": str(path.relative_to(PROJECT_ROOT)),
        "aggregate": data["aggregate"],
        "n_questions": len(rows),
        "metrics": {},
    }
    for comp in COMPARISONS:
        out["metrics"][comp.name] = {}
        for k in KS:
            base_key = f"{comp.base_prefix}_r{k}"
            hdmm_key = f"hdmm_r{k}"
            base = np.asarray([float(r[base_key]) for r in rows], dtype=np.float64)
            hdmm = np.asarray([float(r[hdmm_key]) for r in rows], dtype=np.float64)
            diff = hdmm - base
            mean, lo, hi, p_le_zero = bootstrap_ci(diff, n_resample, confidence, seed + k + len(comp.name))
            out["metrics"][comp.name][f"R@{k}"] = {
                "baseline_mean": float(base.mean()),
                "hdmm_mean": float(hdmm.mean()),
                "delta_mean": mean,
                "ci_lo": lo,
                "ci_hi": hi,
                "p_boot_delta_le_zero": p_le_zero,
                "ci_excludes_zero": lo > 0,
                **win_tie_loss(diff),
            }
    return out


def fmt(x: float) -> str:
    return f"{x:.4f}"


def render_markdown(results: Dict, confidence: float) -> str:
    pct = int(round(confidence * 100))
    lines: List[str] = [
        "# Strict NV-Embed-v2 Trio Secondary Audit",
        "",
        "## Purpose",
        "",
        "Reviewer-facing pilot audit after the full strict-NV trio passed gate checks. This audit uses only completed per-question JSONs, with no model/API calls, to test whether the gains are stable under paired bootstrap and whether HDMM wins more questions than it loses.",
        "",
        "## Bootstrap CI",
        "",
        f"Paired bootstrap: {results['metadata']['n_resample']} resamples, {pct}% percentile CI. `p_boot` is the fraction of bootstrap means with delta <= 0.",
        "",
        "| Dataset | Comparison | Metric | Base | HDMM | Delta | CI | p_boot | W/T/L |",
        "|---|---|---|---:|---:|---:|---|---:|---:|",
    ]
    for dataset, block in results["datasets"].items():
        for comp, metrics in block["metrics"].items():
            for metric, row in metrics.items():
                lines.append(
                    f"| {dataset} | {comp} | {metric} | {fmt(row['baseline_mean'])} | "
                    f"{fmt(row['hdmm_mean'])} | {fmt(row['delta_mean'])} | "
                    f"[{fmt(row['ci_lo'])}, {fmt(row['ci_hi'])}] | "
                    f"{row['p_boot_delta_le_zero']:.4f} | "
                    f"{row['win']}/{row['tie']}/{row['loss']} |"
                )
    lines.extend(
        [
            "",
            "## Reading",
            "",
            "- All checked deltas should have CIs above zero before promotion into the main evidence narrative.",
            "- Win/tie/loss is not a significance test; it helps reviewers see whether gains come from broad per-question improvements rather than a tiny number of outliers.",
            "- Published HippoRAG2 numbers remain external anchors; this audit supports the project same-runner strict-NV robustness claim.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-resample", type=int, default=10000)
    parser.add_argument("--confidence", type=float, default=0.95)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out-json", type=Path, default=DEFAULT_OUT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_OUT_MD)
    args = parser.parse_args()

    results = {
        "metadata": {
            "task": "strict_nv_trio_secondary_audit",
            "n_resample": args.n_resample,
            "confidence": args.confidence,
            "seed": args.seed,
        },
        "datasets": {},
    }
    for name, path in DEFAULT_INPUTS.items():
        if not path.is_file():
            raise FileNotFoundError(path)
        results["datasets"][name] = audit_dataset(name, path, args.n_resample, args.confidence, args.seed)

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    args.out_md.write_text(render_markdown(results, args.confidence), encoding="utf-8")
    print(f"[strict-nv-secondary] wrote {args.out_json}")
    print(f"[strict-nv-secondary] wrote {args.out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Verify strict NV table values against completed JSON artifacts.

This is a local, non-heavy reproducibility gate. It does not load models.
"""
from __future__ import annotations

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    "musique": {
        "path": "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json",
        "ppr_recall2": 0.1095,
        "proxy_recall2": 0.3039,
        "hdmm_recall2": 0.4108,
        "ppr_recall5": 0.2115,
        "proxy_recall5": 0.3944,
        "hdmm_recall5": 0.5052,
        "ppr_recall10": 0.3707,
        "proxy_recall10": 0.4493,
        "hdmm_recall10": 0.5607,
    },
    "2wikimultihopqa": {
        "path": "data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
        "ppr_recall2": 0.2725,
        "proxy_recall2": 0.5270,
        "hdmm_recall2": 0.6280,
        "ppr_recall5": 0.4450,
        "proxy_recall5": 0.6830,
        "hdmm_recall5": 0.7258,
        "ppr_recall10": 0.5948,
        "proxy_recall10": 0.7378,
        "hdmm_recall10": 0.7645,
    },
    "hotpotqa": {
        "path": "data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
        "ppr_recall2": 0.2775,
        "proxy_recall2": 0.4770,
        "hdmm_recall2": 0.8005,
        "ppr_recall5": 0.5145,
        "proxy_recall5": 0.6300,
        "hdmm_recall5": 0.9270,
        "ppr_recall10": 0.7130,
        "proxy_recall10": 0.7165,
        "hdmm_recall10": 0.9675,
    },
}


def main() -> int:
    failures = []
    for dataset, spec in EXPECTED.items():
        path = PROJECT_ROOT / spec["path"]
        if not path.is_file():
            failures.append(f"{dataset}: missing {path}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        agg = data["aggregate"]
        for key, expected in spec.items():
            if key == "path":
                continue
            actual = round(float(agg[key]), 4)
            if actual != expected:
                failures.append(f"{dataset}.{key}: expected {expected:.4f}, got {actual:.4f}")
    if failures:
        print("[strict-nv-table-verifier] FAIL")
        for failure in failures:
            print("-", failure)
        return 1
    print("[strict-nv-table-verifier] PASS")
    for dataset in EXPECTED:
        print(f"- {dataset}: values match JSON aggregate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Verify strong-baseline table numbers against local JSON artifacts.

This local gate is intentionally lightweight: it reads completed aggregate JSONs
only and does not load models, embeddings, APIs, or GPU resources.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]

EXPECTED = {
    "musique_minilm": {
        "path": "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json",
        "values": {
            "aggregate.ppr_recall2": 0.0715,
            "aggregate.proxy_recall2": 0.2310,
            "aggregate.hdmm_recall2": 0.3030,
            "aggregate.ppr_recall5": 0.1480,
            "aggregate.proxy_recall5": 0.3180,
            "aggregate.hdmm_recall5": 0.3760,
        },
    },
    "musique_bge_m3": {
        "path": "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json",
        "values": {
            "aggregate.ppr_recall2": 0.0777,
            "aggregate.proxy_recall2": 0.2662,
            "aggregate.hdmm_recall2": 0.3405,
            "aggregate.ppr_recall5": 0.1893,
            "aggregate.proxy_recall5": 0.3547,
            "aggregate.hdmm_recall5": 0.4106,
        },
    },
    "musique_strict_nv": {
        "path": "data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json",
        "values": {
            "aggregate.ppr_recall2": 0.1095,
            "aggregate.proxy_recall2": 0.3039,
            "aggregate.hdmm_recall2": 0.4108,
            "aggregate.ppr_recall5": 0.2115,
            "aggregate.proxy_recall5": 0.3944,
            "aggregate.hdmm_recall5": 0.5052,
            "aggregate.ppr_recall10": 0.3707,
            "aggregate.proxy_recall10": 0.4493,
            "aggregate.hdmm_recall10": 0.5607,
        },
    },
    "2wiki_strict_nv": {
        "path": "data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
        "values": {
            "aggregate.ppr_recall2": 0.2725,
            "aggregate.proxy_recall2": 0.5270,
            "aggregate.hdmm_recall2": 0.6280,
            "aggregate.ppr_recall5": 0.4450,
            "aggregate.proxy_recall5": 0.6830,
            "aggregate.hdmm_recall5": 0.7258,
            "aggregate.ppr_recall10": 0.5948,
            "aggregate.proxy_recall10": 0.7378,
            "aggregate.hdmm_recall10": 0.7645,
        },
    },
    "hotpot_strict_nv": {
        "path": "data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json",
        "values": {
            "aggregate.ppr_recall2": 0.2775,
            "aggregate.proxy_recall2": 0.4770,
            "aggregate.hdmm_recall2": 0.8005,
            "aggregate.ppr_recall5": 0.5145,
            "aggregate.proxy_recall5": 0.6300,
            "aggregate.hdmm_recall5": 0.9270,
            "aggregate.ppr_recall10": 0.7130,
            "aggregate.proxy_recall10": 0.7165,
            "aggregate.hdmm_recall10": 0.9675,
        },
    },
    "proprag_musique": {
        "path": "data/ablation/proprag/musique_n1000_contriever_no_props.json",
        "values": {
            "aggregate.proprag_metrics.Recall@2": 0.4578,
            "aggregate.proprag_metrics.Recall@4": 0.5730,
            "aggregate.proprag_metrics.Recall@5": 0.6122,
            "aggregate.proprag_metrics.Recall@10": 0.7176,
        },
    },
    "mem0_infer_true": {
        "path": "data/ablation/mem0/longmemeval_n100_infer_true.json",
        "values": {
            "aggregate.mem0_mean_recall2": 0.2433,
            "aggregate.mem0_mean_recall4": 0.3553,
            "aggregate.hdmm_mean_recall2": 0.2649,
            "aggregate.hdmm_mean_recall4": 0.3577,
            "aggregate.ppr_mean_recall2": 0.0861,
            "aggregate.ppr_mean_recall4": 0.1352,
        },
    },
    "memoryos_boundary": {
        "path": "data/ablation/memoryos/_bootstrap_hdmm_vs_memoryos.json",
        "values": {
            "headline_means.hdmm_r2": 0.2649,
            "headline_means.hdmm_r4": 0.3577,
            "headline_means.memoryos_r2": 0.0292,
            "headline_means.memoryos_r4": 0.0409,
        },
    },
}


def get_path(data: dict[str, Any], dotted_path: str) -> Any:
    value: Any = data
    for key in dotted_path.split("."):
        value = value[key]
    return value


def main() -> int:
    failures: list[str] = []
    for name, spec in EXPECTED.items():
        path = PROJECT_ROOT / spec["path"]
        if not path.is_file():
            failures.append(f"{name}: missing {path}")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for dotted_path, expected in spec["values"].items():
            actual = round(float(get_path(data, dotted_path)), 4)
            if actual != expected:
                failures.append(f"{name}.{dotted_path}: expected {expected:.4f}, got {actual:.4f}")

    if failures:
        print("[strong-baseline-table-verifier] FAIL")
        for failure in failures:
            print("-", failure)
        return 1

    print("[strong-baseline-table-verifier] PASS")
    for name in EXPECTED:
        print(f"- {name}: values match JSON artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

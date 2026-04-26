#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
aggregate_efficiency_summary.py
================================

Agent 2 (HDMM) — E4 最终汇总

把 instrument_efficiency_bench.py 在 official_bench 上跑出的 per-system
{retrieval_latency_ms_avg/p95, context_tokens_avg/p95, peak_rss_mb,
artifact_size_mb} 写回 data/official_bench/efficiency_summary.json,
并把 memory family (LongMemEval / LoCoMo / LaMP-QA) 的 on-disk snapshot
派生 memory_size_mb 写入对应行.

设计原则 (符合 SOP 铁律 + 任务要求):
- 绝不发明数据: 缺失 → null + 在 notes 里写明原因
- 已有 v0.2 文件作 base, 仅就地补字段, 不删除既有 graph/recall/source 字段
- 输出新 schema_version 和 generated_at, 旧文件备份为 .v0.2.json

用法:
    .venv_eval/bin/python experiments/aggregate_efficiency_summary.py \\
        --runs data/official_bench/efficiency_runs/musique_n100_n100_main.json
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCH_DIR = PROJECT_ROOT / "data" / "official_bench"
DATA_DIR = PROJECT_ROOT / "data"
SUMMARY_PATH = BENCH_DIR / "efficiency_summary.json"

SYSTEM_KEY_MAP = {"PPR": "PPR", "H2-proxy": "H2-proxy", "HDMM": "HDMM"}

# Memory family → 哪些 on-disk artifact 文件计入 memory_size_mb
# 选取 evaluator 真正"在线持有"的 corpus/snapshot/particles, 排除日志/分析 md
MEMORY_FAMILY_ARTIFACTS = {
    "LongMemEval": [
        DATA_DIR / "longmemeval_s_100k_snapshot.json",
        DATA_DIR / "longmemeval_s_100k_particles_cache.json",
        DATA_DIR / "longmemeval_s_100k_qa.json",
        DATA_DIR / "longmemeval_s_100k_manifest.json",
    ],
    "LoCoMo": [
        DATA_DIR / "locomo_100k_snapshot.json",
        DATA_DIR / "locomo_100k_particles.json",
        DATA_DIR / "locomo_100k_segments.jsonl",
        DATA_DIR / "locomo_100k_qa.json",
        DATA_DIR / "locomo_100k_manifest.json",
    ],
    "LaMP-QA": [
        DATA_DIR / "lamp_qa_sc_100k_snapshot.json",
        DATA_DIR / "lamp_qa_sc_100k_segments.jsonl",
        DATA_DIR / "lamp_qa_sc_100k_particles.json",
        DATA_DIR / "lamp_qa_sc_100k_qa.json",
        DATA_DIR / "lamp_qa_sc_100k_manifest.json",
    ],
}


def _round_or_none(x, ndigits: int = 2):
    if x is None:
        return None
    try:
        if isinstance(x, float) and math.isnan(x):
            return None
        return round(float(x), ndigits)
    except (TypeError, ValueError):
        return None


def _system_row_from_run(run: dict, sys_label: str) -> Optional[dict]:
    for r in run.get("aggregate_per_system", []):
        if r.get("system") == sys_label:
            return r
    return None


def _load_run(path: Path) -> dict:
    return json.loads(path.read_text())


def _on_disk_size_mb(paths: List[Path]) -> Optional[float]:
    sizes = [p.stat().st_size for p in paths if p.is_file()]
    if not sizes:
        return None
    return sum(sizes) / (1024 * 1024)


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge instrumentation runs into efficiency_summary.json")
    parser.add_argument(
        "--runs",
        nargs="+",
        type=Path,
        required=True,
        help="instrumented run JSONs from instrument_efficiency_bench.py",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=SUMMARY_PATH,
        help="path of efficiency_summary.json to update (default: data/official_bench/efficiency_summary.json)",
    )
    parser.add_argument(
        "--topk-context-key",
        type=int,
        default=5,
        help="topk used to fetch context_tokens_avg/p95 from runs (must match instrument run --topk-context)",
    )
    parser.add_argument("--no-backup", action="store_true")
    parser.add_argument("--schema-version", default="v0.4",
                        help="新 schema_version 写入字段（默认 v0.4）")
    parser.add_argument("--pending", nargs="*", default=None,
                        help="覆盖 fields_pending（多个字符串）")
    args = parser.parse_args()

    if not args.out.exists():
        raise SystemExit(f"--out does not exist: {args.out}; run nothing to merge into")

    summary = json.loads(args.out.read_text())

    if not args.no_backup:
        bak = args.out.with_suffix(args.out.suffix + ".bak_v0_2")
        if not bak.exists():
            shutil.copy2(args.out, bak)
            print(f"[backup] {args.out.name} → {bak.name}")

    # 索引 runs by dataset 名 (instrumentation 内部 dataset 名通常 = bench 名)
    runs_by_dataset: Dict[str, dict] = {}
    for p in args.runs:
        run = _load_run(p)
        ds = run.get("dataset")
        if not ds:
            print(f"[skip] {p.name}: missing 'dataset'"); continue
        runs_by_dataset[ds] = run
        print(f"[load] {p.name}: {ds} N={run.get('n_questions_evaluated')}")

    rows = summary.get("rows", [])
    n_filled = 0

    for row in rows:
        ds = row.get("benchmark")
        sys_label = row.get("system")

        if ds in runs_by_dataset:
            run = runs_by_dataset[ds]
            sys_row = _system_row_from_run(run, sys_label)
            if sys_row is None:
                continue
            tk = args.topk_context_key
            row["context_tokens_avg"] = _round_or_none(sys_row.get(f"context_tokens_avg@{tk}"), 1)
            row["context_tokens_p95"] = _round_or_none(sys_row.get(f"context_tokens_p95@{tk}"), 1)
            row["retrieval_latency_ms_avg"] = _round_or_none(sys_row.get("retrieval_latency_ms_avg"), 1)
            row["retrieval_latency_ms_p95"] = _round_or_none(sys_row.get("retrieval_latency_ms_p95"), 1)
            row["peak_memory_rss_mb"] = _round_or_none(run.get("memory", {}).get("peak_rss_end_mb"), 1)
            row["artifact_size_mb_on_disk"] = _round_or_none(run.get("memory", {}).get("artifact_size_mb"), 4)
            # graph 字段在 official_bench 里之前是 null, 这里补
            g = run.get("graph", {})
            row["graph_nodes"] = g.get("n_nodes")
            row["graph_edges"] = g.get("n_edges")
            row["graph_avg_degree"] = round(float(g.get("avg_degree", 0.0)), 3) if g.get("avg_degree") is not None else None
            row["graph_passages"] = g.get("n_passages")
            row["graph_phrases"] = g.get("n_phrases")
            row["context_topk_used"] = tk
            row["n_queries"] = run.get("n_questions_evaluated")
            row["measurement_source"] = (
                f"instrument_efficiency_bench.py @ N={run.get('n_questions_evaluated')} "
                f"on local host {datetime.now().strftime('%Y-%m-%d')}"
            )
            row["latency_tokenizer"] = run.get("config", {}).get("tokenizer")
            row["notes"] = (
                f"v1: latency/context_tokens/peak_rss measured locally via "
                f"experiments/instrument_efficiency_bench.py "
                f"(N_eval={run.get('n_questions_evaluated')}, topk={tk}); "
                f"memory_size_mb = on-disk artifact total"
            )
            n_filled += 1
        else:
            # memory family 派生 memory_size_mb (若有 on-disk snapshot)
            arts = MEMORY_FAMILY_ARTIFACTS.get(ds)
            if arts:
                size_mb = _on_disk_size_mb(arts)
                if size_mb is not None and (row.get("memory_size_mb") is None or row["memory_size_mb"] == 0):
                    row["memory_size_mb"] = round(size_mb, 4)
                    existing = row.get("notes", "")
                    add = (
                        f" | memory_size_mb derived from on-disk snapshot artifacts: "
                        f"{', '.join(p.name for p in arts if p.is_file())}"
                    )
                    row["notes"] = (existing + add).strip(" |")
                    n_filled += 1

    summary["schema_version"] = args.schema_version
    summary["generated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    summary.setdefault("notes_global", []).append(
        f"{args.schema_version} update {datetime.now().strftime('%Y-%m-%d')}: filled {n_filled} rows "
        f"with measured retrieval_latency / context_tokens / peak_rss from "
        f"instrument_efficiency_bench.py and on-disk-derived memory_size_mb for memory family."
    )
    summary["fields_pending"] = args.pending or [
        "memory family (LongMemEval / LoCoMo / LaMP-QA): latency/context_tokens require instrumented rerun of build_*_coverage.py evaluators",
        "GPU peak memory: requires rerun on CUDA-enabled host (current measurements are CPU-side process RSS)",
    ]
    summary["generation_method"] = (
        f"{args.schema_version} = v0.2 base + measured fields from experiments/instrument_efficiency_bench.py "
        "(mixed hosts: local Mac for musique, cloud Linux for hotpotqa/2wikimultihopqa) "
        "+ on-disk snapshot-derived memory_size_mb for memory family"
    )

    args.out.write_text(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"\n[aggregate] wrote {args.out}  rows_filled={n_filled}")


if __name__ == "__main__":
    main()

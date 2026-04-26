#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
在已有 official_bench artifacts 上扫描 HDMM 超参网格：
  - 可一次扫多个 dataset
  - 可扫 gamma 列表
  - 可扫 sq 列表

每个组合会独立写：
  data/official_bench/{dataset}/eval_gamma{γ}_sq{sq}_n{N}.json

并汇总为 sweep JSON + Markdown 表。

重要（物理）：
`run_hdmm_on_hipporag2_bench.hdmm_rank` 对 official 三数据集使用静态语料
`m=0, v=1`，因此 `A = max(ε, v - γm) = 1`，gamma 对 HDMM 排序是 no-op。

所以：
1. official_bench 上扫 gamma 主要用于回归一致性检查；
2. official_bench 上真正有信息量的稳健性通常是 sq；
3. 若论文要讲 gamma 敏感性，应转到带非零质量场 m 的设定
   （如 LongMemEval / memory arena）。
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCH_DIR = PROJECT_ROOT / "data" / "official_bench"
SWEEP_DIR = BENCH_DIR / "sweeps"


def run_eval(py: Path, dataset: str, gamma: float, sq: float, n: int,
             embedder: str, out_suffix: str) -> None:
    cmd = [
        str(py),
        str(PROJECT_ROOT / "experiments" / "run_hdmm_on_hipporag2_bench.py"),
        "--dataset", dataset,
        "--n-questions", str(n),
        "--gamma", str(gamma),
        "--sq", str(sq),
        "--embedder", embedder,
    ]
    if out_suffix.strip():
        cmd += ["--output-suffix", out_suffix.strip()]
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=str(PROJECT_ROOT), check=True)


def load_agg(dataset: str, gamma: float, sq: float, n: int, out_suffix: str) -> Dict[str, Any]:
    suf = out_suffix.strip()
    if suf and not suf.startswith("_"):
        suf = "_" + suf
    path = BENCH_DIR / dataset / f"eval_gamma{gamma}_sq{sq}_n{n}{suf}.json"
    if not path.is_file():
        raise FileNotFoundError(path)
    return json.loads(path.read_text())["aggregate"]


def parse_float_list(raw: str) -> List[float]:
    return [float(x.strip()) for x in raw.split(",") if x.strip()]


def parse_str_list(raw: str) -> List[str]:
    return [x.strip() for x in raw.split(",") if x.strip()]


def main() -> None:
    ap = argparse.ArgumentParser(description="Sweep gamma/sq on official_bench eval")
    ap.add_argument("--dataset", default="musique", help="single dataset; overridden by --datasets")
    ap.add_argument("--datasets", default="", help="comma-separated datasets, e.g. musique,hotpotqa")
    ap.add_argument("--n-questions", type=int, default=200)
    ap.add_argument("--gammas", default="0.5,1.0,2.0,4.0", help="comma-separated")
    ap.add_argument("--sq", type=float, default=0.6, help="single sq; ignored if --sqs is set")
    ap.add_argument("--sqs", default="", help="comma-separated sq list, e.g. 0.4,0.6,0.8")
    ap.add_argument("--embedder", default="sentence-transformers/all-MiniLM-L6-v2")
    ap.add_argument("--python", default=sys.executable, help="interpreter for subprocess")
    ap.add_argument(
        "--output-suffix",
        default="",
        help="传给每次评测；若空则文件名仅含 gamma/sq/n（可能互相覆盖同 gamma 的多次 run，慎用）",
    )
    ap.add_argument("--dry-run", action="store_true", help="只打印将执行的命令")
    ap.add_argument("--markdown", action="store_true", help="结束后打印 Markdown 表")
    args = ap.parse_args()

    py = Path(args.python)
    gammas = parse_float_list(args.gammas)
    sqs = parse_float_list(args.sqs) if args.sqs.strip() else [float(args.sq)]
    datasets = parse_str_list(args.datasets) if args.datasets.strip() else [args.dataset]

    for ds in datasets:
        art_dir = BENCH_DIR / ds
        if not (art_dir / "pass_emb.npy").is_file():
            raise SystemExit(
                f"Missing artifacts at {art_dir} (need pass_emb.npy). "
                "Run build_bench_artifacts first."
            )

    SWEEP_DIR.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        for ds in datasets:
            for g in gammas:
                for sq in sqs:
                    print(
                        f"[dry-run] dataset={ds} gamma={g} sq={sq} "
                        f"n={args.n_questions} suffix={args.output_suffix!r}"
                    )
        return

    rows: List[Dict[str, Any]] = []
    for ds in datasets:
        for g in gammas:
            for sq in sqs:
                suf = args.output_suffix.strip()
                run_eval(py, ds, g, sq, args.n_questions, args.embedder, suf)
                agg = load_agg(ds, g, sq, args.n_questions, suf)
                rows.append({
                    "dataset": ds,
                    "gamma": g,
                    "sq": sq,
                    "n_questions": agg.get("n_questions"),
                    "n_questions_load_cap": agg.get("n_questions_load_cap"),
                    "ppr_r2": agg["ppr_recall2"],
                    "proxy_r2": agg["proxy_recall2"],
                    "hdmm_r2": agg["hdmm_recall2"],
                    "d_ppr_2": agg["delta_ppr_2"],
                    "d_proxy_2": agg["delta_proxy_2"],
                    "ppr_r4": agg["ppr_recall4"],
                    "proxy_r4": agg["proxy_recall4"],
                    "hdmm_r4": agg["hdmm_recall4"],
                    "d_ppr_4": agg["delta_ppr_4"],
                    "d_proxy_4": agg["delta_proxy_4"],
                })

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    tag_ds = "-".join(datasets)
    tag_sq = "multi" if len(sqs) > 1 else str(sqs[0])
    out = SWEEP_DIR / f"sweep_{tag_ds}_n{args.n_questions}_sq{tag_sq}_{stamp}.json"
    payload = {
        "created_utc": stamp,
        "datasets": datasets,
        "embedder": args.embedder,
        "gammas": gammas,
        "sqs": sqs,
        "n_questions": args.n_questions,
        "output_suffix": args.output_suffix or None,
        "static_corpus_note": (
            "official_bench hdmm_rank uses m=0,v=1 per passage; gamma is a no-op for HDMM scores. "
            "Use LongMemEval / memory arena for gamma sensitivity."
        ),
        "rows": rows,
    }
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    print(f"\n[OK] Wrote {out}", flush=True)

    if args.markdown:
        print("\n| dataset | γ | sq | HDMM R@2 | Δ_ppr@2 | Δ_h2@2 | HDMM R@4 | Δ_ppr@4 | Δ_h2@4 |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for r in rows:
            print(
                f"| {r['dataset']} | {r['gamma']} | {r['sq']} | {r['hdmm_r2']:.4f} | "
                f"{r['d_ppr_2']:+.4f} | {r['d_proxy_2']:+.4f} | {r['hdmm_r4']:.4f} | "
                f"{r['d_ppr_4']:+.4f} | {r['d_proxy_4']:+.4f} |"
            )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Transfer frozen LongMemEval LLM value annotations between snapshots.

Use case: a larger-N W1-like snapshot has different particle boundaries from an
existing LLM-judged coarse snapshot built from the same LongMemEval arena. This
script assigns each target particle the m value of the source particle with the
highest lexical overlap. It preserves target raw_text, v, and triples.

This is not a substitute for a fresh same-boundary LLM judge run. It is an
offline bridge that lets us test larger-N mechanism behavior when the LLM API key
is unavailable, while keeping the value signal tied to an already frozen Sonnet
annotation artifact.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

TOKEN_RE = re.compile(r"[a-z0-9]+")


def toks(text: str) -> set[str]:
    return set(TOKEN_RE.findall(str(text).lower()))


def overlap_score(target: set[str], source: set[str]) -> float:
    if not target or not source:
        return 0.0
    inter = len(target & source)
    # Favor source chunks that cover the target, while penalizing huge chunks.
    recall_t = inter / max(1, len(target))
    recall_s = inter / max(1, len(source))
    return 0.7 * recall_t + 0.3 * recall_s


def candidate_indices(target_tokens: set[str], inverted: dict[str, list[int]], fallback_n: int) -> list[int]:
    counts: dict[int, int] = {}
    for tok in target_tokens:
        postings = inverted.get(tok)
        if not postings or len(postings) > 500:
            continue
        for idx in postings:
            counts[idx] = counts.get(idx, 0) + 1
    if not counts:
        return list(range(fallback_n))
    return [idx for idx, _ in sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:200]]


def stats(xs: Iterable[float]) -> dict[str, float]:
    arr = np.array(list(xs), dtype=np.float64)
    return {
        "mean": float(arr.mean()) if arr.size else 0.0,
        "std": float(arr.std()) if arr.size else 0.0,
        "min": float(arr.min()) if arr.size else 0.0,
        "p10": float(np.percentile(arr, 10)) if arr.size else 0.0,
        "median": float(np.median(arr)) if arr.size else 0.0,
        "p90": float(np.percentile(arr, 90)) if arr.size else 0.0,
        "max": float(arr.max()) if arr.size else 0.0,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, help="LLM-judged source snapshot")
    parser.add_argument("--target", required=True, help="target snapshot whose m field will be replaced")
    parser.add_argument("--output", required=True)
    parser.add_argument("--min-score", type=float, default=0.25)
    args = parser.parse_args()

    source_path = PROJECT_ROOT / args.source
    target_path = PROJECT_ROOT / args.target
    output_path = PROJECT_ROOT / args.output

    src = json.loads(source_path.read_text(encoding="utf-8"))
    tgt = json.loads(target_path.read_text(encoding="utf-8"))
    src_parts = src.get("particles", [])
    tgt_parts = tgt.get("particles", [])
    if not src_parts or not tgt_parts:
        raise SystemExit("source and target snapshots must both contain particles")

    src_tokens = [toks(p.get("raw_text", "")) for p in src_parts]
    src_m = [float(p.get("physics", {}).get("m", 0.0)) for p in src_parts]
    inverted: dict[str, list[int]] = {}
    for i, tokset in enumerate(src_tokens):
        for tok in tokset:
            inverted.setdefault(tok, []).append(i)

    transferred = []
    match_scores = []
    fallback = 0
    for p in tgt_parts:
        target_tokens = toks(p.get("raw_text", ""))
        candidates = candidate_indices(target_tokens, inverted, len(src_parts))
        best_i = -1
        best_score = -1.0
        for i in candidates:
            score = overlap_score(target_tokens, src_tokens[i])
            if score > best_score:
                best_i = i
                best_score = score

        old_phys = dict(p.get("physics", {}))
        new_phys = dict(old_phys)
        if best_i >= 0 and best_score >= args.min_score:
            new_phys["m"] = float(src_m[best_i])
        else:
            fallback += 1
            new_phys["m"] = float(old_phys.get("m", 0.0))
        new_phys["m_pre_transfer"] = float(old_phys.get("m", 0.0))

        new_p = dict(p)
        new_p["physics"] = new_phys
        new_p["llm_value_transfer"] = {
            "source_particle_id": str(src_parts[best_i].get("particle_id", "")) if best_i >= 0 else "",
            "overlap_score": float(best_score),
            "used_fallback": not (best_i >= 0 and best_score >= args.min_score),
        }
        transferred.append(new_p)
        match_scores.append(best_score)

    out = dict(tgt)
    out["particles"] = transferred
    md = out.setdefault("metadata", {})
    md["llm_value_transfer"] = {
        "source_snapshot": args.source,
        "target_snapshot": args.target,
        "method": "lexical_overlap_nearest_source_particle",
        "min_score": args.min_score,
        "n_target_particles": len(tgt_parts),
        "n_source_particles": len(src_parts),
        "fallback_count": fallback,
        "fallback_rate": fallback / max(1, len(tgt_parts)),
        "match_score_stats": stats(match_scores),
        "m_transferred_stats": stats([p["physics"]["m"] for p in transferred]),
        "caveat": "Offline bridge; fresh same-boundary LLM judging is preferable for final paper promotion.",
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[transfer] source particles: {len(src_parts)}")
    print(f"[transfer] target particles: {len(tgt_parts)}")
    print(f"[transfer] fallback: {fallback}/{len(tgt_parts)} ({fallback / max(1, len(tgt_parts)):.2%})")
    print(f"[transfer] overlap stats: {md['llm_value_transfer']['match_score_stats']}")
    print(f"[transfer] m stats: {md['llm_value_transfer']['m_transferred_stats']}")
    print(f"[transfer] saved -> {output_path}")


if __name__ == "__main__":
    main()

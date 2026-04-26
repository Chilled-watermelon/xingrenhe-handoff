#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 2 — 百万级长程语料生成器 (The 1M Context Builder)

目标：
  抽取 100 个多跳测试问题 + 8000-10000 个背景噪音段落
  → 总 Token 数逼近 1,000,000
  → 落盘 .txt 和 .json，严禁在此调用切片器或物理评估器（防 OOM）

输出：
  data/task2_musique_1M_arena.txt      — 百万级混合语料
  data/task2_1M_qa.json               — 100 条问题的 GT 支撑段落

用法：
  python experiments/build_musique_1M_arena.py
  python experiments/build_musique_1M_arena.py --n-questions 100 --n-noise 9000
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

DATA_DIR = PROJECT_ROOT / "data"

# ── defaults ──────────────────────────────────────────────────────────────────
SEED            = 42
N_QUESTIONS     = 100
N_NOISE_MIN     = 8_000
N_NOISE_MAX     = 10_000
TARGET_TOKENS   = 1_000_000
TOKEN_PER_WORD  = 1.35          # rough GPT-2 tokenization estimate
MIN_PARA_WORDS  = 15            # filter trivially short paragraphs


# ── dataset loader (reuse same multi-fallback from sandbox builder) ───────────

def load_musique_validation() -> list:
    from datasets import load_dataset  # type: ignore

    paths_and_configs = [
        ("fladhak/musique",      None,      "validation"),
        ("bdsaglam/musique",     None,      "validation"),
        ("dgslibisey/MuSiQue",   None,      "validation"),
        ("musique",              "default", "validation"),
        ("musique",              None,      "validation"),
    ]
    last_exc: Exception | None = None
    for name, config, split in paths_and_configs:
        try:
            ds = (
                load_dataset(name, config, split=split)
                if config is not None
                else load_dataset(name, split=split)
            )
            print(f"[OK] '{name}' (config={config!r}) → {len(ds)} validation items")
            return list(ds)
        except Exception as exc:
            print(f"[WARN] {name}: {str(exc)[:80]}")
            last_exc = exc
    raise RuntimeError(f"All MuSiQue loading strategies failed. Last: {last_exc}")


def extract_paragraphs(item: dict) -> tuple[list[str], list[str]]:
    supporting, noise = [], []
    for p in item.get("paragraphs", []):
        txt = (p.get("paragraph_text") or "").strip()
        if not txt:
            continue
        (supporting if p.get("is_supporting", False) else noise).append(txt)
    return supporting, noise


def word_count(text: str) -> int:
    return len(text.split())


def est_tokens(texts: list[str]) -> float:
    return sum(word_count(t) for t in texts) * TOKEN_PER_WORD


# ── main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build MuSiQue 1M-token arena corpus (data-gen only, no segmentation)."
    )
    parser.add_argument("--n-questions", type=int, default=N_QUESTIONS,
                        help="Number of test questions to sample (default: 100)")
    parser.add_argument("--n-noise-min", type=int, default=N_NOISE_MIN,
                        help="Minimum noise paragraphs (default: 8000)")
    parser.add_argument("--n-noise-max", type=int, default=N_NOISE_MAX,
                        help="Maximum noise paragraphs (default: 10000)")
    parser.add_argument("--target-tokens", type=int, default=TARGET_TOKENS,
                        help="Approximate token target (default: 1_000_000)")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--out-corpus", type=str,
                        default="data/task2_musique_1M_arena.txt")
    parser.add_argument("--out-qa", type=str,
                        default="data/task2_1M_qa.json")
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_corpus = PROJECT_ROOT / args.out_corpus
    out_qa     = PROJECT_ROOT / args.out_qa

    print("=" * 70)
    print("Task 2 — 百万级语料生成器 (1M Context Builder)")
    print(f"  目标 tokens  : {args.target_tokens:,}")
    print(f"  目标问题数   : {args.n_questions}")
    print(f"  噪音段落范围 : {args.n_noise_min:,} – {args.n_noise_max:,}")
    print("=" * 70)

    # ── load dataset ──────────────────────────────────────────────────────────
    all_items = load_musique_validation()
    rng = random.Random(args.seed)

    # ── select N_QUESTIONS answerable items with ≥2 supporting paragraphs ────
    answerable = [
        it for it in all_items
        if it.get("answerable", True)
        and len([p for p in it.get("paragraphs", []) if p.get("is_supporting")]) >= 2
    ]
    if len(answerable) < args.n_questions:
        # relax: any item with ≥2 supporting
        answerable = [
            it for it in all_items
            if len([p for p in it.get("paragraphs", []) if p.get("is_supporting")]) >= 2
        ]
        print(f"  [relaxed] items with ≥2 supporting: {len(answerable)}")

    rng.shuffle(answerable)
    selected = answerable[: args.n_questions]
    selected_ids = {it["id"] for it in selected}
    print(f"  Questions selected : {len(selected)} / {len(answerable)} candidates")

    # ── build QA ground-truth ─────────────────────────────────────────────────
    qa_items: list[dict] = []
    supporting_corpus: list[str] = []

    hop_distribution: dict[int, int] = {}
    for it in selected:
        sup, _ = extract_paragraphs(it)
        supporting_corpus.extend(sup)
        n_hop = len(sup)
        hop_distribution[n_hop] = hop_distribution.get(n_hop, 0) + 1
        qa_items.append(
            {
                "id": it["id"],
                "question": it["question"],
                "answer": it.get("answer", ""),
                "supporting_paragraph_texts": sup,
                "n_supporting": n_hop,
            }
        )

    # ── collect noise paragraphs from non-selected items ─────────────────────
    noise_pool: list[str] = []
    for it in all_items:
        if it["id"] in selected_ids:
            continue
        sup, others = extract_paragraphs(it)
        for txt in sup + others:
            if word_count(txt) >= MIN_PARA_WORDS:
                noise_pool.append(txt)

    # Deduplicate noise (some paragraphs appear in multiple QA items)
    seen: set[str] = set()
    unique_noise: list[str] = []
    for txt in noise_pool:
        key = txt[:120]
        if key not in seen:
            seen.add(key)
            unique_noise.append(txt)

    rng.shuffle(unique_noise)
    print(f"  Unique noise pool  : {len(unique_noise):,} paragraphs")

    # ── calibrate noise count to approach target_tokens ──────────────────────
    support_tokens  = est_tokens(supporting_corpus)
    tokens_needed   = args.target_tokens - support_tokens
    words_needed    = tokens_needed / TOKEN_PER_WORD

    # Sample 500 paragraphs to estimate average word count
    sample_wc = [word_count(t) for t in unique_noise[:500]]
    avg_noise_wc = sum(sample_wc) / len(sample_wc) if sample_wc else 100.0
    n_noise_needed = int(words_needed / avg_noise_wc)

    n_noise = max(
        args.n_noise_min,
        min(args.n_noise_max, n_noise_needed, len(unique_noise)),
    )
    noise_paragraphs = unique_noise[:n_noise]

    print(f"  Avg noise para wc  : {avg_noise_wc:.1f} words")
    print(f"  n_noise (calibrated): {n_noise:,}")

    # ── assemble and shuffle ──────────────────────────────────────────────────
    all_paragraphs = supporting_corpus + noise_paragraphs
    rng.shuffle(all_paragraphs)

    total_words   = sum(word_count(p) for p in all_paragraphs)
    total_tokens  = total_words * TOKEN_PER_WORD
    total_chars   = sum(len(p) for p in all_paragraphs)

    corpus_text = "\n\n".join(all_paragraphs)

    # ── save ──────────────────────────────────────────────────────────────────
    out_corpus.write_text(corpus_text, encoding="utf-8")
    out_qa.write_text(json.dumps(qa_items, ensure_ascii=False, indent=2), encoding="utf-8")

    corpus_mb = out_corpus.stat().st_size / (1024 * 1024)

    # ── report ────────────────────────────────────────────────────────────────
    print()
    print("=" * 70)
    print("✅  百万级语料生成完成！")
    print(f"  Corpus file        : {out_corpus}  ({corpus_mb:.1f} MB)")
    print(f"  QA file            : {out_qa}")
    print(f"  Questions          : {len(qa_items)}")
    print(f"  Supporting paras   : {len(supporting_corpus)}")
    print(f"  Noise paragraphs   : {len(noise_paragraphs):,}")
    print(f"  Total paragraphs   : {len(all_paragraphs):,}")
    print(f"  Total words        : {total_words:,}")
    print(f"  Estimated tokens   : {total_tokens:,.0f}  (target: {args.target_tokens:,})")
    print(f"  Token coverage     : {total_tokens / args.target_tokens * 100:.1f}%")
    print()
    print("  Hop distribution:")
    for hop, count in sorted(hop_distribution.items()):
        print(f"    {hop}-hop questions : {count}")
    print()
    print("⚠️   严禁在此时调用切片器或物理评估器进行全量计算（防 OOM）！")
    print("    下一步：等待 GPU/分布式基础设施就绪后，再启动 run_task2_1M.py")
    print("=" * 70)

    # ── save build manifest ───────────────────────────────────────────────────
    manifest = {
        "task": "task2_1M_arena",
        "corpus_path": str(out_corpus),
        "qa_path": str(out_qa),
        "n_questions": len(qa_items),
        "n_supporting_paragraphs": len(supporting_corpus),
        "n_noise_paragraphs": len(noise_paragraphs),
        "n_total_paragraphs": len(all_paragraphs),
        "total_words": total_words,
        "estimated_tokens": round(total_tokens),
        "target_tokens": args.target_tokens,
        "token_coverage_pct": round(total_tokens / args.target_tokens * 100, 2),
        "corpus_size_mb": round(corpus_mb, 2),
        "seed": args.seed,
        "hop_distribution": hop_distribution,
    }
    manifest_path = DATA_DIR / "task2_1M_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  Manifest saved     : {manifest_path}")


if __name__ == "__main__":
    main()

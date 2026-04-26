#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 2 Stage 1 - Step 1: Build MuSiQue 50k Micro-Universe Sandbox

Samples 10 answerable questions + supporting paragraphs + ~400 noise paragraphs.
Saves:
  data/task2_musique_sandbox_50k.txt  — shuffled ~50k-token corpus
  data/task2_sandbox_qa.json          — 10 QA items with ground-truth supporting texts
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

DATA_DIR = PROJECT_ROOT / "data"

SEED = 42
N_QUESTIONS = 10
N_NOISE_TARGET = 400
MIN_PARA_WORDS = 15          # filter trivially short paragraphs
TOKEN_PER_WORD = 1.35        # rough token estimate


def load_musique() -> list:
    """Try multiple loading strategies for MuSiQue validation set."""
    from datasets import load_dataset  # type: ignore

    # Ordered by preference: most complete mirrors first
    # All have the same schema: paragraphs[{idx, is_supporting, paragraph_text, title}]
    paths_and_configs = [
        ("fladhak/musique", None, "validation"),
        ("bdsaglam/musique", None, "validation"),
        ("dgslibisey/MuSiQue", None, "validation"),
        ("musique", "default", "validation"),
        ("musique", None, "validation"),
    ]
    last_exc: Exception | None = None
    for name, config, split in paths_and_configs:
        try:
            if config is not None:
                ds = load_dataset(name, config, split=split)
            else:
                ds = load_dataset(name, split=split)
            print(f"[OK] Loaded '{name}' (config={config!r}, split={split!r}) -> {len(ds)} items")
            return list(ds)
        except Exception as exc:
            print(f"[WARN] {name}/{config}/{split}: {str(exc)[:80]}")
            last_exc = exc
    raise RuntimeError(f"All MuSiQue loading strategies failed. Last error: {last_exc}")


def extract_paragraphs(item: dict) -> tuple[list[str], list[str]]:
    """Return (supporting_texts, all_para_texts) for one QA item."""
    paragraphs = item.get("paragraphs", [])
    supporting, others = [], []
    for p in paragraphs:
        txt = (p.get("paragraph_text") or "").strip()
        if not txt:
            continue
        if p.get("is_supporting", False):
            supporting.append(txt)
        else:
            others.append(txt)
    return supporting, others


def word_count(text: str) -> int:
    return len(text.split())


def est_tokens(texts: list[str]) -> float:
    return sum(word_count(t) for t in texts) * TOKEN_PER_WORD


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("Task 2 Step 1: Building MuSiQue 50k Micro-Universe Sandbox")
    print("=" * 60)

    try:
        from datasets import load_dataset  # noqa: F401  just check import
    except ImportError:
        raise ImportError("请先安装: pip install datasets")

    all_items = load_musique()

    rng = random.Random(SEED)

    # ── Step A: select 10 answerable questions with ≥2 supporting paragraphs ──
    answerable = []
    for item in all_items:
        sup, _ = extract_paragraphs(item)
        answerable_flag = item.get("answerable", True)
        if len(sup) >= 2 and answerable_flag:
            answerable.append(item)

    print(f"Answerable items with ≥2 supporting paragraphs: {len(answerable)}")
    if len(answerable) < N_QUESTIONS:
        # Relax: any item with ≥2 supporting
        answerable = []
        for item in all_items:
            sup, _ = extract_paragraphs(item)
            if len(sup) >= 2:
                answerable.append(item)
        print(f"  [relaxed] items with ≥2 supporting: {len(answerable)}")

    rng.shuffle(answerable)
    selected = answerable[:N_QUESTIONS]
    selected_ids = {item["id"] for item in selected}

    # ── Step B: collect noise paragraphs from NON-selected items ──
    noise_pool: list[str] = []
    for item in all_items:
        if item["id"] in selected_ids:
            continue
        sup, others = extract_paragraphs(item)
        for txt in sup + others:
            if word_count(txt) >= MIN_PARA_WORDS:
                noise_pool.append(txt)

    rng.shuffle(noise_pool)
    print(f"Noise pool: {len(noise_pool)} paragraphs, sampling {N_NOISE_TARGET}")

    # ── Step C: build QA ground-truth JSON ──
    qa_items: list[dict] = []
    supporting_corpus: list[str] = []

    for qa in selected:
        sup, _ = extract_paragraphs(qa)
        supporting_corpus.extend(sup)
        qa_items.append(
            {
                "id": qa["id"],
                "question": qa["question"],
                "answer": qa.get("answer", ""),
                "supporting_paragraph_texts": sup,
                "n_supporting": len(sup),
            }
        )

    # ── Step D: build corpus & calibrate noise count for ~50k tokens ──
    support_tokens = est_tokens(supporting_corpus)
    tokens_needed = 50_000 - support_tokens
    words_needed = tokens_needed / TOKEN_PER_WORD
    avg_noise_words = (
        sum(word_count(t) for t in noise_pool[:200]) / min(200, len(noise_pool))
        if noise_pool
        else 100
    )
    n_noise = min(
        N_NOISE_TARGET,
        len(noise_pool),
        max(100, int(words_needed / avg_noise_words) + 20),
    )

    noise_paragraphs = noise_pool[:n_noise]

    all_paragraphs = supporting_corpus + noise_paragraphs
    rng.shuffle(all_paragraphs)

    total_words = sum(word_count(p) for p in all_paragraphs)
    estimated_tokens = total_words * TOKEN_PER_WORD

    corpus_text = "\n\n".join(all_paragraphs)

    # ── Step E: save ──
    sandbox_path = DATA_DIR / "task2_musique_sandbox_50k.txt"
    sandbox_path.write_text(corpus_text, encoding="utf-8")

    qa_path = DATA_DIR / "task2_sandbox_qa.json"
    qa_path.write_text(json.dumps(qa_items, ensure_ascii=False, indent=2), encoding="utf-8")

    print()
    print("=" * 60)
    print("Sandbox built successfully!")
    print(f"  Questions selected    : {len(qa_items)}")
    print(f"  Supporting paragraphs : {len(supporting_corpus)}")
    print(f"  Noise paragraphs      : {len(noise_paragraphs)}")
    print(f"  Total paragraphs      : {len(all_paragraphs)}")
    print(f"  Total words           : {total_words:,}")
    print(f"  Estimated tokens      : {estimated_tokens:,.0f}")
    print(f"  Corpus file           : {sandbox_path} ({sandbox_path.stat().st_size/1024:.1f} KB)")
    print(f"  QA file               : {qa_path}")
    print()
    print("Questions summary:")
    for i, qa in enumerate(qa_items):
        print(f"  Q{i+1:02d} [{qa['n_supporting']} hops] {qa['question'][:75]}...")


if __name__ == "__main__":
    main()

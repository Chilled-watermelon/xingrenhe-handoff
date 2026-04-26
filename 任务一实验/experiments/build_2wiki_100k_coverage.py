#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a support-complete hotpot-style multi-hop QA coverage corpus around ~100k tokens.

Default outputs target 2Wiki, but the same script also works for HotpotQA-style
datasets that expose:
  - question / answer / type
  - supporting_facts.title
  - context.title / context.sentences
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List, Tuple

from datasets import load_dataset  # type: ignore


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

DEFAULT_DATASET = "framolfese/2WikiMultihopQA"
DEFAULT_CONFIG: str | None = None
DEFAULT_SPLIT = "validation"
DEFAULT_TARGET_TOKENS = 100_000
DEFAULT_NUM_QUESTIONS = 100
TOKEN_PER_WORD = 1.35
SEED = 42


def normalize_title(title: str) -> str:
    return " ".join(str(title).strip().split()).lower()


def paragraph_from_context(title: str, sentences: List[str]) -> str:
    sent_text = " ".join(str(s).strip() for s in sentences if str(s).strip()).strip()
    if not sent_text:
        return ""
    title = " ".join(str(title).strip().split())
    return f"{title}. {sent_text}" if title else sent_text


def extract_context_paragraphs(item: dict) -> List[Tuple[str, str]]:
    context = item.get("context", {})
    titles = context.get("title", []) if isinstance(context, dict) else []
    sentences = context.get("sentences", []) if isinstance(context, dict) else []
    pairs: List[Tuple[str, str]] = []
    for title, sent_list in zip(titles, sentences):
        para = paragraph_from_context(str(title), list(sent_list))
        if para:
            pairs.append((str(title), para))
    return pairs


def extract_support_paragraphs(item: dict) -> List[str]:
    support = item.get("supporting_facts", {})
    support_titles = support.get("title", []) if isinstance(support, dict) else []
    wanted = {normalize_title(t) for t in support_titles if str(t).strip()}
    if not wanted:
        return []

    support_paragraphs: List[str] = []
    seen: set[str] = set()
    for title, para in extract_context_paragraphs(item):
        norm = normalize_title(title)
        if norm in wanted and para not in seen:
            seen.add(para)
            support_paragraphs.append(para)
    return support_paragraphs


def word_count(text: str) -> int:
    return len(text.split())


def main() -> None:
    parser = argparse.ArgumentParser(description="Build hotpot-style 100k coverage corpus.")
    parser.add_argument("--dataset", type=str, default=DEFAULT_DATASET)
    parser.add_argument("--config", type=str, default=DEFAULT_CONFIG)
    parser.add_argument("--split", type=str, default=DEFAULT_SPLIT)
    parser.add_argument("--num-questions", type=int, default=DEFAULT_NUM_QUESTIONS)
    parser.add_argument("--target-tokens", type=int, default=DEFAULT_TARGET_TOKENS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument(
        "--out-corpus",
        type=str,
        default="data/task2_2wiki_100k_coverage_arena.txt",
    )
    parser.add_argument(
        "--out-qa",
        type=str,
        default="data/task2_2wiki_100k_coverage_qa.json",
    )
    parser.add_argument(
        "--out-manifest",
        type=str,
        default="data/task2_2wiki_100k_coverage_manifest.json",
    )
    args = parser.parse_args()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_corpus = PROJECT_ROOT / args.out_corpus
    out_qa = PROJECT_ROOT / args.out_qa
    out_manifest = PROJECT_ROOT / args.out_manifest

    print("=" * 72)
    print("Task 2 — Multi-hop 100k Coverage Builder")
    print(f"  dataset       : {args.dataset}")
    print(f"  config        : {args.config or '<none>'}")
    print(f"  split         : {args.split}")
    print(f"  target tokens : {args.target_tokens:,}")
    print(f"  questions     : {args.num_questions}")
    print("=" * 72)

    rng = random.Random(args.seed)
    if args.config:
        all_items = list(load_dataset(args.dataset, args.config, split=args.split))
    else:
        all_items = list(load_dataset(args.dataset, split=args.split))
    print(f"[OK] loaded {len(all_items):,} rows")

    valid_items: List[dict] = []
    for item in all_items:
        support_paragraphs = extract_support_paragraphs(item)
        if len(support_paragraphs) >= 2:
            valid_items.append(item)

    if len(valid_items) < args.num_questions:
        raise RuntimeError(
            f"Not enough valid items with >=2 support paragraphs: {len(valid_items)}"
        )

    rng.shuffle(valid_items)
    selected = valid_items[: args.num_questions]
    selected_ids = {str(item["id"]) for item in selected}

    qa_items: List[Dict[str, object]] = []
    support_corpus: List[str] = []
    support_seen: set[str] = set()
    support_title_hist: Dict[int, int] = {}

    for item in selected:
        support_paragraphs = extract_support_paragraphs(item)
        n_support = len(support_paragraphs)
        support_title_hist[n_support] = support_title_hist.get(n_support, 0) + 1
        for para in support_paragraphs:
            if para not in support_seen:
                support_seen.add(para)
                support_corpus.append(para)
        qa_items.append(
            {
                "id": str(item["id"]),
                "question": item["question"],
                "answer": item.get("answer", ""),
                "type": item.get("type", ""),
                "supporting_paragraph_texts": support_paragraphs,
                "n_supporting": n_support,
            }
        )

    noise_pool: List[str] = []
    noise_seen: set[str] = set(support_seen)
    for item in all_items:
        for _, para in extract_context_paragraphs(item):
            if para in noise_seen:
                continue
            if str(item["id"]) in selected_ids and para in extract_support_paragraphs(item):
                continue
            noise_seen.add(para)
            noise_pool.append(para)

    rng.shuffle(noise_pool)

    target_words = int(args.target_tokens / TOKEN_PER_WORD)
    selected_paragraphs = list(support_corpus)
    total_words = sum(word_count(p) for p in selected_paragraphs)
    noise_count = 0
    for para in noise_pool:
        if total_words >= target_words:
            break
        selected_paragraphs.append(para)
        total_words += word_count(para)
        noise_count += 1

    rng.shuffle(selected_paragraphs)
    corpus_text = "\n\n".join(selected_paragraphs)

    out_corpus.write_text(corpus_text, encoding="utf-8")
    out_qa.write_text(json.dumps(qa_items, ensure_ascii=False, indent=2), encoding="utf-8")

    manifest = {
        "dataset": args.dataset,
        "config": args.config,
        "split": args.split,
        "target_tokens": args.target_tokens,
        "target_words": target_words,
        "selected_words": total_words,
        "questions": len(qa_items),
        "unique_support_paragraphs": len(support_corpus),
        "noise_paragraphs": noise_count,
        "total_paragraphs": len(selected_paragraphs),
        "seed": args.seed,
        "support_title_hist": support_title_hist,
    }
    out_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print()
    print("[DONE] multi-hop coverage corpus built")
    print(f"  corpus   : {out_corpus}")
    print(f"  qa       : {out_qa}")
    print(f"  manifest : {out_manifest}")
    print(f"  support paragraphs : {len(support_corpus)}")
    print(f"  noise paragraphs   : {noise_count}")
    print(f"  total paragraphs   : {len(selected_paragraphs)}")
    print(f"  selected words     : {total_words:,}")


if __name__ == "__main__":
    main()

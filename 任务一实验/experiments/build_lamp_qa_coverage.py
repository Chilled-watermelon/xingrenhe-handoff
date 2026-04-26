#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a support-complete LaMP-QA retrieval arena around ~100k tokens.

Outputs:
  - arena text corpus
  - qa json with supporting_paragraph_texts
  - manifest json
"""

from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path
from typing import Dict, List

from datasets import load_dataset  # type: ignore


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = "alireza7/LaMP-QA"
DEFAULT_CONFIG = "Society_and_Culture"
DEFAULT_SPLIT = "train"
DEFAULT_NUM_QUESTIONS = 100
DEFAULT_TARGET_TOKENS = 100_000
TOKEN_PER_WORD = 1.35
SEED = 42


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", str(text).strip())


def normalize_key(text: str) -> str:
    return normalize_text(text).lower()


def word_count(text: str) -> int:
    return len(normalize_text(text).split())


def split_sentences(text: str) -> List[str]:
    text = normalize_text(text)
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]


def narrative_chunks(text: str, window: int = 2) -> List[str]:
    sents = split_sentences(text)
    if not sents:
        return []
    if len(sents) <= window:
        return [" ".join(sents)]
    chunks: List[str] = []
    for i in range(0, len(sents), window):
        chunk = " ".join(sents[i : i + window]).strip()
        if chunk:
            chunks.append(chunk)
    return chunks


def extract_profile_texts(item: dict) -> List[str]:
    texts: List[str] = []
    for entry in item.get("profile", []):
        text = normalize_text(entry.get("text", ""))
        if text:
            texts.append(text)
    return texts


def extract_candidate_contexts(item: dict) -> List[str]:
    contexts: List[str] = []
    seen: set[str] = set()

    for text in extract_profile_texts(item):
        key = normalize_key(text)
        if key not in seen:
            seen.add(key)
            contexts.append(text)

    narrative = normalize_text(item.get("narrative", ""))
    if narrative:
        for chunk in narrative_chunks(narrative):
            key = normalize_key(chunk)
            if key not in seen:
                seen.add(key)
                contexts.append(chunk)
    return contexts


def overlap_score(evidence: str, candidate: str) -> int:
    ev_tokens = set(re.findall(r"\w+", evidence.lower()))
    cand_tokens = set(re.findall(r"\w+", candidate.lower()))
    if not ev_tokens or not cand_tokens:
        return 0
    return len(ev_tokens & cand_tokens)


def extract_support_paragraphs(item: dict) -> List[str]:
    supports: List[str] = []
    seen: set[str] = set()
    candidates = extract_candidate_contexts(item)
    candidate_keys = [normalize_key(c) for c in candidates]

    for aspect in item.get("rubric_aspects", []):
        evidence = normalize_text(aspect.get("evidence", ""))
        if not evidence:
            continue
        ev_key = normalize_key(evidence)
        chosen = ""
        for candidate, cand_key in zip(candidates, candidate_keys):
            if ev_key and ev_key in cand_key:
                chosen = candidate
                break
        if not chosen:
            scored = sorted(
                ((overlap_score(evidence, candidate), candidate) for candidate in candidates),
                key=lambda x: x[0],
                reverse=True,
            )
            if scored and scored[0][0] >= 4:
                chosen = scored[0][1]
        if chosen:
            key = normalize_key(chosen)
            if key not in seen:
                seen.add(key)
                supports.append(chosen)

    if not supports:
        narrative = normalize_text(item.get("narrative", ""))
        if narrative:
            supports.append(narrative)
        else:
            profile_texts = extract_profile_texts(item)
            if profile_texts:
                supports.append(profile_texts[0])

    return supports


def main() -> None:
    parser = argparse.ArgumentParser(description="Build LaMP-QA retrieval coverage corpus.")
    parser.add_argument("--dataset", type=str, default=DEFAULT_DATASET)
    parser.add_argument("--config", type=str, default=DEFAULT_CONFIG)
    parser.add_argument("--split", type=str, default=DEFAULT_SPLIT)
    parser.add_argument("--num-questions", type=int, default=DEFAULT_NUM_QUESTIONS)
    parser.add_argument("--target-tokens", type=int, default=DEFAULT_TARGET_TOKENS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument(
        "--out-corpus",
        type=str,
        default="data/lamp_qa_sc_100k_arena.txt",
    )
    parser.add_argument(
        "--out-qa",
        type=str,
        default="data/lamp_qa_sc_100k_qa.json",
    )
    parser.add_argument(
        "--out-manifest",
        type=str,
        default="data/lamp_qa_sc_100k_manifest.json",
    )
    args = parser.parse_args()

    out_corpus = PROJECT_ROOT / args.out_corpus
    out_qa = PROJECT_ROOT / args.out_qa
    out_manifest = PROJECT_ROOT / args.out_manifest
    out_corpus.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 72)
    print("LaMP-QA Retrieval Coverage Builder")
    print(f"  dataset       : {args.dataset}")
    print(f"  config        : {args.config}")
    print(f"  split         : {args.split}")
    print(f"  target tokens : {args.target_tokens:,}")
    print(f"  questions     : {args.num_questions}")
    print("=" * 72)

    rng = random.Random(args.seed)
    all_items = list(load_dataset(args.dataset, args.config, split=args.split))
    print(f"[OK] loaded {len(all_items):,} rows")

    valid_items: List[dict] = []
    for item in all_items:
        if extract_support_paragraphs(item):
            valid_items.append(item)

    if len(valid_items) < args.num_questions:
        raise RuntimeError(f"Not enough valid items: {len(valid_items)}")

    rng.shuffle(valid_items)
    selected = valid_items[: args.num_questions]
    selected_ids = {str(item["id"]) for item in selected}

    qa_items: List[Dict[str, object]] = []
    support_corpus: List[str] = []
    support_seen: set[str] = set()
    support_hist: Dict[int, int] = {}

    selected_support_lookup: Dict[str, set[str]] = {}
    for item in selected:
        item_id = str(item["id"])
        support_paragraphs = extract_support_paragraphs(item)
        selected_support_lookup[item_id] = {normalize_key(x) for x in support_paragraphs}
        n_support = len(support_paragraphs)
        support_hist[n_support] = support_hist.get(n_support, 0) + 1
        for para in support_paragraphs:
            key = normalize_key(para)
            if key not in support_seen:
                support_seen.add(key)
                support_corpus.append(para)
        qa_items.append(
            {
                "id": item_id,
                "question": normalize_text(item.get("question", "")),
                "answer": "",
                "category": item.get("category", ""),
                "config": args.config,
                "supporting_paragraph_texts": support_paragraphs,
                "n_supporting": n_support,
            }
        )

    noise_pool: List[str] = []
    noise_seen: set[str] = set(support_seen)
    for item in all_items:
        item_id = str(item["id"])
        supports = selected_support_lookup.get(item_id, set())
        for para in extract_candidate_contexts(item):
            key = normalize_key(para)
            if key in noise_seen:
                continue
            if item_id in selected_ids and key in supports:
                continue
            noise_seen.add(key)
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
    out_corpus.write_text("\n\n".join(selected_paragraphs), encoding="utf-8")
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
        "support_hist": support_hist,
    }
    out_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print()
    print("[DONE] LaMP-QA coverage corpus built")
    print(f"  corpus   : {out_corpus}")
    print(f"  qa       : {out_qa}")
    print(f"  manifest : {out_manifest}")
    print(f"  support paragraphs : {len(support_corpus)}")
    print(f"  noise paragraphs   : {noise_count}")
    print(f"  total paragraphs   : {len(selected_paragraphs)}")
    print(f"  selected words     : {total_words:,}")


if __name__ == "__main__":
    main()

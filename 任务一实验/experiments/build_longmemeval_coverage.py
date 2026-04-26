#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a session-level LongMemEval retrieval arena around ~100k tokens.
"""

from __future__ import annotations

import argparse
import json
import random
import re
from pathlib import Path
from typing import Dict, List


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = "data/longmemeval_s_cleaned.json"
DEFAULT_NUM_QUESTIONS = 100
DEFAULT_TARGET_TOKENS = 100_000
TOKEN_PER_WORD = 1.35
SEED = 42


def normalize_text(text: str) -> str:
    return " ".join(str(text).strip().split())


def word_count(text: str) -> int:
    return len(normalize_text(text).split())


def trim_to_words(text: str, max_words: int = 80) -> str:
    words = normalize_text(text).split()
    if len(words) <= max_words:
        return " ".join(words)
    return " ".join(words[:max_words]).strip()


def session_to_text(session: List[dict]) -> str:
    turns: List[str] = []
    for turn in session:
        role = normalize_text(turn.get("role", ""))
        content = normalize_text(turn.get("content", ""))
        if content:
            prefix = f"{role}: " if role else ""
            turns.append(f"{prefix}{content}")
    return "\n".join(turns).strip()


def turn_to_text(turn: dict) -> str:
    role = normalize_text(turn.get("role", ""))
    content = normalize_text(turn.get("content", ""))
    if not content:
        return ""
    prefix = f"{role}: " if role else ""
    return f"{prefix}{content}"


def overlap_score(text: str, query: str) -> int:
    text_words = set(normalize_text(text).lower().split())
    query_words = set(normalize_text(query).lower().split())
    return len(text_words & query_words)


def extract_relevant_sentences(content: str, question: str, answer: str) -> str:
    text = normalize_text(content)
    if not text:
        return ""
    sentences = [
        normalize_text(part)
        for part in re.split(r"(?<=[.!?])\s+|\n+|(?<=:)\s+", text)
        if normalize_text(part)
    ]
    if not sentences:
        return trim_to_words(text)

    answer_low = normalize_text(answer).lower()
    query = f"{question} {answer}".strip()

    answer_hits = [sent for sent in sentences if answer_low and answer_low in sent.lower()]
    if answer_hits:
        return trim_to_words(" ".join(answer_hits[:2]).strip())

    scored = sorted(
        ((overlap_score(sent, query), sent) for sent in sentences),
        key=lambda item: (item[0], len(item[1])),
        reverse=True,
    )
    best = [sent for score, sent in scored[:2] if score > 0]
    chosen = " ".join(best).strip() if best else sentences[0]
    return trim_to_words(chosen)


def extract_support_snippets(
    session: List[dict],
    question: str,
    answer: str,
    window_radius: int = 1,
) -> List[str]:
    snippets: List[str] = []
    seen: set[str] = set()
    answer_turn_idxs = [idx for idx, turn in enumerate(session) if turn.get("has_answer")]
    user_answer_turn_idxs = [
        idx
        for idx in answer_turn_idxs
        if normalize_text(session[idx].get("role", "")).lower() == "user"
    ]

    if answer_turn_idxs:
        selected_turn_idxs = user_answer_turn_idxs or answer_turn_idxs
        for idx in selected_turn_idxs:
            turn = session[idx]
            role = normalize_text(turn.get("role", ""))
            content = extract_relevant_sentences(str(turn.get("content", "")), question, answer)
            prefix = f"{role}: " if role else ""
            snippet = trim_to_words(f"{prefix}{content}".strip())
            key = normalize_text(snippet)
            if snippet and key not in seen:
                seen.add(key)
                snippets.append(snippet)
        return snippets

    query = f"{question} {answer}".strip()
    scored: List[tuple[int, str]] = []
    for idx in range(len(session)):
        start = max(0, idx - window_radius)
        end = min(len(session), idx + window_radius + 1)
        snippet = "\n".join(
            text for text in (turn_to_text(turn) for turn in session[start:end]) if text
        ).strip()
        if snippet:
            compact = trim_to_words(extract_relevant_sentences(snippet, question, answer))
            scored.append((overlap_score(compact, query), compact))

    scored.sort(key=lambda item: (item[0], len(item[1])), reverse=True)
    for _, snippet in scored[:2]:
        key = normalize_text(snippet)
        if key not in seen:
            seen.add(key)
            snippets.append(snippet)
    return snippets


def main() -> None:
    parser = argparse.ArgumentParser(description="Build LongMemEval session retrieval coverage corpus.")
    parser.add_argument("--input-json", type=str, default=DEFAULT_INPUT)
    parser.add_argument("--num-questions", type=int, default=DEFAULT_NUM_QUESTIONS)
    parser.add_argument("--target-tokens", type=int, default=DEFAULT_TARGET_TOKENS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--out-corpus", type=str, default="data/longmemeval_s_100k_arena.txt")
    parser.add_argument("--out-qa", type=str, default="data/longmemeval_s_100k_qa.json")
    parser.add_argument("--out-manifest", type=str, default="data/longmemeval_s_100k_manifest.json")
    args = parser.parse_args()

    input_path = PROJECT_ROOT / args.input_json
    out_corpus = PROJECT_ROOT / args.out_corpus
    out_qa = PROJECT_ROOT / args.out_qa
    out_manifest = PROJECT_ROOT / args.out_manifest
    out_corpus.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 72)
    print("LongMemEval Retrieval Coverage Builder")
    print(f"  input         : {input_path}")
    print(f"  target tokens : {args.target_tokens:,}")
    print(f"  questions     : {args.num_questions}")
    print("=" * 72)

    with input_path.open("r", encoding="utf-8") as f:
        all_items = json.load(f)
    print(f"[OK] loaded {len(all_items):,} rows")

    valid_items = [item for item in all_items if item.get("answer_session_ids")]
    if len(valid_items) < args.num_questions:
        raise RuntimeError(f"Not enough valid items with answer_session_ids: {len(valid_items)}")

    rng = random.Random(args.seed)
    rng.shuffle(valid_items)
    selected = valid_items[: args.num_questions]
    selected_ids = {str(item["question_id"]) for item in selected}

    qa_items: List[Dict[str, object]] = []
    support_corpus: List[str] = []
    support_seen: set[str] = set()
    support_hist: Dict[int, int] = {}
    selected_support_lookup: Dict[str, set[str]] = {}

    for item in selected:
        qid = str(item["question_id"])
        answer_ids = set(item.get("answer_session_ids", []))
        support_texts: List[str] = []
        question = normalize_text(item.get("question", ""))
        answer = normalize_text(item.get("answer", ""))
        for sess_id, session in zip(item.get("haystack_session_ids", []), item.get("haystack_sessions", [])):
            if sess_id not in answer_ids:
                continue
            support_texts.extend(extract_support_snippets(session, question, answer))
        if not support_texts:
            continue

        selected_support_lookup[qid] = {" ".join(x.split()) for x in support_texts}
        support_hist[len(support_texts)] = support_hist.get(len(support_texts), 0) + 1

        for text in support_texts:
            key = " ".join(text.split())
            if key not in support_seen:
                support_seen.add(key)
                support_corpus.append(text)

        qa_items.append(
            {
                "id": qid,
                "question": question,
                "answer": answer,
                "question_type": item.get("question_type", ""),
                "question_date": item.get("question_date", ""),
                "supporting_paragraph_texts": support_texts,
                "n_supporting": len(support_texts),
            }
        )

    noise_pool: List[str] = []
    noise_seen = set(support_seen)
    for item in all_items:
        qid = str(item["question_id"])
        selected_supports = selected_support_lookup.get(qid, set())
        for session in item.get("haystack_sessions", []):
            text = session_to_text(session)
            key = " ".join(text.split())
            if not text or key in noise_seen:
                continue
            if qid in selected_ids and key in selected_supports:
                continue
            noise_seen.add(key)
            noise_pool.append(text)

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
        "source_file": args.input_json,
        "target_tokens": args.target_tokens,
        "target_words": target_words,
        "selected_words": total_words,
        "questions": len(qa_items),
        "unique_support_sessions": len(support_corpus),
        "noise_sessions": noise_count,
        "total_sessions": len(selected_paragraphs),
        "seed": args.seed,
        "support_hist": support_hist,
    }
    out_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    print()
    print("[DONE] LongMemEval coverage corpus built")
    print(f"  corpus   : {out_corpus}")
    print(f"  qa       : {out_qa}")
    print(f"  manifest : {out_manifest}")
    print(f"  support sessions : {len(support_corpus)}")
    print(f"  noise sessions   : {noise_count}")
    print(f"  total sessions   : {len(selected_paragraphs)}")
    print(f"  selected words   : {total_words:,}")


if __name__ == "__main__":
    main()

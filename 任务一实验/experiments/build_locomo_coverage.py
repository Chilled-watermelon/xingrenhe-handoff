#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a session-level LoCoMo retrieval arena around ~100k tokens.
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Dict, List


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = "data/locomo10.json"
DEFAULT_NUM_QUESTIONS = 100
DEFAULT_TARGET_TOKENS = 100_000
TOKEN_PER_WORD = 1.35
SEED = 42


def normalize_text(text: str) -> str:
    return " ".join(str(text).strip().split())


def word_count(text: str) -> int:
    return len(normalize_text(text).split())


def session_to_text(session: List[dict]) -> str:
    lines: List[str] = []
    for turn in session:
        speaker = normalize_text(turn.get("speaker", ""))
        dia_id = normalize_text(turn.get("dia_id", ""))
        text = normalize_text(turn.get("text", ""))
        if text:
            prefix = f"{speaker} {dia_id}".strip()
            lines.append(f"{prefix}: {text}" if prefix else text)
    return "\n".join(lines).strip()


def turn_to_text(turn: dict) -> str:
    speaker = normalize_text(turn.get("speaker", ""))
    dia_id = normalize_text(turn.get("dia_id", ""))
    text = normalize_text(turn.get("text", ""))
    if not text:
        return ""
    prefix = f"{speaker} {dia_id}".strip()
    return f"{prefix}: {text}" if prefix else text


def evidence_to_session_key(evidence_id: str) -> str | None:
    prefix = str(evidence_id).split(":")[0].strip()
    if prefix.startswith("D") and prefix[1:].isdigit():
        return f"session_{int(prefix[1:])}"
    return None


def evidence_session_keys(evidence_ids: List[str]) -> set[str]:
    out = set()
    for item in evidence_ids:
        session_key = evidence_to_session_key(item)
        if session_key:
            out.add(session_key)
    return out


def extract_support_snippets(
    conv_sessions: Dict[str, List[dict]],
    evidence_ids: List[str],
    window_radius: int = 1,
) -> List[str]:
    snippets: List[str] = []
    seen: set[str] = set()
    for evidence_id in evidence_ids:
        session_key = evidence_to_session_key(evidence_id)
        session = conv_sessions.get(session_key or "", [])
        if not isinstance(session, list) or not session:
            continue
        turn_idx = None
        for idx, turn in enumerate(session):
            if normalize_text(turn.get("dia_id", "")) == normalize_text(evidence_id):
                turn_idx = idx
                break
        if turn_idx is None:
            continue
        start = max(0, turn_idx - window_radius)
        end = min(len(session), turn_idx + window_radius + 1)
        snippet = "\n".join(
            text for text in (turn_to_text(turn) for turn in session[start:end]) if text
        ).strip()
        key = normalize_text(snippet)
        if snippet and key not in seen:
            seen.add(key)
            snippets.append(snippet)
    return snippets


def main() -> None:
    parser = argparse.ArgumentParser(description="Build LoCoMo retrieval coverage corpus.")
    parser.add_argument("--input-json", type=str, default=DEFAULT_INPUT)
    parser.add_argument("--num-questions", type=int, default=DEFAULT_NUM_QUESTIONS)
    parser.add_argument("--target-tokens", type=int, default=DEFAULT_TARGET_TOKENS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--out-corpus", type=str, default="data/locomo_100k_arena.txt")
    parser.add_argument("--out-qa", type=str, default="data/locomo_100k_qa.json")
    parser.add_argument("--out-manifest", type=str, default="data/locomo_100k_manifest.json")
    args = parser.parse_args()

    input_path = PROJECT_ROOT / args.input_json
    out_corpus = PROJECT_ROOT / args.out_corpus
    out_qa = PROJECT_ROOT / args.out_qa
    out_manifest = PROJECT_ROOT / args.out_manifest
    out_corpus.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 72)
    print("LoCoMo Retrieval Coverage Builder")
    print(f"  input         : {input_path}")
    print(f"  target tokens : {args.target_tokens:,}")
    print(f"  questions     : {args.num_questions}")
    print("=" * 72)

    with input_path.open("r", encoding="utf-8") as f:
        conversations = json.load(f)
    print(f"[OK] loaded {len(conversations):,} conversations")

    flat_questions: List[dict] = []
    for conv in conversations:
        qa_list = conv.get("qa", [])
        for idx, qa in enumerate(qa_list):
            if qa.get("evidence"):
                flat_questions.append(
                    {
                        "conv": conv,
                        "qa": qa,
                        "qid": f"{conv.get('sample_id', 'conv')}__{idx}",
                    }
                )

    if len(flat_questions) < args.num_questions:
        raise RuntimeError(f"Not enough valid LoCoMo questions: {len(flat_questions)}")

    rng = random.Random(args.seed)
    rng.shuffle(flat_questions)
    selected = flat_questions[: args.num_questions]
    selected_ids = {item["qid"] for item in selected}

    qa_items: List[Dict[str, object]] = []
    support_corpus: List[str] = []
    support_seen: set[str] = set()
    support_hist: Dict[int, int] = {}
    selected_support_lookup: Dict[str, set[str]] = {}

    for item in selected:
        conv = item["conv"]
        qa = item["qa"]
        qid = item["qid"]
        conv_sessions = conv.get("conversation", {})
        wanted_sessions = evidence_session_keys(qa.get("evidence", []))
        support_texts = extract_support_snippets(conv_sessions, qa.get("evidence", []))
        support_sessions: List[str] = []
        for sess_key in sorted(wanted_sessions, key=lambda x: int(x.split("_")[1])):
            session = conv_sessions.get(sess_key, [])
            if isinstance(session, list):
                text = session_to_text(session)
                if text:
                    support_sessions.append(text)
        if not support_texts:
            continue

        selected_support_lookup[qid] = {" ".join(x.split()) for x in support_texts}
        support_hist[len(support_texts)] = support_hist.get(len(support_texts), 0) + 1

        for text in support_sessions:
            key = " ".join(text.split())
            if key not in support_seen:
                support_seen.add(key)
                support_corpus.append(text)

        qa_items.append(
            {
                "id": qid,
                "question": normalize_text(qa.get("question", "")),
                "answer": normalize_text(qa.get("answer", "")),
                "category": qa.get("category", ""),
                "supporting_paragraph_texts": support_texts,
                "n_supporting": len(support_texts),
                "evidence": qa.get("evidence", []),
                "sample_id": conv.get("sample_id", ""),
            }
        )

    noise_pool: List[str] = []
    noise_seen = set(support_seen)
    for item in flat_questions:
        conv = item["conv"]
        qid = item["qid"]
        conv_sessions = conv.get("conversation", {})
        selected_supports = selected_support_lookup.get(qid, set())
        for key, session in conv_sessions.items():
            if not key.startswith("session_") or key.endswith("_date_time"):
                continue
            if not isinstance(session, list):
                continue
            text = session_to_text(session)
            norm = " ".join(text.split())
            if not text or norm in noise_seen:
                continue
            if qid in selected_ids and norm in selected_supports:
                continue
            noise_seen.add(norm)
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
    print("[DONE] LoCoMo coverage corpus built")
    print(f"  corpus   : {out_corpus}")
    print(f"  qa       : {out_qa}")
    print(f"  manifest : {out_manifest}")
    print(f"  support sessions : {len(support_corpus)}")
    print(f"  noise sessions   : {noise_count}")
    print(f"  total sessions   : {len(selected_paragraphs)}")
    print(f"  selected words   : {total_words:,}")


if __name__ == "__main__":
    main()

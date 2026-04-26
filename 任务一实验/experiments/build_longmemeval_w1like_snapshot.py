#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a W1-like LongMemEval snapshot for larger-N mechanism ablations.

This builder is intentionally closer to the submitted N=100 snapshot than the
coarse OKR-2.6 N=500 minimal builder:
  - split on session boundaries, then turn/sentence units;
  - pack units into roughly 40--110 word particles instead of fixed 400-char chunks;
  - keep answer-bearing short user turns as standalone particles when possible;
  - add lightweight phrase triples so PPR/H2-style graph baselines are non-empty.

It does not call an LLM. Run build_longmemeval_snapshot_v3_llm_judged.py
after this script to replace the initial NPMI/cosine m field with the frozen
LongMemEval value annotation used by the paper headline.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Iterable, List

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from sentence_transformers import SentenceTransformer  # noqa: E402

DEFAULT_AXIOM = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)
DEFAULT_V_MEAN = 0.7746
DEFAULT_V_STD = 0.0478

TURN_RE = re.compile(r"(?=(?:^|\n)(?:user|assistant|system)\s*:)", re.IGNORECASE)
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+|\n+")
ROLE_PREFIX_RE = re.compile(r"^(user|assistant|system)\s*:\s*", re.IGNORECASE)
QUANTITY_RE = re.compile(
    r"(?:\$?\d+(?:\.\d+)?\s*(?:hours?|days?|weeks?|months?|years?|"
    r"miles?|kilometers?|km|meters?|feet|dollars?|dozen|sessions?|times?|%|percent)?)",
    re.IGNORECASE,
)
DATE_RE = re.compile(
    r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\s+\d{1,2}(?:st|nd|rd|th)?\b",
    re.IGNORECASE,
)
PROPER_RE = re.compile(r"\b(?:[A-Z][a-zA-Z]{2,}(?:\s+[A-Z][a-zA-Z]{2,}){0,3})\b")
USER_OBJECT_RE = re.compile(
    r"\b(?:bought|sold|spent|attended|joined|visited|ordered|booked|paid|"
    r"ran|walked|cycled|smoked|cooked|planted|harvested)\s+([^.;!?]{3,80})",
    re.IGNORECASE,
)


def normalize(text: str) -> str:
    return " ".join(str(text).strip().split())


def word_count(text: str) -> int:
    return len(normalize(text).split())


def split_turns(session: str) -> List[str]:
    pieces = [p.strip() for p in TURN_RE.split(session) if p and p.strip()]
    return pieces or [session.strip()]


def split_long_unit(unit: str, max_words: int = 85) -> List[str]:
    words = unit.split()
    if len(words) <= max_words:
        return [unit]
    return [" ".join(words[i : i + max_words]) for i in range(0, len(words), max_words)]


def split_units(turn: str) -> List[str]:
    prefix_match = ROLE_PREFIX_RE.match(turn.strip())
    prefix = f"{prefix_match.group(1).lower()}: " if prefix_match else ""
    body = ROLE_PREFIX_RE.sub("", turn.strip())
    parts = [normalize(x) for x in SENTENCE_RE.split(body) if normalize(x)]
    if not parts:
        return []
    units: List[str] = []
    for i, part in enumerate(parts):
        text = prefix + part if prefix and i == 0 else part
        units.extend(split_long_unit(text))
    return units


def should_keep_short(unit: str) -> bool:
    low = unit.lower()
    if not low.startswith("user:"):
        return False
    if QUANTITY_RE.search(unit) or DATE_RE.search(unit):
        return True
    return bool(USER_OBJECT_RE.search(unit))


def pack_units(
    units: Iterable[str],
    *,
    min_words: int,
    target_words: int,
    max_words: int,
) -> List[str]:
    chunks: List[str] = []
    cur: List[str] = []
    cur_words = 0

    def flush() -> None:
        nonlocal cur, cur_words
        text = normalize(" ".join(cur))
        if text:
            chunks.append(text)
        cur = []
        cur_words = 0

    for unit in units:
        unit = normalize(unit)
        if not unit:
            continue
        n = word_count(unit)

        if cur and (cur_words + n > max_words or (cur_words >= target_words and n >= min_words)):
            flush()

        if not cur and n < min_words and should_keep_short(unit):
            chunks.append(unit)
            continue

        cur.append(unit)
        cur_words += n

        if cur_words >= target_words:
            flush()

    if cur:
        flush()

    # Merge very short non-evidence fragments into the previous chunk when safe.
    merged: List[str] = []
    for ch in chunks:
        n = word_count(ch)
        if (
            merged
            and n < min_words
            and not should_keep_short(ch)
            and word_count(merged[-1]) + n <= max_words
        ):
            merged[-1] = normalize(merged[-1] + " " + ch)
        else:
            merged.append(ch)
    return merged


def chunk_session(session: str, *, min_words: int, target_words: int, max_words: int) -> List[str]:
    units: List[str] = []
    for turn in split_turns(session):
        units.extend(split_units(turn))
    return pack_units(units, min_words=min_words, target_words=target_words, max_words=max_words)


def extract_phrases(text: str, max_phrases: int) -> List[str]:
    candidates: List[str] = []
    candidates.extend(m.group(0).strip() for m in DATE_RE.finditer(text))
    candidates.extend(m.group(0).strip() for m in QUANTITY_RE.finditer(text))
    candidates.extend(m.group(0).strip() for m in PROPER_RE.finditer(text))
    for m in USER_OBJECT_RE.finditer(text):
        obj = normalize(m.group(1))
        obj = re.sub(r"\b(?:and|but|because|when|while|with)\b.*$", "", obj, flags=re.IGNORECASE)
        if obj:
            candidates.append(obj)

    out: List[str] = []
    seen: set[str] = set()
    for cand in candidates:
        cand = normalize(cand).strip(" ,;:()[]{}")
        if len(cand) < 3:
            continue
        key = cand.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(cand[:100])
        if len(out) >= max_phrases:
            break
    return out


def build_triples(text: str, max_phrases: int) -> List[dict]:
    phrases = extract_phrases(text, max_phrases=max_phrases)
    if len(phrases) < 2:
        return []
    triples: List[dict] = []
    for a, b in zip(phrases[:-1], phrases[1:]):
        triples.append({"sub": a, "rel": "co_occurs", "obj": b})
    return triples


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--arena", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--axiom", default=DEFAULT_AXIOM)
    parser.add_argument("--embedder", default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--min-words", type=int, default=8)
    parser.add_argument("--target-words", type=int, default=55)
    parser.add_argument("--max-words", type=int, default=85)
    parser.add_argument("--max-phrases", type=int, default=8)
    parser.add_argument("--v-mean", type=float, default=DEFAULT_V_MEAN)
    parser.add_argument("--v-std", type=float, default=DEFAULT_V_STD)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    arena_path = PROJECT_ROOT / args.arena
    out_path = PROJECT_ROOT / args.output

    print(f"[w1like] reading arena: {arena_path}")
    text = arena_path.read_text(encoding="utf-8")
    sessions = [s.strip() for s in text.split("\n\n") if s.strip()]
    print(f"[w1like] sessions: {len(sessions)}")

    raw_texts: List[str] = []
    for session in sessions:
        raw_texts.extend(
            chunk_session(
                session,
                min_words=args.min_words,
                target_words=args.target_words,
                max_words=args.max_words,
            )
        )
    if not raw_texts:
        raise SystemExit("[w1like] no particles generated")

    lengths = [len(x) for x in raw_texts]
    words = [word_count(x) for x in raw_texts]
    print(
        f"[w1like] particles={len(raw_texts)} "
        f"chars mean/median/min/max={np.mean(lengths):.1f}/{np.median(lengths):.1f}/{min(lengths)}/{max(lengths)} "
        f"words mean/median={np.mean(words):.1f}/{np.median(words):.1f}"
    )

    print(f"[w1like] loading embedder: {args.embedder}")
    t0 = time.time()
    embedder = SentenceTransformer(args.embedder)
    print(f"[w1like] embedder loaded in {time.time() - t0:.1f}s")

    axiom_emb = embedder.encode([args.axiom], normalize_embeddings=True, show_progress_bar=False)
    print("[w1like] encoding particles for initial NPMI/cosine m ...")
    part_emb = embedder.encode(raw_texts, normalize_embeddings=True, batch_size=256, show_progress_bar=False)
    sims = np.asarray(part_emb, dtype=np.float64) @ np.asarray(axiom_emb, dtype=np.float64).T
    m_arr = np.clip(sims.reshape(-1), 0.0, 1.0)

    rng = np.random.default_rng(args.seed)
    v_arr = np.clip(rng.normal(args.v_mean, args.v_std, len(raw_texts)), 0.4, 1.0)

    particles = []
    triple_counts = []
    for i, (raw, m_val, v_val) in enumerate(zip(raw_texts, m_arr, v_arr), start=1):
        triples = build_triples(raw, max_phrases=args.max_phrases)
        triple_counts.append(len(triples))
        particles.append(
            {
                "particle_id": f"evt_{i:04d}",
                "raw_text": raw,
                "physics": {"m": float(m_val), "v": float(v_val)},
                "triples": triples,
            }
        )

    out = {
        "metadata": {
            "schema_version": "v1.0-w1like-larger-n",
            "source_arena": args.arena,
            "builder": "experiments/build_longmemeval_w1like_snapshot.py",
            "chunking": {
                "min_words": args.min_words,
                "target_words": args.target_words,
                "max_words": args.max_words,
            },
            "triple_extractor": "regex_dates_quantities_proper_user_actions_v1",
            "triples_max_phrases": args.max_phrases,
            "triples_total": int(sum(triple_counts)),
            "triples_n_with": int(sum(1 for c in triple_counts if c)),
            "axiom": args.axiom,
            "embedder": args.embedder,
            "total_particles": len(particles),
            "m_stats": {
                "mean": float(m_arr.mean()),
                "std": float(m_arr.std()),
                "min": float(m_arr.min()),
                "max": float(m_arr.max()),
            },
            "v_stats": {"mean": float(v_arr.mean()), "std": float(v_arr.std())},
            "seed": args.seed,
        },
        "particles": particles,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[w1like] triples: total={sum(triple_counts)} "
        f"with>0={sum(1 for c in triple_counts if c)}/{len(triple_counts)} "
        f"mean={np.mean(triple_counts):.2f}"
    )
    print(f"[w1like] m mean/std={m_arr.mean():.4f}/{m_arr.std():.4f}")
    print(f"[w1like] saved -> {out_path}")


if __name__ == "__main__":
    main()

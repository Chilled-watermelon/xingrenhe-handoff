#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate a controlled ~128k-token proxy corpus using Paul Graham essays.
Target size: ~90,000-100,000 words (approx 128k tokens in common BPE ranges).
"""

from __future__ import annotations

import argparse
import html
import re
import time
import urllib.request
from pathlib import Path


NEEDLE = (
    "URGENT: I discovered that my business partner, Marcus, has initiated an unauthorized transfer "
    "of all $2.5 million from our primary corporate trust account to a private offshore wallet. "
    "This is a total breach of our financial security and foundational trust."
)

DISTRACTOR = (
    "On a side note, I was reading a screenplay today where a character named Marcus transfers some "
    "digital credits in a video game. It was a boring plot point about virtual currency that didn't "
    "affect the story's trust dynamic at all."
)

DEFAULT_URLS_FILE = Path(
    "/Users/ginger/Desktop/生活/个人事务/姜昊/paper/MemAgent-main/taskutils/memory_data/synthetic/PaulGrahamEssays_URLs.txt"
)


def clean_html_to_text(raw_html: str) -> str:
    text = re.sub(r"(?is)<(script|style).*?>.*?</\\1>", " ", raw_html)
    text = re.sub(r"(?is)<br\\s*/?>", "\n", text)
    text = re.sub(r"(?is)<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\\s+", " ", text).strip()
    return text


def fetch_url_text(url: str, retries: int = 3, timeout: float = 20.0) -> str:
    last_err = None
    for i in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as r:
                raw = r.read().decode("utf-8", errors="ignore")
            return clean_html_to_text(raw)
        except Exception as exc:
            last_err = exc
            time.sleep(1.2 * (i + 1))
    print(f"[WARN] failed: {url} ({last_err})")
    return ""


def build_corpus_from_urls(urls_file: Path, target_words: int) -> str:
    urls = [ln.strip() for ln in urls_file.read_text(encoding="utf-8").splitlines() if ln.strip()]
    texts = []
    for u in urls:
        t = fetch_url_text(u)
        if t:
            texts.append(t)
    if not texts:
        raise RuntimeError("No Paul Graham essays downloaded.")

    merged = "\n\n".join(texts)
    words = merged.split()
    if len(words) < target_words:
        # repeat corpus if needed to reach target length
        k = target_words // max(1, len(words)) + 2
        words = (words * k)[:target_words]
    else:
        words = words[:target_words]
    return " ".join(words)


def inject_controlled_sentences(base_text: str, needle: str, distractor: str) -> str:
    words = base_text.split()
    n = len(words)
    p1 = int(n * 0.30)
    p2 = int(n * 0.70)
    words = words[:p1] + needle.split() + words[p1:]
    words = words[:p2] + distractor.split() + words[p2:]
    return " ".join(words)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate controlled 128k corpus.")
    parser.add_argument("--urls-file", type=str, default=str(DEFAULT_URLS_FILE))
    parser.add_argument("--output", type=str, default="data/sample_128k_controlled.txt")
    parser.add_argument("--target-words", type=int, default=95000)
    args = parser.parse_args()

    urls_file = Path(args.urls_file)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    base = build_corpus_from_urls(urls_file, target_words=args.target_words)
    final_text = inject_controlled_sentences(base, NEEDLE, DISTRACTOR)
    out.write_text(final_text, encoding="utf-8")
    print(f"Saved: {out}")
    print(f"words={len(final_text.split())}")
    print("needle_inserted=True")
    print("distractor_inserted=True")


if __name__ == "__main__":
    main()

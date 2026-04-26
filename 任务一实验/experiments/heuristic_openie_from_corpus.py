#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
heuristic_openie_from_corpus.py
────────────────────────────────
当官方仓库未附带 hotpotqa / 2wikimultihopqa 的 OpenIE 缓存时，从 corpus 生成
**与 HippoRAG 官方 JSON 同 schema** 的 `openie_results_ner_gpt-4o-mini.json`，
以便 `build_bench_artifacts.py` 能建图并跑 PPR / HippoRAG2-proxy / HDMM。

⚠️ 本文件产出的 triple/entity **不是** GPT-4o-mini OpenIE，而是轻量启发式规则：
  - 实体：标题分词 + 正文前 ~800 字符内连续大写词串（Wikipedia 风格专名）
  - 三元组：标题实体与正文实体之间用「mentions / co_occurs」连边

用途：**协议一致的检索对照实验**；主文/表注必须写 `openie_source=heuristic_v1`，
不可声称与 HippoRAG2 论文 OpenIE 完全一致。

用法：
  python experiments/heuristic_openie_from_corpus.py --dataset hotpotqa
  python experiments/heuristic_openie_from_corpus.py --dataset 2wikimultihopqa
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import List, Set

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HR2 = PROJECT_ROOT / "third_party" / "HippoRAG"
OUT_DIR = HR2 / "outputs"

# 专名：连续的大写字母开头片段（允许中间小写），长度 >= 2
PROPER_RE = re.compile(r"\b(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+|[A-Z]{2,})\b")


def chunk_id(title: str, text: str) -> str:
    raw = (title + "\n" + text[:200]).encode("utf-8")
    return "chunk-" + hashlib.md5(raw).hexdigest()


def title_tokens(title: str) -> List[str]:
    parts = re.split(r"[\s,_\-]+", title.strip())
    return [p for p in parts if len(p) >= 2][:6]


def extract_proper_nouns(text: str, max_n: int = 12) -> List[str]:
    seen: Set[str] = set()
    out: List[str] = []
    for m in PROPER_RE.finditer(text[:1200]):
        s = m.group(0).strip()
        if len(s) < 2 or s in seen:
            continue
        seen.add(s)
        out.append(s)
        if len(out) >= max_n:
            break
    return out


def build_doc_record(title: str, text: str) -> dict:
    passage = f"{title}\n{text}"
    ents: List[str] = []
    seen: Set[str] = set()
    for e in title_tokens(title) + extract_proper_nouns(text):
        e = e.strip()
        if not e or e in seen:
            continue
        seen.add(e)
        ents.append(e)
    if not ents:
        ents = [title[:80]] if title else ["unknown"]

    triples: List[List[str]] = []
    head = ents[0]
    for e in ents[1:8]:
        triples.append([head, "mentions", e])
    for i in range(len(ents) - 1):
        triples.append([ents[i], "co_occurs", ents[i + 1]])

    return {
        "idx": chunk_id(title, text),
        "title": title,
        "text": text,
        "passage": passage,
        "extracted_entities": ents[:20],
        "extracted_triples": triples[:40],
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True, choices=["hotpotqa", "2wikimultihopqa"])
    args = ap.parse_args()
    ds = args.dataset
    corp_path = HR2 / "reproduce" / "dataset" / f"{ds}_corpus.json"
    if not corp_path.is_file():
        raise SystemExit(f"Missing {corp_path}")

    rows = json.loads(corp_path.read_text(encoding="utf-8"))
    docs = []
    total_ent_chars = 0
    total_ents = 0
    for i, row in enumerate(rows):
        title = str(row.get("title", f"doc_{i}"))
        text = str(row.get("text", ""))
        rec = build_doc_record(title, text)
        docs.append(rec)
        for e in rec["extracted_entities"]:
            total_ent_chars += len(e)
            total_ents += 1

    out_obj = {
        "docs": docs,
        "avg_ent_chars": round(total_ent_chars / max(1, total_ents), 4),
        "openie_source": "heuristic_v1_title_and_proper_nouns",
        "openie_note": "NOT gpt-4o-mini OpenIE; for benchmark graph build only.",
    }

    dest = OUT_DIR / ds
    dest.mkdir(parents=True, exist_ok=True)
    out_path = dest / "openie_results_ner_gpt-4o-mini.json"
    out_path.write_text(json.dumps(out_obj, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] {len(docs)} docs → {out_path}")
    print(f"     avg_ent_chars={out_obj['avg_ent_chars']}")


if __name__ == "__main__":
    main()

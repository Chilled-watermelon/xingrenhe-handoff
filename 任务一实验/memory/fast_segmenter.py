#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fast local segmenter:
FastCoref (optional) + SpaCy sentence split + semantic chunking.
"""

from __future__ import annotations

import re
import time
from typing import Dict, List

import numpy as np
import spacy
from scipy.signal import find_peaks
from sentence_transformers import SentenceTransformer


class FastSegmenter:
    def __init__(self, coref_window_chars: int = 2000, coref_overlap_chars: int = 200) -> None:
        self.nlp = spacy.load("en_core_web_sm")
        self.embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        self.coref_window_chars = coref_window_chars
        self.coref_overlap_chars = coref_overlap_chars
        self.coref = None
        self.coref_enabled = False
        self._pronouns = {
            "he",
            "him",
            "his",
            "she",
            "her",
            "hers",
            "it",
            "its",
            "they",
            "them",
            "their",
            "theirs",
            "this",
            "that",
            "these",
            "those",
        }
        try:
            from fastcoref import FCoref

            self.coref = FCoref(device="cpu")
            self.coref_enabled = True
        except Exception as exc:
            print(f"[WARN] FastCoref unavailable, downgrade to no-coref mode: {exc}")

    def _resolve_with_clusters(self, text: str) -> str:
        if not self.coref_enabled or self.coref is None:
            return self._heuristic_pronoun_resolution(text)

        result = self.coref.predict(texts=[text])[0]
        clusters = result.clusters
        if not clusters:
            return text

        words = text.split()
        if not words:
            return text

        replacements: Dict[int, tuple[int, List[str]]] = {}
        for cluster in clusters:
            # cluster: tuple of ((start,end), (start,end), ...)
            mentions = list(cluster)
            canonical_tokens = None
            for st, ed in mentions:
                st_i, ed_i = int(st), int(ed)
                if st_i < 0 or ed_i >= len(words) or st_i > ed_i:
                    continue
                m_tokens = words[st_i : ed_i + 1]
                m_text = " ".join(m_tokens).strip().lower().strip(".,!?;:")
                if m_text and m_text not in self._pronouns:
                    canonical_tokens = m_tokens
                    break
            if canonical_tokens is None:
                continue

            for st, ed in mentions:
                st_i, ed_i = int(st), int(ed)
                if st_i < 0 or ed_i >= len(words) or st_i > ed_i:
                    continue
                m_tokens = words[st_i : ed_i + 1]
                m_text = " ".join(m_tokens).strip().lower().strip(".,!?;:")
                if m_text in self._pronouns:
                    replacements[st_i] = (ed_i, canonical_tokens)

        if not replacements:
            return self._heuristic_pronoun_resolution(text)

        rebuilt: List[str] = []
        i = 0
        while i < len(words):
            if i in replacements:
                end_i, rep = replacements[i]
                rebuilt.extend(rep)
                i = end_i + 1
            else:
                rebuilt.append(words[i])
                i += 1
        resolved = " ".join(rebuilt)
        return self._heuristic_pronoun_resolution(resolved)

    def _heuristic_pronoun_resolution(self, text: str) -> str:
        """
        Lightweight fallback resolution:
        replace he/him/his with latest PERSON mention.
        """
        doc = self.nlp(text)
        resolved_sentences: List[str] = []
        last_person = None
        for sent in doc.sents:
            s = sent.text.strip()
            if not s:
                continue

            # update person memory from this sentence entities first
            found_person = False
            for ent in sent.ents:
                if ent.label_ == "PERSON":
                    last_person = ent.text.strip()
                    found_person = True
                    break
            if not found_person:
                # fallback: first proper noun token
                for tok in sent:
                    if tok.pos_ == "PROPN":
                        last_person = tok.text.strip()
                        break

            if last_person:
                s = re.sub(r"\b([Hh]e|[Hh]im)\b", last_person, s)
                s = re.sub(r"\b([Hh]is)\b", f"{last_person}'s", s)
            resolved_sentences.append(s)

        return " ".join(resolved_sentences) if resolved_sentences else text

    def resolve_references(self, text: str) -> str:
        # Prevent OOM on ultra-long text by chunked coref.
        if len(text) <= self.coref_window_chars:
            return self._resolve_with_clusters(text)

        paragraphs = [p for p in text.split("\n\n") if p.strip()]
        if not paragraphs:
            paragraphs = [text]

        resolved_parts: List[str] = []
        step = max(1, self.coref_window_chars - self.coref_overlap_chars)
        for para in paragraphs:
            if len(para) <= self.coref_window_chars:
                resolved_parts.append(self._resolve_with_clusters(para))
                continue

            # Sliding window inside long paragraph.
            windows: List[str] = []
            i = 0
            while i < len(para):
                windows.append(para[i : i + self.coref_window_chars])
                i += step
            resolved_windows = [self._resolve_with_clusters(w) for w in windows]
            resolved_parts.append(" ".join(resolved_windows))

        return "\n\n".join(resolved_parts)

    def split_sentences(self, text: str) -> List[str]:
        doc = self.nlp(text)
        sents = [s.text.strip() for s in doc.sents if s.text.strip()]
        return sents

    def semantic_chunk(self, sentences: List[str], distance_threshold: float = 0.08) -> List[str]:
        if not sentences:
            return []
        if len(sentences) == 1:
            return sentences

        emb = self.embedder.encode(sentences, normalize_embeddings=True)
        emb = np.asarray(emb, dtype=np.float64)
        sims = np.sum(emb[:-1] * emb[1:], axis=1)
        dists = 1.0 - sims

        # Primarily rely on relative peaks (prominence) for robust long-text adaptation.
        boundaries = set()
        prominence = max(0.03, float(np.std(dists)) * 0.5)
        peaks, _ = find_peaks(dists, prominence=prominence)
        boundaries.update(peaks.tolist())
        # Dynamic threshold fallback for degenerate signals.
        if not boundaries:
            dyn_thr = float(np.mean(dists) + np.std(dists))
            boundaries.update(np.where(dists > max(distance_threshold, dyn_thr))[0].tolist())
        if not boundaries and len(dists) >= 2 and float(np.max(dists)) > 0.10:
            boundaries.add(int(np.argmax(dists)))

        chunks: List[str] = []
        start = 0
        for cut in sorted(boundaries):
            end = cut + 1
            if end > start:
                chunks.append(" ".join(sentences[start:end]).strip())
                start = end
        if start < len(sentences):
            chunks.append(" ".join(sentences[start:]).strip())

        # enforce ~40-100 words
        finalized: List[str] = []
        for ch in chunks:
            words = ch.split()
            if len(words) <= 100:
                finalized.append(ch)
            else:
                # split long chunks by sentence accumulation
                tmp = []
                for s in self.split_sentences(ch):
                    w = s.split()
                    if not tmp:
                        tmp.extend(w)
                    elif len(tmp) + len(w) <= 100:
                        tmp.extend(w)
                    else:
                        finalized.append(" ".join(tmp))
                        tmp = w.copy()
                if tmp:
                    finalized.append(" ".join(tmp))

        # merge too-short chunks to neighbors
        merged: List[str] = []
        for ch in finalized:
            if not merged:
                merged.append(ch)
                continue
            if len(ch.split()) < 40:
                if len((merged[-1] + " " + ch).split()) <= 100:
                    merged[-1] = merged[-1] + " " + ch
                else:
                    merged.append(ch)
            else:
                merged.append(ch)
        return [c.strip() for c in merged if c.strip()]

    def process(self, text: str) -> List[Dict[str, str]]:
        resolved = self.resolve_references(text)
        sents = self.split_sentences(resolved)
        chunks = self.semantic_chunk(sents)
        return [
            {"particle_id": f"evt_{i+1:04d}", "raw_text": c}
            for i, c in enumerate(chunks)
        ]


def _demo() -> None:
    seg = FastSegmenter()
    txt = "Marcus moved money. He ran."
    t0 = time.perf_counter()
    out = seg.process(txt)
    print("elapsed_sec", time.perf_counter() - t0)
    print(out)


if __name__ == "__main__":
    _demo()

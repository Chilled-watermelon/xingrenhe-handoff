#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 1: Value-Driven NIAH graph builder (HippoRAG2-style extraction + HDMM physics injection)
"""

from __future__ import annotations

import argparse
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import scipy.sparse as sp
import torch
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in os.sys.path:
    os.sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator
from core.physics import DEVICE, DTYPE, compute_physics
from memory.graph_store import GraphStore


def normalize_base_url(url: str | None) -> str:
    """
    Normalize user-supplied base URL to OpenAI SDK compatible format:
    must end with /v1/ (NOT /v1/chat/).
    """
    default_url = "https://llmapi.paratera.com/v1/"
    if not url:
        return default_url
    raw = url.strip()
    raw = raw.replace("/v1/chat/", "/v1/").replace("/v1/chat", "/v1/")
    if raw.endswith("/"):
        pass
    else:
        raw = raw + "/"
    if "/v1/" not in raw:
        raw = raw.rstrip("/") + "/v1/"
    return raw


def chunk_text_by_words(text: str, words_per_chunk: int = 1200) -> List[str]:
    """
    A simple chunker (token-approx by words), suitable for 10k-token sanity.
    """
    words = text.split()
    if not words:
        return []
    chunks = []
    for i in range(0, len(words), words_per_chunk):
        chunks.append(" ".join(words[i : i + words_per_chunk]))
    return chunks


@dataclass
class ExtractionResult:
    entities: List[str]
    relations: List[Tuple[str, str, str]]  # (head, relation, tail)


class GraphBuilder:
    """
    HippoRAG2-style graph construction:
    - Event nodes: text chunks
    - Entity nodes: extracted entities
    - OpenIE-style relations
    - Inject m/v/r/R via AxiomaticEvaluator + HDMM physics
    """

    def __init__(
        self,
        evaluator: AxiomaticEvaluator,
        api_key: str | None = None,
        base_url: str | None = None,
        model_name: str = "GLM-4-Plus",
        timeout: float = 20.0,
        max_retries: int = 3,
    ) -> None:
        key = api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError("Missing API key. Set API_KEY or OPENAI_API_KEY.")

        self.evaluator = evaluator
        self.model_name = model_name
        self.max_retries = max_retries
        self.client = OpenAI(
            api_key=key,
            base_url=normalize_base_url(base_url or os.getenv("BASE_URL")),
            timeout=timeout,
        )

    def _extract_entities_relations(self, chunk_text: str) -> ExtractionResult:
        """
        Extract entities + OpenIE relations from one chunk using user-specified LLM API.
        """
        prompt = (
            "You are an information extraction engine.\n"
            "Return STRICT JSON with keys: entities, relations.\n"
            "entities: array of unique strings.\n"
            "relations: array of objects {head, relation, tail}.\n"
            "Do not return markdown.\n"
            f"TEXT:\n{chunk_text}"
        )
        last_err: Exception | None = None
        content = ""
        for attempt in range(1, self.max_retries + 1):
            try:
                resp = self.client.chat.completions.create(
                    model=self.model_name,
                    temperature=0,
                    messages=[{"role": "user", "content": prompt}],
                )
                content = (resp.choices[0].message.content or "").strip()
                break
            except Exception as exc:
                last_err = exc
                if attempt < self.max_retries:
                    time.sleep(1.5 * attempt)
                else:
                    print(f"[WARN] extraction failed after retries: {exc}")

        if not content:
            if last_err is not None:
                # Hard fallback: return empty extraction but keep pipeline alive.
                return ExtractionResult(entities=[], relations=[])
            return ExtractionResult(entities=[], relations=[])
        try:
            obj = json.loads(content)
        except json.JSONDecodeError:
            # Robust fallback: keep alnum lines as entities if JSON parse fails
            lines = [ln.strip("-• ").strip() for ln in content.splitlines() if ln.strip()]
            ents = [x for x in lines if len(x) > 1][:20]
            return ExtractionResult(entities=ents, relations=[])

        raw_entities = obj.get("entities", [])
        raw_relations = obj.get("relations", [])

        entities = []
        seen = set()
        for e in raw_entities:
            s = str(e).strip()
            if s and s not in seen:
                seen.add(s)
                entities.append(s)

        relations: List[Tuple[str, str, str]] = []
        for r in raw_relations:
            if not isinstance(r, dict):
                continue
            h = str(r.get("head", "")).strip()
            rel = str(r.get("relation", "")).strip()
            t = str(r.get("tail", "")).strip()
            if h and rel and t:
                relations.append((h, rel, t))

        return ExtractionResult(entities=entities, relations=relations)

    def build_graph_from_chunks(self, chunks: List[str], axiom: str, delta_tau: float = 100.0) -> GraphStore:
        """
        Build KG and inject physics from chunk list.
        """
        n_events = len(chunks)
        event_ids = [f"evt_{i}" for i in range(n_events)]

        # Event-level m/v from evaluator
        event_m = []
        event_v = []
        extracted: List[ExtractionResult] = []
        for ch in chunks:
            m = self.evaluator.compute_m(ch, axiom)
            v = self.evaluator.compute_v(ch)
            event_m.append(m)
            event_v.append(v)
            extracted.append(self._extract_entities_relations(ch))

        # Entity indexing
        entity_to_id: Dict[str, str] = {}
        entity_names: Dict[str, str] = {}
        entity_idx = 0
        for ex in extracted:
            for e in ex.entities:
                if e not in entity_to_id:
                    eid = f"ent_{entity_idx}"
                    entity_to_id[e] = eid
                    entity_names[eid] = e
                    entity_idx += 1

        entity_ids = [f"ent_{i}" for i in range(entity_idx)]
        node_ids = event_ids + entity_ids
        n_total = len(node_ids)
        id_to_pos = {nid: i for i, nid in enumerate(node_ids)}

        # Build sparse adjacency edges
        rows: List[int] = []
        cols: List[int] = []
        vals: List[float] = []
        relation_dicts: List[dict] = []

        # Event-Entity edges + relation-induced Entity-Entity edges
        for i, ex in enumerate(extracted):
            evt_id = event_ids[i]
            evt_pos = id_to_pos[evt_id]
            for e in ex.entities:
                ent_id = entity_to_id[e]
                ent_pos = id_to_pos[ent_id]
                rows.extend([evt_pos, ent_pos])
                cols.extend([ent_pos, evt_pos])
                vals.extend([1.0, 1.0])

            for h, rel, t in ex.relations:
                h_id = entity_to_id.get(h)
                t_id = entity_to_id.get(t)
                if h_id is None or t_id is None:
                    continue
                hp = id_to_pos[h_id]
                tp = id_to_pos[t_id]
                rows.extend([hp, tp])
                cols.extend([tp, hp])
                vals.extend([1.0, 1.0])
                relation_dicts.append(
                    {
                        "event_id": evt_id,
                        "head": h,
                        "relation": rel,
                        "tail": t,
                    }
                )

        if len(rows) == 0:
            adjacency = sp.csr_matrix((n_total, n_total), dtype=np.float64)
        else:
            adjacency = sp.coo_matrix((vals, (rows, cols)), shape=(n_total, n_total), dtype=np.float64).tocsr()

        # Node physics tensors: shape (N,)
        m = torch.zeros(n_total, dtype=DTYPE, device=DEVICE)
        v = torch.zeros(n_total, dtype=DTYPE, device=DEVICE)

        # Event nodes
        m[:n_events] = torch.tensor(event_m, dtype=DTYPE, device=DEVICE)
        v[:n_events] = torch.tensor(event_v, dtype=DTYPE, device=DEVICE)

        # Entity m = max connected event m; entity v = mean connected event v (fallback: 0.9)
        ent_event_m: Dict[str, List[float]] = {eid: [] for eid in entity_ids}
        ent_event_v: Dict[str, List[float]] = {eid: [] for eid in entity_ids}
        for i, ex in enumerate(extracted):
            for e in ex.entities:
                eid = entity_to_id[e]
                ent_event_m[eid].append(event_m[i])
                ent_event_v[eid].append(event_v[i])

        for eid in entity_ids:
            pos = id_to_pos[eid]
            if ent_event_m[eid]:
                m[pos] = float(max(ent_event_m[eid]))
                v[pos] = float(sum(ent_event_v[eid]) / len(ent_event_v[eid]))
            else:
                m[pos] = 0.01
                v[pos] = 0.9

        # Physics collapse
        A, r, R = compute_physics(m=m, v=v, delta_tau=delta_tau)

        node_types = ["event"] * n_events + ["entity"] * len(entity_ids)
        event_texts = {event_ids[i]: chunks[i] for i in range(n_events)}
        store = GraphStore(
            adjacency=adjacency,
            node_ids=node_ids,
            node_types=node_types,
            event_texts=event_texts,
            entity_names=entity_names,
            relations=relation_dicts,
        )
        store.attach_physics(m=m, v=v, A=A, r=r, R=R)
        return store

    def build_graph_from_text(
        self,
        text: str,
        axiom: str,
        words_per_chunk: int = 1200,
        delta_tau: float = 100.0,
    ) -> GraphStore:
        chunks = chunk_text_by_words(text, words_per_chunk=words_per_chunk)
        return self.build_graph_from_chunks(chunks=chunks, axiom=axiom, delta_tau=delta_tau)


def _find_event_r_by_keyword(store: GraphStore, keyword: str) -> List[Tuple[str, float]]:
    out: List[Tuple[str, float]] = []
    if store.r is None:
        return out
    for nid in store.node_ids:
        if not nid.startswith("evt_"):
            continue
        text = store.event_texts.get(nid, "")
        if keyword.lower() in text.lower():
            idx = store.node_ids.index(nid)
            out.append((nid, float(store.r[idx].item())))
    return out


def _find_event_metrics_by_keyword(store: GraphStore, keyword: str) -> List[Tuple[str, float, float, float]]:
    out: List[Tuple[str, float, float, float]] = []
    if store.r is None or store.m is None or store.v is None:
        return out
    for idx, nid in enumerate(store.node_ids):
        if not nid.startswith("evt_"):
            continue
        text = store.event_texts.get(nid, "")
        if keyword.lower() in text.lower():
            out.append(
                (
                    nid,
                    float(store.m[idx].item()),
                    float(store.v[idx].item()),
                    float(store.r[idx].item()),
                )
            )
    return out


def _find_entity_r_by_name(store: GraphStore, entity_name: str) -> float | None:
    if store.r is None:
        return None
    target = entity_name.lower()
    for idx, nid in enumerate(store.node_ids):
        if not nid.startswith("ent_"):
            continue
        name = store.entity_names.get(nid, "")
        if name.lower() == target:
            return float(store.r[idx].item())
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Build HDMM graph with physics injection.")
    parser.add_argument("--input", type=str, required=True, help="Path to plain text input.")
    parser.add_argument("--axiom", type=str, required=True, help="Axiom sentence for m-scoring.")
    parser.add_argument("--model-name", type=str, default="GLM-4-Plus")
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--needle-keyword", type=str, default="needle")
    parser.add_argument("--distractor-keyword", type=str, default="distractor")
    parser.add_argument("--words-per-chunk", type=int, default=1200)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--delta-tau", type=float, default=100.0)
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--max-retries", type=int, default=3)
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
    builder = GraphBuilder(
        evaluator=evaluator,
        base_url=args.base_url,
        model_name=args.model_name,
        timeout=args.timeout,
        max_retries=args.max_retries,
    )
    store = builder.build_graph_from_text(
        text=text,
        axiom=args.axiom,
        words_per_chunk=args.words_per_chunk,
        delta_tau=args.delta_tau,
    )

    needle_hits = _find_event_metrics_by_keyword(store, args.needle_keyword)
    distractor_hits = _find_event_metrics_by_keyword(store, args.distractor_keyword)
    marcus_r = _find_entity_r_by_name(store, "Marcus")

    print(f"Built graph: nodes={len(store.node_ids)}, edges={store.adjacency.nnz}")
    print("Needle candidate event metrics:")
    for nid, mv, vv, rv in needle_hits[:5]:
        print(f"  {nid}: m={mv:.12f}, v={vv:.12f}, r={rv:.12f}")
    print("Distractor candidate event metrics:")
    for nid, mv, vv, rv in distractor_hits[:5]:
        print(f"  {nid}: m={mv:.12f}, v={vv:.12f}, r={rv:.12f}")

    if marcus_r is not None:
        print(f"Entity Marcus: r={marcus_r:.12f}")
    else:
        print("Entity Marcus: not found")

    if needle_hits and distractor_hits:
        needle_r = needle_hits[0][3]
        distractor_r = distractor_hits[0][3]
        gap = distractor_r - needle_r
        print(f"Gap = r_distractor - r_needle = {gap:.12f}")
        assert distractor_r > needle_r, "Expected distractor to be further than needle"
        assert gap > 0.7, "Expected physical separation gap > 0.7"


if __name__ == "__main__":
    main()

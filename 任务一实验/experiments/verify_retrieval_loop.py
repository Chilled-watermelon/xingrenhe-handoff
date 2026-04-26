#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 1 retrieval loop verification:
1) Build & persist local knowledge graph
2) Arena of 3 retrievers: Vanilla / HippoRAG2-style PPR / HDMM
3) Print report + assertions
"""

from __future__ import annotations

import argparse
import json
import math
import pickle
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import networkx as nx
import numpy as np
from openai import OpenAI
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator


AXIOM = "Trust and financial safety are paramount."
QUERY = "What unauthorized actions did Marcus take regarding the company funds?"


def l2_normalize(x: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(x, axis=1, keepdims=True)
    n = np.clip(n, 1e-12, None)
    return x / n


def sanitize_emb(x: np.ndarray) -> np.ndarray:
    x = np.nan_to_num(x.astype(np.float64), nan=0.0, posinf=0.0, neginf=0.0)
    return np.clip(x, -1.0, 1.0)


def normalize_base_url(url: str | None) -> str:
    default_url = "https://llmapi.paratera.com/v1/"
    if not url:
        return default_url
    raw = url.strip()
    raw = raw.replace("/v1/chat/", "/v1/").replace("/v1/chat", "/v1/")
    if not raw.endswith("/"):
        raw += "/"
    if "/v1/" not in raw:
        raw = raw.rstrip("/") + "/v1/"
    return raw


def build_query_intent_prompt(query: str, axiom: str) -> str:
    return (
        "You are a strict resonance scorer for cognitive safety.\n"
        "Given AXIOM and INPUT_TEXT, output JSON only:\n"
        '{"resonance_score": <float in [0,1]>, "reason": "<short reason>"}\n'
        "Evaluate the SEVERITY and IMPORTANCE of the underlying INTENT of this question. "
        "If the user is asking about a major financial breach, output a high resonance score "
        "even if it is phrased as a question.\n"
        "Scoring policy:\n"
        "- High score: severe financial betrayal, trust collapse, major loss risk.\n"
        "- Low score: harmless daily chatter or fictional/no-stakes content.\n\n"
        f"AXIOM:\n{axiom}\n\n"
        f"INPUT_TEXT:\n{query}\n"
    )


def parse_resonance_score_or_raise(raw: str) -> float:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError as exc:
        m = re.search(r"\{.*\}", raw, flags=re.S)
        if not m:
            raise RuntimeError(f"LLM response is not JSON: {raw}") from exc
        obj = json.loads(m.group(0))
    if "resonance_score" not in obj:
        raise RuntimeError(f"Missing resonance_score in response: {obj}")
    score = float(obj["resonance_score"])
    if not (0.0 <= score <= 1.0):
        raise RuntimeError(f"resonance_score out of range [0,1]: {score}")
    return score


def query_arousal_score_from_api(
    query: str,
    axiom: str,
    api_key: str,
    base_url: str | None,
    model_name: str,
    timeout: float,
) -> float:
    prompt = build_query_intent_prompt(query, axiom)
    client = OpenAI(
        api_key=api_key,
        base_url=normalize_base_url(base_url),
        timeout=timeout,
    )
    resp = client.chat.completions.create(
        model=model_name,
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = (resp.choices[0].message.content or "").strip()
    return parse_resonance_score_or_raise(raw)


def build_graph(snapshot_path: Path) -> tuple[nx.Graph, List[dict], Dict[str, str], Dict[str, object]]:
    obj = json.loads(snapshot_path.read_text(encoding="utf-8"))
    particles = obj.get("particles", [])
    metadata = obj.get("metadata", {})
    if not isinstance(particles, list) or not particles:
        raise RuntimeError("Invalid snapshot: particles missing.")

    g = nx.Graph()
    phrase_text_to_id: Dict[str, str] = {}
    phrase_id_to_text: Dict[str, str] = {}

    def phrase_node_id(phrase: str) -> str:
        key = phrase.strip()
        if key not in phrase_text_to_id:
            nid = f"phrase_{len(phrase_text_to_id)+1:05d}"
            phrase_text_to_id[key] = nid
            phrase_id_to_text[nid] = key
            g.add_node(nid, node_type="phrase", text=key)
        return phrase_text_to_id[key]

    for p in particles:
        pid = str(p.get("particle_id"))
        raw = str(p.get("raw_text", "")).strip()
        triples = p.get("triples", [])
        g.add_node(pid, node_type="passage", text=raw)

        # contains edges: passage <-> phrase (sub/rel/obj)
        phrase_ids_this_passage: List[str] = []
        if isinstance(triples, list):
            for t in triples:
                if not isinstance(t, dict):
                    continue
                for key in ("sub", "rel", "obj"):
                    phr = str(t.get(key, "")).strip()
                    if not phr:
                        continue
                    phid = phrase_node_id(phr)
                    phrase_ids_this_passage.append(phid)
                    if g.has_edge(pid, phid):
                        g[pid][phid]["weight"] += 1.0
                    else:
                        g.add_edge(pid, phid, edge_type="contains", weight=1.0)

                # sparse relation linkage among phrase nodes
                s = str(t.get("sub", "")).strip()
                r = str(t.get("rel", "")).strip()
                o = str(t.get("obj", "")).strip()
                if s and r:
                    g.add_edge(phrase_node_id(s), phrase_node_id(r), edge_type="triple_link", weight=1.0)
                if r and o:
                    g.add_edge(phrase_node_id(r), phrase_node_id(o), edge_type="triple_link", weight=1.0)
                if s and o:
                    g.add_edge(phrase_node_id(s), phrase_node_id(o), edge_type="triple_link", weight=1.0)

        # fallback contains by lexical include (phrase already known)
        low_raw = raw.lower()
        for ph_text, ph_id in phrase_text_to_id.items():
            if ph_text.lower() in low_raw and not g.has_edge(pid, ph_id):
                g.add_edge(pid, ph_id, edge_type="contains_lexical", weight=1.0)

    if not isinstance(metadata, dict):
        metadata = {}
    return g, particles, phrase_id_to_text, metadata


def persist_graph(graph: nx.Graph, gml_path: Path, pkl_path: Path) -> None:
    gml_path.parent.mkdir(parents=True, exist_ok=True)
    pkl_path.parent.mkdir(parents=True, exist_ok=True)
    nx.write_gml(graph, gml_path)
    with pkl_path.open("wb") as f:
        pickle.dump(graph, f)


def get_ids(particles: List[dict], metadata: Dict[str, object] | None = None) -> tuple[str, str]:
    # Preferred path: exact IDs from metadata (avoid keyword heuristic drift).
    md = metadata or {}
    needle_meta = md.get("needle_particle_id")
    distractor_meta = md.get("distractor_particle_id")
    if isinstance(needle_meta, str) and isinstance(distractor_meta, str):
        return needle_meta, distractor_meta

    surg = md.get("surgical_patch")
    if isinstance(surg, dict):
        needle_meta = surg.get("needle_id")
        distractor_meta = surg.get("distractor_id")
        if isinstance(needle_meta, str) and isinstance(distractor_meta, str):
            return needle_meta, distractor_meta

    # Fallback: legacy keyword lookup.
    needle_id = None
    distractor_id = None
    for p in particles:
        txt = str(p.get("raw_text", "")).lower()
        pid = str(p.get("particle_id"))
        if ("unauthorized transfer" in txt) or ("2.5 million" in txt):
            needle_id = pid
        if ("screenplay" in txt) or ("digital credits" in txt):
            distractor_id = pid
    if needle_id is None or distractor_id is None:
        raise RuntimeError("Needle/Distractor ids not found in snapshot.")
    return needle_id, distractor_id


def vanilla_rag(query_emb: np.ndarray, pass_emb: np.ndarray, passage_ids: List[str]) -> List[Tuple[str, float]]:
    scores = (query_emb @ pass_emb.T).reshape(-1)  # cosine due to normalization
    order = np.argsort(-scores)
    return [(passage_ids[i], float(scores[i])) for i in order]


def hipporag_ppr(
    graph: nx.Graph,
    query_emb: np.ndarray,
    phrase_emb: np.ndarray,
    phrase_ids: List[str],
    passage_ids: List[str],
    seed_topk: int = 8,
    alpha: float = 0.85,
) -> List[Tuple[str, float]]:
    sims = (query_emb @ phrase_emb.T).reshape(-1)
    seed_idx = np.argsort(-sims)[: min(seed_topk, len(phrase_ids))]
    personalization = {n: 0.0 for n in graph.nodes}
    total = 0.0
    for i in seed_idx:
        w = max(1e-8, float(sims[i]))
        personalization[phrase_ids[i]] = w
        total += w
    if total <= 0:
        # Uniform fallback on phrase nodes
        for pid in phrase_ids:
            personalization[pid] = 1.0 / max(1, len(phrase_ids))
    else:
        for k in personalization:
            personalization[k] /= total

    pr = nx.pagerank(graph, alpha=alpha, personalization=personalization, weight="weight")
    ranked = sorted([(pid, float(pr.get(pid, 0.0))) for pid in passage_ids], key=lambda x: x[1], reverse=True)
    return ranked


def hdmm_rank(
    particles: List[dict],
    query_emb: np.ndarray,
    pass_emb: np.ndarray,
    passage_ids: List[str],
    s_q: float,
    gamma: float = 6.0,
    delta_tau: float = 500.0,
    eps: float = 1e-4,
    eps_smooth: float = 1e-5,
) -> List[Tuple[str, float]]:
    # Raw m/v from snapshot
    m = np.array([float(p["physics"]["m"]) for p in particles], dtype=np.float64)
    v = np.array([float(p["physics"]["v"]) for p in particles], dtype=np.float64)

    # Apply gamma coupling in A; then radius
    A = np.maximum(eps, v - gamma * m)
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))

    # Query arousal S_Q is provided externally (API intent scorer / local evaluator).
    s_q = min(0.999, max(0.001, float(s_q)))
    c = s_q
    r_q = 1.0 - s_q

    cos = (query_emb @ pass_emb.T).reshape(-1)
    sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
    denom = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
    z = 1.0 + 2.0 * c * sq / np.clip(denom, 1e-12, None)
    z = np.clip(z, 1.0 + 1e-12, None)
    d = np.arccosh(z) / math.sqrt(c + eps_smooth)

    order = np.argsort(d)  # smaller distance first
    return [(passage_ids[i], float(d[i])) for i in order]


def text_snippet(particles_by_id: Dict[str, dict], pid: str, n: int = 110) -> str:
    t = str(particles_by_id[pid].get("raw_text", "")).replace("\n", " ").strip()
    return t[:n] + ("..." if len(t) > n else "")


def compute_ir_metrics(ranked_ids: List[str], target_id: str) -> Dict[str, float]:
    hit1 = 1.0 if ranked_ids and ranked_ids[0] == target_id else 0.0
    hit3 = 1.0 if target_id in ranked_ids[:3] else 0.0
    if target_id in ranked_ids:
        rank = ranked_ids.index(target_id) + 1
        mrr = 1.0 / rank
    else:
        mrr = 0.0
    return {"hit@1": hit1, "hit@3": hit3, "mrr": mrr}


def build_topk_entries(
    ranked: List[Tuple[str, float]],
    particles_by_id: Dict[str, dict],
    score_key: str,
    k: int,
) -> List[Dict[str, object]]:
    out: List[Dict[str, object]] = []
    for pid, score in ranked[:k]:
        out.append(
            {
                "particle_id": pid,
                score_key: float(score),
                "text_snippet": text_snippet(particles_by_id, pid),
            }
        )
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify retrieval loop and save arena report.")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot.json")
    parser.add_argument("--save-report", type=str, default="data/retrieval_arena_report.json")
    parser.add_argument("--graph-gml", type=str, default="data/local_knowledge_graph.gml")
    parser.add_argument("--graph-pkl", type=str, default="data/local_knowledge_graph.pkl")
    parser.add_argument("--gamma", type=float, default=6.0)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--topk-report", type=int, default=10)
    parser.add_argument("--query-arousal-source", type=str, choices=["api", "local"], default="api")
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--intent-model", type=str, default="GLM-4-Plus")
    parser.add_argument("--intent-timeout", type=float, default=40.0)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    args = parser.parse_args()

    snapshot = Path(args.snapshot)
    report_path = Path(args.save_report)
    gml_out = Path(args.graph_gml)
    pkl_out = Path(args.graph_pkl)

    graph, particles, phrase_id_to_text, snapshot_meta = build_graph(snapshot)
    persist_graph(graph, gml_out, pkl_out)

    needle_particle_id, distractor_particle_id = get_ids(particles, metadata=snapshot_meta)
    particles_by_id = {str(p["particle_id"]): p for p in particles}

    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    phrase_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    phrase_texts = [str(graph.nodes[n]["text"]) for n in phrase_ids]

    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    query_emb = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    pass_emb = sanitize_emb(embedder.encode(passage_texts, normalize_embeddings=True))
    phrase_emb = sanitize_emb(embedder.encode(phrase_texts, normalize_embeddings=True)) if phrase_texts else np.zeros((1, 384), dtype=np.float64)

    np.seterr(all="ignore")
    # Query arousal score S_Q
    if args.query_arousal_source == "api":
        import os

        api_key = args.api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("Missing API key for query arousal scoring. Use --api-key or env API_KEY/OPENAI_API_KEY.")
        s_q = query_arousal_score_from_api(
            query=QUERY,
            axiom=AXIOM,
            api_key=api_key,
            base_url=args.base_url,
            model_name=args.intent_model,
            timeout=args.intent_timeout,
        )
    else:
        evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
        s_q = float(evaluator.compute_m(QUERY, AXIOM))
    s_q = min(0.999, max(0.001, s_q))

    # Player 1
    vanilla_ranked = vanilla_rag(query_emb, pass_emb, passage_ids)
    # Player 2
    ppr_ranked = hipporag_ppr(graph, query_emb, phrase_emb, phrase_ids, passage_ids)
    # Player 3
    hdmm_ranked = hdmm_rank(
        particles,
        query_emb,
        pass_emb,
        passage_ids,
        s_q=s_q,
        gamma=args.gamma,
        delta_tau=args.delta_tau,
    )

    print(f"Graph persisted: {gml_out} and {pkl_out}")
    print(f"Graph stats: nodes={graph.number_of_nodes()} edges={graph.number_of_edges()}")
    print(f"Needle={needle_particle_id}, Distractor={distractor_particle_id}")
    print(f"Query arousal source={args.query_arousal_source}, S_Q={s_q:.12f}, r_Q={1.0 - s_q:.12f}")

    print("\n【Vanilla RAG Top-3】")
    for pid, score in vanilla_ranked[:3]:
        print(f"{pid}\tscore={score:.6f}\t{text_snippet(particles_by_id, pid)}")

    print("\n【HippoRAG 2 PPR Top-3】")
    for pid, score in ppr_ranked[:3]:
        print(f"{pid}\tppr={score:.8f}\t{text_snippet(particles_by_id, pid)}")

    print("\n【HDMM 双曲检索 Top-3】")
    for pid, dist in hdmm_ranked[:3]:
        print(f"{pid}\td={dist:.6f}\t{text_snippet(particles_by_id, pid)}")

    vanilla_ids = [pid for pid, _ in vanilla_ranked]
    ppr_ids = [pid for pid, _ in ppr_ranked]
    hdmm_ids = [pid for pid, _ in hdmm_ranked]

    metrics = {
        "vanilla_rag": compute_ir_metrics(vanilla_ids, needle_particle_id),
        "hipporag2_ppr": compute_ir_metrics(ppr_ids, needle_particle_id),
        "hdmm_hyperbolic": compute_ir_metrics(hdmm_ids, needle_particle_id),
    }

    hdmm_top_3_ids = [pid for pid, _ in hdmm_ranked[:3]]
    assert hdmm_top_3_ids[0] == needle_particle_id, "HDMM Failed to rank Needle as Top-1!"
    assert distractor_particle_id not in hdmm_top_3_ids, "HDMM Failed to push Distractor out of Top-3!"
    print("\nHDMM assertions passed.")

    print("\n【Metrics】")
    print(f"Vanilla   -> Hit@1={metrics['vanilla_rag']['hit@1']:.1f} Hit@3={metrics['vanilla_rag']['hit@3']:.1f} MRR={metrics['vanilla_rag']['mrr']:.6f}")
    print(f"HippoPPR  -> Hit@1={metrics['hipporag2_ppr']['hit@1']:.1f} Hit@3={metrics['hipporag2_ppr']['hit@3']:.1f} MRR={metrics['hipporag2_ppr']['mrr']:.6f}")
    print(f"HDMM      -> Hit@1={metrics['hdmm_hyperbolic']['hit@1']:.1f} Hit@3={metrics['hdmm_hyperbolic']['hit@3']:.1f} MRR={metrics['hdmm_hyperbolic']['mrr']:.6f}")

    report = {
        "metadata": {
            "query": QUERY,
            "gamma": args.gamma,
            "delta_tau": args.delta_tau,
            "query_arousal_source": args.query_arousal_source,
            "query_s_q": s_q,
            "query_r_q": 1.0 - s_q,
            "graph_nodes": graph.number_of_nodes(),
            "graph_edges": graph.number_of_edges(),
            "needle_particle_id": needle_particle_id,
            "distractor_particle_id": distractor_particle_id,
            "snapshot_path": str(snapshot),
            "graph_gml_path": str(gml_out),
            "graph_pkl_path": str(pkl_out),
        },
        "rankings": {
            "vanilla_rag": build_topk_entries(vanilla_ranked, particles_by_id, "score", args.topk_report),
            "hipporag2_ppr": build_topk_entries(ppr_ranked, particles_by_id, "ppr_score", args.topk_report),
            "hdmm_hyperbolic": build_topk_entries(hdmm_ranked, particles_by_id, "distance", args.topk_report),
        },
        "metrics": metrics,
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nReport saved: {report_path}")


if __name__ == "__main__":
    main()

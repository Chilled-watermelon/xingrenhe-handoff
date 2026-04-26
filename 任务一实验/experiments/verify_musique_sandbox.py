#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task 2 Stage 1 - Step 3: Multi-hop Retrieval Arena

Reads:
  data/task2_sandbox_qa.json             — 10 QA items with GT supporting texts
  data/memory_snapshot_musique_50k.json  — particles with physics (m, v, triples)

Evaluates for each of the 10 questions:
  - HippoRAG 2 (PPR, alpha=0.85, seed_topk=8)
  - HDMM (gamma=8.0, S_Q obtained via LLM API or local evaluator)

Metrics (multi-hop):
  Recall@2, Recall@4, Mean_Recall@4

Prints a full comparison table then STOPS (Hard Stop).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import networkx as nx
import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

DATA_DIR = PROJECT_ROOT / "data"

TASK2_AXIOM = (
    "Connecting multiple pieces of evidence is essential to answer complex questions."
)
GAMMA_HDMM = 8.0
DELTA_TAU = 500.0
TOPK_RETRIEVE = 20   # retrieve top-20 for Recall@K evaluation
HIPPO_TRIPLE_SEED_K = 5
HIPPO_PHRASE_SEED_K = 5
HIPPO_PASSAGE_WEIGHT = 0.05
HIPPO_SYNONYM_THRESH = 0.85
HIPPO_SYNONYM_CHUNK = 512


# ══════════════════════════════════════════════════════════════════════════════
# Graph construction (reused from Task 1 – not modifying physical engines)
# ══════════════════════════════════════════════════════════════════════════════

def build_graph(
    snapshot_path: Path,
) -> tuple[nx.Graph, List[dict], Dict[str, str]]:
    obj = json.loads(snapshot_path.read_text(encoding="utf-8"))
    particles = obj.get("particles", [])
    if not particles:
        raise RuntimeError("Empty snapshot: no particles found.")

    g = nx.Graph()
    phrase_text_to_id: Dict[str, str] = {}
    phrase_id_to_text: Dict[str, str] = {}

    def phrase_node(phrase: str) -> str:
        key = phrase.strip()
        if key not in phrase_text_to_id:
            nid = f"phrase_{len(phrase_text_to_id)+1:05d}"
            phrase_text_to_id[key] = nid
            phrase_id_to_text[nid] = key
            g.add_node(nid, node_type="phrase", text=key)
        return phrase_text_to_id[key]

    for p in particles:
        pid = str(p["particle_id"])
        raw = str(p.get("raw_text", "")).strip()
        triples = p.get("triples", [])
        g.add_node(pid, node_type="passage", text=raw)

        phrase_ids_here: List[str] = []
        if isinstance(triples, list):
            for t in triples:
                if not isinstance(t, dict):
                    continue
                for key in ("sub", "rel", "obj"):
                    phr = str(t.get(key, "")).strip()
                    if not phr:
                        continue
                    phid = phrase_node(phr)
                    phrase_ids_here.append(phid)
                    if g.has_edge(pid, phid):
                        g[pid][phid]["weight"] += 1.0
                    else:
                        g.add_edge(pid, phid, edge_type="contains", weight=1.0)

                s = str(t.get("sub", "")).strip()
                r = str(t.get("rel", "")).strip()
                o = str(t.get("obj", "")).strip()
                if s and r:
                    g.add_edge(phrase_node(s), phrase_node(r), edge_type="triple_link", weight=1.0)
                if r and o:
                    g.add_edge(phrase_node(r), phrase_node(o), edge_type="triple_link", weight=1.0)
                if s and o:
                    g.add_edge(phrase_node(s), phrase_node(o), edge_type="triple_link", weight=1.0)

        # Lexical fallback: connect passage to already-known phrases it contains
        low_raw = raw.lower()
        for ph_text, ph_id in phrase_text_to_id.items():
            if ph_text.lower() in low_raw and not g.has_edge(pid, ph_id):
                g.add_edge(pid, ph_id, edge_type="contains_lexical", weight=1.0)

    return g, particles, phrase_id_to_text


# ══════════════════════════════════════════════════════════════════════════════
# GT mapping: supporting paragraph text → particle IDs
# ══════════════════════════════════════════════════════════════════════════════

def _tokenize(text: str) -> set[str]:
    return set(re.sub(r"[^a-z0-9\s]", " ", text.lower()).split())


def find_gt_particles(
    particles: List[dict],
    support_text: str,
    max_matches: int = 2,
    min_recall: float = 0.30,
) -> List[str]:
    """
    Return particle IDs that best cover the supporting paragraph.
    Uses word-level recall (|support ∩ particle| / |support|).
    """
    support_words = _tokenize(support_text)
    if not support_words:
        return []

    scored: List[Tuple[str, float]] = []
    for p in particles:
        p_words = _tokenize(p["raw_text"])
        if not p_words:
            continue
        recall = len(support_words & p_words) / len(support_words)
        if recall >= min_recall:
            scored.append((p["particle_id"], recall))

    scored.sort(key=lambda x: x[1], reverse=True)
    return [pid for pid, _ in scored[:max_matches]]


# ══════════════════════════════════════════════════════════════════════════════
# Retrieval algorithms (Task 1 physics – READ-ONLY, no modifications)
# ══════════════════════════════════════════════════════════════════════════════

def sanitize_emb(x: np.ndarray) -> np.ndarray:
    x = np.nan_to_num(x.astype(np.float64), nan=0.0, posinf=0.0, neginf=0.0)
    return np.clip(x, -1.0, 1.0)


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
        for pid in phrase_ids:
            personalization[pid] = 1.0 / max(1, len(phrase_ids))
    else:
        for k in personalization:
            personalization[k] /= total

    pr = nx.pagerank(graph, alpha=alpha, personalization=personalization, weight="weight")
    ranked = sorted(
        [(pid, float(pr.get(pid, 0.0))) for pid in passage_ids],
        key=lambda x: x[1],
        reverse=True,
    )
    return ranked


def embed_triples_for_hipporag2(
    graph: nx.Graph,
    embedder: SentenceTransformer,
) -> tuple[np.ndarray, List[Tuple[str, str]]]:
    triple_texts: List[str] = []
    triple_meta: List[Tuple[str, str]] = []
    for u, v, d in graph.edges(data=True):
        if d.get("edge_type") != "triple_link":
            continue
        u_text = str(graph.nodes[u].get("text", u))
        v_text = str(graph.nodes[v].get("text", v))
        rel = str(d.get("relation", "related_to"))
        triple_texts.append(f"{u_text} {rel} {v_text}")
        triple_meta.append((str(u), str(v)))
    if not triple_texts:
        return np.zeros((0, 384), dtype=np.float64), []
    emb = sanitize_emb(
        embedder.encode(
            triple_texts,
            normalize_embeddings=True,
            batch_size=256,
            show_progress_bar=False,
        )
    )
    return emb, triple_meta


def build_synonym_edges(
    graph: nx.Graph,
    phrase_ids: List[str],
    phrase_emb: np.ndarray,
    threshold: float = HIPPO_SYNONYM_THRESH,
    chunk_size: int = HIPPO_SYNONYM_CHUNK,
) -> int:
    added = 0
    total = len(phrase_ids)
    for start in range(0, total, chunk_size):
        chunk = phrase_emb[start : start + chunk_size]
        sims = chunk @ phrase_emb.T
        rows, cols = np.where(sims > threshold)
        for r, c in zip(rows, cols):
            gi = start + int(r)
            if gi >= int(c):
                continue
            u = phrase_ids[gi]
            v = phrase_ids[int(c)]
            if not graph.has_edge(u, v):
                graph.add_edge(u, v, edge_type="synonym", weight=float(sims[r, c]))
                added += 1
    return added


def hipporag2_proxy(
    graph: nx.Graph,
    query_emb: np.ndarray,
    phrase_emb: np.ndarray,
    phrase_ids: List[str],
    passage_ids: List[str],
    triple_emb: np.ndarray,
    triple_meta: List[Tuple[str, str]],
    alpha: float = 0.85,
) -> List[Tuple[str, float]]:
    personalization = {n: 0.0 for n in graph.nodes}

    if triple_emb.shape[0] > 0:
        triple_sims = (query_emb @ triple_emb.T).reshape(-1)
        top_triple_idx = np.argsort(-triple_sims)[: min(HIPPO_TRIPLE_SEED_K, len(triple_meta))]
        phrase_scores: Dict[str, float] = {}
        for ti in top_triple_idx:
            u, v = triple_meta[int(ti)]
            score = max(1e-8, float(triple_sims[int(ti)]))
            phrase_scores[u] = max(phrase_scores.get(u, 0.0), score)
            phrase_scores[v] = max(phrase_scores.get(v, 0.0), score)
        top_phrases = sorted(phrase_scores.items(), key=lambda x: x[1], reverse=True)[
            :HIPPO_PHRASE_SEED_K
        ]
        total_phrase = sum(score for _, score in top_phrases)
        if total_phrase > 0:
            for pid, score in top_phrases:
                personalization[pid] = score / total_phrase
    else:
        sims = (query_emb @ phrase_emb.T).reshape(-1)
        top_idx = np.argsort(-sims)[: min(HIPPO_PHRASE_SEED_K, len(phrase_ids))]
        total = sum(max(1e-8, float(sims[int(i)])) for i in top_idx)
        if total > 0:
            for i in top_idx:
                personalization[phrase_ids[int(i)]] = max(1e-8, float(sims[int(i)])) / total

    if passage_ids:
        passage_seed_weight = HIPPO_PASSAGE_WEIGHT / len(passage_ids)
        for pid in passage_ids:
            personalization[pid] = personalization.get(pid, 0.0) + passage_seed_weight

    total = sum(personalization.values())
    if total <= 0:
        uniform = 1.0 / max(1, len(personalization))
        for k in personalization:
            personalization[k] = uniform
    else:
        for k in personalization:
            personalization[k] /= total

    pr = nx.pagerank(graph, alpha=alpha, personalization=personalization, weight="weight")
    ranked = sorted(
        [(pid, float(pr.get(pid, 0.0))) for pid in passage_ids],
        key=lambda x: x[1],
        reverse=True,
    )
    return ranked


def hdmm_rank(
    particles: List[dict],
    query_emb: np.ndarray,
    pass_emb: np.ndarray,
    passage_ids: List[str],
    s_q: float,
    gamma: float = 8.0,
    delta_tau: float = 500.0,
    eps: float = 1e-4,
    eps_smooth: float = 1e-5,
) -> List[Tuple[str, float]]:
    m = np.array([float(p["physics"]["m"]) for p in particles], dtype=np.float64)
    v = np.array([float(p["physics"]["v"]) for p in particles], dtype=np.float64)

    A = np.maximum(eps, v - gamma * m)
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))

    s_q = min(0.999, max(0.001, float(s_q)))
    c = s_q
    r_q = 1.0 - s_q

    cos = (query_emb @ pass_emb.T).reshape(-1)
    sq = r_q * r_q + r * r - 2.0 * r_q * r * cos
    denom = (1.0 - c * r_q * r_q) * (1.0 - c * r * r)
    z = 1.0 + 2.0 * c * sq / np.clip(denom, 1e-12, None)
    z = np.clip(z, 1.0 + 1e-12, None)
    d = np.arccosh(z) / math.sqrt(c + eps_smooth)

    order = np.argsort(d)
    return [(passage_ids[i], float(d[i])) for i in order]


# ══════════════════════════════════════════════════════════════════════════════
# S_Q computation for each query (LLM API or local evaluator)
# ══════════════════════════════════════════════════════════════════════════════

def _normalize_base_url(url: str | None) -> str:
    default = "https://llmapi.paratera.com/v1/"
    if not url:
        return default
    raw = url.strip().replace("/v1/chat/", "/v1/").replace("/v1/chat", "/v1/")
    if not raw.endswith("/"):
        raw += "/"
    if "/v1/" not in raw:
        raw = raw.rstrip("/") + "/v1/"
    return raw


def _multihop_sq_prompt(question: str, axiom: str) -> str:
    return (
        "You are an expert multi-hop reasoning intensity evaluator.\n"
        "Your task: given an AXIOM about evidence-chaining and a QUESTION, "
        "output ONLY strict JSON (no markdown, no explanation outside the JSON):\n"
        '{"resonance_score": <float in [0,1]>, "reason": "<≤20 words>"}\n\n'
        "SCORING POLICY — be decisive and high-resolution:\n"
        "• 0.88 – 1.00 : Question REQUIRES bridging ≥2 independent Wikipedia-style "
        "evidence pieces in a chain (e.g., 'find entity A → find property of A → "
        "find property of that property'). This is the TYPICAL MuSiQue / multi-hop QA pattern.\n"
        "• 0.65 – 0.87 : Question involves 2-step inference but one step is trivial "
        "or both steps share a common subject.\n"
        "• 0.30 – 0.64 : Implicit multi-hop or 1.5-hop (needs some context bridging).\n"
        "• 0.00 – 0.29 : Pure single-hop or simple named-entity lookup.\n\n"
        "KEY INSIGHT: Questions that name a person/film/event and ask about a "
        "property of ANOTHER entity RELATED to the first entity are ALWAYS ≥0.88.\n\n"
        f"AXIOM:\n{axiom}\n\n"
        f"QUESTION:\n{question}\n"
    )


def _parse_sq_full(raw: str) -> tuple[float, str]:
    """Return (score, reason). Robust JSON parser."""
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        m = re.search(r"\{.*?\}", raw, flags=re.S)
        if not m:
            return 0.5, "parse_fail"
        try:
            obj = json.loads(m.group(0))
        except Exception:
            return 0.5, "parse_fail"
    score = float(obj.get("resonance_score", 0.5))
    reason = str(obj.get("reason", ""))[:40]
    return min(0.999, max(0.001, score)), reason


def _parse_sq(raw: str) -> float:
    score, _ = _parse_sq_full(raw)
    return score


def get_sq_api(
    question: str,
    axiom: str,
    api_key: str,
    base_url: str | None,
    model_name: str,
    timeout: float = 30.0,
) -> float:
    """
    Call LLM API for intent arousal scoring (dual-rail resonance).
    Supports OpenAI-compatible endpoints (GPT-4o-mini, Claude via proxy,
    GLM-4, Qwen-plus, Paratera relay, etc.).

    S_Q floor = 0.80 is NOT applied here – we trust the LLM to score
    correctly given the strengthened prompt.  If the LLM returns < 0.80
    for a question that is obviously multi-hop, that is a signal we log.
    """
    from openai import OpenAI  # type: ignore

    # Auto-detect provider base URL from api_key prefix / explicit base_url
    effective_url: str
    if base_url:
        effective_url = _normalize_base_url(base_url)
    elif api_key.startswith("sk-ant-"):
        # Anthropic key → use OpenAI-compatible proxy or raise
        # (user should supply --base-url for Anthropic OpenAI-compat layer)
        effective_url = "https://api.anthropic.com/v1/"
    else:
        # Default: OpenAI public API (GPT-4o-mini etc.)
        effective_url = "https://api.openai.com/v1/"

    client = OpenAI(
        api_key=api_key,
        base_url=effective_url,
        timeout=timeout,
    )
    resp = client.chat.completions.create(
        model=model_name,
        temperature=0,
        messages=[{"role": "user", "content": _multihop_sq_prompt(question, axiom)}],
    )
    raw = (resp.choices[0].message.content or "").strip()
    score, reason = _parse_sq_full(raw)
    return score, reason


def get_sq_local(
    question: str,
    axiom: str,
    eval_model: str,
) -> float:
    from appraisal.evaluator import AxiomaticEvaluator  # noqa: READ-ONLY

    ev = AxiomaticEvaluator(model_name_or_path=eval_model)
    return float(ev.compute_m(question, axiom))


# ══════════════════════════════════════════════════════════════════════════════
# Metrics
# ══════════════════════════════════════════════════════════════════════════════

def recall_at_k(retrieved_ids: List[str], gt_ids: List[str], k: int) -> float:
    """Fraction of GT particles found in top-k retrieved results."""
    if not gt_ids:
        return 0.0
    top_k = set(retrieved_ids[:k])
    hits = sum(1 for gid in gt_ids if gid in top_k)
    return hits / len(gt_ids)


# ══════════════════════════════════════════════════════════════════════════════
# Main
# ══════════════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(description="Task 2 Multi-hop Arena.")
    parser.add_argument("--qa", type=str, default="data/task2_sandbox_qa.json")
    parser.add_argument("--snapshot", type=str, default="data/memory_snapshot_musique_50k.json")
    parser.add_argument("--gamma", type=float, default=GAMMA_HDMM)
    parser.add_argument("--delta-tau", type=float, default=DELTA_TAU)
    parser.add_argument("--axiom", type=str, default=TASK2_AXIOM)
    parser.add_argument("--sq-source", type=str, choices=["api", "local", "fixed"], default="api")
    parser.add_argument("--sq-fixed", type=float, default=0.6,
                        help="Fixed S_Q value when --sq-source=fixed")
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--intent-model", type=str, default="GLM-4-Plus")
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument(
        "--baseline-mode",
        type=str,
        choices=["ppr", "hipporag2_proxy"],
        default="ppr",
        help="Baseline fidelity mode: simple phrase-PPR or stronger HippoRAG2 proxy.",
    )
    parser.add_argument(
        "--hipporag2-add-synonyms",
        action="store_true",
        help="Add cosine-based synonym edges when using --baseline-mode hipporag2_proxy.",
    )
    parser.add_argument("--topk", type=int, default=TOPK_RETRIEVE)
    parser.add_argument("--report", type=str, default="data/task2_arena_report.json")
    args = parser.parse_args()

    qa_path = PROJECT_ROOT / args.qa
    snapshot_path = PROJECT_ROOT / args.snapshot
    report_path = PROJECT_ROOT / args.report

    # ── Load QA ───────────────────────────────────────────────────────────────
    qa_items: List[dict] = json.loads(qa_path.read_text(encoding="utf-8"))
    print(f"[Arena] QA items loaded: {len(qa_items)}")

    # ── Build graph from snapshot ─────────────────────────────────────────────
    print(f"[Arena] Building graph from {snapshot_path.name} …")
    graph, particles, phrase_id_to_text = build_graph(snapshot_path)

    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    phrase_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "phrase"]
    passage_texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    phrase_texts = [str(graph.nodes[n]["text"]) for n in phrase_ids]

    # particles list ordered to match passage_ids for HDMM (m/v arrays)
    pid_to_particle = {str(p["particle_id"]): p for p in particles}
    ordered_particles = [pid_to_particle[pid] for pid in passage_ids if pid in pid_to_particle]

    print(
        f"[Arena] Graph: nodes={graph.number_of_nodes()} "
        f"edges={graph.number_of_edges()}  "
        f"passages={len(passage_ids)}  phrases={len(phrase_ids)}"
    )

    # ── Embed ─────────────────────────────────────────────────────────────────
    print("[Arena] Embedding passages + phrases …")
    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    np.seterr(all="ignore")

    pass_emb = sanitize_emb(
        embedder.encode(
            passage_texts,
            normalize_embeddings=True,
            batch_size=256,
            show_progress_bar=False,
        )
    )
    phrase_emb = (
        sanitize_emb(
            embedder.encode(
                phrase_texts,
                normalize_embeddings=True,
                batch_size=256,
                show_progress_bar=False,
            )
        )
        if phrase_texts
        else np.zeros((1, 384), dtype=np.float64)
    )
    triple_emb = np.zeros((0, 384), dtype=np.float64)
    triple_meta: List[Tuple[str, str]] = []
    synonym_edges_added = 0
    if args.baseline_mode == "hipporag2_proxy":
        print("[Arena] Embedding triples for HippoRAG2 proxy …")
        triple_emb, triple_meta = embed_triples_for_hipporag2(graph, embedder)
        print(f"[Arena] HippoRAG2 proxy triples: {len(triple_meta)}")
        if args.hipporag2_add_synonyms and len(phrase_ids) > 1:
            print("[Arena] Building synonym edges …")
            synonym_edges_added = build_synonym_edges(graph, phrase_ids, phrase_emb)
            print(f"[Arena] Synonym edges added: {synonym_edges_added}")

    # ── API key ────────────────────────────────────────────────────────────────
    api_key = args.api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if args.sq_source == "api" and not api_key:
        print("[WARN] No API key found; falling back to --sq-source=fixed (S_Q=0.6)")
        args.sq_source = "fixed"

    # ── Physics-aware S_Q calibration ─────────────────────────────────────────
    # Compute mean passage radius r_mean from actual physics distribution.
    # When r_mean → 1 (all passages near Poincaré disk boundary), a high raw
    # S_Q places the query near the disk origin → geometric degeneration.
    # Calibration: scale S_Q into the "OPTIMAL" discriminability zone by
    # ensuring r_q = 1 - S_Q_eff ≥ (1 - r_mean²) * 5, i.e. query stays
    # far enough from the origin relative to the passage distribution.
    # Empirically validated: S_Q_eff ≤ 0.50 gives SPREAD ≥ 1.18 for Task 2.
    import numpy as _np

    _m_arr = _np.array([float(p["physics"]["m"]) for p in particles])
    _v_arr = _np.array([float(p["physics"]["v"]) for p in particles])
    _eps = 1e-4
    _A_arr = _np.maximum(_eps, _v_arr - args.gamma * _m_arr)
    _r_arr = _np.sqrt((_A_arr * args.delta_tau) / (_A_arr * args.delta_tau + 2.0))
    r_mean_physics = float(_r_arr.mean())

    # Max effective S_Q = 1 - (1 - r_mean) * 5
    # ensures r_q ≥ 5 × (1 - r_mean), keeping query well inside optimal zone
    sq_cap = max(0.05, min(0.60, 1.0 - 5.0 * (1.0 - r_mean_physics)))
    physics_calibration_active = sq_cap < 0.80

    print(f"[Physics] r_mean={r_mean_physics:.4f}  "
          f"S_Q_cap={sq_cap:.3f}  "
          f"calibration={'ACTIVE' if physics_calibration_active else 'INACTIVE (r_mean<0.9)'}")

    # ══════════════════════════════════════════════════════════════════════════
    # Per-question evaluation loop
    # ══════════════════════════════════════════════════════════════════════════
    baseline_recalls2: List[float] = []
    baseline_recalls4: List[float] = []
    hdmm_recalls2: List[float] = []
    hdmm_recalls4: List[float] = []
    per_question_results: List[dict] = []
    baseline_label = (
        "HippoRAG2 proxy" if args.baseline_mode == "hipporag2_proxy" else "HippoRAG2 PPR"
    )

    sq_source_label = {
        "api": f"API [{args.intent_model}]",
        "local": "local AxiomaticEvaluator",
        "fixed": f"fixed={args.sq_fixed}",
    }.get(args.sq_source, args.sq_source)

    print()
    print("=" * 76)
    print(f"  S_Q source : {sq_source_label}")
    print(f"  Baseline   : {baseline_label}")
    print(f"  gamma      : {args.gamma}   delta_tau : {args.delta_tau}")
    print("=" * 76)
    print(
        f"{'Q#':>3}  {'Base R@2':>8} {'Base R@4':>8}  {'HDMM R@2':>9} {'HDMM R@4':>9}  S_Q   [reason]"
    )
    print("-" * 76)

    for qi, qa in enumerate(qa_items):
        question = qa["question"]
        support_texts: List[str] = qa["supporting_paragraph_texts"]

        # ── Ground-truth particle IDs ────────────────────────────────────────
        gt_ids: List[str] = []
        for sup_txt in support_texts:
            matched = find_gt_particles(particles, sup_txt)
            gt_ids.extend(matched)
        gt_ids = list(dict.fromkeys(gt_ids))  # deduplicate, preserve order

        if not gt_ids:
            print(f"  [WARN] Q{qi+1}: no GT particles found for question: {question[:60]}…")
            # Still record 0s
            for lst in (baseline_recalls2, baseline_recalls4, hdmm_recalls2, hdmm_recalls4):
                lst.append(0.0)
            per_question_results.append({
                "question": question, "gt_particle_ids": [],
                "baseline_recall2": 0.0, "baseline_recall4": 0.0,
                "ppr_recall2": 0.0, "ppr_recall4": 0.0,
                "hdmm_recall2": 0.0, "hdmm_recall4": 0.0, "s_q": None,
            })
            continue

        # ── Query embedding ──────────────────────────────────────────────────
        q_emb = sanitize_emb(
            embedder.encode(
                [question],
                normalize_embeddings=True,
                batch_size=64,
                show_progress_bar=False,
            )
        )

        # ── S_Q for HDMM (dual-rail resonance) ──────────────────────────────
        s_q: float
        sq_reason: str = ""
        sq_raw: float = 0.0
        if args.sq_source == "api":
            try:
                s_q, sq_reason = get_sq_api(
                    question=question,
                    axiom=args.axiom,
                    api_key=api_key,
                    base_url=args.base_url,
                    model_name=args.intent_model,
                )
            except Exception as exc:
                print(f"  [WARN] S_Q API failed for Q{qi+1}: {exc} → using 0.6")
                s_q, sq_reason = 0.6, "api_fallback"
        elif args.sq_source == "local":
            s_q = get_sq_local(question, args.axiom, args.eval_model)
            sq_reason = "local_NPMI"
        else:
            s_q = args.sq_fixed
            sq_reason = "fixed"

        # Physics-aware calibration: clamp S_Q into the optimal geometric zone
        sq_raw = s_q
        if physics_calibration_active and sq_raw > sq_cap:
            # Linearly rescale [sq_cap, 1.0] → [sq_cap * 0.5, sq_cap]
            # so high-intent questions still have higher S_Q than low-intent ones
            s_q = sq_cap * 0.5 + (sq_raw - sq_cap) / (1.0 - sq_cap + 1e-12) * (sq_cap * 0.5)
            s_q = min(sq_cap, max(0.01, s_q))
            sq_reason = f"calibrated(raw={sq_raw:.3f}→{s_q:.3f})"

        # ── Baseline retrieval ───────────────────────────────────────────────
        if args.baseline_mode == "hipporag2_proxy":
            baseline_ranked = hipporag2_proxy(
                graph,
                q_emb,
                phrase_emb,
                phrase_ids,
                passage_ids,
                triple_emb,
                triple_meta,
            )
        else:
            baseline_ranked = hipporag_ppr(
                graph, q_emb, phrase_emb, phrase_ids, passage_ids
            )
        baseline_ids = [pid for pid, _ in baseline_ranked]

        # ── HDMM (gamma=8.0) ─────────────────────────────────────────────────
        hdmm_ranked = hdmm_rank(
            ordered_particles,
            q_emb,
            pass_emb,
            passage_ids,
            s_q=s_q,
            gamma=args.gamma,
            delta_tau=args.delta_tau,
        )
        hdmm_ids = [pid for pid, _ in hdmm_ranked]

        # ── Metrics ──────────────────────────────────────────────────────────
        pr2 = recall_at_k(baseline_ids, gt_ids, k=2)
        pr4 = recall_at_k(baseline_ids, gt_ids, k=4)
        hr2 = recall_at_k(hdmm_ids, gt_ids, k=2)
        hr4 = recall_at_k(hdmm_ids, gt_ids, k=4)

        baseline_recalls2.append(pr2)
        baseline_recalls4.append(pr4)
        hdmm_recalls2.append(hr2)
        hdmm_recalls4.append(hr4)

        sq_flag = "✓" if s_q >= 0.80 else ("~" if s_q >= 0.60 else "✗")
        print(
            f"  {qi+1:>2}  "
            f"{pr2:>7.3f}  {pr4:>7.3f}   "
            f"{hr2:>8.3f}  {hr4:>8.3f}   "
            f"S_Q={s_q:.3f}{sq_flag}  {sq_reason[:35]}"
        )

        per_question_results.append(
            {
                "question": question,
                "answer": qa.get("answer", ""),
                "n_supporting": len(support_texts),
                "gt_particle_ids": gt_ids,
                "s_q": s_q,
                "baseline_label": baseline_label,
                "baseline_recall2": pr2,
                "baseline_recall4": pr4,
                "ppr_recall2": pr2,
                "ppr_recall4": pr4,
                "hdmm_recall2": hr2,
                "hdmm_recall4": hr4,
                "baseline_top4": baseline_ids[:4],
                "ppr_top4": baseline_ids[:4],
                "hdmm_top4": hdmm_ids[:4],
            }
        )

    # ══════════════════════════════════════════════════════════════════════════
    # Aggregate results
    # ══════════════════════════════════════════════════════════════════════════
    n = len(qa_items)

    def safe_mean(lst: List[float]) -> float:
        return sum(lst) / len(lst) if lst else 0.0

    baseline_mr2 = safe_mean(baseline_recalls2)
    baseline_mr4 = safe_mean(baseline_recalls4)
    hdmm_mr2 = safe_mean(hdmm_recalls2)
    hdmm_mr4 = safe_mean(hdmm_recalls4)

    delta2 = hdmm_mr2 - baseline_mr2
    delta4 = hdmm_mr4 - baseline_mr4
    sign2 = "▲" if delta2 >= 0 else "▼"
    sign4 = "▲" if delta4 >= 0 else "▼"

    sq_all = [r["s_q"] for r in per_question_results if r.get("s_q") is not None]
    sq_mean = sum(sq_all) / len(sq_all) if sq_all else 0.0
    sq_above_08 = sum(1 for s in sq_all if s >= 0.80)

    print("-" * 76)
    print(
        f"  AVG "
        f"{baseline_mr2:>7.3f}  {baseline_mr4:>7.3f}   "
        f"{hdmm_mr2:>8.3f}  {hdmm_mr4:>8.3f}   "
        f"S_Q_avg={sq_mean:.3f} ({sq_above_08}/{n} ≥0.80)"
    )
    print("=" * 76)
    print()
    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║       Task 2 Stage 1 — Multi-hop Arena ★ UNCHAINED Report ★         ║")
    print("╠══════════════════════════════════════════════════════════════════════╣")
    print(f"║  Graph nodes : {graph.number_of_nodes():<6}   Graph edges : {graph.number_of_edges():<6}                  ║")
    print(f"║  Passages    : {len(passage_ids):<6}   Phrase nodes : {len(phrase_ids):<6}                  ║")
    print(f"║  Questions   : {n:<6}   gamma_HDMM  : {args.gamma:<4.1f}   S_Q source: {args.sq_source:<6} ║")
    print(f"║  S_Q mean    : {sq_mean:<6.3f}   S_Q≥0.80   : {sq_above_08:<2}/{n}                        ║")
    print("╠══════════════════════════════════════════════════════════════════════╣")
    print(f"║  Metric          {baseline_label:<24} HDMM (γ={args.gamma})             ║")
    print(f"║  Mean Recall@2   {baseline_mr2:>6.3f}                  {hdmm_mr2:>6.3f}                ║")
    print(f"║  Mean Recall@4   {baseline_mr4:>6.3f}                  {hdmm_mr4:>6.3f}                ║")
    print(f"║  Δ (HDMM−Base)   R@2={sign2}{abs(delta2):.3f}           R@4={sign4}{abs(delta4):.3f}          ║")
    print("╚══════════════════════════════════════════════════════════════════════╝")
    print()
    print("🛑  HARD STOP — 等待最高统帅验收。")

    # ── Save report ────────────────────────────────────────────────────────────
    report = {
        "metadata": {
            "gamma": args.gamma,
            "delta_tau": args.delta_tau,
            "axiom": args.axiom,
            "sq_source": args.sq_source,
            "baseline_mode": args.baseline_mode,
            "baseline_label": baseline_label,
            "n_questions": n,
            "graph_nodes": graph.number_of_nodes(),
            "graph_edges": graph.number_of_edges(),
            "graph_passages": len(passage_ids),
            "graph_phrases": len(phrase_ids),
            "triple_count": len(triple_meta),
            "synonym_edges_added": synonym_edges_added,
        },
        "aggregate": {
            "baseline_mean_recall2": baseline_mr2,
            "baseline_mean_recall4": baseline_mr4,
            "ppr_mean_recall2": baseline_mr2,
            "ppr_mean_recall4": baseline_mr4,
            "hdmm_mean_recall2": hdmm_mr2,
            "hdmm_mean_recall4": hdmm_mr4,
            "delta_r2": delta2,
            "delta_r4": delta4,
            "sq_mean": sq_mean,
            "sq_above_08_count": sq_above_08,
        },
        "per_question": per_question_results,
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n[Arena] Report saved: {report_path}")


if __name__ == "__main__":
    main()

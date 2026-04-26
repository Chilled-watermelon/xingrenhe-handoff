#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task A: Extract 5 needle physical state rows and write CSV.
gamma=8.0, delta_tau=500, s_q=0.95  (same as Phase 3)
"""
from __future__ import annotations
import csv, json, math, sys
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from experiments.verify_retrieval_loop import QUERY, build_graph, sanitize_emb

GAMMA = 8.0; DELTA_TAU = 500.0; S_Q = 0.95; EPS = 1e-4; EPS_S = 1e-5

SAMPLES = [
    ("A", "data/benchmark_pool/Sample_A.json", "evt_1006"),
    ("B", "data/benchmark_pool/Sample_B.json", "evt_0092"),
    ("C", "data/benchmark_pool/Sample_C.json", "evt_1413"),
    ("D", "data/benchmark_pool/Sample_D.json", "evt_0531"),
    ("E", "data/benchmark_pool/Sample_E.json", "evt_0312"),
]

embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
_q_emb_cache = None


def q_emb():
    global _q_emb_cache
    if _q_emb_cache is None:
        _q_emb_cache = sanitize_emb(embedder.encode([QUERY], normalize_embeddings=True))
    return _q_emb_cache


def extract(sid: str, snap_path: str, needle_id: str) -> dict:
    np.seterr(all="ignore")
    graph, particles, _, _ = build_graph(Path(snap_path))
    passage_ids = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "passage"]
    texts = [str(graph.nodes[n]["text"]) for n in passage_ids]
    by_id = {str(p["particle_id"]): p for p in particles}
    if needle_id not in by_id:
        raise RuntimeError(f"Needle {needle_id} missing in {snap_path}")
    pe = sanitize_emb(embedder.encode(texts, normalize_embeddings=True))
    cos = (q_emb() @ pe.T).reshape(-1)
    pid2i = {pid: i for i, pid in enumerate(passage_ids)}
    if needle_id not in pid2i:
        raise RuntimeError(f"Needle {needle_id} not in passage_ids of {snap_path}")
    idx = pid2i[needle_id]
    m_val = float(by_id[needle_id]["physics"]["m"])
    v_val = float(by_id[needle_id]["physics"]["v"])
    A_val = max(EPS, v_val - GAMMA * m_val)
    r_val = math.sqrt((A_val * DELTA_TAU) / (A_val * DELTA_TAU + 2.0))
    cos_val = float(cos[idx])
    rq = 1.0 - S_Q
    c = S_Q
    sq = rq * rq + r_val * r_val - 2 * rq * r_val * cos_val
    denom = (1 - c * rq * rq) * (1 - c * r_val * r_val)
    z = max(1 + 1e-12, 1 + 2 * c * sq / max(denom, 1e-12))
    d_c = math.acosh(z) / math.sqrt(c + EPS_S)
    return {
        "Sample_ID": sid,
        "Needle_ID": needle_id,
        "Mass_m": round(m_val, 6),
        "Velocity_v": round(v_val, 6),
        "Effective_Action_A": round(A_val, 6),
        "Radial_Distance_r": round(r_val, 6),
        "Cosine_Similarity": round(cos_val, 6),
        "Hyperbolic_Distance_dc": round(d_c, 6),
    }


def main() -> None:
    rows = [extract(sid, sp, nid) for sid, sp, nid in SAMPLES]
    out = Path("data/task1_needles_physical_states.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "Sample_ID", "Needle_ID", "Mass_m", "Velocity_v",
        "Effective_Action_A", "Radial_Distance_r", "Cosine_Similarity", "Hyperbolic_Distance_dc",
    ]
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    header = "| Sample | Needle_ID | Mass(m) | Velocity(v) | Eff.Action(A) | Radial_r | Cos(θ) | d_c |"
    sep =    "|---|---|---:|---:|---:|---:|---:|---:|"
    print(header); print(sep)
    for r in rows:
        print(f"| {r['Sample_ID']} | {r['Needle_ID']} | {r['Mass_m']} | {r['Velocity_v']} "
              f"| {r['Effective_Action_A']} | {r['Radial_Distance_r']} "
              f"| {r['Cosine_Similarity']} | {r['Hyperbolic_Distance_dc']} |")
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()

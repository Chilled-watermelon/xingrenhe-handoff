#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_hdmm_on_hipporag2_bench.py
───────────────────────────────
在官方 HippoRAG2 reproduce 数据集上比较 PPR / HippoRAG2-proxy / HDMM。

前置条件：
  已运行 build_bench_artifacts.py 生成 data/official_bench/{dataset}/

输出：
  data/official_bench/{dataset}/eval_gamma{g}_sq{sq}_n{N}{suffix}.json
  （可选 --output-suffix，例如换 NV-Embed-v2 时避免覆盖 MiniLM 结果）

包含 Recall@2, @4, @5, @10（与 HippoRAG2 官方代码相同公式）。
aggregate 含 artifact_embedder / artifact_openie_source / n_questions_load_cap 等溯源字段（新跑评测即有）。

用法示例：
  python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique
  python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique --n-questions 100
  python experiments/run_hdmm_on_hipporag2_bench.py --all
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import networkx as nx
import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HR2_ROOT     = PROJECT_ROOT / "third_party" / "HippoRAG"
BENCH_DIR    = PROJECT_ROOT / "data" / "official_bench"
sys.path.insert(0, str(PROJECT_ROOT))

DATASETS = ["musique", "hotpotqa", "2wikimultihopqa"]
K_LIST   = [2, 4, 5, 10]
TOPK     = 20


class AutoModelEmbedder:
    """Small wrapper for NV-Embed-v2's official AutoModel.encode API."""

    def __init__(self, model_name: str, *, device_map: str = "auto") -> None:
        import os

        import torch
        from transformers import AutoModel

        dtype = torch.float16 if torch.cuda.is_available() else torch.float32
        max_memory = {"cpu": os.getenv("NV_MAX_MEMORY_CPU", "160GiB")}
        if torch.cuda.is_available():
            for idx in range(torch.cuda.device_count()):
                max_memory[idx] = os.getenv("NV_MAX_MEMORY_CUDA", "6GiB")

        offload_folder = os.getenv(
            "NV_OFFLOAD_FOLDER",
            str(PROJECT_ROOT / "data" / "official_bench" / "nv_embed_offload"),
        )
        Path(offload_folder).mkdir(parents=True, exist_ok=True)

        self.max_length = int(os.getenv("NV_MAX_LENGTH", "512"))
        self.model = AutoModel.from_pretrained(
            model_name,
            trust_remote_code=True,
            torch_dtype=dtype,
            device_map=device_map,
            max_memory=max_memory,
            offload_folder=offload_folder,
            low_cpu_mem_usage=True,
        )
        print(f"  AutoModel device map: {getattr(self.model, 'hf_device_map', None)}", flush=True)

    def encode(self, texts, *, normalize_embeddings=True, batch_size=1,
               show_progress_bar=False, convert_to_numpy=True):
        import torch

        chunks = []
        t0 = time.time()
        for i in range(0, len(texts), batch_size):
            with torch.no_grad():
                emb = self.model.encode(
                    texts[i:i + batch_size],
                    batch_size=min(batch_size, len(texts) - i),
                    max_length=self.max_length,
                    num_workers=0,
                )
            if isinstance(emb, torch.Tensor):
                emb = emb.detach().float().cpu().numpy()
            else:
                emb = np.asarray(emb, dtype=np.float32)
            chunks.append(emb)
            done = min(i + batch_size, len(texts))
            if show_progress_bar and (done == len(texts) or done % max(1, batch_size * 50) == 0):
                rate = done / max(1e-6, time.time() - t0)
                eta = (len(texts) - done) / max(1e-6, rate)
                print(f"    encoded {done:,}/{len(texts):,}  rate={rate:.2f}/s  ETA={eta/60:.1f}m", flush=True)
        arr = np.concatenate(chunks, axis=0) if chunks else np.zeros((0, 4096), dtype=np.float32)
        if normalize_embeddings:
            norm = np.linalg.norm(arr, axis=1, keepdims=True)
            arr = arr / np.clip(norm, 1e-12, None)
        return arr.astype(np.float32)

    def get_embedding_dimension(self) -> int:
        cfg = getattr(self.model, "config", None)
        return int(getattr(cfg, "hidden_size", 4096))


def load_embedder(embedder_name: str, device: str = None):
    if device == "auto-map":
        return AutoModelEmbedder(embedder_name, device_map="auto")
    if device:
        try:
            import torch as _torch
            mk = {"torch_dtype": _torch.float16} if device in ("mps", "cuda") else None
            return SentenceTransformer(embedder_name, device=device,
                                       model_kwargs=mk, trust_remote_code=True)
        except TypeError:
            return SentenceTransformer(embedder_name, device=device)
    return SentenceTransformer(embedder_name)

# HippoRAG2 proxy constants
HIPPO_TRIPLE_SEED_K  = 5
HIPPO_PHRASE_SEED_K  = 5
HIPPO_PASSAGE_WEIGHT = 0.05
PPR_ALPHA            = 0.85


# ══════════════════════════════════════════════════════════════════════════════
# Artifact loading
# ══════════════════════════════════════════════════════════════════════════════

def load_artifacts(dataset: str, art_suffix: str = ""):
    d = BENCH_DIR / dataset
    suf = f"_{art_suffix}" if art_suffix else ""
    info_file = f"build_info{suf}.json"
    if not (d / info_file).exists():
        raise FileNotFoundError(
            f"Artifacts missing for '{dataset}' at {d}/{info_file}.\n"
            f"Run:  python experiments/build_bench_artifacts.py --dataset {dataset}"
            + (f" --out-suffix {art_suffix}" if art_suffix else "")
        )

    print(f"  Loading artifacts from {d}{f' (suffix={art_suffix!r})' if art_suffix else ''}…")
    t0 = time.time()

    def suffixed_or_default(stem: str) -> Path:
        suffixed = d / f"{stem}{suf}.json"
        return suffixed if suffixed.exists() else d / f"{stem}.json"

    passage_ids   = json.loads(suffixed_or_default("passage_ids").read_text())
    phrase_ids    = json.loads(suffixed_or_default("phrase_ids").read_text())
    triple_meta   = [tuple(x) for x in json.loads(suffixed_or_default("triple_meta").read_text())]
    passage_texts = json.loads(suffixed_or_default("passage_texts").read_text())
    phrase_texts  = json.loads(suffixed_or_default("phrase_texts").read_text())
    edges         = json.loads(suffixed_or_default("edges").read_text())

    pass_emb   = np.load(str(d / f"pass_emb{suf}.npy")).astype(np.float64)
    phrase_emb = np.load(str(d / f"phrase_emb{suf}.npy")).astype(np.float64)
    triple_emb = np.load(str(d / f"triple_emb{suf}.npy")).astype(np.float64)

    info = json.loads((d / info_file).read_text())
    print(f"  Loaded: {len(passage_ids)} passages, {len(phrase_ids)} phrases, "
          f"{len(triple_meta)} triples  ({time.time()-t0:.1f}s)")
    print(f"  Embedder: {info.get('embedder','?')}  dim={info.get('embedding_dim','?')}")

    # Rebuild NetworkX graph (fast — just edge reconstruction from raw list)
    print("  Rebuilding graph…", end="", flush=True)
    t1 = time.time()
    G = nx.Graph()
    pid_set = set(passage_ids)
    eid_set = set(phrase_ids)
    for pid in passage_ids:
        G.add_node(pid, node_type="passage")
    for eid in phrase_ids:
        G.add_node(eid, node_type="phrase", text=phrase_texts.get(eid, ""))
    for e in edges:
        G.add_edge(e["u"], e["v"],
                   edge_type=e["edge_type"],
                   relation=e.get("relation", ""),
                   weight=e.get("weight", 1.0))
    print(f" {G.number_of_nodes()} nodes, {G.number_of_edges()} edges  ({time.time()-t1:.1f}s)")

    return G, passage_ids, phrase_ids, triple_meta, passage_texts, pass_emb, phrase_emb, triple_emb, info


# ══════════════════════════════════════════════════════════════════════════════
# Retrieval algorithms
# ══════════════════════════════════════════════════════════════════════════════

def sanitize_emb(x: np.ndarray) -> np.ndarray:
    x = np.nan_to_num(x.astype(np.float64), nan=0.0, posinf=0.0, neginf=0.0)
    return np.clip(x, -1.0, 1.0)


def hipporag_ppr(G, q_emb, phrase_emb, phrase_ids, passage_ids,
                 seed_topk=8, alpha=PPR_ALPHA):
    sims = (q_emb @ phrase_emb.T).reshape(-1)
    top  = np.argsort(-sims)[:seed_topk]
    pers = {n: 0.0 for n in G.nodes}
    total = sum(max(1e-8, float(sims[i])) for i in top)
    for i in top:
        pers[phrase_ids[i]] = max(1e-8, float(sims[i])) / total
    pr = nx.pagerank(G, alpha=alpha, personalization=pers, weight="weight")
    return sorted([(pid, float(pr.get(pid, 0.0))) for pid in passage_ids],
                  key=lambda x: x[1], reverse=True)


def hipporag2_proxy(G, q_emb, phrase_emb, phrase_ids, passage_ids,
                    triple_emb, triple_meta, alpha=PPR_ALPHA):
    pers = {n: 0.0 for n in G.nodes}
    if triple_emb.shape[0] > 0:
        tsims = (q_emb @ triple_emb.T).reshape(-1)
        top   = np.argsort(-tsims)[:HIPPO_TRIPLE_SEED_K]
        pscores: Dict[str, float] = {}
        for ti in top:
            u, v = triple_meta[int(ti)]
            s = max(1e-8, float(tsims[int(ti)]))
            pscores[u] = max(pscores.get(u, 0.0), s)
            pscores[v] = max(pscores.get(v, 0.0), s)
        top_p = sorted(pscores.items(), key=lambda x: x[1], reverse=True)[:HIPPO_PHRASE_SEED_K]
        tot   = sum(s for _, s in top_p)
        if tot > 0:
            for pid, s in top_p:
                pers[pid] = s / tot
    else:
        sims = (q_emb @ phrase_emb.T).reshape(-1)
        top  = np.argsort(-sims)[:HIPPO_PHRASE_SEED_K]
        tot  = sum(max(1e-8, float(sims[i])) for i in top)
        if tot > 0:
            for i in top:
                pers[phrase_ids[int(i)]] = max(1e-8, float(sims[int(i)])) / tot

    pw = HIPPO_PASSAGE_WEIGHT / max(1, len(passage_ids))
    for pid in passage_ids:
        pers[pid] = pers.get(pid, 0.0) + pw
    tot = sum(pers.values())
    if tot > 0:
        for k in pers: pers[k] /= tot
    pr = nx.pagerank(G, alpha=alpha, personalization=pers, weight="weight")
    return sorted([(pid, float(pr.get(pid, 0.0))) for pid in passage_ids],
                  key=lambda x: x[1], reverse=True)


def hdmm_rank(passage_ids, q_emb, pass_emb,
              s_q=0.6, gamma=1.0, delta_tau=500.0, eps=1e-4, eps_s=1e-5):
    """HDMM on static corpus: m=0, v=1 for every particle."""
    n = len(passage_ids)
    m = np.zeros(n, dtype=np.float64)
    v = np.ones(n,  dtype=np.float64)
    A = np.maximum(eps, v - gamma * m)   # = 1 for static corpus
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))

    c   = min(0.999, max(0.001, float(s_q)))
    r_q = 1.0 - c
    cos = (q_emb @ pass_emb.T).reshape(-1)
    sq  = r_q**2 + r**2 - 2.0 * r_q * r * cos
    den = (1.0 - c * r_q**2) * (1.0 - c * r**2)
    z   = 1.0 + 2.0 * c * sq / np.clip(den, 1e-12, None)
    z   = np.clip(z, 1.0 + 1e-12, None)
    d   = np.arccosh(z) / math.sqrt(c + eps_s)
    return [(passage_ids[i], float(d[i])) for i in np.argsort(d)]


# ══════════════════════════════════════════════════════════════════════════════
# Gold-doc parsing
# ══════════════════════════════════════════════════════════════════════════════

def get_gold_docs(sample: dict, dataset: str) -> List[str]:
    if "supporting_facts" in sample:
        gold_titles = {item[0] for item in sample["supporting_facts"]}
        if dataset.startswith("hotpotqa"):
            return [f"{c[0]}\n{''.join(c[1])}"
                    for c in sample["context"] if c[0] in gold_titles]
        return [f"{c[0]}\n{' '.join(c[1])}"
                for c in sample["context"] if c[0] in gold_titles]
    if "contexts" in sample:
        return [f"{c['title']}\n{c['text']}"
                for c in sample["contexts"] if c.get("is_supporting")]
    gold = []
    for p in sample["paragraphs"]:
        if p.get("is_supporting") is False:
            continue
        t = p.get("text", p.get("paragraph_text", ""))
        gold.append(f"{p['title']}\n{t}")
    return list(set(gold))


# ══════════════════════════════════════════════════════════════════════════════
# Recall
# ══════════════════════════════════════════════════════════════════════════════

def recall_at_k(ranked_ids, gold_texts, passage_texts, k):
    top_texts = {passage_texts.get(pid, "") for pid in ranked_ids[:k]}
    gold_set  = set(gold_texts)
    if not gold_set:
        return 0.0
    return len(top_texts & gold_set) / len(gold_set)


def safe_mean(lst): return float(np.mean(lst)) if lst else 0.0


# ══════════════════════════════════════════════════════════════════════════════
# Evaluation driver
# ══════════════════════════════════════════════════════════════════════════════

def eval_dataset(dataset: str, n_questions: int,
                 gamma: float, sq: float, delta_tau: float,
                 embedder_name: str, art_suffix: str = "",
                 device: str = None) -> dict:
    print(f"\n{'='*70}")
    print(f"  EVAL  {dataset}  N={n_questions}  γ={gamma}  sq={sq}"
          + (f"  art_suffix={art_suffix!r}" if art_suffix else ""))
    print(f"{'='*70}")

    # ── Load artifacts ──────────────────────────────────────────────────────
    G, passage_ids, phrase_ids, triple_meta, passage_texts, pass_emb, phrase_emb, triple_emb, art_info = \
        load_artifacts(dataset, art_suffix=art_suffix)

    # ── Load QA questions ───────────────────────────────────────────────────
    qa_path = HR2_ROOT / "reproduce" / "dataset" / f"{dataset}.json"
    qa_list = json.loads(qa_path.read_text())[:n_questions]
    print(f"  Questions: {len(qa_list)}")

    # ── Load embedder for query encoding ────────────────────────────────────
    print(f"  Loading embedder for queries: {embedder_name} (device={device or 'auto'})…")
    embedder = load_embedder(embedder_name, device=device)
    _ged = getattr(embedder, "get_embedding_dimension", None)
    d_cli = int(_ged()) if callable(_ged) else int(embedder.get_sentence_embedding_dimension())
    d_art = int(art_info.get("embedding_dim", 0) or 0)
    if d_art and d_cli != d_art:
        raise ValueError(
            f"Query embedder output dim={d_cli} but artifacts dim={d_art} "
            f"(built with {art_info.get('embedder')!r}). "
            f"Rebuild: python experiments/build_bench_artifacts.py --dataset {dataset} "
            f"--embedder {embedder_name} --force"
        )
    art_emb = art_info.get("embedder")
    if art_emb and art_emb != embedder_name:
        print(
            f"  WARNING: artifacts built with embedder {art_emb!r}, "
            f"but queries use {embedder_name!r}. Metrics are not cross-model comparable; "
            f"use matching --embedder or rebuild artifacts.",
            flush=True,
        )

    # ── Run retrieval ────────────────────────────────────────────────────────
    accum = {m: {k: [] for k in K_LIST} for m in ("ppr", "proxy", "hdmm")}
    per_q = []
    t0 = time.time()

    for qi, sample in enumerate(qa_list):
        if qi % 50 == 0:
            elapsed = time.time() - t0
            eta = elapsed / max(1, qi) * (len(qa_list) - qi)
            print(f"  Q {qi+1:>4}/{len(qa_list)}  elapsed={elapsed:.0f}s  ETA={eta:.0f}s",
                  flush=True)

        gold = get_gold_docs(sample, dataset)
        if not gold:
            continue

        q_emb = sanitize_emb(
            embedder.encode([sample["question"]], normalize_embeddings=True,
                            show_progress_bar=False)
        )

        ppr_ids   = [p for p, _ in hipporag_ppr(G, q_emb, phrase_emb, phrase_ids, passage_ids)]
        proxy_ids = [p for p, _ in hipporag2_proxy(G, q_emb, phrase_emb, phrase_ids, passage_ids,
                                                    triple_emb, triple_meta)]
        hdmm_ids  = [p for p, _ in hdmm_rank(passage_ids, q_emb, pass_emb,
                                              s_q=sq, gamma=gamma, delta_tau=delta_tau)]

        row = {"question": sample["question"],
               "answer":   sample.get("answer", ""),
               "n_gold":   len(gold)}
        for k in K_LIST:
            rp  = recall_at_k(ppr_ids,   gold, passage_texts, k)
            rx  = recall_at_k(proxy_ids, gold, passage_texts, k)
            rh  = recall_at_k(hdmm_ids,  gold, passage_texts, k)
            accum["ppr"][k].append(rp)
            accum["proxy"][k].append(rx)
            accum["hdmm"][k].append(rh)
            row[f"ppr_r{k}"]   = rp
            row[f"proxy_r{k}"] = rx
            row[f"hdmm_r{k}"]  = rh
        per_q.append(row)

    # ── Aggregate ────────────────────────────────────────────────────────────
    print(f"\n{'='*70}")
    hdr = f"{'Metric':<16} {'PPR':>8} {'H2-proxy':>10} {'HDMM':>8}  "
    hdr += f"{'Δ(HDMM-PPR)':>13}  {'Δ(HDMM-H2)':>12}"
    print(hdr)
    print(f"{'='*70}")
    agg = {
        "dataset": dataset,
        "n_questions": len(per_q),
        "n_questions_load_cap": n_questions,
        "gamma": gamma, "delta_tau": delta_tau, "sq": sq,
        "embedder": embedder_name,
        # 与 build_info.json 对齐的溯源（旧 JSON 重跑评测后会自动补齐）
        "artifact_embedder": art_info.get("embedder"),
        "artifact_embedding_dim": art_info.get("embedding_dim"),
        "artifact_openie_source": art_info.get("openie_source"),
    }
    for k in K_LIST:
        mp = safe_mean(accum["ppr"][k])
        mx = safe_mean(accum["proxy"][k])
        mh = safe_mean(accum["hdmm"][k])
        d1, d2 = mh - mp, mh - mx
        agg[f"ppr_recall{k}"]   = round(mp, 4)
        agg[f"proxy_recall{k}"] = round(mx, 4)
        agg[f"hdmm_recall{k}"]  = round(mh, 4)
        agg[f"delta_ppr_{k}"]   = round(d1, 4)
        agg[f"delta_proxy_{k}"] = round(d2, 4)
        flag = "✓" if d1 > 0 and d2 > 0 else ("~" if d1 > 0 else "✗")
        print(f"  Recall@{k:<9} {mp:>8.4f}  {mx:>8.4f}  {mh:>8.4f}  "
              f"{d1:>+12.4f}  {d2:>+11.4f}  {flag}")
    print(f"{'='*70}")
    print(f"  Total eval time: {time.time()-t0:.0f}s")

    return {"aggregate": agg, "per_question": per_q}


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(description="Eval HDMM vs HippoRAG2 on official benchmarks")
    parser.add_argument("--dataset", choices=DATASETS + ["all"], default="musique")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--n-questions", type=int, default=1000)
    parser.add_argument("--gamma",     type=float, default=1.0)
    parser.add_argument("--sq",        type=float, default=0.6)
    parser.add_argument("--delta-tau", type=float, default=500.0)
    parser.add_argument("--embedder",  default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument(
        "--output-suffix",
        default="",
        help="输出文件名后缀（在 .json 之前），如 _NV-Embed-v2；禁止含 / 或 ..",
    )
    parser.add_argument(
        "--art-suffix",
        default="",
        help="加载 suffix-named artifacts (pass_emb_<suf>.npy + build_info_<suf>.json)；空 = legacy。",
    )
    parser.add_argument(
        "--device",
        default=None,
        help="Optional device override (cpu/mps/cuda). Default: SentenceTransformer auto-pick.",
    )
    args = parser.parse_args()

    suf = (args.output_suffix or "").strip()
    if ".." in suf or "/" in suf or "\\" in suf:
        raise SystemExit("--output-suffix must not contain path separators or '..'")
    if suf and not suf.startswith("_"):
        suf = "_" + suf

    art_suffix = (args.art_suffix or "").strip()
    if ".." in art_suffix or "/" in art_suffix or "\\" in art_suffix:
        raise SystemExit("--art-suffix must not contain path separators or '..'")

    targets = DATASETS if (args.all or args.dataset == "all") else [args.dataset]
    for ds in targets:
        result = eval_dataset(ds, args.n_questions, args.gamma, args.sq,
                              args.delta_tau, args.embedder,
                              art_suffix=art_suffix, device=args.device)
        out = (BENCH_DIR / ds /
               f"eval_gamma{args.gamma}_sq{args.sq}_n{args.n_questions}{suf}.json")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, ensure_ascii=False, indent=2))
        print(f"  Saved → {out}")

    print("\n[All done]")


if __name__ == "__main__":
    main()

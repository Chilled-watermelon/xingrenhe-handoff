#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_bench_artifacts.py
────────────────────────
一次性构建 HippoRAG2 官方 reproduce benchmark 的所有可复用 artifacts：

  ├── data/official_bench/{dataset}/
  │   ├── build_info.json          # 构建元数据（版本、配置、文件 hash）
  │   ├── passage_ids.json         # 有序 passage-id 列表
  │   ├── phrase_ids.json          # 有序 phrase-id 列表
  │   ├── triple_meta.json         # [(u, v), ...]  triple 端点
  │   ├── passage_texts.json       # {pid: "title\\ntext"}
  │   ├── pass_emb.npy             # (n_passages, D) float32
  │   ├── phrase_emb.npy           # (n_phrases, D) float32
  │   ├── triple_emb.npy           # (n_triples, D) float32
  │   └── edges.json               # [{u, v, edge_type, relation?, weight}]

用法：
  # 构建单个数据集（幂等，已存在会跳过）
  python experiments/build_bench_artifacts.py --dataset musique

  # 强制重建
  python experiments/build_bench_artifacts.py --dataset musique --force

  # 全部三个数据集
  python experiments/build_bench_artifacts.py --all

依赖（均在 .venv_eval / 或 pip install）：
  sentence-transformers, numpy, networkx（仅用于建图检查）

OpenIE 来源：
  third_party/HippoRAG/outputs/{dataset}/openie_results_ner_gpt-4o-mini.json
  （官方仓库附带，无需额外 API 调用）
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
HR2_ROOT     = PROJECT_ROOT / "third_party" / "HippoRAG"
BENCH_DIR    = PROJECT_ROOT / "data" / "official_bench"
sys.path.insert(0, str(PROJECT_ROOT))

DATASETS = ["musique", "hotpotqa", "2wikimultihopqa"]
DEFAULT_EMBEDDER = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_BATCH    = 256
SYNONYM_THRESH   = 0.85   # used only if --add-synonyms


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


# ══════════════════════════════════════════════════════════════════════════════
# Helpers
# ══════════════════════════════════════════════════════════════════════════════

def file_md5(path: Path, nbytes: int = 4096) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        h.update(f.read(nbytes))
    return h.hexdigest()


def sanitize_emb(x: np.ndarray) -> np.ndarray:
    x = np.nan_to_num(x.astype(np.float32), nan=0.0, posinf=0.0, neginf=0.0)
    return np.clip(x, -1.0, 1.0)


# ══════════════════════════════════════════════════════════════════════════════
# Data loading
# ══════════════════════════════════════════════════════════════════════════════

def load_corpus_and_openie(dataset: str) -> Tuple[List[dict], str]:
    """
    Merge corpus + OpenIE cache into enriched doc list.
    Returns (docs, openie_source_note) where note comes from first doc's
    ``openie_source`` if present, else a default string for official cache.
    """
    corpus_path = HR2_ROOT / "reproduce" / "dataset" / f"{dataset}_corpus.json"
    openie_path = HR2_ROOT / "outputs" / dataset / "openie_results_ner_gpt-4o-mini.json"

    if not corpus_path.exists():
        raise FileNotFoundError(f"Missing corpus: {corpus_path}")
    if not openie_path.exists():
        raise FileNotFoundError(
            f"Missing cached OpenIE: {openie_path}\n"
            "Clone official HippoRAG2 repo and ensure reproduce/outputs is present."
        )

    corpus  = json.loads(corpus_path.read_text())
    openie  = json.loads(openie_path.read_text())
    oi_docs = openie["docs"]

    oi_by_title: Dict[str, dict] = {od["title"]: od for od in oi_docs}

    openie_src_note = (
        (oi_docs[0].get("openie_source") if oi_docs else None)
        or "gpt-4o-mini (cached in HippoRAG2 official repo)"
    )

    enriched = []
    for i, doc in enumerate(corpus):
        title = doc["title"]
        text  = doc["text"]
        od    = oi_by_title.get(title, {})
        enriched.append({
            "idx":      od.get("idx", f"doc-{i:06d}"),
            "title":    title,
            "text":     text,
            "passage":  f"{title}\n{text}",
            "entities": od.get("extracted_entities", []),
            "triples":  od.get("extracted_triples", []),   # [[h, r, t], ...]
        })
    return enriched, openie_src_note


# ══════════════════════════════════════════════════════════════════════════════
# Graph building (no NetworkX at build time — save raw edge/node lists)
# ══════════════════════════════════════════════════════════════════════════════

def build_raw_graph(docs: List[dict]):
    """
    Returns:
      passage_ids:    List[str]
      phrase_ids:     List[str]
      passage_texts:  Dict[str, str]   pid → "title\\ntext"
      phrase_texts:   Dict[str, str]   eid → entity string
      edges:          List[dict]       raw edge records for serialization
      triple_meta:    List[Tuple[str, str]]  (u_eid, v_eid) for triple edges
    """
    passage_ids:   List[str]  = []
    phrase_ids:    List[str]  = []
    passage_texts: Dict[str, str] = {}
    phrase_texts:  Dict[str, str] = {}
    phrase_set:    Dict[str, bool] = {}

    edges: List[dict] = []

    print(f"  Building raw graph from {len(docs)} docs…")
    t0 = time.time()

    for doc in docs:
        pid = doc["idx"]
        passage_ids.append(pid)
        passage_texts[pid] = doc["passage"]

        for ent in doc["entities"]:
            eid = f"ent::{ent}"
            if eid not in phrase_set:
                phrase_ids.append(eid)
                phrase_texts[eid] = ent
                phrase_set[eid] = True
            # passage → entity link
            edges.append({"u": pid, "v": eid, "edge_type": "passage_entity", "weight": 1.0})

    # triple edges
    triple_meta: List[Tuple[str, str]] = []
    for doc in docs:
        for triple in doc.get("triples", []):
            if len(triple) < 2:
                continue
            h, r = triple[0], triple[1]
            t = triple[2] if len(triple) > 2 else triple[1]
            hid, tid = f"ent::{h}", f"ent::{t}"
            if hid in phrase_set and tid in phrase_set:
                edges.append({
                    "u": hid, "v": tid,
                    "edge_type": "triple_link",
                    "relation": r,
                    "weight": 1.0,
                })
                triple_meta.append((hid, tid))

    print(f"  → {len(passage_ids)} passages, {len(phrase_ids)} phrases, "
          f"{len(triple_meta)} triple edges  ({time.time()-t0:.1f}s)")
    return passage_ids, phrase_ids, passage_texts, phrase_texts, edges, triple_meta


# ══════════════════════════════════════════════════════════════════════════════
# Embedding
# ══════════════════════════════════════════════════════════════════════════════

def batch_encode(embedder: SentenceTransformer,
                 texts: List[str],
                 label: str,
                 batch_size: int = DEFAULT_BATCH) -> np.ndarray:
    t0 = time.time()
    print(f"  Embedding {len(texts):>7,} {label} …", flush=True)
    emb = embedder.encode(
        texts,
        normalize_embeddings=True,
        batch_size=batch_size,
        show_progress_bar=True,
        convert_to_numpy=True,
    )
    emb = sanitize_emb(emb)
    print(f"    Done: {emb.shape}  ({time.time()-t0:.1f}s)  "
          f"~{emb.nbytes/1024/1024:.0f} MB")
    return emb


def embed_triples(
    triple_meta: List[Tuple[str, str]],
    phrase_texts: Dict[str, str],
    edges: List[dict],
    embedder: SentenceTransformer,
    batch_size: int = DEFAULT_BATCH,
) -> np.ndarray:
    edge_map: Dict[Tuple[str, str], str] = {}
    for e in edges:
        if e["edge_type"] == "triple_link":
            edge_map[(e["u"], e["v"])] = e.get("relation", "related_to")

    texts = []
    for u, v in triple_meta:
        u_txt = phrase_texts.get(u, u.replace("ent::", ""))
        v_txt = phrase_texts.get(v, v.replace("ent::", ""))
        rel   = edge_map.get((u, v), "related_to")
        texts.append(f"{u_txt} {rel} {v_txt}")

    if not texts:
        dim_fn = getattr(embedder, "get_embedding_dimension", None)
        dim = int(dim_fn()) if callable(dim_fn) else 384
        return np.zeros((0, dim), dtype=np.float32)

    return batch_encode(embedder, texts, "triples", batch_size)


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


# ══════════════════════════════════════════════════════════════════════════════
# Build orchestrator
# ══════════════════════════════════════════════════════════════════════════════

def build_dataset(dataset: str,
                  embedder_name: str = DEFAULT_EMBEDDER,
                  batch_size: int = DEFAULT_BATCH,
                  force: bool = False,
                  out_suffix: str = "",
                  device: str = None,
                  limit_docs: int = 0) -> Path:
    out_dir = BENCH_DIR / dataset
    out_dir.mkdir(parents=True, exist_ok=True)

    suf = f"_{out_suffix}" if out_suffix else ""
    info_path = out_dir / f"build_info{suf}.json"
    if info_path.exists() and not force:
        print(f"  [{dataset}] Artifacts already exist at {out_dir}. Skipping (use --force to rebuild).")
        return out_dir

    print(f"\n{'='*70}")
    print(f"  Building artifacts for: {dataset}")
    print(f"{'='*70}")
    t_start = time.time()

    # ── 1. Load data ─────────────────────────────────────────────────────────
    print("\n[1] Loading corpus + OpenIE…")
    openie_path = HR2_ROOT / "outputs" / dataset / "openie_results_ner_gpt-4o-mini.json"
    docs, openie_src_note = load_corpus_and_openie(dataset)
    if limit_docs:
        docs = docs[:limit_docs]
        openie_src_note = f"{openie_src_note}; smoke_limit_docs={limit_docs}"

    # ── 2. Build graph structures ─────────────────────────────────────────────
    print("\n[2] Building graph…")
    passage_ids, phrase_ids, passage_texts, phrase_texts, edges, triple_meta = \
        build_raw_graph(docs)

    # ── 3. Load embedder ─────────────────────────────────────────────────────
    print(f"\n[3] Loading embedder: {embedder_name} (device={device or 'auto'})…")
    embedder = load_embedder(embedder_name, device=device)

    # ── 4. Embed passages ─────────────────────────────────────────────────────
    print("\n[4] Embedding passages…")
    passage_text_list = [passage_texts[pid] for pid in passage_ids]
    pass_emb = batch_encode(embedder, passage_text_list, "passages", batch_size)

    # ── 5. Embed phrases ─────────────────────────────────────────────────────
    print("\n[5] Embedding phrases…")
    phrase_text_list = [phrase_texts[eid] for eid in phrase_ids]
    phrase_emb = batch_encode(embedder, phrase_text_list, "phrases", batch_size)

    # ── 6. Embed triples ─────────────────────────────────────────────────────
    print("\n[6] Embedding triples…")
    triple_emb = embed_triples(triple_meta, phrase_texts, edges, embedder, batch_size)

    # ── 7. Save artifacts ─────────────────────────────────────────────────────
    print("\n[7] Saving artifacts…")

    def save_json(obj, name):
        p = out_dir / name
        p.write_text(json.dumps(obj, ensure_ascii=False))
        print(f"    {name:<28} {p.stat().st_size/1024:.0f} KB")
        return p

    def save_npy(arr, name):
        p = out_dir / name
        np.save(str(p), arr)
        print(f"    {name:<28} {p.stat().st_size/1024/1024:.1f} MB  shape={arr.shape}")
        return p

    if out_suffix:
        save_npy(pass_emb,                     f"pass_emb_{out_suffix}.npy")
        save_npy(phrase_emb,                   f"phrase_emb_{out_suffix}.npy")
        save_npy(triple_emb,                   f"triple_emb_{out_suffix}.npy")
        if limit_docs:
            save_json(passage_ids,                 f"passage_ids_{out_suffix}.json")
            save_json(phrase_ids,                  f"phrase_ids_{out_suffix}.json")
            save_json([list(t) for t in triple_meta], f"triple_meta_{out_suffix}.json")
            save_json(passage_texts,               f"passage_texts_{out_suffix}.json")
            save_json(phrase_texts,                f"phrase_texts_{out_suffix}.json")
            save_json(edges,                       f"edges_{out_suffix}.json")
        elif not (out_dir / "passage_ids.json").exists():
            save_json(passage_ids,                 "passage_ids.json")
            save_json(phrase_ids,                  "phrase_ids.json")
            save_json([list(t) for t in triple_meta], "triple_meta.json")
            save_json(passage_texts,               "passage_texts.json")
            save_json(phrase_texts,                "phrase_texts.json")
            save_json(edges,                       "edges.json")
        else:
            print(f"    (graph topology JSONs already present; reused — embedder swap only)")
    else:
        save_json(passage_ids,                 "passage_ids.json")
        save_json(phrase_ids,                  "phrase_ids.json")
        save_json([list(t) for t in triple_meta], "triple_meta.json")
        save_json(passage_texts,               "passage_texts.json")
        save_json(phrase_texts,                "phrase_texts.json")
        save_json(edges,                       "edges.json")
        save_npy(pass_emb,                     "pass_emb.npy")
        save_npy(phrase_emb,                   "phrase_emb.npy")
        save_npy(triple_emb,                   "triple_emb.npy")

    # ── 8. Write build info ───────────────────────────────────────────────────
    elapsed = time.time() - t_start
    info = {
        "dataset":        dataset,
        "embedder":       embedder_name,
        "embedding_dim":  int(pass_emb.shape[1]),
        "n_passages":     len(passage_ids),
        "n_phrases":      len(phrase_ids),
        "n_triple_edges": len(triple_meta),
        "n_graph_edges":  len(edges),
        "openie_source":  openie_src_note,
        "openie_path_md5": file_md5(openie_path),
        "build_elapsed_s": round(elapsed, 1),
        "limit_docs":      int(limit_docs),
    }
    save_json(info, f"build_info{suf}.json")

    print(f"\n  [{dataset}] Artifacts ready → {out_dir}  ({elapsed:.0f}s total)")
    return out_dir


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(description="Build HippoRAG2 benchmark artifacts (one-time)")
    parser.add_argument("--dataset", choices=DATASETS + ["all"], default="musique")
    parser.add_argument("--all", action="store_true", help="Build all three datasets")
    parser.add_argument("--embedder", default=DEFAULT_EMBEDDER)
    parser.add_argument("--batch-size", type=int, default=DEFAULT_BATCH)
    parser.add_argument("--force", action="store_true", help="Rebuild even if artifacts exist")
    parser.add_argument("--out-suffix", default="",
                        help="Suffix for embed/info files (e.g. bge_m3 → pass_emb_bge_m3.npy + build_info_bge_m3.json); "
                             "leaves topology JSONs unchanged. Empty = legacy behavior.")
    parser.add_argument("--device", default=None,
                        help="Optional device override (cpu/mps/cuda). Default: SentenceTransformer auto-pick.")
    parser.add_argument("--limit-docs", type=int, default=0,
                        help="Smoke/debug only: build artifacts from the first N corpus docs.")
    args = parser.parse_args()

    targets = DATASETS if (args.all or args.dataset == "all") else [args.dataset]
    for ds in targets:
        build_dataset(ds, args.embedder, args.batch_size, args.force,
                      out_suffix=args.out_suffix, device=args.device,
                      limit_docs=args.limit_docs)

    print("\n[All done] Artifacts saved to:", BENCH_DIR)


if __name__ == "__main__":
    main()

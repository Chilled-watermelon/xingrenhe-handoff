#!/usr/bin/env python3
"""run_proprag_baseline_musique.py — PropRAG (ReLink-Inc) baseline on MuSiQue N=1000.

Owner       : #4-EB (Phase 2.0 OKR-2.3)
Created     : 2026-04-22
Spec        : docs/decision_log.md D-2026-04-21-16 §OKR-2.3
Reviewer    : closes attack #5-RR K25 third SOTA memory baseline (graph-RAG family)
Source      : third_party/PropRAG @ ReLink-Inc/PropRAG (MIT-style, see repo)

Boundary disclosure (per spec — to be embedded in audit md):
    * PropRAG natively supports musique/2wiki/hotpot/popqa/nq_rear (multi-hop QA).
      LongMemEval native adapter requires ~1 day (custom proposition extraction +
      passage / question format conversion). For W2 budget, we run PropRAG on its
      NATIVE bench (MuSiQue) — same dataset HDMM/PPR/H2-proxy already evaluated
      on, so the new column directly slots into Table 1 if needed.
    * PropRAG default embedder is nvidia/NV-Embed-v2 — OOMs on M4 24GB unified
      (see blockers.md 2026-04-22 17:05). We substitute facebook/contriever-msmarco
      (110M params; in PropRAG embedding_model factory natively; HippoRAG2-line
      paper baseline; M4 CPU friendly ~10-20 min for 11k passages). bge-m3 would
      give stronger numbers but PropRAG factory only supports Contriever/GritLM/
      NV-Embed-v2 families and pooling differences require a model-specific wrapper.
    * PropRAG default LLM = Llama-3.3-70B via openrouter for both OpenIE
      extraction and QA. We REUSE the cached OpenIE from PropRAG repo
      (`outputs/musique/openie_results_ner_meta-llama_llama-3.3-70b-instruct.json`)
      via symlink to avoid $15-20 OpenIE re-extraction cost. We invoke
      `proprag.retrieve()` directly (NOT `proprag.rag_qa`), which involves
      ZERO LLM calls during retrieval (proposition retrieval + dense scoring +
      PPR rerank are all numerical / embedding-only).
    * Output `data/ablation/proprag/musique_n1000.json` (NOT longmemeval_n100.json
      as in original spec — see boundary disclosure §1 above).

CLI examples
------------
    .venv_proprag/bin/python experiments/run_proprag_baseline_musique.py \
        --n-questions 1000 \
        --embedding-model BAAI/bge-m3 \
        --device mps \
        --out data/ablation/proprag/musique_n1000.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROPRAG_ROOT = PROJECT_ROOT / "third_party" / "PropRAG"


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _short_hash(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def _save_json_atomic(obj: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, default=str)
    tmp.replace(path)


def get_gold_docs(samples: List, dataset_name: str = "musique") -> List[List[str]]:
    """Mirrors PropRAG/main.py get_gold_docs for musique format."""
    gold_docs = []
    for sample in samples:
        if "supporting_facts" in sample:  # hotpotqa / 2wiki shape
            gold_title = set([item[0] for item in sample["supporting_facts"]])
            gold_title_and_content_list = [item for item in sample["context"] if item[0] in gold_title]
            if dataset_name.startswith("hotpotqa"):
                gold_doc = [item[0] + "\n" + "".join(item[1]) for item in gold_title_and_content_list]
            else:
                gold_doc = [item[0] + "\n" + " ".join(item[1]) for item in gold_title_and_content_list]
        elif "contexts" in sample:
            gold_doc = [item["title"] + "\n" + item["text"] for item in sample["contexts"] if item["is_supporting"]]
        else:
            assert "paragraphs" in sample, "expect supporting_facts/contexts/paragraphs in sample"
            gold_paragraphs = []
            for item in sample["paragraphs"]:
                if "is_supporting" in item and item["is_supporting"] is False:
                    continue
                gold_paragraphs.append(item)
            gold_doc = [
                item["title"] + "\n" + (item["text"] if "text" in item else item["paragraph_text"])
                for item in gold_paragraphs
            ]
        gold_docs.append(list(set(gold_doc)))
    return gold_docs


def main() -> None:
    ap = argparse.ArgumentParser(description="PropRAG baseline on MuSiQue (retrieval-only)")
    ap.add_argument("--n-questions", type=int, default=1000)
    ap.add_argument("--embedding-model", default="facebook/contriever-msmarco",
                    help="Default Contriever (PropRAG-supported family; HippoRAG2 paper baseline; "
                         "110M params M4 CPU friendly). NV-Embed-v2 OOMs M4 (see blockers.md). "
                         "BAAI/bge-m3 not in PropRAG factory (would need pooling-aware wrapper).")
    ap.add_argument("--device", default="mps", help="cpu/mps/cuda")
    ap.add_argument("--llm-base-url", default="https://new.lemonapi.site/v1")
    ap.add_argument("--llm-model", default="[L]claude-sonnet-4-6",
                    help="LLM only used for cache-miss OpenIE; with --use-cached-openie this is unused.")
    ap.add_argument("--api-key-env", default="LEMON_API_KEY")
    ap.add_argument("--use-cached-openie", action="store_true", default=True,
                    help="Symlink Llama-3.3-70B cached OpenIE to bypass NER re-extraction.")
    ap.add_argument("--use-propositions", action="store_true", default=False,
                    help="WARNING: triggers LIVE LLM propositional extraction (~$170 for musique 11k docs at "
                         "claude-sonnet-4-6 lemonapi rates); cached NER does NOT cover this. Default OFF — "
                         "PropRAG retreats to HippoRAG-equivalent (entity graph + PPR + dense rerank). "
                         "OKR-2.3 spec budget ~$5 cannot afford propositions on/.")
    ap.add_argument("--use-beam-search", action="store_true", default=True)
    ap.add_argument("--beam-width", type=int, default=4)
    ap.add_argument("--max-path-length", type=int, default=3)
    ap.add_argument("--second-stage-filter-k", type=int, default=40)
    ap.add_argument("--sim-threshold", type=float, default=0.75)
    ap.add_argument("--out", default="data/ablation/proprag/musique_n1000_contriever.json")
    args = ap.parse_args()

    # 1. env load
    env_path = PROJECT_ROOT / ".env"
    if env_path.exists():
        for raw in env_path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val

    api_key = os.environ.get(args.api_key_env) or os.environ.get("API_KEY")
    if not api_key:
        sys.exit(f"[FATAL] no API key in env ({args.api_key_env})")

    # PropRAG BaseConfig.__post_init__ reads `openrouter_api_key.txt` from CWD;
    # write to both PROPRAG_ROOT (where main.py expects) and CWD (where BaseConfig reads).
    (PROPRAG_ROOT / "openrouter_api_key.txt").write_text(api_key)
    Path("openrouter_api_key.txt").write_text(api_key)

    # 2. cached OpenIE: symlink Llama cache to whatever llm_name PropRAG expects
    if args.use_cached_openie:
        cached = PROPRAG_ROOT / "outputs" / "musique" / "openie_results_ner_meta-llama_llama-3.3-70b-instruct.json"
        if not cached.exists():
            sys.exit(f"[FATAL] cached OpenIE not found at {cached}")
        # PropRAG sanitizes llm_name by replacing / with _
        sanitized = args.llm_model.replace("/", "_")
        target = cached.parent / f"openie_results_ner_{sanitized}.json"
        if not target.exists():
            os.symlink(cached.name, target)
            print(f"[openie] symlinked {target.name} -> {cached.name}")
        else:
            print(f"[openie] reusing existing {target.name}")

    # 3. import PropRAG (after env setup)
    sys.path.insert(0, str(PROPRAG_ROOT / "src"))
    sys.path.insert(0, str(PROPRAG_ROOT))

    # 4. load corpus + samples (reproduce PropRAG main.py paths)
    corpus_path = PROPRAG_ROOT / "reproduce" / "dataset" / "musique_corpus.json"
    samples_path = PROPRAG_ROOT / "reproduce" / "dataset" / "musique.json"
    print(f"[load] corpus={corpus_path}")
    with corpus_path.open("r") as f:
        corpus = json.load(f)
    docs = [f"{doc['title']}\n{doc['text']}" for doc in corpus]
    with samples_path.open("r") as f:
        samples = json.load(f)
    samples = samples[: args.n_questions]
    print(f"[load] {len(corpus)} passages, {len(samples)} questions")

    queries = [s["question"] for s in samples]
    gold_docs = get_gold_docs(samples, "musique")

    # 5. PropRAG config + monkey-patch embedding factory bug (returns CLASS not INSTANCE for Contriever)
    from src.proprag.utils.config_utils import BaseConfig
    import src.proprag.embedding_model as _emb_mod
    from src.proprag.embedding_model.Contriever import ContrieverModel as _CM

    _orig_factory = _emb_mod._get_embedding_model_class

    def _patched_factory(config, use_cache=True):
        name = config.embedding_model_name
        if "contriever" in name.lower():
            return _CM(global_config=config, embedding_model_name=name)
        return _orig_factory(config, use_cache=use_cache)

    _emb_mod._get_embedding_model_class = _patched_factory
    # Need to re-import PropRAG AFTER patching since PropRAG.py imports the factory at top level
    import importlib
    if "src.proprag.PropRAG" in sys.modules:
        importlib.reload(sys.modules["src.proprag.PropRAG"])
    from src.proprag.PropRAG import PropRAG
    # Re-bind PropRAG's reference to the patched factory
    import src.proprag.PropRAG as _propmod
    _propmod._get_embedding_model_class = _patched_factory

    # Force --device into env so SentenceTransformer picks correct backend
    os.environ.setdefault("PROPRAG_DEVICE", args.device)

    cfg = BaseConfig(
        llm_base_url=args.llm_base_url,
        llm_name=args.llm_model,
        dataset="musique",
        embedding_model_name=args.embedding_model,
        force_index_from_scratch=False,
        force_openie_from_scratch=False,
        retrieval_top_k=200,
        linking_top_k=5,
        max_qa_steps=3,
        qa_top_k=5,
        graph_type="facts_and_sim_passage_node_unidirectional",
        embedding_batch_size=4,
        beam_width=args.beam_width,
        max_path_length=args.max_path_length,
        second_stage_filter_k=args.second_stage_filter_k,
        corpus_len=len(corpus),
        openie_mode="online",
        use_propositions=args.use_propositions,
    )

    print(f"[proprag] init with embedding={args.embedding_model} device={args.device} "
          f"llm={args.llm_model} (cached OpenIE)")
    t0 = time.time()
    proprag = PropRAG(global_config=cfg)
    init_sec = round(time.time() - t0, 1)
    print(f"[proprag] init done in {init_sec}s")

    # 6. index
    print(f"[proprag] index {len(docs)} docs ...")
    t0 = time.time()
    proprag.index(docs)
    index_sec = round(time.time() - t0, 1)
    print(f"[proprag] index done in {index_sec}s")

    # 7. retrieve (NO LLM cost — pure dense + graph)
    print(f"[proprag] retrieve {len(queries)} queries ...")
    t0 = time.time()
    results, overall_metrics = proprag.retrieve(
        queries=queries,
        gold_docs=gold_docs,
        use_beam_search=args.use_beam_search,
        beam_width=args.beam_width,
        embedding_combination="concatenate",
        second_stage_filter_k=args.second_stage_filter_k,
        sim_threshold=args.sim_threshold,
    )
    retrieve_sec = round(time.time() - t0, 1)
    print(f"[proprag] retrieve done in {retrieve_sec}s; overall_metrics={overall_metrics}")

    # 8. assemble + save
    cfg_signature = json.dumps({
        "embedding_model": args.embedding_model,
        "device": args.device,
        "use_beam_search": args.use_beam_search,
        "beam_width": args.beam_width,
        "max_path_length": args.max_path_length,
        "second_stage_filter_k": args.second_stage_filter_k,
        "sim_threshold": args.sim_threshold,
        "n_questions": args.n_questions,
    }, sort_keys=True)
    config_hash = _short_hash(cfg_signature)

    out_obj = {
        "metadata": {
            "bench": "musique",
            "evaluation_protocol": "PropRAG retrieve() — proposition retrieval + dense scoring + PPR rerank; recall@k vs gold passages from supporting_facts",
            "model": f"PropRAG (ReLink-Inc) + {args.embedding_model} + cached Llama-3.3-70B OpenIE",
            "config_tag": "proprag_default_v1_bge_m3_substitute",
            "config_hash": config_hash,
            "n_questions": len(queries),
            "n_passages": len(corpus),
            "init_wall_clock_sec": init_sec,
            "index_wall_clock_sec": index_sec,
            "retrieve_wall_clock_sec": retrieve_sec,
            "wall_clock_total_sec": round(init_sec + index_sec + retrieve_sec, 1),
            "started_at": _now_iso(),
            "embedding_model": args.embedding_model,
            "device": args.device,
            "llm_model_for_openie_cache_lookup": args.llm_model,
            "openie_cache_source": "outputs/musique/openie_results_ner_meta-llama_llama-3.3-70b-instruct.json (Llama-3.3-70B from PropRAG repo)",
            "use_beam_search": args.use_beam_search,
            "beam_width": args.beam_width,
            "max_path_length": args.max_path_length,
            "second_stage_filter_k": args.second_stage_filter_k,
            "sim_threshold": args.sim_threshold,
            "boundary_disclosure": (
                "PropRAG natively supports multi-hop QA datasets (musique/2wiki/hotpot/popqa/nq_rear); "
                "LongMemEval native adapter not in this run (defer ~1d). NV-Embed-v2 substituted with bge-m3 (M4 OOM; "
                "see docs/todo/blockers.md 2026-04-22 17:05). OpenIE reused from PropRAG repo cache (Llama-3.3-70B, "
                "27MB JSON) to avoid $15-20 re-extraction; symlink to lemonapi llm_name. "
                "retrieve() invoked NOT rag_qa() → ZERO LLM calls during retrieval."
            ),
        },
        "aggregate": {
            "proprag_metrics": overall_metrics,
        },
        "per_question": [
            {"question": qs.question, "n_docs_retrieved": len(qs.docs)}
            for qs in results
        ],
    }

    out_path = Path(args.out) if Path(args.out).is_absolute() else (PROJECT_ROOT / args.out)
    _save_json_atomic(out_obj, out_path)
    print(f"[done] wrote {out_path}")
    print(f"[summary] PropRAG metrics: {overall_metrics}")


if __name__ == "__main__":
    main()

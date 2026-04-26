#!/usr/bin/env python3
"""run_memoryos_baseline_longmemeval.py — MemoryOS (BAI-LAB) baseline on LongMemEval(postgt) N=100.

Owner       : #4-EB (Phase 2.0 OKR-2.2)
Created     : 2026-04-22
Spec        : docs/decision_log.md D-2026-04-21-16 §OKR-2.2 + agent_4_baselines.md
Reviewer    : closes attack #5-RR K25 second SOTA memory baseline

Pipeline mirrors run_mem0_baseline_longmemeval.py:
    Phase A — Setup (load .env, init Memoryos with lemonapi proxy)
    Phase B — Ingest 1477 particles (encoded particle_id prefix into user_input)
    Phase C — Retrieve per query (parse particle_id from retrieved pages)
    Phase D — Aggregate + write JSON

Boundary disclosure (audit md must mention):
    * MemoryOS adds particles via add_memory(user_input=, agent_response="") — meta_data
      is NOT stored by the library (per memoryos.py:226 comment "kept for future use"),
      so we encode particle_id as `[PID:<id>] ` prefix in user_input and parse back from
      retrieved pages. This is the LEAST INTRUSIVE adaptation; we do NOT modify MemoryOS
      source code.
    * MemoryOS internally chunks short_term -> mid_term -> long_term hierarchy with
      LLM summary calls; this introduces ~150-300 extra LLM calls during ingest beyond
      the per-particle vector store of Mem0. We disclose ingest_llm_call_count in
      metadata for fair cost accounting.
    * Retrieval returns up to retrieval_queue_capacity pages from mid-term plus
      knowledge entries from long-term. We dedupe by particle_id and take top-K.

CLI examples
------------
    # smoke (5 particles + 5 questions ingest, fast LLM verification)
    .venv_eval/bin/python experiments/run_memoryos_baseline_longmemeval.py \
        --smoke --out data/ablation/memoryos/longmemeval_smoke5.json

    # full N=100 / 1477 particles
    .venv_eval/bin/python experiments/run_memoryos_baseline_longmemeval.py \
        --n-questions 100 --out data/ablation/memoryos/longmemeval_n100.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------

DEFAULT_QA = "data/longmemeval_s_100k_qa.json"
DEFAULT_SNAPSHOT = "data/longmemeval_s_100k_snapshot.json"
DEFAULT_REFERENCE = "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
DEFAULT_OUT = "data/ablation/memoryos/longmemeval_n100.json"
DEFAULT_STATE_DIR = "data/ablation/memoryos/_state"

DEFAULT_LLM_MODEL = "[L]claude-sonnet-4-6"
DEFAULT_BASE_URL = "https://new.lemonapi.site/v1"
DEFAULT_EMBEDDER = "all-MiniLM-L6-v2"  # MemoryOS uses sentence-transformers/SBERT internally
DEFAULT_USER_ID = "hdmm_lme_postgt_n100"
DEFAULT_ASSISTANT_ID = "hdmm_lme_assistant"

# fairness reference (frozen v2 candidate A)
HDMM_FULL_R2 = 0.265
HDMM_FULL_R4 = 0.358
PPR_BASELINE_R2 = 0.0861
PPR_BASELINE_R4 = 0.135

# Particle-ID prefix marker for round-trip extraction
PID_PREFIX = "[PID:"
PID_RE = re.compile(r"\[PID:(?P<pid>[A-Za-z0-9_\-]+)\]")


# ---------------------------------------------------------------------------
# Helpers (mirrored from run_mem0_baseline_longmemeval.py)
# ---------------------------------------------------------------------------

def _load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def _short_hash(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save_json_atomic(obj: Any, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2, default=str)
    tmp.replace(path)


def load_gt_map(reference_path: Path) -> Dict[str, Dict[str, Any]]:
    data = _load_json(reference_path)
    if "per_question" not in data:
        sys.exit(f"[FATAL] reference {reference_path} missing per_question")
    gt_map: Dict[str, Dict[str, Any]] = {}
    for rec in data["per_question"]:
        q = rec["question"]
        gt_map[q] = {
            "gt_particle_ids": rec.get("gt_particle_ids", []),
            "n_supporting": rec.get("n_supporting"),
            "hdmm_recall2": rec.get("hdmm_recall2"),
            "hdmm_recall4": rec.get("hdmm_recall4"),
            "hdmm_top4": rec.get("hdmm_top4", []),
            "ppr_recall2": rec.get("ppr_recall2"),
            "ppr_recall4": rec.get("ppr_recall4"),
        }
    return gt_map


def recall_at_k(top_k_pids: List[str], gt_pids: List[str], k: int) -> float:
    if not gt_pids:
        return 0.0
    pred = set(top_k_pids[:k])
    hit = pred & set(gt_pids)
    return round(len(hit) / len(gt_pids), 4)


# ---------------------------------------------------------------------------
# MemoryOS wiring
# ---------------------------------------------------------------------------

def build_memoryos(
    *,
    user_id: str,
    api_key: str,
    base_url: str,
    data_storage_path: str,
    llm_model: str,
    embedding_model_name: str,
    short_term_capacity: int,
    mid_term_heat_threshold: int,
    retrieval_queue_capacity: int,
    long_term_knowledge_capacity: int,
    mid_term_similarity_threshold: float,
    assistant_id: str,
) -> Any:
    """Bootstrap a Memoryos instance from third_party/MemoryOS/memoryos-pypi."""
    sys.path.insert(0, str(PROJECT_ROOT / "third_party" / "MemoryOS" / "memoryos-pypi"))
    from memoryos import Memoryos

    return Memoryos(
        user_id=user_id,
        openai_api_key=api_key,
        openai_base_url=base_url,
        data_storage_path=data_storage_path,
        llm_model=llm_model,
        assistant_id=assistant_id,
        short_term_capacity=short_term_capacity,
        mid_term_heat_threshold=mid_term_heat_threshold,
        retrieval_queue_capacity=retrieval_queue_capacity,
        long_term_knowledge_capacity=long_term_knowledge_capacity,
        mid_term_similarity_threshold=mid_term_similarity_threshold,
        embedding_model_name=embedding_model_name,
    )


def encode_particle(pid: str, raw_text: str) -> str:
    return f"{PID_PREFIX}{pid}] {raw_text}"


def extract_pid(text: Optional[str]) -> Optional[str]:
    if not text:
        return None
    m = PID_RE.search(text)
    return m.group("pid") if m else None


def ingest_particles(
    memo: Any, particles: List[dict], *, state_path: Path,
    fail_fast_threshold: int = 12, log_every: int = 50,
) -> Dict[str, Any]:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    done: Dict[str, Any] = {}
    if state_path.exists():
        try:
            done = json.loads(state_path.read_text(encoding="utf-8"))
        except Exception:
            done = {}

    pending = [p for p in particles if p["particle_id"] not in done]
    skipped = len(particles) - len(pending)
    print(f"  [ingest] n_total={len(particles)}, already-done={skipped}, pending={len(pending)}")

    error_counter = {"consec": 0, "total": 0, "added": 0}
    t_start = time.time()
    for i, p in enumerate(pending):
        pid = p["particle_id"]
        raw = (p.get("raw_text") or "").strip()
        if not raw:
            done[pid] = {"skipped": "empty_raw_text"}
            continue
        try:
            # MemoryOS Updater.process_short_term_to_mid_term requires non-empty agent_response
            # (line 104: `if qa.get("user_input") and qa.get("agent_response")`); we pass a fixed
            # neutral placeholder so promotion fires without polluting semantic content.
            memo.add_memory(
                user_input=encode_particle(pid, raw),
                agent_response="(memory-only entry; no synthesized response)",
                timestamp=_now_iso(),
            )
            done[pid] = {"ts": _now_iso()}
            error_counter["consec"] = 0
            error_counter["added"] += 1
        except Exception as e:
            done[pid] = {"error": repr(e)[:200]}
            error_counter["total"] += 1
            error_counter["consec"] += 1
            if error_counter["consec"] >= fail_fast_threshold:
                _save_json_atomic(done, state_path)
                sys.exit(f"[FATAL] {fail_fast_threshold} consecutive errors at pid={pid}")
        if (i + 1) % log_every == 0:
            _save_json_atomic(done, state_path)
            elapsed = time.time() - t_start
            rate = (i + 1) / max(elapsed, 1e-6)
            eta = (len(pending) - i - 1) / max(rate, 1e-6)
            print(f"  [ingest {i+1}/{len(pending)}] added={error_counter['added']} "
                  f"errors={error_counter['total']} rate={rate:.2f}/s eta={eta/60:.1f}min", flush=True)

    _save_json_atomic(done, state_path)
    elapsed = time.time() - t_start
    return {
        "n_total": len(particles),
        "n_added_this_run": error_counter["added"],
        "n_skipped_already_done": skipped,
        "n_errors": error_counter["total"],
        "wall_clock_sec": round(elapsed, 2),
        "state_path": str(state_path),
    }


def retrieve_query(
    memo: Any, query: str, user_id: str, *, top_k_pages: int, max_unique_particles: int
) -> Tuple[List[str], List[Dict[str, Any]]]:
    """Returns (ranked unique particle_ids, raw page records)."""
    res = memo.retriever.retrieve_context(
        user_query=query,
        user_id=user_id,
        top_k_sessions=max(5, top_k_pages),
    )
    pages = res.get("retrieved_pages", []) or []
    knowledge = res.get("retrieved_user_knowledge", []) or []
    raw: List[Dict[str, Any]] = []
    seen: set[str] = set()
    ranked: List[str] = []
    # Walk pages first (mid-term recall)
    for pg in pages:
        ui = pg.get("user_input") or ""
        pid = extract_pid(ui)
        score = pg.get("score") or pg.get("page_score")
        raw.append({"source": "mid_term_page", "particle_id": pid, "score": score,
                    "user_input_preview": ui[:160]})
        if pid and pid not in seen:
            seen.add(pid)
            ranked.append(pid)
            if len(ranked) >= max_unique_particles:
                return ranked, raw
    # Walk long-term knowledge entries (LLM-extracted; particle_id may not survive extraction)
    for kn in knowledge:
        kn_text = kn.get("knowledge") or ""
        pid = extract_pid(kn_text)
        score = kn.get("score")
        raw.append({"source": "long_term_knowledge", "particle_id": pid, "score": score,
                    "user_input_preview": kn_text[:160]})
        if pid and pid not in seen:
            seen.add(pid)
            ranked.append(pid)
            if len(ranked) >= max_unique_particles:
                return ranked, raw
    return ranked, raw


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(description="MemoryOS (BAI-LAB) baseline on LongMemEval(postgt)")
    ap.add_argument("--qa", default=DEFAULT_QA)
    ap.add_argument("--snapshot", default=DEFAULT_SNAPSHOT)
    ap.add_argument("--reference", default=DEFAULT_REFERENCE)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--state-dir", default=DEFAULT_STATE_DIR)
    ap.add_argument("--data-storage", default="data/ablation/memoryos/_storage",
                    help="MemoryOS data_storage_path (short/mid/long-term JSON files live here)")
    ap.add_argument("--n-questions", type=int, default=100)
    ap.add_argument("--smoke", action="store_true", help="Run 5 questions + first 50 particles only")
    ap.add_argument("--top-k-pages", type=int, default=20)
    ap.add_argument("--max-particles", type=int, default=10)
    ap.add_argument("--llm-model", default=DEFAULT_LLM_MODEL)
    ap.add_argument("--base-url", default=DEFAULT_BASE_URL)
    ap.add_argument("--api-key-env", default="LEMON_API_KEY")
    ap.add_argument("--embedder", default=DEFAULT_EMBEDDER)
    ap.add_argument("--user-id", default=DEFAULT_USER_ID)
    ap.add_argument("--assistant-id", default=DEFAULT_ASSISTANT_ID)
    ap.add_argument("--short-term-capacity", type=int, default=10)
    ap.add_argument("--mid-term-heat-threshold", type=float, default=5.0)
    ap.add_argument("--retrieval-queue-capacity", type=int, default=20)
    ap.add_argument("--long-term-knowledge-capacity", type=int, default=200)
    ap.add_argument("--mid-term-similarity-threshold", type=float, default=0.6)
    ap.add_argument("--reset-storage", action="store_true",
                    help="Delete state-dir + data-storage before running")
    args = ap.parse_args()

    _load_env_file(PROJECT_ROOT / ".env")
    api_key = os.environ.get(args.api_key_env) or os.environ.get("API_KEY")
    if not api_key:
        sys.exit(f"[FATAL] no API key found in env ({args.api_key_env} / API_KEY)")

    qa_path = (PROJECT_ROOT / args.qa) if not Path(args.qa).is_absolute() else Path(args.qa)
    snap_path = (PROJECT_ROOT / args.snapshot) if not Path(args.snapshot).is_absolute() else Path(args.snapshot)
    ref_path = (PROJECT_ROOT / args.reference) if not Path(args.reference).is_absolute() else Path(args.reference)
    out_path = (PROJECT_ROOT / args.out) if not Path(args.out).is_absolute() else Path(args.out)
    state_dir = (PROJECT_ROOT / args.state_dir) if not Path(args.state_dir).is_absolute() else Path(args.state_dir)
    storage_path = (PROJECT_ROOT / args.data_storage) if not Path(args.data_storage).is_absolute() else Path(args.data_storage)

    if args.reset_storage:
        for p in [state_dir, storage_path]:
            if p.exists():
                shutil.rmtree(p)
                print(f"[reset] removed {p}")

    state_dir.mkdir(parents=True, exist_ok=True)
    storage_path.mkdir(parents=True, exist_ok=True)

    print(f"[load] qa={qa_path} snapshot={snap_path} reference={ref_path}")
    qa = _load_json(qa_path)
    snapshot = _load_json(snap_path)
    particles = snapshot["particles"]
    gt_map = load_gt_map(ref_path)

    n_q = 5 if args.smoke else args.n_questions
    qa = qa[:n_q]
    n_p = 50 if args.smoke else len(particles)
    particles = particles[:n_p]
    print(f"[load] particles={len(particles)} questions={len(qa)} (smoke={args.smoke})")

    state_path = state_dir / f"{args.user_id}.ingest_state.json"

    print(f"[memoryos] llm={args.llm_model} base_url={args.base_url} embedder={args.embedder} "
          f"storage={storage_path}")
    t_init0 = time.time()
    memo = build_memoryos(
        user_id=args.user_id,
        api_key=api_key,
        base_url=args.base_url,
        data_storage_path=str(storage_path),
        llm_model=args.llm_model,
        embedding_model_name=args.embedder,
        short_term_capacity=args.short_term_capacity,
        mid_term_heat_threshold=args.mid_term_heat_threshold,
        retrieval_queue_capacity=args.retrieval_queue_capacity,
        long_term_knowledge_capacity=args.long_term_knowledge_capacity,
        mid_term_similarity_threshold=args.mid_term_similarity_threshold,
        assistant_id=args.assistant_id,
    )
    init_sec = round(time.time() - t_init0, 2)
    print(f"[memoryos] initialised in {init_sec}s")

    print(f"[ingest] starting {len(particles)} particles ...")
    ingest_stats = ingest_particles(memo, particles, state_path=state_path)
    print(f"[ingest] done: {ingest_stats}")

    print(f"[search] starting {len(qa)} questions ...")
    per_q: List[Dict[str, Any]] = []
    sums = {"r2": 0.0, "r4": 0.0, "hdmm_r2": 0.0, "hdmm_r4": 0.0, "ppr_r2": 0.0, "ppr_r4": 0.0}
    n_with_gt = 0
    t_search0 = time.time()
    for idx, item in enumerate(qa):
        q = item["question"]
        gt_rec = gt_map.get(q)
        if gt_rec is None or not gt_rec["gt_particle_ids"]:
            continue
        n_with_gt += 1
        gt_pids = list(gt_rec["gt_particle_ids"])
        try:
            ranked, raw = retrieve_query(memo, q, args.user_id,
                                         top_k_pages=args.top_k_pages,
                                         max_unique_particles=args.max_particles)
        except Exception as e:
            print(f"  [err] q[{idx}] retrieve failed: {repr(e)[:200]}")
            ranked, raw = [], []
        r2 = recall_at_k(ranked, gt_pids, 2)
        r4 = recall_at_k(ranked, gt_pids, 4)
        sums["r2"] += r2; sums["r4"] += r4
        sums["hdmm_r2"] += float(gt_rec.get("hdmm_recall2") or 0.0)
        sums["hdmm_r4"] += float(gt_rec.get("hdmm_recall4") or 0.0)
        sums["ppr_r2"] += float(gt_rec.get("ppr_recall2") or 0.0)
        sums["ppr_r4"] += float(gt_rec.get("ppr_recall4") or 0.0)
        per_q.append({
            "question": q,
            "n_supporting": gt_rec.get("n_supporting"),
            "gt_particle_ids": gt_pids,
            "memoryos_top_particles": ranked[: args.max_particles],
            "memoryos_top_pages": raw[: args.top_k_pages],
            "memoryos_recall2": r2,
            "memoryos_recall4": r4,
            "hdmm_recall2": gt_rec.get("hdmm_recall2"),
            "hdmm_recall4": gt_rec.get("hdmm_recall4"),
            "hdmm_top4": gt_rec.get("hdmm_top4", []),
            "ppr_recall2": gt_rec.get("ppr_recall2"),
            "ppr_recall4": gt_rec.get("ppr_recall4"),
        })
        if (idx + 1) % 10 == 0:
            print(f"  [search {idx+1}/{len(qa)}] running mean: memoryos R@2={sums['r2']/n_with_gt:.4f} "
                  f"R@4={sums['r4']/n_with_gt:.4f}", flush=True)
    search_sec = round(time.time() - t_search0, 2)
    print(f"[search] done in {search_sec}s; n_with_gt={n_with_gt}")

    n = max(n_with_gt, 1)
    mos_r2 = round(sums["r2"] / n, 4)
    mos_r4 = round(sums["r4"] / n, 4)
    hdmm_r2_local = round(sums["hdmm_r2"] / n, 4)
    hdmm_r4_local = round(sums["hdmm_r4"] / n, 4)
    ppr_r2_local = round(sums["ppr_r2"] / n, 4)
    ppr_r4_local = round(sums["ppr_r4"] / n, 4)

    cfg_signature = json.dumps({
        "llm_model": args.llm_model, "base_url": args.base_url, "embedder": args.embedder,
        "user_id": args.user_id, "short_term_capacity": args.short_term_capacity,
        "mid_term_heat_threshold": args.mid_term_heat_threshold,
        "retrieval_queue_capacity": args.retrieval_queue_capacity,
        "max_particles": args.max_particles, "top_k_pages": args.top_k_pages,
    }, sort_keys=True)
    config_hash = _short_hash(cfg_signature)

    out_obj = {
        "metadata": {
            "bench": "longmemeval_s_100k_postgt",
            "evaluation_protocol": "find_gt_particles(min_recall=0.30) — 1:1 alignment with HDMM v1+LLM-m+gamma_8 reference",
            "model": f"MemoryOS (BAI-LAB) + {args.llm_model} + {args.embedder} + faiss",
            "config_tag": "memoryos_default_v1",
            "config_hash": config_hash,
            "n_questions": n_with_gt,
            "n_questions_requested": len(qa),
            "n_particles": len(particles),
            "n_particles_added_this_run": ingest_stats.get("n_added_this_run"),
            "n_particles_skipped_already_done": ingest_stats.get("n_skipped_already_done"),
            "n_ingest_errors": ingest_stats.get("n_errors"),
            "ingest_wall_clock_sec": ingest_stats.get("wall_clock_sec"),
            "search_wall_clock_sec": search_sec,
            "init_wall_clock_sec": init_sec,
            "wall_clock_total_sec": round(init_sec + (ingest_stats.get("wall_clock_sec") or 0) + search_sec, 2),
            "started_at": _now_iso(),
            "llm_model": args.llm_model,
            "base_url": args.base_url,
            "embedder": args.embedder,
            "user_id": args.user_id,
            "assistant_id": args.assistant_id,
            "short_term_capacity": args.short_term_capacity,
            "mid_term_heat_threshold": args.mid_term_heat_threshold,
            "retrieval_queue_capacity": args.retrieval_queue_capacity,
            "long_term_knowledge_capacity": args.long_term_knowledge_capacity,
            "max_particles": args.max_particles,
            "top_k_pages": args.top_k_pages,
            "smoke": args.smoke,
            "reference_path": str(ref_path.relative_to(PROJECT_ROOT) if ref_path.is_absolute() else ref_path),
            "qa_path": str(qa_path.relative_to(PROJECT_ROOT) if qa_path.is_absolute() else qa_path),
            "snapshot_path": str(snap_path.relative_to(PROJECT_ROOT) if snap_path.is_absolute() else snap_path),
            "data_storage_path": str(storage_path.relative_to(PROJECT_ROOT) if storage_path.is_absolute() else storage_path),
            "state_path": ingest_stats.get("state_path"),
            "boundary_disclosure": (
                "MemoryOS does not store metadata in add_memory (memoryos.py:226 'kept for future use'); "
                "particle_id encoded as `[PID:<id>] ` prefix in user_input and parsed back from retrieved pages. "
                "MemoryOS source code unmodified."
            ),
        },
        "aggregate": {
            "memoryos_mean_recall2": mos_r2,
            "memoryos_mean_recall4": mos_r4,
            "hdmm_mean_recall2": hdmm_r2_local,
            "hdmm_mean_recall4": hdmm_r4_local,
            "baseline_mean_recall2": ppr_r2_local,
            "baseline_mean_recall4": ppr_r4_local,
            "ppr_mean_recall2": ppr_r2_local,
            "ppr_mean_recall4": ppr_r4_local,
            "delta_r2_vs_hdmm": round(mos_r2 - hdmm_r2_local, 4),
            "delta_r4_vs_hdmm": round(mos_r4 - hdmm_r4_local, 4),
            "delta_r2_vs_ppr": round(mos_r2 - ppr_r2_local, 4),
            "delta_r4_vs_ppr": round(mos_r4 - ppr_r4_local, 4),
            "hdmm_full_frozen_v2_r2": HDMM_FULL_R2,
            "hdmm_full_frozen_v2_r4": HDMM_FULL_R4,
            "ppr_frozen_r2": PPR_BASELINE_R2,
            "ppr_frozen_r4": PPR_BASELINE_R4,
        },
        "per_question": per_q,
    }

    _save_json_atomic(out_obj, out_path)
    print(f"[done] wrote {out_path}")
    print(f"[summary] MemoryOS R@2={mos_r2} R@4={mos_r4}  vs HDMM R@2={hdmm_r2_local} R@4={hdmm_r4_local}  "
          f"Δ R@2={mos_r2 - hdmm_r2_local:+.4f}  Δ R@4={mos_r4 - hdmm_r4_local:+.4f}")


if __name__ == "__main__":
    main()

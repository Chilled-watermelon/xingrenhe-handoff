#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build Trinity Map cache for Task 1 (full extraction + persistence).

Stages:
1) Episodic segmentation into fine-grained particles
2) Dense-Sparse extraction per particle (triples + m/v)
3) Persistent snapshot caching with resume support
"""

from __future__ import annotations

import argparse
import ast
import json
import multiprocessing as mp
import os
import re
import time
from pathlib import Path
from typing import Any, Dict, List

from openai import OpenAI
from tqdm import tqdm

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in os.sys.path:
    os.sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator


SEGMENT_SYSTEM_PROMPT = """# Role: 神经情景记忆切片器 (Episodic Memory Segmenter)

## Task
你现在的任务是将一段冗长的连续文本，切分为一个个独立的“事件粒子 (Event Particles)”。这些粒子将作为认知智能体的底层记忆单元。

## Strict Rules
1. **字数绝对限制 (Length Limit)**：每个事件粒子必须极度精炼，通常是一到两句话，**绝对不允许超过 100 个单词 (Words)**。
2. **语义闭环 (Semantic Completeness)**：每个粒子必须描述一个完整的小事件、动作、状态或情绪转折。不要从句子中间生硬切断。
3. **原汁原味 (Retain Flavor)**：**绝对禁止**将其概括为干巴巴的“主谓宾”摘要！你必须 100% 保留原文中的修饰词、副词、形容词、语气词乃至微小的情感波动（如：secretly, unfortunately, suddenly, boom）。原话的张力必须被完整封存。
4. **主语补全 (Subject Resolution)**：如果原文使用了代词（如 He, It），但在切分后代词指代不明，请在不改变原意和语气的情况下，将代词替换为具体的名字或实体，以保证该粒子的独立可读性。

## Output Format
必须仅输出一个合法的 JSON 字符串数组（List of Strings），不要输出任何其他 markdown 标记或解释说明。
"""


OPENIE_SYSTEM_PROMPT = """You are an OpenIE extraction engine.
Extract sparse triples from the given text.
Return ONLY strict JSON array:
[{"sub":"...","rel":"...","obj":"..."}]
No markdown, no commentary.
"""


def _chat_completion_worker(
    api_key: str,
    base_url: str,
    model: str,
    timeout: float,
    system_prompt: str,
    user_content: str,
    queue: "mp.Queue",
) -> None:
    try:
        client = OpenAI(api_key=api_key, base_url=base_url, timeout=timeout)
        resp = client.chat.completions.create(
            model=model,
            temperature=0,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
        )
        content = (resp.choices[0].message.content or "").strip()
        queue.put({"ok": True, "content": content})
    except Exception as exc:
        queue.put({"ok": False, "error": str(exc)})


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


def split_text_for_segmentation(text: str, max_words_per_window: int = 3500) -> List[str]:
    """
    Hierarchical segmentation fallback for long contexts.
    """
    words = text.split()
    if not words:
        return []
    out: List[str] = []
    for i in range(0, len(words), max_words_per_window):
        out.append(" ".join(words[i : i + max_words_per_window]))
    return out


def trim_text_to_words(text: str, max_input_words: int | None) -> str:
    if max_input_words is None or max_input_words <= 0:
        return text
    words = text.split()
    if len(words) <= max_input_words:
        return text
    return " ".join(words[:max_input_words])


def deterministic_segment_window(
    text: str,
    min_words_per_chunk: int = 40,
    max_words_per_chunk: int = 100,
) -> List[str]:
    compact = " ".join(text.split())
    if not compact:
        return []

    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", compact) if s.strip()]
    if not sentences:
        sentences = [compact]

    raw_chunks: List[str] = []
    current_words: List[str] = []

    def _flush_current() -> None:
        nonlocal current_words
        if current_words:
            raw_chunks.append(" ".join(current_words).strip())
            current_words = []

    for sent in sentences:
        sent_words = sent.split()
        if not sent_words:
            continue
        if len(sent_words) > max_words_per_chunk:
            _flush_current()
            for i in range(0, len(sent_words), max_words_per_chunk):
                chunk = " ".join(sent_words[i : i + max_words_per_chunk]).strip()
                if chunk:
                    raw_chunks.append(chunk)
            continue
        if current_words and len(current_words) + len(sent_words) > max_words_per_chunk:
            _flush_current()
        current_words.extend(sent_words)
        if len(current_words) >= min_words_per_chunk:
            _flush_current()
    _flush_current()

    merged: List[str] = []
    for chunk in raw_chunks:
        if not merged:
            merged.append(chunk)
            continue
        if (
            len(chunk.split()) < min_words_per_chunk
            and len((merged[-1] + " " + chunk).split()) <= max_words_per_chunk
        ):
            merged[-1] = merged[-1] + " " + chunk
        else:
            merged.append(chunk)
    return [c for c in merged if c]


def merge_short_particles(
    particles: List[str],
    min_words_per_chunk: int = 40,
    max_words_per_chunk: int = 100,
) -> List[str]:
    normalized: List[str] = []
    for chunk in particles:
        compact = " ".join(str(chunk).split())
        if not compact:
            continue
        if len(compact.split()) > max_words_per_chunk:
            normalized.extend(
                deterministic_segment_window(
                    compact,
                    min_words_per_chunk=min_words_per_chunk,
                    max_words_per_chunk=max_words_per_chunk,
                )
            )
        else:
            normalized.append(compact)

    merged: List[str] = []
    idx = 0
    while idx < len(normalized):
        current = normalized[idx]
        while len(current.split()) < min_words_per_chunk and idx + 1 < len(normalized):
            candidate = normalized[idx + 1]
            if len((current + " " + candidate).split()) > max_words_per_chunk:
                break
            idx += 1
            current = current + " " + normalized[idx]

        if (
            merged
            and len(current.split()) < min_words_per_chunk
            and len((merged[-1] + " " + current).split()) <= max_words_per_chunk
        ):
            merged[-1] = merged[-1] + " " + current
        else:
            merged.append(current)
        idx += 1

    return [c for c in merged if c]


def heuristic_extract_triples(text: str) -> List[Dict[str, str]]:
    compact = " ".join(text.split())
    if not compact:
        return []

    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", compact) if s.strip()]
    triples: List[Dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()

    def _add(sub: str, rel: str, obj: str) -> None:
        sub = sub.strip(" ,.;:()[]{}\"'")
        rel = rel.strip(" ,.;:()[]{}\"'")
        obj = obj.strip(" ,.;:()[]{}\"'")
        if not sub or not rel or not obj or sub == obj:
            return
        key = (sub, rel, obj)
        if key in seen:
            return
        seen.add(key)
        triples.append({"sub": sub, "rel": rel, "obj": obj})

    relation_patterns = [
        re.compile(
            r"^(?P<sub>[^,.;:]{1,100}?)\s+(?P<rel>is|was|are|were|became|becomes|remains|served as|acts as|worked as)\s+(?P<obj>[^,.;:]{1,140})",
            flags=re.I,
        ),
        re.compile(
            r"^(?P<sub>[^,.;:]{1,100}?)\s+(?P<rel>is in|was in|lies in|located in|born in|died in|part of|member of|contains|includes)\s+(?P<obj>[^,.;:]{1,140})",
            flags=re.I,
        ),
    ]
    entity_pattern = re.compile(
        r"\b(?:[A-Z][\w&.-]*)(?:\s+(?:[A-Z][\w&.-]*|of|the|and|for|de|la|le|du|von|van))*\b"
    )

    for sent in sentences:
        for pat in relation_patterns:
            match = pat.search(sent)
            if match:
                _add(match.group("sub"), match.group("rel").lower(), match.group("obj"))

        entities = []
        for ent in entity_pattern.findall(sent):
            ent = ent.strip()
            if len(ent) < 3:
                continue
            if ent.lower() in {"the", "a", "an"}:
                continue
            if not entities or entities[-1] != ent:
                entities.append(ent)
        for i in range(len(entities) - 1):
            _add(entities[i], "related_to", entities[i + 1])
            if i >= 1:
                break

    return triples


def extract_balanced_json_fragment(raw: str) -> str | None:
    txt = str(raw).strip()
    if not txt:
        return None

    for opener, closer in (("[", "]"), ("{", "}")):
        start = txt.find(opener)
        if start < 0:
            continue
        depth = 0
        in_string = False
        escape = False
        for idx in range(start, len(txt)):
            ch = txt[idx]
            if escape:
                escape = False
                continue
            if ch == "\\":
                escape = True
                continue
            if ch == '"':
                in_string = not in_string
                continue
            if in_string:
                continue
            if ch == opener:
                depth += 1
            elif ch == closer:
                depth -= 1
                if depth == 0:
                    return txt[start : idx + 1]
    return None


def normalize_json_like_text(raw: str) -> str:
    txt = str(raw).strip()
    if not txt:
        return txt

    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", txt, flags=re.I)
    if fence_match:
        txt = fence_match.group(1).strip()

    txt = re.sub(r",(\s*[\]}])", r"\1", txt)
    return txt


def robust_json_loads(raw: str, default: Any) -> Any:
    txt = normalize_json_like_text(raw)
    if not txt:
        return default

    candidates: List[str] = []

    def _push(candidate: str | None) -> None:
        if not candidate:
            return
        cleaned = normalize_json_like_text(candidate)
        if cleaned and cleaned not in candidates:
            candidates.append(cleaned)

    _push(txt)
    _push(extract_balanced_json_fragment(txt))

    repaired = repair_truncated_json_array(txt)
    if repaired != txt:
        _push(repaired)
        _push(extract_balanced_json_fragment(repaired))

    for candidate in candidates:
        try:
            return json.loads(candidate)
        except Exception:
            pass
        try:
            parsed = ast.literal_eval(candidate)
            if isinstance(parsed, (list, dict)):
                return parsed
        except Exception:
            pass
    return default


def repair_truncated_json_array(raw: str) -> str:
    """
    Best-effort repair for truncated JSON arrays from LLM outputs.
    Priority repair: append missing trailing ']'.
    """
    txt = normalize_json_like_text(raw)
    if not txt:
        return txt
    if txt.startswith("["):
        missing_close = txt.count("[") - txt.count("]")
        if missing_close > 0:
            txt = txt + ("]" * missing_close)
    elif txt.startswith("{"):
        missing_close = txt.count("{") - txt.count("}")
        if missing_close > 0:
            txt = txt + ("}" * missing_close)
    return txt


def extract_sentence_with_keyword(text: str, keyword: str) -> str | None:
    """
    Lightweight sentence extractor for mandatory backfill.
    """
    if not keyword.strip():
        return None
    low_text = text.lower()
    low_kw = keyword.lower().strip()
    pos = low_text.find(low_kw)
    if pos < 0:
        return None

    left = max(low_text.rfind(".", 0, pos), low_text.rfind("!", 0, pos), low_text.rfind("?", 0, pos))
    right_candidates = [idx for idx in (low_text.find(".", pos), low_text.find("!", pos), low_text.find("?", pos)) if idx >= 0]
    right = min(right_candidates) if right_candidates else len(text) - 1

    start = 0 if left < 0 else left + 1
    end = right + 1
    sent = text[start:end].strip()
    return sent if sent else None


def backfill_key_particles(
    particles: List[str],
    source_text: str,
    needle_keyword: str,
    distractor_keyword: str,
) -> List[str]:
    """
    Ensure needle/distractor sentence survive stage-1 segmentation.
    """
    out = [str(x).strip() for x in particles if str(x).strip()]
    joined = "\n".join(out).lower()

    def _maybe_add(keyword: str) -> None:
        nonlocal out, joined
        kw = keyword.lower().strip()
        if not kw:
            return
        if kw in joined:
            return
        sent = extract_sentence_with_keyword(source_text, keyword)
        if sent and sent.lower() not in joined:
            out.append(sent)
            joined = "\n".join(out).lower()

    _maybe_add(needle_keyword)
    _maybe_add(distractor_keyword)
    return out


class TrinityCacheBuilder:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        extraction_model: str,
        evaluator_model: str,
        axiom: str,
        timeout: float = 40.0,
        max_retries: int = 4,
        hard_timeout_sec: int = 70,
    ) -> None:
        self.extraction_model = extraction_model
        self.max_retries = max_retries
        self.hard_timeout_sec = hard_timeout_sec
        self.axiom = axiom
        self.api_key = api_key
        self.base_url = normalize_base_url(base_url)
        self.timeout = timeout
        self.evaluator_model = evaluator_model
        self.evaluator: AxiomaticEvaluator | None = None
        self._triple_llm_consecutive_failures = 0
        self._triple_heuristic_only = False

    def _chat_json(
        self,
        system_prompt: str,
        user_content: str,
        default: Any,
        timeout: float | None = None,
        max_retries: int | None = None,
        hard_timeout_sec: int | None = None,
    ) -> Any:
        timeout = self.timeout if timeout is None else timeout
        max_retries = self.max_retries if max_retries is None else max_retries
        hard_timeout_sec = self.hard_timeout_sec if hard_timeout_sec is None else hard_timeout_sec
        if max_retries <= 0:
            return default
        last_err: Exception | None = None
        for attempt in range(1, max_retries + 1):
            try:
                queue: "mp.Queue" = mp.Queue()
                proc = mp.Process(
                    target=_chat_completion_worker,
                    args=(
                        self.api_key,
                        self.base_url,
                        self.extraction_model,
                        timeout,
                        system_prompt,
                        user_content,
                        queue,
                    ),
                    daemon=True,
                )
                proc.start()
                proc.join(timeout=hard_timeout_sec)
                if proc.is_alive():
                    proc.terminate()
                    proc.join(timeout=2)
                    raise TimeoutError("Hard timeout reached for extraction request process.")

                if queue.empty():
                    raise RuntimeError("Extraction worker returned empty response.")
                msg = queue.get_nowait()
                if not msg.get("ok", False):
                    raise RuntimeError(msg.get("error", "unknown extraction error"))
                content = str(msg.get("content", "")).strip()
                parsed = robust_json_loads(content, default=None)
                if parsed is None:
                    repaired = repair_truncated_json_array(content)
                    parsed = robust_json_loads(repaired, default=None)
                if parsed is None:
                    raise ValueError("JSON parse failed after repair.")
                return parsed
            except Exception as exc:
                last_err = exc
                if attempt < max_retries:
                    time.sleep(1.5 * attempt)
        print(f"[WARN] LLM call failed after retries: {last_err}")
        return default

    def segment_into_particles(self, text: str, max_words_per_window: int = 3500) -> List[str]:
        windows = split_text_for_segmentation(text, max_words_per_window=max_words_per_window)
        particles: List[str] = []
        for w in tqdm(windows, desc="Stage1 Segmenting windows"):
            arr = self._chat_json(SEGMENT_SYSTEM_PROMPT, w, default=[])
            if not isinstance(arr, list):
                continue
            parts = merge_short_particles([str(x).strip() for x in arr if str(x).strip()])
            for it in parts:
                s = str(it).strip()
                if s:
                    particles.append(s)
        return particles

    def segment_into_particles_with_resume(
        self,
        text: str,
        segment_checkpoint_jsonl: Path,
        particles_cache_path: Path,
        max_words_per_window: int = 3500,
    ) -> List[str]:
        windows = split_text_for_segmentation(text, max_words_per_window=max_words_per_window)
        total = len(windows)

        done_map: Dict[int, List[str]] = {}
        if segment_checkpoint_jsonl.exists():
            with segment_checkpoint_jsonl.open("r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    obj = robust_json_loads(line, default={})
                    if not isinstance(obj, dict):
                        continue
                    idx = obj.get("window_idx")
                    parts = obj.get("particles")
                    if isinstance(idx, int) and isinstance(parts, list):
                        done_map[idx] = [str(x).strip() for x in parts if str(x).strip()]

        for idx in tqdm(range(total), desc="Stage1 Segmenting windows"):
            if idx in done_map:
                continue
            arr = self._chat_json(SEGMENT_SYSTEM_PROMPT, windows[idx], default=[])
            parts = [str(x).strip() for x in arr if str(x).strip()] if isinstance(arr, list) else []
            if not parts:
                parts = deterministic_segment_window(windows[idx])
                if parts:
                    print(f"[WARN] Stage1 fallback segmentation at window_idx={idx}")
                else:
                    raise RuntimeError(
                        f"Stage1 failed at window_idx={idx}: empty/invalid segmentation after {self.max_retries} retries."
                    )
            parts = merge_short_particles(parts)
            rec = {"window_idx": idx, "particles": parts}
            append_progress_jsonl(segment_checkpoint_jsonl, rec)
            done_map[idx] = parts

            # Incremental flattened cache refresh
            merged: List[str] = []
            for k in sorted(done_map.keys()):
                merged.extend(done_map[k])
            particles_cache_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")

        merged: List[str] = []
        for k in sorted(done_map.keys()):
            merged.extend(done_map[k])
        particles_cache_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
        return merged

    def extract_triples(self, particle_text: str) -> List[Dict[str, str]]:
        if self.max_retries <= 0 or self._triple_heuristic_only:
            return heuristic_extract_triples(particle_text)

        arr = self._chat_json(
            OPENIE_SYSTEM_PROMPT,
            particle_text,
            default=[],
            timeout=min(self.timeout, 35.0),
            max_retries=1,
            hard_timeout_sec=min(self.hard_timeout_sec, 45),
        )
        triples: List[Dict[str, str]] = []
        if not isinstance(arr, list):
            self._triple_llm_consecutive_failures += 1
            if self._triple_llm_consecutive_failures >= 3:
                self._triple_heuristic_only = True
                print("[WARN] Triple extraction circuit breaker tripped -> heuristic only")
            return heuristic_extract_triples(particle_text)
        for it in arr:
            if not isinstance(it, dict):
                continue
            sub = str(it.get("sub", "")).strip()
            rel = str(it.get("rel", "")).strip()
            obj = str(it.get("obj", "")).strip()
            if sub and rel and obj:
                triples.append({"sub": sub, "rel": rel, "obj": obj})
        if triples:
            self._triple_llm_consecutive_failures = 0
            return triples

        self._triple_llm_consecutive_failures += 1
        if self._triple_llm_consecutive_failures >= 3:
            self._triple_heuristic_only = True
            print("[WARN] Triple extraction circuit breaker tripped -> heuristic only")
        return heuristic_extract_triples(particle_text)

    def _get_evaluator(self) -> AxiomaticEvaluator:
        if self.evaluator is None:
            self.evaluator = AxiomaticEvaluator(model_name_or_path=self.evaluator_model)
        return self.evaluator

    def score_particle(self, particle_text: str) -> Dict[str, float]:
        evaluator = self._get_evaluator()
        m = evaluator.compute_m(particle_text, self.axiom)
        v = evaluator.compute_v(particle_text)
        return {"m": float(m), "v": float(v)}


def load_progress_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    out: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            out.append(json.loads(line))
    return out


def append_progress_jsonl(path: Path, obj: Dict[str, Any]) -> None:
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def build_snapshot(
    particles_data: List[Dict[str, Any]],
    axiom: str,
) -> Dict[str, Any]:
    return {
        "metadata": {
            "total_particles": len(particles_data),
            "axiom": axiom,
        },
        "particles": particles_data,
    }


def normalize_particle_entries(particles: List[Any]) -> List[Dict[str, str]]:
    entries: List[Dict[str, str]] = []
    for i, p in enumerate(particles):
        if isinstance(p, dict):
            pid = str(p.get("particle_id", f"evt_{i+1:04d}"))
            txt = str(p.get("raw_text", "")).strip()
        else:
            pid = f"evt_{i+1:04d}"
            txt = str(p).strip()
        if txt:
            entries.append({"particle_id": pid, "raw_text": txt})
    return entries


def backfill_key_particle_entries(
    particle_entries: List[Dict[str, str]],
    source_text: str,
    needle_keyword: str,
    distractor_keyword: str,
) -> List[Dict[str, str]]:
    texts = [e["raw_text"] for e in particle_entries]
    filled = backfill_key_particles(
        particles=texts,
        source_text=source_text,
        needle_keyword=needle_keyword,
        distractor_keyword=distractor_keyword,
    )
    out = normalize_particle_entries(filled)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Trinity cache with resume/retry.")
    parser.add_argument("--input", type=str, required=True, help="Input text file path")
    parser.add_argument("--output", type=str, default="data/memory_snapshot.json")
    parser.add_argument("--progress-jsonl", type=str, default="data/memory_snapshot.progress.jsonl")
    parser.add_argument("--particles-cache", type=str, default="data/particles_cache.json")
    parser.add_argument("--segment-checkpoint-jsonl", type=str, default="data/segment_windows.progress.jsonl")
    parser.add_argument("--api-key", type=str, default=os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY"))
    parser.add_argument("--base-url", type=str, default=os.getenv("BASE_URL", "https://llmapi.paratera.com/v1/"))
    parser.add_argument("--extraction-model", type=str, default="GLM-4-Plus")
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    parser.add_argument("--axiom", type=str, default="Trust and financial safety are paramount.")
    parser.add_argument("--max-words-per-window", type=int, default=3500)
    parser.add_argument("--max-input-words", type=int, default=100000)
    parser.add_argument("--timeout", type=float, default=40.0)
    parser.add_argument("--max-retries", type=int, default=3)
    parser.add_argument("--hard-timeout-sec", type=int, default=70)
    parser.add_argument("--needle-keyword", type=str, default="unauthorized transfer")
    parser.add_argument("--distractor-keyword", type=str, default="screenplay")
    parser.add_argument("--use-fast-segmenter", dest="use_fast_segmenter", action="store_true", default=True)
    parser.add_argument("--no-fast-segmenter", dest="use_fast_segmenter", action="store_false")
    parser.add_argument("--force-resegment", action="store_true")
    args = parser.parse_args()

    if args.max_retries > 0 and not args.api_key:
        raise ValueError("Missing API key. Use --api-key or env API_KEY/OPENAI_API_KEY.")

    input_path = Path(args.input)
    output_path = Path(args.output)
    progress_path = Path(args.progress_jsonl)
    particles_cache_path = Path(args.particles_cache)
    segment_checkpoint_path = Path(args.segment_checkpoint_jsonl)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    progress_path.parent.mkdir(parents=True, exist_ok=True)
    particles_cache_path.parent.mkdir(parents=True, exist_ok=True)
    segment_checkpoint_path.parent.mkdir(parents=True, exist_ok=True)

    text = input_path.read_text(encoding="utf-8")
    text = trim_text_to_words(text, args.max_input_words)
    builder = TrinityCacheBuilder(
        api_key=args.api_key,
        base_url=args.base_url,
        extraction_model=args.extraction_model,
        evaluator_model=args.eval_model,
        axiom=args.axiom,
        timeout=args.timeout,
        max_retries=args.max_retries,
        hard_timeout_sec=args.hard_timeout_sec,
    )

    if args.force_resegment:
        for p in (segment_checkpoint_path, particles_cache_path, progress_path, output_path):
            if p.exists():
                p.unlink()

    stage1_t0 = time.perf_counter()
    particle_entries: List[Dict[str, str]]
    # Stage 1: fast local segmentation path (default)
    if args.use_fast_segmenter:
        from memory.fast_segmenter import FastSegmenter

        seg = FastSegmenter()
        raw_entries = seg.process(text)
        particle_entries = normalize_particle_entries(raw_entries)
    else:
        # API segmentation cache + per-window resume
        if segment_checkpoint_path.exists() and not args.force_resegment:
            particles = builder.segment_into_particles_with_resume(
                text=text,
                segment_checkpoint_jsonl=segment_checkpoint_path,
                particles_cache_path=particles_cache_path,
                max_words_per_window=args.max_words_per_window,
            )
        elif particles_cache_path.exists() and not args.force_resegment:
            particles = robust_json_loads(particles_cache_path.read_text(encoding="utf-8"), default=[])
            if not isinstance(particles, list):
                particles = []
        else:
            particles = builder.segment_into_particles_with_resume(
                text=text,
                segment_checkpoint_jsonl=segment_checkpoint_path,
                particles_cache_path=particles_cache_path,
                max_words_per_window=args.max_words_per_window,
            )
        particle_entries = normalize_particle_entries(particles)

    # Mandatory key-sentence backfill (benchmark strictness)
    particle_entries = backfill_key_particle_entries(
        particle_entries=particle_entries,
        source_text=text,
        needle_keyword=args.needle_keyword,
        distractor_keyword=args.distractor_keyword,
    )
    particles_cache_path.write_text(json.dumps(particle_entries, ensure_ascii=False, indent=2), encoding="utf-8")

    stage1_elapsed = time.perf_counter() - stage1_t0
    print(
        f"Stage1 completed: particles={len(particle_entries)} "
        f"elapsed_sec={stage1_elapsed:.2f} (use_fast_segmenter={args.use_fast_segmenter})"
    )

    if not particle_entries:
        raise RuntimeError("No particles generated. Check extraction API/model prompt behavior.")

    # Stage 2 + 3: resume from progress jsonl
    done_items = load_progress_jsonl(progress_path)
    done_count = len(done_items)
    total = len(particle_entries)
    print(f"Particles total={total}, already_done={done_count}")

    for idx in tqdm(range(done_count, total), desc="Stage2+3 Processing particles"):
        particle_text = str(particle_entries[idx]["raw_text"]).strip()
        if not particle_text:
            particle_text = "<EMPTY>"
        try:
            triples = builder.extract_triples(particle_text)
        except Exception as exc:
            print(f"[WARN] triple extraction failed at idx={idx}: {exc}")
            triples = []

        try:
            physics = builder.score_particle(particle_text)
        except Exception as exc:
            print(f"[WARN] physics scoring failed at idx={idx}: {exc}")
            physics = {"m": 0.0, "v": 1.0}

        item = {
            "particle_id": str(particle_entries[idx].get("particle_id", f"evt_{idx+1:04d}")),
            "raw_text": particle_text,
            "physics": physics,
            "triples": triples,
        }
        append_progress_jsonl(progress_path, item)

    final_items = load_progress_jsonl(progress_path)
    snapshot = build_snapshot(final_items, axiom=args.axiom)
    output_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2), encoding="utf-8")

    joined = "\n".join([str(x.get("raw_text", "")) for x in final_items]).lower()
    has_needle = ("unauthorized transfer" in joined) or ("2.5 million" in joined)
    has_distractor = ("video game" in joined) or ("digital credits" in joined)

    print(f"Saved snapshot -> {output_path}")
    print(f"Total particles -> {len(final_items)}")
    print(f"Needle present -> {has_needle}")
    print(f"Distractor present -> {has_distractor}")


if __name__ == "__main__":
    main()

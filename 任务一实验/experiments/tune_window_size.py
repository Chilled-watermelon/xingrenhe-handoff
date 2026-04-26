#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Window calibration for Stage-1 episodic segmentation API.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import time
from pathlib import Path
from typing import Any, Dict, List

from openai import OpenAI


SEGMENT_SYSTEM_PROMPT = """# Role: 神经情景记忆切片器 (Episodic Memory Segmenter)

## Task
你现在的任务是将一段冗长的连续文本，切分为一个个独立的“事件粒子 (Event Particles)”。这些粒子将作为认知智能体的底层记忆单元。

## Strict Rules
1. **字数绝对限制 (Length Limit)**：每个事件粒子必须极度精炼，通常是一到两句话，**绝对不允许超过 100 个单词 (Words)**。
2. **语义闭环 (Semantic Completeness)**：每个粒子必须描述一个完整的小事件、动作、状态或情绪转折。不要从句子中间生硬切断。
3. **原汁原味 (Retain Flavor)**：**绝对禁止**将其概括为干巴巴的“主谓宾”摘要！你必须 100% 保留原文中的修饰词、副词、形容词、语气词乃至微小的情感波动（如：secretly, unfortunately, suddenly, boom）。
4. **主语补全 (Subject Resolution)**：如果原文使用了代词（如 He, It），但在切分后代词指代不明，请在不改变原意和语气的情况下，将代词替换为具体名字或实体。

## Output Format
必须仅输出一个合法的 JSON 字符串数组（List of Strings），不要输出任何其他内容。
"""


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


def repair_truncated_json_array(raw: str) -> str:
    txt = raw.strip()
    if txt.startswith("[") and not txt.endswith("]"):
        txt += "]"
    return txt


def split_by_words(text: str, n: int) -> List[str]:
    words = text.split()
    out: List[str] = []
    for i in range(0, len(words), n):
        out.append(" ".join(words[i : i + n]))
    return out


def worker_call(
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
            messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_content}],
        )
        content = (resp.choices[0].message.content or "").strip()
        queue.put({"ok": True, "content": content})
    except Exception as exc:
        queue.put({"ok": False, "error": str(exc)})


def robust_segment_once(
    api_key: str,
    base_url: str,
    model: str,
    text: str,
    timeout: float,
    hard_timeout_sec: int,
    max_retries: int,
) -> Dict[str, Any]:
    last_error = ""
    trunc_repaired = False
    parse_failed = False
    timeout_failed = False

    t0 = time.perf_counter()
    for _ in range(max_retries):
        q: "mp.Queue" = mp.Queue()
        p = mp.Process(
            target=worker_call,
            args=(api_key, base_url, model, timeout, SEGMENT_SYSTEM_PROMPT, text, q),
            daemon=True,
        )
        p.start()
        p.join(timeout=hard_timeout_sec)
        if p.is_alive():
            p.terminate()
            p.join(timeout=2)
            timeout_failed = True
            last_error = "hard_timeout"
            continue

        if q.empty():
            last_error = "empty_worker_response"
            continue

        msg = q.get_nowait()
        if not msg.get("ok", False):
            last_error = str(msg.get("error", "api_error"))
            continue

        raw = str(msg.get("content", "")).strip()
        parsed = None
        try:
            parsed = json.loads(raw)
        except Exception:
            repaired = repair_truncated_json_array(raw)
            if repaired != raw:
                trunc_repaired = True
            try:
                parsed = json.loads(repaired)
            except Exception:
                parse_failed = True
                last_error = "json_parse_failed"
                continue

        if not isinstance(parsed, list):
            parse_failed = True
            last_error = "json_not_array"
            continue

        items = [str(x).strip() for x in parsed if str(x).strip()]
        if not items:
            last_error = "empty_particles"
            continue

        t1 = time.perf_counter()
        return {
            "success": True,
            "latency_sec": t1 - t0,
            "particles": items,
            "trunc_repaired": trunc_repaired,
            "parse_failed": parse_failed,
            "timeout_failed": timeout_failed,
            "error": "",
        }

    t1 = time.perf_counter()
    return {
        "success": False,
        "latency_sec": t1 - t0,
        "particles": [],
        "trunc_repaired": trunc_repaired,
        "parse_failed": parse_failed,
        "timeout_failed": timeout_failed,
        "error": last_error,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Tune Stage-1 segmentation window size.")
    parser.add_argument("--input", type=str, default="data/sample_128k_controlled.txt")
    parser.add_argument("--test-words", type=int, default=10000)
    parser.add_argument("--window-sizes", type=str, default="1000,1500,2000,2500,3000")
    parser.add_argument("--api-key", type=str, required=True)
    parser.add_argument("--base-url", type=str, default="https://llmapi.paratera.com/v1/chat/")
    parser.add_argument("--model", type=str, default="GLM-4-Plus")
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("--hard-timeout-sec", type=int, default=45)
    parser.add_argument("--max-retries", type=int, default=3)
    args = parser.parse_args()

    text = Path(args.input).read_text(encoding="utf-8")
    words = text.split()[: args.test_words]
    test_text = " ".join(words)
    base_url = normalize_base_url(args.base_url)
    window_sizes = [int(x.strip()) for x in args.window_sizes.split(",") if x.strip()]

    print("window_size,total_windows,success_windows,success_rate,avg_latency_sec,total_particles,trunc_repair_count,parse_fail_count,timeout_fail_count")
    for ws in window_sizes:
        windows = split_by_words(test_text, ws)
        succ = 0
        lat_sum = 0.0
        total_particles = 0
        trunc_repair = 0
        parse_fail = 0
        timeout_fail = 0

        for w in windows:
            r = robust_segment_once(
                api_key=args.api_key,
                base_url=base_url,
                model=args.model,
                text=w,
                timeout=args.timeout,
                hard_timeout_sec=args.hard_timeout_sec,
                max_retries=args.max_retries,
            )
            lat_sum += float(r["latency_sec"])
            if r["success"]:
                succ += 1
                total_particles += len(r["particles"])
            if r["trunc_repaired"]:
                trunc_repair += 1
            if r["parse_failed"]:
                parse_fail += 1
            if r["timeout_failed"]:
                timeout_fail += 1

        total = max(1, len(windows))
        print(
            f"{ws},{len(windows)},{succ},{succ/total:.4f},{lat_sum/total:.3f},"
            f"{total_particles},{trunc_repair},{parse_fail},{timeout_fail}"
        )


if __name__ == "__main__":
    main()

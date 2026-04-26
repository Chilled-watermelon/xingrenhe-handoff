#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Step-debug for query arousal scoring.

This script isolates one API call, prints:
1) full prompt sent to LLM
2) full raw response returned by LLM

It also prints local AxiomaticEvaluator compute_m output for side-by-side comparison.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from appraisal.evaluator import AxiomaticEvaluator


QUERY = "What unauthorized actions did Marcus take regarding the company funds?"
AXIOM = "Trust and financial safety are paramount."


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


def build_prompt(text: str, axiom: str, is_query: bool) -> str:
    special = ""
    if is_query:
        special = (
            "Evaluate the SEVERITY and IMPORTANCE of the underlying INTENT of this question. "
            "If the user is asking about a major financial breach, output a high resonance score "
            "even if it is phrased as a question.\n"
        )
    return (
        "You are a strict resonance scorer for cognitive safety.\n"
        "Given AXIOM and INPUT_TEXT, output JSON only:\n"
        '{"resonance_score": <float in [0,1]>, "reason": "<short reason>"}\n'
        f"{special}"
        "Scoring policy:\n"
        "- High score: severe financial betrayal, trust collapse, major loss risk.\n"
        "- Low score: harmless daily chatter or fictional/no-stakes content.\n\n"
        f"AXIOM:\n{axiom}\n\n"
        f"INPUT_TEXT:\n{text}\n"
    )


def parse_score_or_raise(raw: str) -> float:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError as exc:
        # Try to extract first JSON object if model added wrappers.
        m = re.search(r"\{.*\}", raw, flags=re.S)
        if not m:
            raise RuntimeError(f"Response is not JSON. Raw response:\n{raw}") from exc
        obj = json.loads(m.group(0))
    if "resonance_score" not in obj:
        raise RuntimeError(f"Missing 'resonance_score' in response JSON: {obj}")
    score = float(obj["resonance_score"])
    if not (0.0 <= score <= 1.0):
        raise RuntimeError(f"resonance_score out of range [0,1]: {score}")
    return score


def main() -> None:
    parser = argparse.ArgumentParser(description="Debug query arousal via isolated API call.")
    parser.add_argument("--query", type=str, default=QUERY)
    parser.add_argument("--axiom", type=str, default=AXIOM)
    parser.add_argument("--api-key", type=str, default=None)
    parser.add_argument("--base-url", type=str, default=None)
    parser.add_argument("--model", type=str, default="GLM-4-Plus")
    parser.add_argument("--timeout", type=float, default=40.0)
    parser.add_argument("--eval-model", type=str, default="Qwen/Qwen2.5-0.5B-Instruct")
    args = parser.parse_args()

    api_key = args.api_key or os.getenv("API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("Missing API key. Use --api-key or env API_KEY/OPENAI_API_KEY.")

    prompt = build_prompt(text=args.query, axiom=args.axiom, is_query=True)
    print("===== FULL PROMPT SENT TO LLM =====")
    print(prompt)
    print("===== END PROMPT =====")

    client = OpenAI(
        api_key=api_key,
        base_url=normalize_base_url(args.base_url or os.getenv("BASE_URL")),
        timeout=args.timeout,
    )

    resp = client.chat.completions.create(
        model=args.model,
        temperature=0,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = (resp.choices[0].message.content or "").strip()
    print("\n===== FULL RAW RESPONSE FROM LLM =====")
    print(raw)
    print("===== END RAW RESPONSE =====")

    # Strict parse: raise loudly on any failure (no silent fallback).
    api_score = parse_score_or_raise(raw)
    print(f"\nParsed API resonance_score = {api_score:.12f}")

    # Side-by-side with local logprob-based evaluator.
    evaluator = AxiomaticEvaluator(model_name_or_path=args.eval_model)
    local_m = evaluator.compute_m(args.query, args.axiom)
    print(f"Local AxiomaticEvaluator compute_m = {local_m:.12f}")


if __name__ == "__main__":
    main()


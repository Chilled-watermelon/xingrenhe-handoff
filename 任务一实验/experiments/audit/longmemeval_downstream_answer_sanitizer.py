#!/usr/bin/env python3
"""Sanitize LongMemEval downstream-answer audit predictions and recompute metrics.

The answer audit stores raw generations for transparency. Some models may include
hidden-reasoning style `<think>...</think>` text despite the prompt. This script
keeps the raw file intact, strips such blocks for scoring, and writes a separate
sanitized JSON/Markdown report.
"""
from __future__ import annotations

import argparse
import json
import re
import string
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def normalize_answer(s: str) -> str:
    s = s.lower()
    s = s.replace("insufficient.", "insufficient")
    s = s.translate(str.maketrans("", "", string.punctuation))
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def sanitize_prediction(pred: str) -> str:
    text = pred.strip()
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.IGNORECASE | re.DOTALL).strip()
    if not text:
        return "INSUFFICIENT"
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return "INSUFFICIENT"
    # The prompt asks for only the answer; after removing thinking text, the last
    # non-empty line is the safest deterministic parse.
    return lines[-1]


def exact_match(pred: str, gold: str) -> float:
    return 1.0 if normalize_answer(pred) == normalize_answer(gold) else 0.0


def token_f1(pred: str, gold: str) -> float:
    pred_toks = normalize_answer(pred).split()
    gold_toks = normalize_answer(gold).split()
    if not pred_toks and not gold_toks:
        return 1.0
    if not pred_toks or not gold_toks:
        return 0.0
    counts: dict[str, int] = {}
    for tok in pred_toks:
        counts[tok] = counts.get(tok, 0) + 1
    overlap = 0
    for tok in gold_toks:
        count = counts.get(tok, 0)
        if count > 0:
            overlap += 1
            counts[tok] = count - 1
    if overlap == 0:
        return 0.0
    precision = overlap / len(pred_toks)
    recall = overlap / len(gold_toks)
    return 2 * precision * recall / (precision + recall)


def mean(xs: Iterable[float]) -> float:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0


def recompute(data: dict[str, Any]) -> dict[str, Any]:
    result = json.loads(json.dumps(data))
    changed = 0
    for row in result["per_question"]:
        gold = row["gold_answer"]
        for system in ("ppr", "proxy", "hdmm"):
            raw = str(row["systems"][system]["prediction"])
            sanitized = sanitize_prediction(raw)
            if sanitized != raw:
                changed += 1
            row["systems"][system]["raw_prediction"] = raw
            row["systems"][system]["prediction"] = sanitized
            row["systems"][system]["em"] = exact_match(sanitized, gold)
            row["systems"][system]["f1"] = token_f1(sanitized, gold)
            row["systems"][system]["insufficient"] = 1.0 if normalize_answer(sanitized) == "insufficient" else 0.0

    per_question = result["per_question"]
    aggregate: dict[str, Any] = {}
    for system in ("ppr", "proxy", "hdmm"):
        aggregate[system] = {
            "em": mean(row["systems"][system]["em"] for row in per_question),
            "f1": mean(row["systems"][system]["f1"] for row in per_question),
            "insufficient_rate": mean(row["systems"][system]["insufficient"] for row in per_question),
        }
    aggregate["delta_vs_hdmm"] = {
        "vs_ppr_em": aggregate["hdmm"]["em"] - aggregate["ppr"]["em"],
        "vs_ppr_f1": aggregate["hdmm"]["f1"] - aggregate["ppr"]["f1"],
        "vs_proxy_em": aggregate["hdmm"]["em"] - aggregate["proxy"]["em"],
        "vs_proxy_f1": aggregate["hdmm"]["f1"] - aggregate["proxy"]["f1"],
    }
    result["aggregate"] = aggregate

    by_type: dict[str, dict[str, dict[str, float]]] = defaultdict(dict)
    for qtype in sorted({row["question_type"] for row in per_question}):
        rows = [row for row in per_question if row["question_type"] == qtype]
        for system in ("ppr", "proxy", "hdmm"):
            by_type[qtype][system] = {
                "n": len(rows),
                "em": mean(row["systems"][system]["em"] for row in rows),
                "f1": mean(row["systems"][system]["f1"] for row in rows),
            }
    result["by_question_type"] = by_type
    result["metadata"]["sanitizer"] = "strip <think>...</think>; score last non-empty answer line"
    result["metadata"]["n_predictions_sanitized"] = changed
    return result


def render_md(result: dict[str, Any]) -> str:
    meta = result["metadata"]
    agg = result["aggregate"]
    lines = [
        "# LongMemEval Downstream Answer Audit — Sanitized",
        "",
        f"> **Model**: `{meta['answer_model']}`  ",
        f"> **Question slice**: `{meta['n_questions_evaluated']}`  ",
        f"> **Sanitizer**: `{meta['sanitizer']}`  ",
        f"> **Predictions sanitized**: `{meta['n_predictions_sanitized']}`",
        "",
        "## Aggregate",
        "",
        "| System | EM | F1 | INSUFFICIENT rate |",
        "|---|---:|---:|---:|",
    ]
    for system in ("ppr", "proxy", "hdmm"):
        row = agg[system]
        lines.append(f"| `{system}` | {row['em']:.3f} | {row['f1']:.3f} | {row['insufficient_rate']:.3f} |")
    delta = agg["delta_vs_hdmm"]
    lines.extend(
        [
            "",
            "## HDMM Delta",
            "",
            f"- vs `ppr`: Δ EM = `{delta['vs_ppr_em']:+.3f}`, Δ F1 = `{delta['vs_ppr_f1']:+.3f}`",
            f"- vs `proxy`: Δ EM = `{delta['vs_proxy_em']:+.3f}`, Δ F1 = `{delta['vs_proxy_f1']:+.3f}`",
            "",
            "## Reading",
            "",
            "- This report is the preferred scoring view when raw generations contain `<think>` blocks.",
            "- Raw generations remain in the JSON under `raw_prediction` for auditability.",
            "- Promote only if sanitized results remain positive; otherwise report as a boundary.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_json", type=Path)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-md", type=Path, required=True)
    args = parser.parse_args()

    data = json.loads((PROJECT_ROOT / args.input_json).read_text(encoding="utf-8"))
    result = recompute(data)
    out_json = PROJECT_ROOT / args.out_json
    out_md = PROJECT_ROOT / args.out_md
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    out_md.write_text(render_md(result), encoding="utf-8")
    print(f"[answer-sanitizer] wrote {out_json}")
    print(f"[answer-sanitizer] wrote {out_md}")
    print(
        "[answer-sanitizer] HDMM F1={:.3f} PPR F1={:.3f} H2 F1={:.3f}".format(
            result["aggregate"]["hdmm"]["f1"],
            result["aggregate"]["ppr"]["f1"],
            result["aggregate"]["proxy"]["f1"],
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

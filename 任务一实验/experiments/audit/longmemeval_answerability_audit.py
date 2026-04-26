#!/usr/bin/env python3
"""Answer-bearing context audit for LongMemEval.

This API-free audit checks whether the gold answer string appears in the
retrieved top-k memory snippets for PPR, H2-proxy, and HDMM. It is weaker than a
fixed LLM answer generator, but it tests whether retrieval gains expose
answer-bearing evidence without spending model credits.
"""
from __future__ import annotations

import argparse
import json
import re
import string
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PPR_JSON = "data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
DEFAULT_PROXY_JSON = "data/ablation/v1_llm_proxy/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json"
DEFAULT_SNAPSHOT = "data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json"
DEFAULT_OUT_JSON = "data/ablation/longmemeval_answerability_audit_v13_n100.json"
DEFAULT_OUT_MD = "docs/rebuttal/longmemeval/answerability_audit_v13_n100.md"


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_text(text: str) -> str:
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation.replace("$", "")))
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def answer_variants(answer: str) -> set[str]:
    raw = answer.strip()
    variants = {raw, normalize_text(raw)}
    if raw.startswith("$"):
        variants.add(raw[1:])
    variants.add(raw.replace("$", ""))
    variants.add(raw.replace(",", ""))
    variants.add(normalize_text(raw.replace("$", "")))
    return {v.strip().lower() for v in variants if v and v.strip()}


def context_for(top_ids: Iterable[str], pid_to_text: Dict[str, str]) -> str:
    return "\n".join(pid_to_text.get(str(pid), "") for pid in top_ids)


def contains_answer(context: str, answer: str) -> bool:
    ctx = normalize_text(context)
    for ans in answer_variants(answer):
        if not ans:
            continue
        if ans in ctx:
            return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ppr-json", default=DEFAULT_PPR_JSON)
    ap.add_argument("--proxy-json", default=DEFAULT_PROXY_JSON)
    ap.add_argument("--snapshot", default=DEFAULT_SNAPSHOT)
    ap.add_argument("--out-json", default=DEFAULT_OUT_JSON)
    ap.add_argument("--out-md", default=DEFAULT_OUT_MD)
    ap.add_argument("--top-k", type=int, default=4)
    ap.add_argument("--n-questions", type=int, default=100)
    args = ap.parse_args()

    ppr_json = load_json(PROJECT_ROOT / args.ppr_json)
    proxy_json = load_json(PROJECT_ROOT / args.proxy_json)
    snapshot = load_json(PROJECT_ROOT / args.snapshot)
    pid_to_text = {str(p["particle_id"]): str(p.get("raw_text", "")) for p in snapshot["particles"]}

    ppr_by_q = {row["question"]: row for row in ppr_json["per_question"]}
    proxy_by_q = {row["question"]: row for row in proxy_json["per_question"]}
    rows = ppr_json["per_question"][: args.n_questions]

    counts = {
        "ppr": {"hit": 0, "n": 0},
        "proxy": {"hit": 0, "n": 0},
        "hdmm": {"hit": 0, "n": 0},
    }
    by_type: Dict[str, Dict[str, Dict[str, int]]] = defaultdict(
        lambda: {
            "ppr": {"hit": 0, "n": 0},
            "proxy": {"hit": 0, "n": 0},
            "hdmm": {"hit": 0, "n": 0},
        }
    )
    per_question = []

    for row in rows:
        question = str(row["question"])
        answer = str(row.get("answer", ""))
        qtype = str(row.get("question_type", "unknown"))
        if not answer:
            continue
        proxy_row = proxy_by_q[question]
        systems = {
            "ppr": list(ppr_by_q[question]["baseline_top4"])[: args.top_k],
            "proxy": list(proxy_row["baseline_top4"])[: args.top_k],
            "hdmm": list(row["hdmm_top4"])[: args.top_k],
        }
        out_row = {
            "question": question,
            "answer": answer,
            "question_type": qtype,
            "systems": {},
        }
        for system, top_ids in systems.items():
            hit = contains_answer(context_for(top_ids, pid_to_text), answer)
            counts[system]["n"] += 1
            counts[system]["hit"] += int(hit)
            by_type[qtype][system]["n"] += 1
            by_type[qtype][system]["hit"] += int(hit)
            out_row["systems"][system] = {"top_ids": top_ids, "answer_in_context": hit}
        per_question.append(out_row)

    aggregate = {}
    for system, c in counts.items():
        aggregate[system] = {
            "n": c["n"],
            "answer_context_rate": c["hit"] / c["n"] if c["n"] else 0.0,
        }
    aggregate["delta_vs_hdmm"] = {
        "vs_ppr": aggregate["hdmm"]["answer_context_rate"] - aggregate["ppr"]["answer_context_rate"],
        "vs_proxy": aggregate["hdmm"]["answer_context_rate"] - aggregate["proxy"]["answer_context_rate"],
    }

    by_type_rates = {}
    for qtype, block in by_type.items():
        by_type_rates[qtype] = {
            system: {
                "n": c["n"],
                "answer_context_rate": c["hit"] / c["n"] if c["n"] else 0.0,
            }
            for system, c in block.items()
        }

    result = {
        "metadata": {
            "task": "longmemeval_answerability_audit",
            "top_k": args.top_k,
            "n_questions": len(per_question),
            "ppr_json": args.ppr_json,
            "proxy_json": args.proxy_json,
            "snapshot": args.snapshot,
        },
        "aggregate": aggregate,
        "by_question_type": by_type_rates,
        "per_question": per_question,
    }

    out_json = PROJECT_ROOT / args.out_json
    out_md = PROJECT_ROOT / args.out_md
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    lines = [
        "# LongMemEval Answer-Bearing Context Audit",
        "",
        "> API-free proxy for downstream answerability: whether the gold answer string appears in retrieved top-k snippets.",
        "",
        "## Aggregate",
        "",
        "| System | Answer-context rate | n |",
        "|---|---:|---:|",
    ]
    for system in ("ppr", "proxy", "hdmm"):
        row = aggregate[system]
        lines.append(f"| `{system}` | {row['answer_context_rate']:.3f} | {row['n']} |")
    delta = aggregate["delta_vs_hdmm"]
    lines.extend(
        [
            "",
            "## HDMM Delta",
            "",
            f"- vs `ppr`: {delta['vs_ppr']:+.3f}",
            f"- vs `proxy`: {delta['vs_proxy']:+.3f}",
            "",
            "## By Question Type",
            "",
            "| Question type | PPR | H2-proxy | HDMM | n |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for qtype in sorted(by_type_rates):
        block = by_type_rates[qtype]
        lines.append(
            f"| `{qtype}` | {block['ppr']['answer_context_rate']:.3f} | "
            f"{block['proxy']['answer_context_rate']:.3f} | "
            f"{block['hdmm']['answer_context_rate']:.3f} | {block['hdmm']['n']} |"
        )
    lines.extend(
        [
            "",
            "## Reading",
            "",
            "- This is not an answer-generation metric; it only checks whether retrieved snippets expose the answer string.",
            "- Positive HDMM deltas support downstream answerability; negative or tied deltas should be treated as a claim boundary.",
            "",
        ]
    )
    out_md.write_text("\n".join(lines), encoding="utf-8")
    print(f"[answerability] wrote {out_json}")
    print(f"[answerability] wrote {out_md}")
    print(json.dumps(aggregate, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

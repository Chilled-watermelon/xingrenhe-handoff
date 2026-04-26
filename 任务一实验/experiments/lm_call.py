#!/usr/bin/env python3
"""Generic LLM call utility for HDMM experiments.

Owner       : #2b-PW (落盘 2026-04-18 18:42)
Spec source : docs/team/api_resource_brief.md §3
Coords      : docs/coords/writers_handshake.jsonl ts=2026-04-18T18:35
Notes       : - Stdlib only (urllib.request); no `pip install` required.
              - OpenAI Chat Completions compatible.
              - **CRITICAL**: model id MUST start with `[L]` or `[L][V]` prefix
                (otherwise the API returns model_not_found).
              - Reads OPENAI_BASE_URL / OPENAI_API_KEY from environment;
                load via `set -a && source experiments/.env && set +a` first.
              - Stream is forced to False per user preference.
              - Supports single prompt (--prompt / --prompt-file) and batch
                (--prompts-jsonl one-record-per-line; each line is a JSON
                object with keys `id`, `prompt`, optional `system`).

CLI examples
------------
    # Single prompt, JSON output
    python experiments/lm_call.py \
      --model "[L]gpt-5.4-medium" \
      --prompt "What is 2 + 2?" \
      --max-tokens 50

    # Single prompt, plain text output
    python experiments/lm_call.py \
      --model "[L]gpt-5.4-medium" \
      --prompt "Reply with one word: ok" \
      --output text

    # Batch from jsonl
    python experiments/lm_call.py \
      --model "[L]gpt-5.4-medium" \
      --prompts-jsonl data/lm_inputs/npmi_pairs.jsonl \
      --out data/lm_outputs/npmi_scores.jsonl

Typical use cases (suggestions for #3-EA / #4-EB)
-------------------------------------------------
    1. NPMI scorer for method §3.2 Eq.~\\eqref{eq:value}:
       Build pairs of (axiom a, memory item x) and ask the LLM to estimate
       a normalized PMI score in [0, 1].
    2. Contradiction checker for method §3.5 Algorithm 3:
       Given (x_old, x_new), ask the LLM to label "contradicts" / "compatible".
    3. Reviewer simulation (limit usage; review_v1/v2/v2.5 already cover):
       Pass main.tex sections and ask for ACL Rolling Review style scoring.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, Iterator, Optional


def _env_or_die(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        sys.exit(
            f"[ERROR] environment variable {name} is not set. "
            "Run `set -a && source experiments/.env && set +a` first "
            "(see experiments/.env.example for the template). "
            "Real key is distributed by #1-CS via standup 私聊."
        )
    return value


def _post_chat(
    *,
    base_url: str,
    api_key: str,
    model: str,
    messages: list[Dict[str, str]],
    max_tokens: int,
    temperature: float,
    timeout: float,
    retries: int,
    retry_backoff: float,
) -> Dict[str, Any]:
    if not (model.startswith("[L]") or model.startswith("[L][V]")):
        sys.exit(
            f"[ERROR] model id '{model}' does not start with '[L]' or '[L][V]' prefix. "
            "Per docs/team/api_resource_brief.md §3.2, omitting the prefix returns "
            "model_not_found. Common fix: change to '[L]{model}'."
        )

    url = f"{base_url.rstrip('/')}/chat/completions"
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": False,
    }
    body = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    last_error: Optional[BaseException] = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw)
        except urllib.error.HTTPError as e:
            last_error = e
            err_body = ""
            try:
                err_body = e.read().decode("utf-8", errors="replace")
            except Exception:
                pass
            print(
                f"[WARN] attempt {attempt + 1}/{retries + 1} HTTPError {e.code}: {err_body[:200]}",
                file=sys.stderr,
            )
            if e.code in (400, 401, 403, 404):
                break
        except (urllib.error.URLError, TimeoutError) as e:
            last_error = e
            print(
                f"[WARN] attempt {attempt + 1}/{retries + 1} network error: {e!r}",
                file=sys.stderr,
            )
        except json.JSONDecodeError as e:
            last_error = e
            print(f"[WARN] attempt {attempt + 1}/{retries + 1} json decode error: {e}", file=sys.stderr)
            break

        if attempt < retries:
            sleep_s = retry_backoff * (2**attempt)
            print(f"[WARN] sleeping {sleep_s:.1f}s before retry...", file=sys.stderr)
            time.sleep(sleep_s)

    sys.exit(f"[ERROR] all {retries + 1} attempts failed; last error: {last_error!r}")


def _extract_content(resp: Dict[str, Any]) -> str:
    try:
        return resp["choices"][0]["message"]["content"] or ""
    except (KeyError, IndexError, TypeError):
        return ""


def _build_messages(prompt: str, system: Optional[str]) -> list[Dict[str, str]]:
    messages: list[Dict[str, str]] = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    return messages


def _read_prompts_jsonl(path: Path) -> Iterator[Dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        for line_idx, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                sys.exit(f"[ERROR] {path}:{line_idx} not valid JSON: {e}")
            if "prompt" not in obj:
                sys.exit(f"[ERROR] {path}:{line_idx} missing required key `prompt`")
            obj.setdefault("id", f"line_{line_idx}")
            yield obj


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", required=True, help="Model id WITH `[L]` or `[L][V]` prefix.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--prompt", help="Single prompt string.")
    src.add_argument("--prompt-file", help="Path to a file whose contents is the prompt.")
    src.add_argument("--prompts-jsonl", help="Path to jsonl batch input.")
    parser.add_argument("--system", default=None, help="Optional system prompt for single-prompt mode.")
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--retry-backoff", type=float, default=2.0)
    parser.add_argument(
        "--output",
        choices=["json", "text"],
        default="json",
        help="json: full API response; text: only the assistant content. (Single mode only.)",
    )
    parser.add_argument("--out", help="Path to write batch jsonl output (required for --prompts-jsonl).")
    args = parser.parse_args()

    base_url = _env_or_die("OPENAI_BASE_URL")
    api_key = _env_or_die("OPENAI_API_KEY")

    if args.prompts_jsonl:
        if not args.out:
            sys.exit("[ERROR] --out required when --prompts-jsonl is used.")
        in_path = Path(args.prompts_jsonl)
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        n_done = 0
        n_fail = 0
        with out_path.open("w", encoding="utf-8") as fout:
            for record in _read_prompts_jsonl(in_path):
                messages = _build_messages(record["prompt"], record.get("system") or args.system)
                try:
                    resp = _post_chat(
                        base_url=base_url,
                        api_key=api_key,
                        model=args.model,
                        messages=messages,
                        max_tokens=args.max_tokens,
                        temperature=args.temperature,
                        timeout=args.timeout,
                        retries=args.retries,
                        retry_backoff=args.retry_backoff,
                    )
                    content = _extract_content(resp)
                    out_obj = {
                        "id": record["id"],
                        "model": args.model,
                        "content": content,
                        "usage": resp.get("usage"),
                    }
                    n_done += 1
                except SystemExit as e:
                    out_obj = {"id": record["id"], "model": args.model, "error": str(e)}
                    n_fail += 1
                fout.write(json.dumps(out_obj, ensure_ascii=False) + "\n")
                fout.flush()
                if (n_done + n_fail) % 10 == 0:
                    print(f"[progress] done={n_done} fail={n_fail}", file=sys.stderr)
        print(f"[OK] batch finished. done={n_done} fail={n_fail} → {out_path}", file=sys.stderr)
        return

    if args.prompt_file:
        prompt_text = Path(args.prompt_file).read_text(encoding="utf-8")
    else:
        prompt_text = args.prompt or ""
        if not prompt_text:
            sys.exit("[ERROR] --prompt is empty.")

    messages = _build_messages(prompt_text, args.system)
    resp = _post_chat(
        base_url=base_url,
        api_key=api_key,
        model=args.model,
        messages=messages,
        max_tokens=args.max_tokens,
        temperature=args.temperature,
        timeout=args.timeout,
        retries=args.retries,
        retry_backoff=args.retry_backoff,
    )

    if args.output == "text":
        sys.stdout.write(_extract_content(resp))
    else:
        json.dump(resp, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate Round 30 Banana figure candidates through Xiaoyun API.

Security:
- Requires XIAOYUN_API_KEY in the environment.
- Does not print or persist the API key.
- Saves images and JSON metadata only.
"""

from __future__ import annotations

import json
import os
import base64
import re
import struct
import time
import urllib.request
import argparse
from http.client import RemoteDisconnected
from urllib.error import HTTPError, URLError
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROMPTS = [
    ("figure1_architecture", ROOT / "figures/prompts/figure1_architecture_prompt_v32_no_duplicate_titles.md"),
    ("figure2_failure_regime_mechanism", ROOT / "figures/prompts/figure2_failure_regime_mechanism_prompt_v30_banana.md"),
    ("figure3_evidence_boundary_map", ROOT / "figures/prompts/figure3_evidence_boundary_map_prompt_v30_banana.md"),
    ("figure4_value_scorer_safety", ROOT / "figures/prompts/figure4_value_scorer_safety_prompt_v30_banana.md"),
]
MODELS = [
    "gemini-3-pro-image-preview",
]
MODEL_ALIASES = {
    "gemini-3-pro-image-preview": "Nano Banana Pro",
    "gemini-3.1-flash-image-preview": "Nano Banana 2",
    "gemini-2.5-flash-image": "Nano Banana legacy/stable",
    "gemini-2.5-flash-image-preview": "Nano Banana legacy preview",
}
OUT_DIR = ROOT / "figures/candidates/round30_visual_density"
DESKTOP_DIR = Path.home() / "Desktop"


def prompt_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text.split("## English Prompt", 1)[-1].strip()


def request_json(url: str, payload: dict, key: str, timeout: int) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8", "ignore"))


def download(url: str, timeout: int = 180) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read()


def available_models(key: str) -> set[str]:
    req = urllib.request.Request(
        "https://www.xiaoyunapi.com/v1/models",
        headers={
            "Authorization": f"Bearer {key}",
            "User-Agent": "Mozilla/5.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        obj = json.loads(response.read().decode("utf-8", "ignore"))
    return {item.get("id", "") for item in obj.get("data", [])}


def generate_with_retries(model: str, payload: dict, key: str, attempts: int = 3) -> dict:
    last_error: str | None = None
    url = f"https://www.xiaoyunapi.com/v1beta/models/{model}:generateContent"
    for attempt in range(1, attempts + 1):
        try:
            return request_json(
                url,
                payload,
                key,
                timeout=300,
            )
        except HTTPError as exc:
            try:
                body = exc.read().decode("utf-8", "ignore")
            except Exception:
                body = ""
            last_error = f"HTTPError {exc.code}: {body or exc}"
            if attempt < attempts and exc.code not in {400, 401, 402, 403, 404}:
                time.sleep(5 * attempt)
            else:
                break
        except (URLError, TimeoutError, RemoteDisconnected) as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            if attempt < attempts:
                time.sleep(5 * attempt)
    raise RuntimeError(last_error or "unknown generation failure")


def extract_image(obj: dict) -> tuple[bytes, str]:
    for candidate in obj.get("candidates", []):
        for part in candidate.get("content", {}).get("parts", []):
            inline_data = part.get("inlineData") or part.get("inline_data")
            if inline_data and inline_data.get("data"):
                mime = inline_data.get("mimeType") or inline_data.get("mime_type") or "image/png"
                return base64.b64decode(inline_data["data"]), mime

            text = part.get("text", "")
            match = re.search(r"data:(image/[a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=\\n\\r]+)", text)
            if match:
                return base64.b64decode(match.group(2)), match.group(1)

    raise RuntimeError("No image data found in Banana 4K response")


def extension_for_mime(mime: str) -> str:
    if "jpeg" in mime or "jpg" in mime:
        return ".jpg"
    if "webp" in mime:
        return ".webp"
    return ".png"


def image_dimensions(data: bytes) -> tuple[int, int] | None:
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        return struct.unpack(">II", data[16:24])

    if data.startswith(b"\xff\xd8"):
        idx = 2
        while idx + 9 < len(data):
            if data[idx] != 0xFF:
                idx += 1
                continue
            marker = data[idx + 1]
            idx += 2
            if marker in (0xD8, 0xD9):
                continue
            if idx + 2 > len(data):
                break
            segment_len = int.from_bytes(data[idx:idx + 2], "big")
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height = int.from_bytes(data[idx + 3:idx + 5], "big")
                width = int.from_bytes(data[idx + 5:idx + 7], "big")
                return width, height
            idx += segment_len

    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate prompts, output paths, and environment without API calls.",
    )
    parser.add_argument(
        "--candidates-per-figure",
        type=int,
        default=3,
        help="Number of candidates to generate per figure prompt.",
    )
    parser.add_argument(
        "--models",
        nargs="+",
        default=MODELS,
        help="Gemini-native image model ids to cycle through.",
    )
    parser.add_argument(
        "--image-size",
        default="4K",
        choices=["1K", "2K", "4K"],
        help="Requested Gemini imageConfig.imageSize value.",
    )
    parser.add_argument(
        "--aspect-ratio",
        default="16:9",
        help="Requested Gemini imageConfig.aspectRatio value.",
    )
    parser.add_argument(
        "--min-long-edge",
        type=int,
        default=3000,
        help="Mark generated images as resolution_pass only if their long edge reaches this value.",
    )
    parser.add_argument(
        "--only",
        nargs="+",
        help="Optional list of figure ids to generate, e.g. figure1_architecture.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.candidates_per_figure < 1:
        raise SystemExit("--candidates-per-figure must be >= 1")

    key = os.environ.get("XIAOYUN_API_KEY")
    if not key and not args.dry_run:
        raise SystemExit(
            "XIAOYUN_API_KEY is not set. Export it in the shell before running this script."
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    summary: list[dict] = []
    active_models = args.models

    if key:
        available = available_models(key)
        active_models = [model for model in args.models if model in available]
        if not active_models:
            image_like = sorted(
                model for model in available
                if any(token in model.lower() for token in ("image", "imagen", "grok-imagine"))
            )
            raise SystemExit(
                "None of the configured image models are available. "
                f"Available image-like models include: {image_like[:20]}"
            )

    if args.dry_run:
        print(f"root: {ROOT}")
        print(f"out_dir: {OUT_DIR}")
        print(f"desktop_dir: {DESKTOP_DIR}")
        print(f"XIAOYUN_API_KEY set: {bool(key)}")
        selected_prompts = [
            (figure_name, prompt_path)
            for figure_name, prompt_path in PROMPTS
            if not args.only or figure_name in args.only
        ]
        for figure_name, prompt_path in selected_prompts:
            prompt = prompt_text(prompt_path)
            print(f"{figure_name}: prompt_chars={len(prompt)} prompt_path={prompt_path}")
        print(f"configured_models: {args.models}")
        print(f"active_models: {active_models}")
        print(f"model_aliases: {[MODEL_ALIASES.get(model, 'unknown') for model in active_models]}")
        print(f"candidates_per_figure: {args.candidates_per_figure}")
        print(f"requested_image_size: {args.image_size}")
        print(f"requested_aspect_ratio: {args.aspect_ratio}")
        print(f"min_long_edge: {args.min_long_edge}")
        return

    selected_prompts = [
        (figure_name, prompt_path)
        for figure_name, prompt_path in PROMPTS
        if not args.only or figure_name in args.only
    ]
    if not selected_prompts:
        raise SystemExit(f"No prompts matched --only={args.only}")

    for figure_name, prompt_path in selected_prompts:
        prompt = prompt_text(prompt_path)
        for idx in range(1, args.candidates_per_figure + 1):
            model = active_models[(idx - 1) % len(active_models)]
            started = time.time()
            payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {
                                "text": (
                                    prompt
                                    + f"\n\nRender at native {args.image_size} quality. Use a clean {args.aspect_ratio} landscape canvas. "
                                    + "Make all diagram labels large, sparse, and readable in a two-column academic paper."
                                )
                            }
                        ],
                    }
                ],
                "generationConfig": {
                    "responseModalities": ["TEXT", "IMAGE"],
                    "imageConfig": {
                        "aspectRatio": args.aspect_ratio,
                        "imageSize": args.image_size,
                    },
                },
            }
            try:
                obj = generate_with_retries(model, payload, key)
            except RuntimeError as exc:
                log = {
                    "figure": figure_name,
                    "candidate": idx,
                    "model": model,
                    "model_alias": MODEL_ALIASES.get(model, "unknown"),
                    "prompt_path": str(prompt_path.relative_to(ROOT)),
                    "requested_image_size": args.image_size,
                    "requested_aspect_ratio": args.aspect_ratio,
                    "elapsed_sec": round(time.time() - started, 2),
                    "error": str(exc),
                }
                log_path = OUT_DIR / f"{figure_name}_candidate_{idx}_{model}_{timestamp}.error.json"
                log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
                summary.append(log)
                print(f"failed {figure_name} candidate {idx} with {model}: {exc}")
                continue
            image_bytes, mime = extract_image(obj)
            dimensions = image_dimensions(image_bytes)
            long_edge = max(dimensions) if dimensions else None
            resolution_pass = bool(long_edge and long_edge >= args.min_long_edge)
            stem = f"{figure_name}_candidate_{idx}_{model}_{timestamp}"
            image_path = OUT_DIR / f"{stem}{extension_for_mime(mime)}"
            log_path = OUT_DIR / f"{stem}.json"
            image_path.write_bytes(image_bytes)
            log = {
                "figure": figure_name,
                "candidate": idx,
                "model": model,
                "model_alias": MODEL_ALIASES.get(model, "unknown"),
                "prompt_path": str(prompt_path.relative_to(ROOT)),
                "requested_image_size": args.image_size,
                "requested_aspect_ratio": args.aspect_ratio,
                "elapsed_sec": round(time.time() - started, 2),
                "mime": mime,
                "dimensions": dimensions,
                "min_long_edge": args.min_long_edge,
                "resolution_pass": resolution_pass,
                "usage": obj.get("usage"),
                "usageMetadata": obj.get("usageMetadata"),
                "bytes": len(image_bytes),
            }
            log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")
            (DESKTOP_DIR / image_path.name).write_bytes(image_bytes)
            summary.append(log | {"image_path": str(image_path)})
            print(f"saved {image_path}")

    (OUT_DIR / f"round30_generation_summary_{timestamp}.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate one Figure 1 candidate through Xiaoyun Banana API.

Security: reads the API key only from XIAOYUN_API_KEY and never writes it to disk.
"""

import json
import os
import time
import urllib.request
from pathlib import Path


BASE_URL = "https://www.xiaoyunapi.com/v1"
MODEL = "nano-banana-pro-4k"
ESTIMATED_PRICE_RMB = 0.4

ROOT = Path(__file__).resolve().parents[1]
PROMPT_PATH = ROOT / "prompts" / "figure1_architecture_prompt_v25_formula_polish.md"
OUT_DIR = ROOT / "candidates"
DESKTOP = Path("/Users/ginger/Desktop")


def main() -> None:
    key = os.environ.get("XIAOYUN_API_KEY")
    if not key:
        raise SystemExit("Missing XIAOYUN_API_KEY")

    prompt_text = PROMPT_PATH.read_text(encoding="utf-8")
    prompt = prompt_text.split("## English Prompt", 1)[-1].strip()

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "n": 1,
        "size": "4096x2304",
        "response_format": "url",
    }

    started = time.time()
    req = urllib.request.Request(
        f"{BASE_URL}/images/generations",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0",
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=300) as response:
        obj = json.loads(response.read().decode("utf-8", "ignore"))

    url = obj["data"][0]["url"]
    image_req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(image_req, timeout=180) as response:
        image_bytes = response.read()

    stamp = time.strftime("%Y-%m-%d")
    name = f"figure1_v25_formula_polish_{MODEL}_{stamp}.png"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / name).write_bytes(image_bytes)
    (DESKTOP / name).write_bytes(image_bytes)

    log = {
        "model": MODEL,
        "prompt_path": str(PROMPT_PATH),
        "output": str(OUT_DIR / name),
        "desktop_copy": str(DESKTOP / name),
        "elapsed_sec": round(time.time() - started, 2),
        "usage": obj.get("usage"),
        "bytes": len(image_bytes),
        "estimated_price_rmb": ESTIMATED_PRICE_RMB,
        "fix_target": "formula typography, central-node spacing, Panel C readability",
    }
    log_name = name.replace(".png", ".json")
    (OUT_DIR / log_name).write_text(
        json.dumps(log, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(str(OUT_DIR / name))
    print(str(DESKTOP / name))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Run official OSU HippoRAG 2 entrypoint (third_party/HippoRAG/main.py) in a reproducible way.

Prerequisites:
  - OPENAI_API_KEY set (for default OpenAI LLM + OpenAI embeddings), or compatible llm_base_url.
  - Official tree at third_party/HippoRAG; optional patch lazy_heavy_llm_imports.patch applied
    so OpenAI-only runs do not require vllm at import time.

Example (bundled tiny MuSiQue slice, low cost):
  cd 任务一实验
  .venv_eval/bin/python experiments/run_official_hipporag2.py \\
    --dataset musique \\
    --llm-name gpt-4o-mini \\
    --embedding-name text-embedding-3-small \\
    --save-dir data/official_hipporag2_runs/musique_smoke

Paper-faithful (requires HF + GPU for NV-Embed-v2, see upstream README):
  python experiments/run_official_hipporag2.py --dataset musique \\
    --embedding-name nvidia/NV-Embed-v2
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    hr2 = root / "third_party" / "HippoRAG"
    if not (hr2 / "main.py").is_file():
        print("Missing third_party/HippoRAG — clone with:", file=sys.stderr)
        print("  git clone https://github.com/OSU-NLP-Group/HippoRAG.git third_party/HippoRAG", file=sys.stderr)
        sys.exit(2)

    parser = argparse.ArgumentParser(description="Wrapper for official HippoRAG2 main.py")
    parser.add_argument("--dataset", type=str, default="musique")
    parser.add_argument("--llm-name", type=str, default="gpt-4o-mini")
    parser.add_argument("--embedding-name", type=str, default="text-embedding-3-small")
    parser.add_argument(
        "--llm-base-url",
        type=str,
        default=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    )
    parser.add_argument(
        "--save-dir",
        type=str,
        default=str(root / "data" / "official_hipporag2_runs" / "default"),
    )
    parser.add_argument("--force-index-from-scratch", type=str, default="false")
    parser.add_argument("--force-openie-from-scratch", type=str, default="false")
    parser.add_argument("--openie-mode", choices=["online", "offline"], default="online")
    args, passthrough = parser.parse_known_args()

    cmd = [
        sys.executable,
        str(hr2 / "main.py"),
        "--dataset",
        args.dataset,
        "--llm_name",
        args.llm_name,
        "--embedding_name",
        args.embedding_name,
        "--llm_base_url",
        args.llm_base_url,
        "--save_dir",
        args.save_dir,
        "--force_index_from_scratch",
        args.force_index_from_scratch,
        "--force_openie_from_scratch",
        args.force_openie_from_scratch,
        "--openie_mode",
        args.openie_mode,
        *passthrough,
    ]
    env = os.environ.copy()
    env.setdefault("TOKENIZERS_PARALLELISM", "false")
    raise SystemExit(subprocess.call(cmd, cwd=str(hr2), env=env))


if __name__ == "__main__":
    main()

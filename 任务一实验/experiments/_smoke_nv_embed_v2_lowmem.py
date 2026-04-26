#!/usr/bin/env python3
"""Low-memory NV-Embed-v2 smoke using the official AutoModel path.

The previous smoke used SentenceTransformer(device="cuda"), which moves the
whole model to one GPU. HippoRAG's native wrapper uses AutoModel with
device_map="auto", so this smoke checks whether offload/multi-device placement
can fit before launching the full benchmark artifact build.
"""
from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")

import torch  # noqa: E402
from transformers import AutoModel  # noqa: E402


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="nvidia/NV-Embed-v2")
    ap.add_argument("--device-map", default="auto")
    ap.add_argument("--dtype", choices=("float16", "bfloat16", "float32"), default="float16")
    ap.add_argument("--max-memory-cuda", default="22GiB")
    ap.add_argument("--max-memory-cpu", default="96GiB")
    ap.add_argument("--offload-folder", default="data/official_bench/nv_embed_offload")
    ap.add_argument("--max-length", type=int, default=512)
    ap.add_argument("--batch-size", type=int, default=1)
    return ap.parse_args()


def main() -> None:
    args = parse_args()
    dtype = {
        "float16": torch.float16,
        "bfloat16": torch.bfloat16,
        "float32": torch.float32,
    }[args.dtype]

    offload = Path(args.offload_folder)
    offload.mkdir(parents=True, exist_ok=True)

    max_memory = {"cpu": args.max_memory_cpu}
    for idx in range(torch.cuda.device_count()):
        max_memory[idx] = args.max_memory_cuda

    print("[start]", time.strftime("%H:%M:%S"), flush=True)
    print("[torch]", torch.__version__, "cuda=", torch.cuda.is_available(), "n_gpu=", torch.cuda.device_count(), flush=True)
    print("[hf_endpoint]", os.environ.get("HF_ENDPOINT"), flush=True)
    print("[device_map]", args.device_map, "max_memory=", max_memory, flush=True)

    t0 = time.time()
    model = AutoModel.from_pretrained(
        args.model,
        trust_remote_code=True,
        torch_dtype=dtype,
        device_map=args.device_map,
        max_memory=max_memory,
        offload_folder=str(offload),
        low_cpu_mem_usage=True,
    )
    print("[load_ok]", f"{time.time() - t0:.1f}s", flush=True)
    print("[hf_device_map]", getattr(model, "hf_device_map", None), flush=True)

    prompts = [
        "The user viewed a 1-bedroom condo on Feb 10.",
        "I work as a data scientist in SF.",
    ][: args.batch_size]

    t1 = time.time()
    with torch.no_grad():
        emb = model.encode(
            prompts,
            max_length=args.max_length,
            batch_size=args.batch_size,
            num_workers=0,
        )
    if isinstance(emb, torch.Tensor):
        shape = tuple(emb.shape)
        sample = emb.detach().float().cpu().numpy()[0, :5].tolist()
    else:
        shape = getattr(emb, "shape", None)
        sample = emb[0][:5].tolist()
    print("[encode_ok]", f"{time.time() - t1:.1f}s", "shape=", shape, flush=True)
    print("[sample]", sample, flush=True)
    print("=== LOWMEM SANDBOX SUCCESS ===", flush=True)


if __name__ == "__main__":
    main()

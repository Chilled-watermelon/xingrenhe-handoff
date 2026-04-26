#!/usr/bin/env python3
"""Quick smoke: load NV-Embed-v2 on M4 MPS + embed 5 sentences."""
import os
import sys
import time

os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
print("[start]", time.strftime("%H:%M:%S"), flush=True)
print("[hf_home]", os.environ.get("HF_HOME"), flush=True)
print("[hf_endpoint]", os.environ.get("HF_ENDPOINT"), flush=True)

import torch  # noqa: E402

print(f"[torch] {torch.__version__} mps_avail={torch.backends.mps.is_available()}", flush=True)

t0 = time.time()
from sentence_transformers import SentenceTransformer  # noqa: E402

print(f"[import_st_ok] {time.time() - t0:.1f}s", flush=True)

t0 = time.time()
try:
    model = SentenceTransformer(
        "nvidia/NV-Embed-v2",
        device="mps",
        trust_remote_code=True,
        model_kwargs={"torch_dtype": torch.float16},
    )
    print(f"[load_ok] {time.time() - t0:.1f}s", flush=True)
except Exception as e:
    print(f"[load_FAIL] {type(e).__name__}: {str(e)[:500]}", flush=True)
    sys.exit(2)

sentences = [
    "The user viewed a 1-bedroom condo on Feb 10.",
    "I love hiking on weekends.",
    "My favorite food is sushi.",
    "I work as a data scientist in SF.",
    "Traveled to Japan last year.",
]
t1 = time.time()
try:
    embs = model.encode(sentences, batch_size=2, show_progress_bar=False, convert_to_numpy=True)
    dt = time.time() - t1
    print(
        f"[encode_ok] 5 sent in {dt:.2f}s ({dt/5:.2f}s/sent) shape={embs.shape} dtype={embs.dtype}",
        flush=True,
    )
    print(f"[sample_emb_0_5] {embs[0][:5].tolist()}", flush=True)
except Exception as e:
    print(f"[encode_FAIL] {type(e).__name__}: {str(e)[:500]}", flush=True)
    sys.exit(3)

print("=== SANDBOX SUCCESS ===", flush=True)

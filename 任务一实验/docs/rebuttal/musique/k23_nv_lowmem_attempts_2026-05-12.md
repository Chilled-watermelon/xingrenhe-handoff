# K23 NV-Embed-v2 Low-Memory Attempts

Date: 2026-05-12


## Attempt: MuSiQue limit300/n20 low-memory benchmark

- Purpose: validate strict `nvidia/NV-Embed-v2` + cached GPT-OpenIE same-runner pipeline under multi-GPU/offload before launching full trio.
- Result: model loading and `device_map=auto` succeeded; build reached passage embedding.
- Failure: encode OOM because `device_map` placed early layers on visible GPU0, which had only tens of MB free after other jobs.
- Interpretation: this is a resource-placement failure, not evidence that the experiment is scientifically impossible. Retry should avoid occupied physical GPU0 or use larger/free GPUs.


## Attempt: MuSiQue limit300/n20 full pipeline smoke on free GPUs

- Command role: engineering smoke only, not manuscript evidence.
- Hardware placement: `CUDA_VISIBLE_DEVICES=1,4,6,7`, `device=auto-map`, `NV_MAX_MEMORY_CUDA=20GiB`, `NV_MAX_LENGTH=256`.
- Build result: success. Built suffix-specific topology and embeddings for 300 passages, 2,004 phrases, and 1,613 triples with `nvidia/NV-Embed-v2` (4096d).
- Eval result: success, but gate failed on the tiny subset (`n=20`, `limit_docs=300`): HDMM beat PPR at R@2/R@4/R@5 but slightly trailed H2-proxy, and R@10 trailed both.
- Interpretation: the strict NV engineering path is viable; this subset is too small and topology-truncated, so it must not be used as paper evidence. Next action is full-corpus MuSiQue NV artifact build and then parameter/gate evaluation.


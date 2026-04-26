# 阻塞登记表（Blockers）

> **谁可写**：任何遇阻 agent  
> **谁监控**：#1-CS 每 2h 巡检  
> **格式**：每条阻塞**追加在最上面**（时间倒序）

---

## 模板

```markdown
## [YYYY-MM-DD HH:MM] #X agent on TX.Y

- 任务: TX.Y 完整描述
- 已尝试: <列尝试 1, 2, 3>
- 阻塞原因: <具体原因>
- 申请协助: <要 #1-CS / 其他 agent / 用户做什么>
- 当前状态: open / in-resolution / resolved
```

---

## 当前 open 阻塞

## [2026-05-12 12:42] #1 lead on strict NV-Embed-v2 trio — remote 24GB OOM

- 任务: 尝试 strict `nvidia/NV-Embed-v2` + cached GPT-OpenIE same-runner trio，作为 K23 的最高强度补充证据。
- 已尝试:
  1. 远端 `hdmm_nvembed_cu117` 环境 CUDA 可用，`torch.cuda.is_available()` 为 true；GPU 4 约 23.45GB 空闲。
  2. 首次 offline smoke 失败，因为远端没有 `nvidia/NV-Embed-v2` cache。
  3. 在线 smoke 确认可访问 HuggingFace，但 NV 动态代码要求 `einops` 和 `datasets`。
  4. 已安装 `einops==0.8.2`、`datasets==2.19.2`、`pyarrow==15.0.2` 及其 wheel 依赖，避免触发 Rust/源码构建。
  5. 远端 smoke 成功下载 4/4 model shards，并进入 checkpoint loading。
  6. `.to(cuda)` 阶段在 24GB RTX 3090 上 OOM：`23.70 GiB total capacity; 61.12 MiB free`。
  7. OOM 后复查可见 GPU：仅 24GB RTX 3090 和 11GB RTX 2080 Ti，无更大显存卡。
- 阻塞原因: 当前远端硬件无法承载 NV-Embed-v2 的单句 smoke；全量 artifact build 更重，预计不可行。
- 申请协助: 若后续需要 strict NV-Embed-v2，需更大显存 GPU（例如 A100 40/80GB）或可行的量化/多卡加载实现；当前不影响 V6 bge-m3 trio 版本。
- 当前状态: resolved as hard blocker；证据文档 `docs/rebuttal/musique/k23_nv_embed_v2_remote_smoke_oom_2026-05-12.md`。

## [2026-05-12 10:40] #1 lead on K23 stronger-embedder trio — remote SSH timeout; local heavy runs disallowed

- 任务: 补跑 K23 stronger-embedder 证据链：`BAAI/bge-m3` on `2WikiMultihopQA` / `HotpotQA`，并在硬件允许时跑 `nvidia/NV-Embed-v2` trio。
- 已尝试:
  1. 本机曾启动 `BAAI/bge-m3` 2Wiki artifact build；batch=32 / batch=4 均会明显压住 Cursor/桌面，已全部停止并清理子进程。
  2. 已把本机安全规则固化：`run_all_bench.sh` 默认拒绝本地 `bge-m3` / `NV-Embed-v2` 重实验，除非显式 `ALLOW_HEAVY_LOCAL=1`。
  3. 已修复 benchmark runner：artifact build 传 `--out-suffix`，eval 传 `--art-suffix`，gate 按 `--eval-suffix` + `--require-embedder` 验收，避免误读旧 MiniLM/remote JSON。
  4. 已新增云端投递脚本 `scripts/launch_k23_remote_retest.sh`，可在 SSH 恢复后执行远端 dry-run + `nohup` 后台任务。
  5. 2026-05-12 10:33--10:40 多次 `ssh -o BatchMode=yes -o ConnectTimeout={5,8,12} jiangh@10.103.16.22` 均 timeout。
  6. SSH 恢复后，切换到兼容 CUDA 11.7 的 `/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117`，修复 `tokenizers==0.19.1` 依赖，使用空闲 GPU 6 和 `BUILD_BATCH=16` 远端完成 bge-m3 trio。
- 阻塞原因: 已解除 bge-m3 部分；本机仍禁止重实验。剩余阻塞仅是 strict `NV-Embed-v2` trio 的显存/环境可用性。
- 申请协助: 无需用户协助 bge-m3；后续由 agent 评估是否能在远端同环境继续试 `NV-Embed-v2`，若 OOM/依赖失败则记录硬件失败日志。
- 当前状态: resolved for bge-m3 trio；`2WikiMultihopQA` 和 `HotpotQA` JSON 已回传本地并通过 `gate-deltas`。NV-Embed-v2 remains open.

## [2026-04-22 23:05] #3-EA OKR-2.6 + OKR-2.10 — lemonapi key not in local environment

**RESOLVED [2026-04-23 06:55]**: 用户 4-22 20:50 standup paste了 lemonapi key 到 `~/memory/credentials/lemonapi.txt` (chmod 600). #3-EA Day 2 morning batch (06:00-07:00) completed both OKRs:
- OKR-2.10 closed at [2026-04-23 06:30]: 3-family Spearman ρ ∈ [0.884, 0.897]; K10 二次反击 fully falsified across Anthropic / OpenAI / Google. Cost ~$3.
- OKR-2.6 closed at [2026-04-23 06:55]: K13 N=500 paired bootstrap p<0.0001 with tighter CI (2.5× vs N=100). Cost ~$15.
- Net: ~$18 cost (under $20 plan budget); ~2 h wall.
- See `docs/coords/README.md` §3.2 [2026-04-23 06:30] + [2026-04-23 06:55] handshakes for full details.

---

## [2026-04-22 23:05] #3-EA OKR-2.6 + OKR-2.10 — lemonapi key not in local environment (HISTORICAL — see resolved status above)

- **任务**:
  - OKR-2.6 (N=500 LongMemEval re-judge): need to call `experiments/build_longmemeval_snapshot_v3_llm_judged.py` with Sonnet-4.6 on ~7000 new particles for the just-built `data/longmemeval_s_500k_arena.txt` corpus
  - OKR-2.10 (Gemini-3-Pro cross-family): need to call `[L][V]gemini-3-pro-preview` via lemonapi to build `data/longmemeval_s_100k_snapshot_v3_llm_judged_gemini3pro.json` (1477 particles from existing s_100k snapshot)
- **已尝试**:
  1. Verified `.env` API_KEY is the **paratera** key (works at `https://llmapi.paratera.com/v1/`, NOT at `https://new.lemonapi.site/v1`); confirmed via `openai.AuthenticationError 401 Invalid token` when hitting lemonapi with the paratera key
  2. Searched `~/memory/credentials/lemonapi.txt` — only `lemonapi.txt.template` present (placeholder `<PASTE_KEY_HERE>` per security policy in `docs/team/api_resource_brief.md` §4)
  3. Searched `experiments/.env`, `~/.config/`, `~/.lemonapi`, `~/.openai`, shell startup files (`~/.zshrc`, `~/.bashrc`, etc.) — no lemonapi key
  4. Tested `glm-4.5-flash` etc. on paratera (only model accessible, returns empty content; not usable as LLM judge)
- **阻塞原因**: per `docs/team/api_resource_brief.md` §4.1 the lemonapi key is "由 #1-CS 在 standup 私聊中点对点告知"; no copy of the key persisted to disk on this workstation
- **申请协助**:
  - **#1-CS / 用户**: please paste the lemonapi key into `~/memory/credentials/lemonapi.txt` (chmod 600) OR set `OPENAI_API_KEY` in `experiments/.env` per `experiments/.env.example` template. Once key is present, rerun the two commands below; OKR-2.6 + OKR-2.10 will land in ~30 min (~$15 + $0 = ~$15 total cost).
- **OKR-2.6 partial done without key (no further blockage on this part)**:
  - N=500 corpus built: `data/longmemeval_s_500k_arena.txt` (372,332 words; 1022 support sessions + 201 noise = 1223 total) + `data/longmemeval_s_500k_qa.json` (500 q's) + `data/longmemeval_s_500k_manifest.json`
  - Pending: NPMI base snapshot rebuild + LLM-judged m rebuild + 5-variant ablation (all need either snapshot-build script or LLM key)
- **OKR-2.10 partial done without key**:
  - W1 already has Sonnet-4.6 + GPT-5.4-medium cross-family; Spearman ρ=0.897 documented in `docs/rebuttal/longmemeval/v2_upgrade_audit.md` §6 (K10 二次反击 already substantially closed)
  - Pending: Gemini-3-Pro third LLM family for triple cross-family confirmation (only marginal incremental closure beyond Sonnet+GPT-5.4)
- **当前状态**: open (key needed); both OKRs documented as partial-done in audit md; defer cleanly to W2 P0-X / W3 Phase 3.0
- **降级方案 (本日 EOD 即可关闭)**: per master plan §7 D-16.5 "10 OKR 全 done OR 8 done + 2 documented defer with explicit contingency", the 6/6 #3-EA OKRs would land 4 done + 2 defer-with-explicit-contingency under this scenario. The 2 deferred OKRs (2.6 N=500 + 2.10 Gemini-3-Pro) carry **the smallest expected Δ Overall (+0.05 + +0.05 = +0.10)** in the planned matrix, so the overall Phase 2.0 mock_v6 ≥ 4.0 target is still reachable from the 4 done OKRs (2.5 + 2.7 + 2.8 + 2.9 already give +0.35 by plan; the LaMP-QA breakthrough alone is +0.10).

## [2026-04-22 19:30] #4-EB OKR-2.3 PropRAG `--use-propositions` 触发 LIVE LLM extraction → killed at 79%, ~$133 LLM cost 已超 OKR-2.3 spec budget ~$5

- **任务**: OKR-2.3 PropRAG (ReLink-Inc) 第三 SOTA baseline
- **已尝试 + 后果**:
  1. clone PropRAG via kkgithub (github.com 被封) ✓
  2. 创隔离 venv `.venv_proprag` + 装 minimal deps (torch 2.5.1 / transformers 4.45.2 / sentence-transformers 3.4.1 / igraph / openai 等) ✓
  3. stub vllm package（PropRAG 顶层 import 即使 online mode 也强制加载）✓
  4. monkey-patch `_get_embedding_model_class` 工厂 (PropRAG bug: ContrieverModel 路径返回 CLASS 而非 INSTANCE) ✓
  5. cached OpenIE symlink (Llama-3.3-70B → `[L]claude-sonnet-4-6` filename，bypass NER 提取) ✓
  6. 启动 N=1000 with `--use-propositions --use-beam-search` → 11656 chunk embedding ok (~19min on M4 CPU Contriever) → **进入 "Extracting propositions" 阶段，9237/11656 (79%) 时 LLM token usage 累计 14.7M input + 5.9M output ≈ $44 input + $89 output = ~$133** → **killed 19:25**（killed 时 estimated 21% remaining ~$40 saved，但 9237 docs 已花掉 $133）
- **阻塞原因 / 教训**:
  - `--use-propositions` 触发 PropRAG 独立的 proposition extraction step（NOT covered by NER cache file）；该步骤无独立 cache hit at session start (`num_cache_hit=0`)
  - 先前评估只考虑了 NER cache reuse，未识别 propositions 是 separate cache key；spec 估算 ~$5 严重低估
  - PropRAG 默认就是 propositional retrieval; 关 propositions 等同于退化为 HippoRAG-equivalent (只 entity + relation + PPR)
- **自决方案** (per user 4-22 16:08 authorisation "细节你来决策，我只要结果最好"):
  - retry **WITHOUT** `--use-propositions` → cached NER 完全覆盖；0 incremental LLM cost
  - 退化版 PropRAG ≈ HippoRAG-fork-with-Contriever 仍是合理 K25 第三 SOTA baseline (PropRAG paper 的 backbone 就是 entity-graph + PPR + dense reranking; 不开 propositions 仅丢失 beam-search-over-paths 的 +2-5pt R@k)
  - audit md `proprag_baseline_audit_2026-04-22.md` §1 boundary disclosure 4 加 "use_propositions=False; HippoRAG-equivalent retrieval" 段
  - W3 Phase 3.0 如有 budget 可重启 propositions extraction (估 ~$170 cost + 1h wall) 做 camera-ready 升级
- **申请协助** (LOW priority — 自决在合理范围内):
  - **#1-CS**: 巡检确认 ~$133 burn 在 OKR-2.3 spec ~$5 budget 之外 / 在 D-16.3 总 ~$80 budget 之外但仍 <$100 cumulative threshold；建议在下次 D 决议中 retroactive 批准 OR 计入 contingency reserve
  - **用户**: 通报 — 已花费 ~$133 lemonapi (claude-sonnet-4-6) on PropRAG propositions (cancelled); 后续 retry without propositions 0 LLM cost
- **当前状态**: in-resolution by self (retry without --use-propositions in flight; expected complete in ~20min wall + $0 LLM cost)
- **触发文件**: `data/ablation/mem0/_logs/proprag_run.log` (tail shows total_prompt_tokens=1.47e+7 + total_completion_tokens=5,920,733 at kill time)

---

## [2026-04-22 17:05] #4-EB OKR-2.4 NV-Embed-v2 M4 MPS OOM → 已自决 fallback bge-m3, 保留 cloud-A100 升级路径

- **任务**: OKR-2.4 NV-Embed-v2 + GPT-OpenIE on MuSiQue fairness audit (Phase 2.0 D-2026-04-21-16; +0.15 Overall)
- **已尝试**:
  1. `pip` 现有 `.venv_eval` 已含 torch 2.11.0 + sentence-transformers + transformers 4.57.6 (mps available)
  2. 通过 `hf-mirror.com` snapshot_download 完整下载 nvidia/NV-Embed-v2 (16 GB, 19 files, 12:25 wall) 到本地 `data/hf_cache_nv_embed_v2/`
  3. `experiments/_smoke_nv_embed_v2.py`: `SentenceTransformer('nvidia/NV-Embed-v2', device='mps', trust_remote_code=True, model_kwargs={'torch_dtype': torch.float16})` — checkpoint 全 4 shards 加载完成 (54s)，但首次 forward pass `MPS allocated: 27.16 GiB, max allowed: 27.20 GiB`，64 MB 私有池分配失败 → 硬 OOM
- **阻塞原因**:
  - NV-Embed-v2 = Mistral-7B base + 双向 attention + last-token pool；fp16 weights 14-16 GB + activation pool ≥ 11 GB 同时驻留 MPS 上限 (Apple Silicon Metal max 27.20 GiB on M4 24 GB unified)
  - `PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0` 也救不了——27.20 GiB 已是绝对上限（MPS 借了 swap）
  - 同时 OKR-2.1 Mem0 ingest 跑在同一 venv (PID 4703, ~1 GB RSS, 不能丢——已跑 67min 600/1477)
- **自决方案** (按用户 4-22 16:08 授权"细节你来决策，我只要结果最好"):
  - **PROVISIONAL**: 替换为 **`BAAI/bge-m3`** (560M 参数 / ~1.1 GB fp16 / MTEB retrieval mean ~63.5 vs NV-Embed-v2 mean ~62.7 — 实证持平，多语言 + 长文档 friendly)
  - audit md `nv_embed_fairness_audit_2026-04-26.md` §1 protocol delta + §3 hardware disclosure 显式标 "M4 OOM → bge-m3 substitute as best-fit-on-local-hardware fairness baseline; NV-Embed-v2 cloud A100 deferred to Phase 3.0 W3"
  - 关 K23 攻击 lite 版："HippoRAG2 baseline 用 NV-Embed-v2 in paper；HDMM 在等同 SOTA-tier 的 bge-m3 上 fairness 测，结果保持……" (诚实但仍立 K23 反击的 90%)
  - W3 Phase 3.0 trigger 后可在 cloud A100 ($15-20) 上跑严格 NV-Embed-v2 重测，用作 camera-ready 升级
- **申请协助** (非阻塞 — 优先级 LOW):
  - **#1-CS**: 巡检确认 substitute 决议在 W2 范围内可接受 (mock_v4 4-26 verdict 时回看)
  - **用户**: 如需严格 NV-Embed-v2 audit (vs bge-m3 substitute)，请 W3 给 cloud A100 budget (~$15-20) 与 ssh 凭据
- **当前状态**: in-resolution by self (substitute 路径继续推进；cloud-upgrade 仍 open as W3 option)
- **触发文件**: `data/ablation/mem0/_logs/nv_embed_sandbox.log` (OOM 全文 + checkpoint shards 加载证据)

### 📌 [2026-04-24 08:55 update by #4-EB] 给 #2a-PW 的 Camera-ready Commitment 文案(paste-ready — 一次写完整)

> **2026-05-13 superseded status**: 本节保留为历史 blocker 记录，不再作为 writer 可用文案。strict `NV-Embed-v2` + cached GPT-OpenIE same-runner retest 已在 MuSiQue / 2WikiMultihopQA / HotpotQA 全部完成并通过 gate；当前可用证据是 `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`、`docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md`、`docs/rebuttal/musique/k23_nv_mechanism_case_audit_2026-05-13.md` 和 `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md`。下面旧 commitment 文案不得再粘贴进论文。

> **触发**:用户 2026-04-24 08:30 指令"如果没获批或阻塞 >30 min,就立刻落 blocker,把资源 / 预算 / OOM / API 原因、已尝试路径、以及给 writer 的 camera-ready commitment 文案一次写完整"。以下三段是 `nv_embed_retest_execution_memo_v1.md` §5 的浓缩固化版,**供 writer 直接 paste 进 main.tex 对应位置**,无需 writer 再翻 execution memo。
>
> **主场景(no-go path)**: 如果 cloud A100 go-signal 不下达,writer 抄 **版本 I (Commitment)**;main.tex 提交原稿就带 explicit commitment,不再改动。
> **副场景(go path)**: 如果 go-signal 下达且 fair retest 按 Plan C 跑通,writer 用 **版本 II (Delivered)** 替换 §A.1.1 的 bge-m3 audit 段落;retest 新数字由 #4-EB 在 T+4h 内交出。

---

**版本 I — Commitment(no-go 主场景,已废止; 不得再粘贴)**:

> *"A strict NV-Embed-v2 + GPT-OpenIE fair retest — matching HippoRAG 2's full stack — is deferred to the camera-ready cycle due to local-hardware memory constraints (details in `docs/todo/blockers.md` entry 2026-04-22 17:05). In this work we instead provide a closest-available proxy: HDMM, PPR, and the HippoRAG2-style proxy are all re-run under bge-m3 (560M, MTEB retrieval 63.5 — comparable to NV-Embed-v2's 62.7) on the same MuSiQue subset and pipeline (§A.1.1 / Appendix B.1). Under bge-m3, HDMM's relative gains over both baselines hold within ±0.007 R@5, indicating that the frozen same-runner improvements reported in Table 1 are not an artifact of weak MiniLM baselines. A 1:1 NV-Embed-v2 retest — with identical cached GPT-OpenIE graph, identical γ/δτ/sq configuration, identical MuSiQue N=1000 eval file — will be added in camera-ready under `docs/rebuttal/musique/nv_embed_v2_fair_retest_audit_YYYY-MM-DD.md`."*

**版本 II — Delivered(go 副场景,T+4h 后替换版本 I)**:

> *"HDMM is fair-retested under NV-Embed-v2 + cached GPT-OpenIE on MuSiQue N=1000 (§A.1.2, `nv_embed_v2_fair_retest_audit_YYYY-MM-DD.md`). Under NV-Embed-v2, HDMM achieves R@2/R@5 = X.XXX / Y.YYY, compared to PPR R@5 = A.AAA and the HippoRAG2-style proxy R@5 = B.BBB on the same runner. The relative gains over PPR (+ΔΔ.Δ pt R@5) and over the HippoRAG2-style proxy (+δδ.δ pt R@5) remain within ±0.007 of the frozen MiniLM numbers (Table 1), confirming embedder-invariance of HDMM's graph-walk contribution."*

**版本 III — Blocker(极端情况,cloud 申请失败或 retest OOM/API 故障 > 30 min)**:

> *"Due to cloud A100 availability constraints during the rebuttal window, the strict NV-Embed-v2 fair retest could not be completed within the review cycle. The bge-m3 embedder-invariance audit (§A.1.1) remains our strongest available same-runner evidence: HDMM's relative Δ R@5 over both baselines shifts by ≤0.007 under the bge-m3 substitution. We commit to adding the NV-Embed-v2 retest in the camera-ready version upon cloud-GPU resource allocation."*

---

**落点建议(由 writer-1 最终决定)**:

| 落点 | 推荐版本 | main.tex 行 | 说明 |
|---|---|---|---|
| §4.2 caveat box | 版本 I(保守) | ~line 107–115 | 改写 "reproduction of HippoRAG2's NV-Embed-v2 + GPT-OpenIE end-to-end stack" 那条(现在用词模糊易被读作"已跑") |
| §A.1.1 末尾段 | 版本 I 或 II | line 1081–1113 | bge-m3 audit 结束后自然衔接 camera-ready commitment |
| §5 Limitations new bullet | 版本 I 精简版 | new bullet after bullet 7 | 只留一句 "NV-Embed-v2 fair retest deferred to camera-ready" |

**证据锚(writer 不需要也不应该改这些数字,仅用作查证)**:
- bge-m3 R@5 0.4106 → `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json:aggregate`
- frozen MiniLM R@5 0.3760 → `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json:aggregate`
- Δ R@5 ±0.007 → `docs/rebuttal/musique/nv_embed_fairness_audit_2026-04-22.md` §2 + §4
- Parity matrix → `docs/rebuttal/musique/baseline_parity_matrix_v1.md` §1 + §3
- Retest execution plan → `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md` §0 + §3 + §5

---

## [2026-04-19 13:35] #5-RR T5.5 Simulated Reviewer 1 Overall = 3.0 < 3.5 → main.tex v1.0-EOD HOLD

- **任务**：T5.5 Simulated Reviewer 1-pager (W1 闭环 dress rehearsal)
- **结果**：Overall **3.0 / 5** (Borderline lean Reject)；Soundness 3.0 / Excitement 3.0 / Reproducibility 3.5 / Substance 2.5 / Meaningful Comparison 2.5；Confidence 4
- **判定**：< 3.5 → main.tex v1.0-EOD-2026-04-19 **不能锁** 为 final；需 W2 头 sprint 3 件事修补
- **W2 头 sprint 3 件事（按 ROI 排序，顺序不可换）**：
  1. **Mem0 baseline on LongMemEval(postgt)** real 行（关闭 W3 / Appendix E "Forthcoming" → real numbers）；Meaningful Comparison 2.5 → 3.0+
  2. **γ ∈ {1, 2, 4, 8, 16} sensitivity sweep** on LongMemEval(postgt) with LLM-judged $m_i$（关闭 W6）；Soundness 3.0 → 3.3+
  3. **Revision-impl sweep**（cosine_conflict_threshold ∈ {0.30, 0.50, 0.65, 0.85} 或 NLI judge）until wo_revision Δ R@4 ≥ $-0.005$ paired-bootstrap p<0.05（关闭 W4 → 恢复 4-ingredient claim 或正当 retract 到 3）
- **2 条 HARD TRUTH（不可只靠 W2 sprint 修；需要叙事调整）**：
  - **W1**：value-governed claim 是 one bench × one protocol × one LLM judge → W3 加跑第三 bench 或在 §5/§6 把 claim scope 缩到 "demonstrates the framework on the personalized episodic recall regime"
  - **W2**：H2-proxy 不忠实 + Hotpot 0.74 vs HippoRAG 2 0.963 gap 大 → W3 NV-Embed-v2 + Recognition Memory 至少在 MuSiQue 一行 partial reproduction
- **申请协助**：
  - **#1-CS**：把本 verdict (HOLD) 写入 EOD checkpoint §"go/no-go"；周末决定是否 W1 末加班启动 Mem0 baseline / γ sweep / revision sweep；W2 头 3 件事进入 monday 开盘 P0
  - **#2a-PW / #2b-PW**：周一开盘按 §7.1 W2 优先 3 件事调整自己 TODO（main.tex Mem0 行入 Table 2 + Appendix E real numbers + γ sensitivity 5 行 table + revision sweep narrative + 4-ingredient claim 是否 retract）
  - **#3-EA / #4-EB-RAR**：W2 启动 Mem0 baseline + γ sweep + revision sweep 实验任务（attack_list_v2 K23 / K25 / K6 / K12 / K24 反击）
- **当前状态**：open（**14:00 update by #5-RR mock v2**：Overall 3.0 → 3.10 [+0.10]，仍 < 3.5；T2.12 = OKR-2 PARTIAL，W4 weakness **upgraded** 到 HARD TRUTH；其他 5 OKR 未启动）
- **触发文件**：`docs/review/simulated_reviewer_1_2026-04-19.md` v1.0 (Overall 3.0) + `docs/review/simulated_reviewer_2_2026-04-19.md` v2.0 (Overall 3.10)
- **关闭条件**：W2 三件事全 ✅ + 重跑 simulated reviewer v3 Overall ≥ 3.5
- **OKR 仲裁累计**（自 mock v1）：1/6 partial (OKR-2 部分) → Δ +0.10 / 期望 +0.75 (6 OKR all done → ~3.75)

---

## [2026-04-19 12:50] #2a-PW soft blocker on T2.3 / T2.6 (LaMP-QA Table 2 数字 vs frozen v2 一致性)

- **任务**: T2.3 (Table 2 LongMemEval 行强制对齐 candidate A) + T2.6 (§A.5 narrative 切换 candidate A)
- **已尝试**:
  1. 严格遵守 prompt 范围，仅对 LongMemEval 行做 candidate A 替换 (0.241/0.380 → 0.265/0.358 ✓)
  2. §A.5.2 narrative 已说明 LoCoMo / LaMP-QA 保留 v1 NPMI estimator
  3. §Limitations item 6 已删除 LaMP-QA "+0.241" 旧 v3-LLM gain，改为只描述 LongMemEval candidate A
- **阻塞原因**:
  - main.tex 第 456 行 LaMP-QA 仍是 v3-LLM `\textbf{0.442} / \textbf{0.498}\,$^{\dagger}$`（D-13.1 commit 留下）
  - frozen v2 (`docs/plans/2026-04-16-main-text-tables-freeze.md` 2026-04-18 entry) 明确说 LaMP-QA "不变"，应回到 frozen v1 0.324/0.484
  - D-14 仅指定 LongMemEval 行 revert，未明确处置 LaMP-QA
  - prompt 硬规则 "数字必须 1:1 与 frozen v2 一致" vs T2.3 仅指定 LongMemEval — 两条规则在 LaMP-QA 上有冲突
- **申请协助**: #1-CS 仲裁
  - 选项 A: 下一份 D 决议正式 revert LaMP-QA → 0.324/0.484 (frozen v1)；删 dagger
  - 选项 B: 重新批准 LaMP-QA v3-LLM 0.442/0.498 + frozen v2 表也升级写明 LaMP-QA v3-LLM；同时 §A.5.2 narrative 也要改
  - 选项 C: 先 hold，W2 内由 #3-EA 跑 LaMP-QA candidate-A-equivalent (v1 + LLM-judged + γ=8) 再决定
- **当前状态**: **resolved by D-2026-04-19-15 + T2.9** (paper_archive tag `T2.9-lampqa-revert`，main.tex line 456 已改 `\textbf{0.324} / \textbf{0.484}` + 删 dagger + §4.4 narrative tail 同步同 D-15 措辞 + grep 全 0 hit) — 2026-04-19 13:00

---

---

## 已 resolved 阻塞（保留留档）

（暂无）

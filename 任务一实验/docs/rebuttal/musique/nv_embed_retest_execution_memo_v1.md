# NV-Embed-v2 Fair Retest — Execution Memo v1 (2026-04-20; §0 status banner updated 2026-04-24 08:45)

> **Owner**: 工程师1号 (Engineer-1) / #4-EB
> **Upstream**: 科学家 (D-2026-04-23-23 / mock_v4.0-cold P0 W4.3 strawman attack)
> **Downstream**: 工程师2号 → #2a-PW (接 camera-ready commitment 文案以抄入 main.tex)
> **Purpose**: 回答"NV-Embed-v2 fair retest 现在能不能跑 / 缺什么资源 / 最小可行 retest 是什么 / ETA / 成本 / 风险 / 一句可以写进文中的 camera-ready commitment 文案"。
> **Spec constraint**: 即使当前不可跑,也必须 **60 分钟内** 交 execution memo,不能沉默等待。

---

## §0 Status Banner (顶部快查 — 2026-04-24 08:45 by #4-EB)

| 字段 | 当前值 |
|---|---|
| **当前方案** | **Plan A+ (Minimal + User's own GPU)** = NV-Embed-v2 + cached GPT-OpenIE + MuSiQue N=1000 on RTX 3090 (用户自有机 vipserver007 jiangh@10.103.16.22) |
| **启停状态** | ▶ **STARTED 2026-04-24 09:15**(用户 2026-04-24 08:45 明确 go-signal "开干吧,跑出无可置疑的强大证据链实验之后再停下来");当前在 Step 1 clone env 准备阶段 |
| **资源成本** | **$0 USD**(用户自有 GPU)/ 预计 70-110 min wall / 1× RTX 3090 (24GB, free 全部) / HF cache 目标位置 `/media/data1/jiangh/hf_cache/` (data1 剩 255G) |
| **输出路径 (未来)** | Primary artifact: `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_nv_embed_v2.json`  ·  Embeddings: `data/official_bench/musique/*_emb_nv_embed_v2.npy`  ·  Audit md: `docs/rebuttal/musique/nv_embed_v2_fairness_audit_YYYY-MM-DD.md`（骨架 1:1 仿 `nv_embed_fairness_audit_2026-04-22.md`） |
| **Go-signal 来源** | 任一即可：① 用户 / #1-CS 在 `docs/decision_log.md` 写 D-决议批准 cloud A100 budget ≥ $12  ②  用户直接指令 "启动方案 A/B/C"  ③ #1-CS standup 明示 "camera-ready 之前跑 NV-Embed-v2" |
| **No-go path** | 已收口：本 memo + `baseline_parity_matrix_v1.md` + `protocol_reference_note_v1.md` 三件套 COPY-READY；#2a-PW 可抄版本 I commitment wording 进 main submission，retest 挂账 camera-ready cycle |
| **Blocker 等级** | 非阻塞 (non-blocker)；不 block 论文 submission；仅影响 K23 closure 强度（COPY-READY → FINAL CLOSED 的最后一跳） |
| **最近 coords 握手** | `docs/coords/README.md` §3.2 [2026-04-24 00:20] #1-CS + [2026-04-24 00:35] #5-RR 裁定 COPY-READY；[2026-04-24 07:30] #4-EB P0 paper QA + T-EB-24 mainline ack；[2026-04-24 08:45] 本 banner 落地 ACK |

**一句话状态**：三方案可选 (A/B/C)，工程师推荐 C；当前 HOLD 等 cloud go-signal；no-go path 已完全收口（commitment wording paste-ready），retest 自身不阻塞 submission。

---

## §0 CURRENT STATUS（2026-04-24 更新；P0-A per #5-RR T-RR-feedback-mock-v4.0-cold `agent_4_baselines.md` §T-RR-feedback 23:40）

| 字段 | 值 |
|---|---|
| 当前选择方案 | **方案 A (Minimal Fair)** — MuSiQue N=1000 + NV-Embed-v2 + cached `gpt-4o-mini` OpenIE + 3 system (PPR / H2-proxy / HDMM)；ETA 3–4 h wall；预算 $6–10 USD；与 bge-m3 audit 1:1 对齐 protocol delta 表 |
| cloud A100 go 信号 | ❌ **未获批**（自 `blockers.md` 2026-04-22 17:05 M4 OOM 登记以来，#1-CS / 用户至今未明示批准 cloud A100 budget + ssh credentials；最近一次公开记录= `coords §3.2` 2026-04-20 11:22 工程师1号 handoff "不启动 cloud 资源,等上游决策"） |
| 如 yes：预计 wall / cost | 3–4 h wall（1 h env 准备 + 0.5 h 下载 NV-Embed-v2 + 0.5 h artifact build + 1 h eval + 1 h audit md） / $6–10 USD |
| 如 yes：产出 JSON | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_nv_embed_v2.json` + `pass_emb_nv_embed_v2.npy` / `phrase_emb_nv_embed_v2.npy` / `triple_emb_nv_embed_v2.npy` + `build_info_nv_embed_v2.json` |
| 如 yes：产出 audit md | `docs/rebuttal/musique/nv_embed_v2_fair_retest_audit_YYYY-MM-DD.md`（骨架 1:1 仿 `nv_embed_fairness_audit_2026-04-22.md`：protocol delta / headline numbers / anchor cross-check / hardware disclosure / SOP self-check） |
| 如 no：Camera-ready commitment 采用版本 | **版本 I 保守**（本 memo §5）——EMNLP 2026 main submission 阶段；不在 rebuttal 阶段主动承诺，避免 vague-promise 指控 |
| Fallback 证据链 (K23 narrative closure) | 保留三层防守：(L1) `nv_embed_fairness_audit_2026-04-22.md` same-runner MiniLM 公平 Δ + (L2) `baseline_parity_matrix_v1.md` §4 bge-m3 embedder-invariance + (L3) `baseline_truth_audit_2026-04-23.md` §2 external anchor 1:1 verified + 本 memo §5 版本 I commitment；**绝不在 main submission 中宣称已完成 NV-Embed retest** |
| 下一步触发 | (a) #1-CS / 用户明示 "启动方案 A" → 本 owner 1 h 内 spin up cloud A100；或 (b) 2026-04-26 EOD 前仍无 go 信号 → `blockers.md` 追加一条明示 "cloud A100 pending"，完全依 version I commitment 关闭 #2a-PW P0-3 K23 narrative fix path + #5-RR P0-A 状态块检核 |
| 对 K23 closure 的贡献 | 本 §0 状态块 **本身不关闭** K23 REOPENED H；K23 的 paper-side closure 需要 #2a-PW 在 2026-04-26 EOD 前把 §4.2 caveat box + §5 Limitations bullet + version I commitment 抄入 main.tex（paste-ready in `mock_v4.0-cold §4.3` / `protocol_reference_note_v1.md` §3–§4）。本 memo 的作用是让 writer 和 reviewer **同时**看到"工程侧可兑现程度 + narrative 承诺分寸" 一致，不超承诺、不缺承诺。|

**关闭逻辑（#5-RR P0-A）**：P0-A 只要求 **状态明文化**（方案 A/B/C + go/no-go + commitment 版本 I/II），**不** 要求 "已批准 / 已启动"。本 §0 块已完整回答四项。K23 narrative fix closure 由 #2a-PW P0-3 在 2026-04-26 EOD 前完成；actual NV-Embed-v2 fair retest 按 camera-ready cycle 安排。

---

## 1. TL;DR

- **当前可跑?**: ❌ 不可(本地 M4 24 GB unified RAM, MPS 27.20 GiB 绝对上限;NV-Embed-v2 fp16 weights ~14–16 GB + activation ~11 GB 同时驻留会 OOM)
- **硬件阻塞**: 已登记 `docs/todo/blockers.md` 2026-04-22 17:05(`#4-EB OKR-2.4 NV-Embed-v2 M4 MPS OOM`)
- **缺什么资源**: 一台 A100 40 GB 或更高的 cloud GPU(或 H100 80 GB/L40S 48 GB 任一),+ SSH / API 访问,+ $15–30 预算(见 §4)
- **最小可行 retest**: MuSiQue N=1000 subset + NV-Embed-v2 + 复用 HippoRAG 2 cached `gpt-4o-mini` OpenIE(与 frozen Table 1 + bge-m3 audit 一致) + 跑 3 个 system(PPR / H2-proxy / HDMM) 共 3 次推理 = 约 2 h cloud A100 wall
- **ETA**: 硬件到手后 3–4 h wall (含 1 h 环境准备 + 30 min 下载 + ~2 h 推理 + 30 min audit md 写出)
- **成本**: $15–30 USD(A100 on-demand ≈ $2–3/h × 4 h + 来回镜像流量),contingency 上限 $50
- **风险**: 主要是数值复现漂移 + 是否重跑 HippoRAG 2 original 全栈;已在 §5 列出
- **Camera-ready commitment 文案**: 已提供在 §5,2 个版本(保守 / 进取),由 #2a-PW 二选一

---

## 2. 为什么 local 不能跑(failure-mode forensics)

来源:`docs/todo/blockers.md` 2026-04-22 17:05,#4-EB 亲测 log。

| 步骤 | 结果 |
|---|---|
| `pip` 现有 `.venv_eval` torch 2.11.0 + sentence-transformers + transformers 4.57.6 (mps) 就位 | ✅ |
| `hf-mirror.com snapshot_download nvidia/NV-Embed-v2` (16 GB, 19 files, 12:25 wall) → `data/hf_cache_nv_embed_v2/` | ✅ |
| `SentenceTransformer('nvidia/NV-Embed-v2', device='mps', trust_remote_code=True, model_kwargs={'torch_dtype': torch.float16})` | ✅ 加载完成 (4 shards, 54s) |
| 首次 forward pass | ❌ **`MPS allocated 27.16 GiB, max allowed 27.20 GiB`**;64 MB 私有池分配失败,硬 OOM |
| `PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0` | ❌ 不救,27.20 GiB 是 Apple Silicon Metal 绝对上限(借了 swap 也到顶) |

**Root cause**: NV-Embed-v2 = Mistral-7B base + 双向 attention + last-token pool;fp16 14–16 GB weights + fp16 activations ≥ 11 GB(batch=16,seq=512)同时驻留 → 超 M4 24 GB unified RAM 的 MPS 上限。

**已尝试的本地 mitigation 均不可行**:
- fp8 quantization: NV-Embed-v2 官方未提供 fp8 checkpoints;自行 AWQ/GPTQ 量化需 ≥1 d 工程 + 精度漂移不可控,retrofit 风险高
- batch_size=1 + activation checkpoint: 即使 batch=1, 双向 attention 下 seq=512 activations 仍 ≥ 8 GB,加 weights 仍超 24 GB
- CPU fp32: 整个 corpus(11656 passages + 58889 phrases + 75916 triples) 推理预估 ~40–80 h, CPU-only 不现实

结论:**必须上 cloud GPU**。

---

## 3. 最小可行 retest — 方案 A / B / C

### 方案 A: Minimal Fair — 仅补 HDMM-side NV-Embed-v2,不重跑 HippoRAG 2 全栈 **(推荐)**

**范围**:
- 1 个 benchmark: MuSiQue N=1000(main.tex Table 1 frozen subset,与 bge-m3 audit 1:1 对齐)
- 1 个 embedder: `nvidia/NV-Embed-v2`(fp16)
- 3 个 system: PPR / H2-proxy / HDMM(不含 HippoRAG 2 original 全栈,不重跑 Llama-3.3-70B reranker)
- 1 份 audit: `docs/rebuttal/musique/nv_embed_v2_fairness_audit_YYYY-MM-DD.md`(骨架仿 `nv_embed_fairness_audit_2026-04-22.md`)
- OpenIE source: 复用 `gpt-4o-mini` cached(与 frozen Table 1 一致,`openie_path_md5=a3367ee27ba75e081b5eaf23684eccc2`)

**所需资源**:
- 1 × A100 40 GB 或 L40S 48 GB 或 H100 80 GB on-demand,约 2–3 h 运行窗口
- `hf-mirror.com` 访问(国内网络)OR 直连 HuggingFace
- lemonapi / paratera LLM key **不需要**(retrieval 推理不过 LLM)
- 本地 artifact `data/hf_cache_nv_embed_v2/` 可 rsync 上云节省下载时间

**脚本复用**:
- `experiments/build_bench_artifacts.py --dataset musique --embedder nvidia/NV-Embed-v2 --device cuda --batch-size 8 --out-suffix nv_embed_v2 --force` (已存在,只需换 --device 和 --embedder)
- `experiments/run_hdmm_on_hipporag2_bench.py --dataset musique --n-questions 1000 --embedder nvidia/NV-Embed-v2 --art-suffix nv_embed_v2 --device cuda --output-suffix _nv_embed_v2` (已存在)
- 产物: `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_nv_embed_v2.json` + 3 个 `*_emb_nv_embed_v2.npy`

**预期产出(骨架与 bge-m3 audit 1:1 对齐)**:
- Protocol delta table (§1): 9 个 dimension,仅 embedder DELTA
- Headline 3-system 对比表 (§2): PPR / H2-proxy / HDMM 各 4 个 R@k
- 相对 Δ 比对: Δ HDMM-PPR 与 Δ HDMM-H2 是否仍在 ±0.01 漂移内(预测 yes,bge-m3 audit 已给出 ±0.007 的先验)
- SOP self-check 8 项

**ETA**: 3–4 h wall = 1 h 环境准备(conda env + torch cuda + hf-mirror push) + 0.5 h 下载 NV-Embed-v2 + 0.5 h artifact build(cuda 下比 M4 MPS 快 ~3×,~8 min) + 1 h eval + 1 h audit md + commit + handshake

**成本**: ~$6–10 USD(A100 on-demand $2.5/h × 3 h = $7.5 + traffic $2)

**风险**: 低
- 若数字波动 > ±0.01 from bge-m3 预测:诚实披露 drift 并标红为 new finding,但 claim framework 不崩
- 若 NV-Embed-v2 cuda backend 与 mps backend 存在 0.1 pt 级精度差:已在 audit 模板中预留"NV-Embed-v2 cuda fp16 vs published paper number 可能有 ±0.5 pt 正常波动"的 disclosure 句

### 方案 B: Full Fidelity — 连 HippoRAG 2 original 全栈也重跑

**范围**:
- 在 A 基础上 + HippoRAG 2 official repo 全栈(`README` 官方命令 + NV-Embed-v2 + Llama-3.3-70B-Instruct reranker,MuSiQue N=1000 复现 R@5 ≈ 0.747 的 paper 数字)

**所需资源**:
- A 需要的一切 + Llama-3.3-70B-Instruct serving(自建 vllm 需 2 × A100 80 GB,或通过 lemonapi / togetherAI / deepinfra 70B API);预算再加 $50–100 USD + 4–6 h wall

**预期产出**: audit md 多一段"HippoRAG 2 official N=1000 R@5 = 0.7XX(复现 vs paper 0.747,±Y pt)"

**风险**: 中等
- HippoRAG 2 README setup 可能存在未文档化的配置漂移(我们不是原作者);复现不完美会引新的 W4.3 亚攻击
- 70B serving 凭据 / 量化选项 / prompt 细节需要 cross-check paper appendix

**ETA**: 6–8 h wall;**成本**: $50–100 USD

**结论**: 除非 cold-start reviewer 第二轮明确要求,否则不推荐作为 camera-ready submission 的首批动作;先方案 A 拿到 HDMM-side 的 NV-Embed-v2 数字,把 strawman 攻击从"方法差"真正压到"embedder 差已消除"。

### 方案 C: Hybrid — 方案 A + 1 sentence external anchor calibration check

**范围**:
- 方案 A + 一个额外 30 min 的 sanity check:在 NV-Embed-v2 环境下,跑 HippoRAG 2 repo 提供的 `hipporag2 retrieval-only` CLI(不启动 LLM reranker,仅做 NV-Embed-v2 dense retrieval)在 MuSiQue N=1000 上的 R@5,看看和 HippoRAG 2 paper 的 retrieval-only 数字(Appendix Table 9 non-reranker row)是否对齐 within ±2 pt。如果对齐,我们的 NV-Embed-v2 pipeline 就跟 HippoRAG 2 paper 的 pipeline 得到 independent validation;若不对齐,则 audit md 显式披露 pipeline-level 差异。

**所需资源**: 方案 A + 30 min额外;**成本**: 同 A + 不显著

**建议**: 推荐作为方案 A 的 bonus sanity check,写在 audit md §3 Hardware disclosure 后面作为 §3.5 External anchor cross-check。

---

## 4. ETA / 成本 / 风险矩阵

| 方案 | ETA wall | 成本 USD | 风险等级 | Camera-ready minimum? |
|---|---|---|---|---|
| A (推荐) | 3–4 h | $6–10 | 低 | ✅ 足够 |
| B | 6–8 h | $50–100 | 中 | overkill |
| C (A + bonus) | 3.5–4.5 h | $7–12 | 低 | ✅ 更稳 |

**Go/no-go 决策树**:
- 若 mock_v4.5-cold 只要求 HDMM-side NV-Embed-v2 fair retest → 方案 A
- 若 reviewer 明确要求 HippoRAG 2 paper 数字复现 → 方案 B
- 若不确定 → 方案 C(最稳,便宜 overhead 1.5 h 换 reviewer 质疑空间收敛)

---

## 5. Camera-ready commitment 文案(paste-ready,#2a-PW 二选一)

> 两条都满足: (a) **不发明数字** (b) **不把 future work 写成已完成** (c) **不删除诚实披露**

### 版本 I — 保守(推荐用于 EMNLP 2026 main submission)

> *"A NV-Embed-v2 fair retest on MuSiQue N=1000 under the same cached `gpt-4o-mini` OpenIE pipeline is reserved for the camera-ready revision; execution memo and minimal viable experiment (3 systems × 1 embedder × 1 benchmark, ~3 h cloud A100 wall, ~\$10 budget) are documented in `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md`. We do not claim parity with a NV-Embed-v2-equipped HippoRAG 2 in this submission; external anchors in Appendix A.1 lines 456–458 remain as upper-bound references, not head-to-head evidence."*

### 版本 II — 进取(如果要在 rebuttal 阶段主动承诺更多)

> *"A NV-Embed-v2 fair retest under same-runner protocol is executable within 3 h wall on cloud A100 (execution memo: `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md`) and will be appended to Appendix A.1 as a new fairness audit row for camera-ready. Additionally, a HippoRAG 2 retrieval-only cross-check on the same NV-Embed-v2 pipeline (Plan C in the memo) will be added as an external anchor calibration to close residual K23 strawman concerns."*

**推荐理由**:
- 版本 I 适合 main submission 阶段;不让 reviewer 产生"你只是在承诺未来会做但拖延"的预期。
- 版本 II 适合 rebuttal 阶段或 cold-start reviewer 明确指控 strawman 之后;用执行路径 concrete 化承诺。

---

## 6. Go/no-go 信号(等上游决策)

工程师1号本 memo 不自行启动 cloud retest;需要以下任一 **明确 go 信号**:

1. **科学家 / #1-CS** 在 `docs/decision_log.md` 写出 D 决议批准 cloud A100 budget ≥ $10
2. **用户** 直接指令 "启动方案 A / B / C"
3. **领导** 在 coords / standup 明示"camera-ready 之前跑 NV-Embed-v2"

**在 go 信号到达前**:
- 工程师1号只交付本 memo + camera-ready commitment 文案,**不启动 cloud 资源**
- 也不催上游 — 本 memo 已充分描述可执行路径和成本,不 block 论文 submission

---

## 7. 版本

- v1 (2026-04-20, 工程师1号): 初版交付;3 方案(A minimal / B full / C hybrid) + ETA/成本/风险矩阵 + 2 个 camera-ready commitment 文案 paste-ready + go/no-go 信号清单; **不启动 cloud 资源,等上游决策**。

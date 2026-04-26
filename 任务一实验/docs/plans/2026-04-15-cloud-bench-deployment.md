# HippoRAG2 Benchmark 复现部署手册

## 目标

在官方 `OSU-NLP-Group/HippoRAG` reproduce 数据集（MuSiQue / HotpotQA / 2WikiMultiHopQA）上，
同一设置下运行 **PPR / HippoRAG2-proxy / HDMM** 并输出 **Recall@2/4/5/10**，
为主文 baseline 对照表提供可审稿的数据。

## 执行分工（默认）

- **由 agent 执行**：环境准备、`build_bench_artifacts.py`、`run_hdmm_on_hipporag2_bench.py`、`run_all_bench.sh`、日志与结果归档；不要默认假设「用户会登录服务器手敲命令」。
- **用户仅在会话断开时**：**重连** Remote-SSH / tmux / SSH 会话即可；重连后由 agent 续跑同一工作区与同一终端上下文。
- **推荐接入方式**：用 Cursor **Remote - SSH** 直接打开远端 `任务一实验/` 根目录，使集成终端即远端 shell，agent 才能替你执行全流程。

---

## 文件布局

```
任务一实验/
├── third_party/HippoRAG/              # 官方仓库（已克隆，commit 见 patches/hipporag2_osu/PINNED_COMMIT.txt）
│   ├── reproduce/dataset/             # 官方评测数据（已随 repo 打包）
│   └── outputs/{dataset}/openie_results_ner_gpt-4o-mini.json   # 预缓存 OpenIE
├── experiments/
│   ├── build_bench_artifacts.py       # 【步骤 1】构建并持久化图+嵌入
│   └── run_hdmm_on_hipporag2_bench.py # 【步骤 2】加载 artifacts，跑检索评测
├── run_all_bench.sh                   # 一键脚本（两步合一）
└── data/official_bench/
    ├── {dataset}/
    │   ├── build_info.json            # 构建元信息
    │   ├── passage_ids.json           # 有序 passage id 列表
    │   ├── phrase_ids.json            # 有序 phrase id 列表
    │   ├── triple_meta.json           # triple (u, v) 端点
    │   ├── passage_texts.json         # {pid: "title\ntext"}
    │   ├── phrase_texts.json          # {eid: entity_string}
    │   ├── edges.json                 # 边列表（全图，用于重建 NetworkX）
    │   ├── pass_emb.npy               # (n_passages, 384) float32
    │   ├── phrase_emb.npy             # (n_phrases, 384) float32
    │   ├── triple_emb.npy             # (n_triples, 384) float32
    │   └── eval_gamma{g}_sq{sq}_n{N}.json   # 评测结果
    └── logs/                          # 每步 stdout log
```

---

## 云服务器快速上手（由 agent 在远端终端执行）

### 1. 环境准备

```bash
# 若仓库尚未在远端：由 agent 执行 clone / rsync；用户无需手敲
git clone https://github.com/OSU-NLP-Group/HippoRAG.git 任务一实验/third_party/HippoRAG
# 或 rsync 整个 任务一实验/ 目录到服务器

cd 任务一实验
# 若用现有 venv
source .venv_eval/bin/activate
# 或新建
python3.10 -m venv .venv_eval && source .venv_eval/bin/activate
pip install sentence-transformers networkx numpy tqdm
pip install -e third_party/HippoRAG --no-deps
# 应用延迟导入补丁（无 GPU/vllm 时必须）
cd third_party/HippoRAG
git apply ../../patches/hipporag2_osu/lazy_heavy_llm_imports.patch
cd ../..
```

**注意**：OpenIE 结果已预缓存（`openie_results_ner_gpt-4o-mini.json`），构建阶段**不需要 API 调用**，只需本地 CPU + 内存。

### 1b. HotpotQA / 2Wiki：无官方 GPT 预缓存时（启发式 OpenIE）

上游仓库当前**只**附带 `musique` 的 `openie_results_ner_gpt-4o-mini.json`。若要在同一文件名/schema 下跑通 Hotpot 与 2Wiki 的 **build + eval**（便于脚本不变），可用：

```bash
cd 任务一实验
# 各跑一次；输出写入 third_party/HippoRAG/outputs/{dataset}/openie_results_ner_gpt-4o-mini.json
# JSON 内含 openie_source: heuristic_v1_...，主文必须注明「非 GPT OpenIE」
.venv_eval/bin/python experiments/heuristic_openie_from_corpus.py --dataset hotpotqa
.venv_eval/bin/python experiments/heuristic_openie_from_corpus.py --dataset 2wikimultihopqa
```

随后与 MuSiQue 相同：`build_bench_artifacts.py` → `run_hdmm_on_hipporag2_bench.py`，或：

```bash
DATASETS="musique hotpotqa 2wikimultihopqa" ./run_all_bench.sh
```

**与 MuSiQue 官方预缓存行不可混读绝对数值**：图结构不同，仅作「同协议 runner 上三数据集是否一致正增益」的补充证据。

**2026-04-15 远端闭环**（`vipserver007`，`~/杏仁核/任务一实验`）：Hotpot / 2Wiki 已用启发式 OpenIE 跑通 **build + eval N=1000**；本机已 rsync `*.remote.json` 至 `data/official_bench/{2wikimultihopqa,hotpotqa}/`。

| 步骤 | 数据集 | 日志 |
| --- | --- | --- |
| 启发式 OpenIE | hotpotqa / 2wikimultihopqa | `third_party/HippoRAG/outputs/{dataset}/openie_results_ner_gpt-4o-mini.json` |
| build + eval | 2wikimultihopqa | `logs/build_2wiki_heuristic.log`，`logs/eval_2wiki_n1000.log`（总 eval ~1168s） |
| build + eval | hotpotqa | `logs/build_hotpot_heuristic.log`，`logs/eval_hotpot_n1000.log`（总 eval ~2047s） |

增量同步本机（在**本机** `任务一实验/` 下）：

```bash
rsync -az jiangh@10.103.16.22:~/杏仁核/任务一实验/data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.json \
  ./data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json
rsync -az jiangh@10.103.16.22:~/杏仁核/任务一实验/data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.json \
  ./data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json
```

### 2. 一键运行（推荐）

```bash
# 默认仅 musique（上游仓库当前只附带 musique 的预缓存 OpenIE）
./run_all_bench.sh
# 若已自行生成 hotpotqa / 2wikimultihopqa 的 openie_results_ner_gpt-4o-mini.json：
# DATASETS="musique hotpotqa 2wikimultihopqa" ./run_all_bench.sh

# 仅跑 MuSiQue
DATASETS="musique" ./run_all_bench.sh

# 20 题快速冒烟（验证流程通）
./run_all_bench.sh --smoke
```

### 3. 分步运行（调试用）

**步骤 1：构建 artifacts（每个数据集只需一次）**

```bash
# 全部三个数据集
python experiments/build_bench_artifacts.py --all

# 单个
python experiments/build_bench_artifacts.py --dataset musique

# 强制重建
python experiments/build_bench_artifacts.py --dataset musique --force
```

构建完成后 `data/official_bench/{dataset}/` 下会有 `.npy` 和 `.json` 文件，
后续评测**直接复用**，不重复计算嵌入。

**步骤 2：评测**

```bash
python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique
python experiments/run_hdmm_on_hipporag2_bench.py --all
python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique --n-questions 100  # 快速验证
```

---

## 时间估算（CPU 服务器，16 核，all-MiniLM-L6-v2）

| 阶段 | musique | hotpotqa | 2wiki | 说明 |
| --- | --- | --- | --- | --- |
| build: 嵌入 | ~15 min | ~10 min | ~10 min | 11-17k 篇 + 57-100k 短语 + 60-120k triple |
| eval: 1000 题 | ~60 min | ~40 min | ~40 min | PPR 每题约 3-4s（68-100k 节点图） |
| **合计** | **~75 min** | **~50 min** | **~50 min** | GPU 快 3-5× |

> GPU 服务器（A100）：build 约 3 min/数据集，eval 约 10 min/数据集，全量 < 1 小时。

---

## 关键设计决策（与论文一致性）

| 项 | 本脚本 | 说明 |
| --- | --- | --- |
| OpenIE 来源 | 官方仓库预缓存 `gpt-4o-mini`（无 API 消耗） | 与官方仓库一致 |
| 嵌入模型 | `all-MiniLM-L6-v2`（默认）；可换 `nvidia/NV-Embed-v2`（需 GPU） | 论文用 NV-Embed-v2，详见下方 |
| HDMM 物理参数 | `m=0, v=1`（静态语料无时序），`γ=1, δτ=500, sq=0.6` | 与其他 benchmark 一致 |
| HippoRAG2-proxy | 含 query-to-triple + passage-seed，**不含** LLM recognition memory | recognition memory 需 per-query LLM 调用，成本高；明确标注 |
| Recall@k | k=[2,4,5,10]，分子 = 检索结果与 gold 文档集合的交集 / gold 总数 | 与 HippoRAG2 `retrieval_eval.py` 公式一致 |

### 与官方论文数字对齐（表 A 标准）

| 条件 | 是否满足 | 行动 |
| --- | --- | --- |
| 官方数据集 + 官方划分 | ✓ | reproduce/dataset/ 原文件 |
| 官方 OpenIE 输出 | ✓ | 使用官方预缓存 JSON |
| 官方嵌入模型（NV-Embed-v2） | ✗（本机无 GPU） | 在 GPU 服务器上换 `--embedder nvidia/NV-Embed-v2` |
| 官方 recognition memory filter | ✗（不含 per-query LLM） | 标注为 `HippoRAG2 (no-rerank)` |

当 `--embedder nvidia/NV-Embed-v2` 且 recognition memory 未开启时，
结果可与论文 Table 1 的 `HippoRAG2 (retrieval only)` 数字对标；
如需完整对齐（含 rerank），参见 `2026-04-15-official-hipporag2-reproduction.md`。

**换嵌入且不覆盖旧 JSON**：评测阶段设 `OUT_SUFFIX=_NV-Embed-v2`（或任意合法后缀），例如：

```bash
FORCE_BUILD=1 EMBEDDER="nvidia/NV-Embed-v2" OUT_SUFFIX=_NV-Embed-v2 ./run_all_bench.sh
# 或仅 eval：.venv_eval/bin/python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique \
#   --embedder nvidia/NV-Embed-v2 --output-suffix _NV-Embed-v2
```

`build_bench_artifacts.py` 与 `run_hdmm_on_hipporag2_bench.py` 会校验 **query 向量维数** 与 `pass_emb.npy` 维数一致；不一致时必须 `--force` 重建 artifacts。

**vipserver007 现状**：`torch.cuda.is_available()` 为 False（驱动 11.7 与当前 PyTorch wheel 不匹配）。`NV-Embed-v2` 需在 **CUDA 可用** 的机器上跑；该机上可继续用 MiniLM 全链路。

### Official bench 上的 γ / sq 扫描（预期「无效应」）

`experiments/sweep_official_bench_params.py` 可对 `musique` / `hotpotqa` / `2wikimultihopqa`
扫描 `--gammas` 与 `--sqs`。

但在当前 official runner 中：

- 每个 passage 都取静态 `m=0, v=1`
- 因而 `r` 对所有 passage 恒相同
- 对单个 query，`sq`（代码里 `c=s_q`）也是常数

所以 HDMM 距离对所有 passage 只剩 **同一个 cosine score 的单调变换**；排序对 `γ` 与 `sq` 都应不变。

结论：

- official 三数据集上的 `γ / sq` 扫描主要用于 **回归一致性**
- **不能**把它当成物理超参敏感性主证据
- 若论文要讨论 `γ` 或 `sq` 的作用，应转到带非零质量场 `m` 的任务（如 `LongMemEval` / memory arena）

---

## 一键汇总（粘表）

在 `任务一实验/` 根目录：

```bash
.venv_eval/bin/python experiments/summarize_official_bench.py --markdown
```

默认优先读文件名含 `remote` 的评测 JSON；可用 `--no-prefer-remote` 改为取最新修改时间的文件。

**回归门禁**（HDMM 相对 PPR 与 H2-proxy 在指定 k 上须均为正；失败 `exit 1`）：

```bash
.venv_eval/bin/python experiments/summarize_official_bench.py --gate-deltas
# 仅检 R@2/4：  --gate-deltas --gate-ks 2,4
```

跑完整 pipeline 时也可：`VERIFY_BENCH=1 ./run_all_bench.sh`（末尾自动调用上述门禁）。

---

## 主文脚注模板（可直接改编）

**中文（启发式 OpenIE）**：「HotpotQA 与 2WikiMultiHopQA 的实体–关系图由 `heuristic_openie_from_corpus.py` 从语料规则生成，文件名与官方预缓存一致但 **非** GPT-4o-mini OpenIE；与 MuSiQue（仓库附带 GPT OpenIE 缓存）的绝对 Recall **不可横向对比**，仅报告在同一评测脚本下相对 PPR 与 HippoRAG2-proxy 的增益。」

**English (heuristic OpenIE)**：「For HotpotQA and 2WikiMultiHopQA, we construct OpenIE-style triples with a lightweight heuristic (`heuristic_openie_from_corpus.py`) using the same JSON schema as the official cache; this is **not** GPT-4o-mini OpenIE. Absolute recalls are **not** comparable to MuSiQue (official GPT cache); we only report gains over PPR and our HippoRAG2-proxy under the same evaluation code.」

**中文（MiniLM vs 论文 NV-Embed）**：「检索嵌入为 `sentence-transformers/all-MiniLM-L6-v2`，与 HippoRAG2 论文主表使用的 `NV-Embed-v2` 不同；本节结果标注为 *retrieval-only / MiniLM*，与论文表数字为不同实验条件。」

---

## 结果文件格式

`data/official_bench/{dataset}/eval_gamma1.0_sq0.6_n1000.json`（若设置 `OUT_SUFFIX`，则文件名在 `n1000` 与 `.json` 之间插入后缀）

```json
{
  "aggregate": {
    "dataset": "musique",
    "n_questions": 1000,
    "gamma": 1.0, "sq": 0.6, "delta_tau": 500.0,
    "embedder": "sentence-transformers/all-MiniLM-L6-v2",
    "ppr_recall2":   0.XXXX,
    "proxy_recall2": 0.XXXX,
    "hdmm_recall2":  0.XXXX,
    "delta_ppr_2":   +0.XXXX,
    "delta_proxy_2": +0.XXXX,
    ... (同上 k=4,5,10)
  },
  "per_question": [...]
}
```

---

## 与总路线图的关系

- 本目录的结果直接对应 `2026-04-14-baseline-fidelity-master-table.md` 中的 `official_bench` 行。
- 当 `delta_proxy_k > 0` 且 `delta_ppr_k > 0` 对所有 benchmark 成立，才将对应行从 `proxy` 升级为 `native`。
- 若需与论文完全一致数字，使用 NV-Embed-v2 + recognition memory，见 `2026-04-15-official-hipporag2-reproduction.md`。

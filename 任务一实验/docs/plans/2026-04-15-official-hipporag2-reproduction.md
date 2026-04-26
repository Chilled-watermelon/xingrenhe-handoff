# 官方 HippoRAG 2（OSU-NLP-Group）复现闭环

## 1. 源码与版本钉

| 项 | 值 |
| --- | --- |
| 上游仓库 | `https://github.com/OSU-NLP-Group/HippoRAG` |
| 论文 | [From RAG to Memory (ICML'25)](https://arxiv.org/abs/2502.14802) |
| 本工作区克隆路径 | `任务一实验/third_party/HippoRAG` |
| 当前记录 commit | 见 `patches/hipporag2_osu/PINNED_COMMIT.txt`（重新克隆后请 `git checkout` 到该 hash） |

重新克隆后建议顺序：

```bash
cd 任务一实验/third_party/HippoRAG
git fetch origin && git checkout $(cat ../../patches/hipporag2_osu/PINNED_COMMIT.txt | head -1)
# 可选：在无 vllm 的机器上仅跑 OpenAI 在线 OpenIE 时，应用延迟导入补丁
git apply ../../patches/hipporag2_osu/lazy_heavy_llm_imports.patch
```

**补丁说明**：上游在 `vllm_offline.py` / `transformers_offline.py` 顶层 `import vllm` / `outlines`，会导致「仅想用 OpenAI API 跑 `main.py`」也必须安装 vllm。补丁把重依赖挪到函数体内，**不改变**实际调用 vLLM / outlines 时的行为。论文级「与上游完全一致」的 Linux+GPU 环境可不应用补丁，直接按官方 `setup.py` 安装。

---

## 2. 环境与依赖

### 2.1 论文级（推荐，与 `setup.py` 一致）

- **OS**：Linux + NVIDIA GPU（官方依赖 `vllm==0.6.6.post1`）。
- **Python**：`>=3.10`。
- **安装**：

```bash
conda create -n hipporag2_official python=3.10 -y
conda activate hipporag2_official
cd 任务一实验/third_party/HippoRAG
pip install -e .
export HF_HOME=<你的 HuggingFace 缓存目录>
export OPENAI_API_KEY=<如需 OpenAI>
```

### 2.2 轻量 API 冒烟（macOS / 无 CUDA，已在本仓库 `.venv_eval` 验证 `import`）

- `pip install -e . --no-deps` 后按 import 报错逐项补包；**必须**应用 `lazy_heavy_llm_imports.patch` 或保持本目录已打补丁的 `third_party` 树。
- 嵌入模型用 **`text-embedding-3-small`** 可走 OpenAI 路径，避免拉 `NV-Embed-v2`。
- 该路径用于**工程冒烟**，与论文主表「NV-Embed-v2 + 指定 LLM」不对齐时，**不得**声称与论文数字一致。

---

## 3. 官方评测入口

上游主脚本：`third_party/HippoRAG/main.py`。

| 参数 | 含义 |
| --- | --- |
| `--dataset` | `musique` / `hotpotqa` / `2wikimultihopqa`（对应 `reproduce/dataset/{name}.json` 与 `{name}_corpus.json`） |
| `--llm_name` / `--llm_base_url` | OpenAI 兼容 LLM |
| `--embedding_name` | 如 `nvidia/NV-Embed-v2` 或 `text-embedding-3-small` |
| `--openie_mode` | `online`（默认）或 `offline`（vLLM 批量 OpenIE） |
| `--save_dir` | 输出根目录（脚本会在其后追加数据集名） |

本仓库包装器（固定 cwd、默认 `TOKENIZERS_PARALLELISM`）：

```bash
cd 任务一实验
.venv_eval/bin/python experiments/run_official_hipporag2.py \
  --dataset musique \
  --llm-name gpt-4o-mini \
  --embedding-name text-embedding-3-small \
  --save-dir data/official_hipporag2_runs/musique_smoke
```

上游自带 `reproduce/dataset/musique.json`：**1000** 条问题；`musique_corpus.json`：**11656** 篇文档。全量跑一次 **OpenIE + 建图 + 检索** API 成本与耗时都很高，请只在钉死 commit 与配置后再跑全量。

**最小官方自检**（8 条 doc、3 条 query，成本极低）：

```bash
cd 任务一实验/third_party/HippoRAG
export OPENAI_API_KEY=...
conda activate hipporag2_official   # 或与 .venv_eval 等价环境
python tests_openai.py
```

---

## 4. 与论文数字对齐（表 A 工作流）

1. 在 ICML'25 论文 PDF 中定位 **MuSiQue / 2WikiMultiHopQA / HotpotQA** 表与脚注，记录：**划分、指标名、LLM、嵌入模型、是否 rerank、top-k**。
2. 将论文表格中的 **HippoRAG 2** 行抄到 `baseline-reference-sheet`（可另建表格）；注明 Table/Figure 编号。
3. 使用 **与论文一致的** `--llm_name`、`--embedding_name`、`--openie_mode` 跑 `main.py`，保存完整 `save_dir` 日志与终端 stdout。
4. 对比指标：上游在 `rag_qa` 流程里会算 retrieval / QA（见 `src/hipporag/evaluation/`）；以 **官方打印的 summary** 为准，截图或 json 归档。
5. 若无法对齐：在表 A 中 **Match?=N**，并在 Notes 写清差异（例如：论文用全 dev、本地仅 reproduce 子集；或嵌入模型不一致）。

---

## 5. 与杏仁核 HDMM 跑数的关系

- `verify_musique_sandbox.py` 中的 **`HippoRAG2 PPR` / `hipporag2_proxy`** 仍是 **杏仁核内实现**，不是本页官方代码路径。
- **只有通过本页流程跑出的、且与论文配置一致的数字**，才能把 `baseline-fidelity-master-table.md` 中对应行升级为 `official`（或带引用号的 `native`）。
- 在此之前，主文表述仍遵守 `paper-claims-freeze.md`：不得写「完全复现官方 HippoRAG2」。

---

## 6. 完成定义（阶段一 HippoRAG2 子项）

- [ ] `PINNED_COMMIT.txt` 与上游 `HEAD` 在复现机上一致（或书面记录差异）。
- [ ] `tests_openai.py` 在目标环境 **exit 0**。
- [ ] 至少一个 **全数据集官方配置**（优先 MuSiQue）跑通并归档 stdout + `save_dir`。
- [ ] 论文表 A 中 **Reported** 与 **Our repro** 并排一行，附引用与容差判定。

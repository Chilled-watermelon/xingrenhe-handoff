# NV-Embed-v2：official-bench 对齐分支与命名规范

**目的**：在 **CUDA 可用** 机器上跑与 HippoRAG2 论文主表更接近的嵌入，**不覆盖** 现有 MiniLM 产物；与 `2026-04-15-cloud-bench-deployment.md` §「换嵌入」一致并单列成文。

---

## 1. 分支语义

| 名称 | 含义 |
| --- | --- |
| **MiniLM 主链** | 默认：`sentence-transformers/all-MiniLM-L6-v2`，产物 **无** 后缀或沿用历史 `*.remote.json` |
| **NV-Embed 对齐链** | `EMBEDDER=nvidia/NV-Embed-v2`，**必须** 设 `OUT_SUFFIX`（或等价 `--output-suffix`），全文唯一 |

---

## 2. 环境变量与文件名

| 变量 / 参数 | 推荐值 | 说明 |
| --- | --- | --- |
| `EMBEDDER` | `nvidia/NV-Embed-v2` | 需 GPU；与 `build_bench_artifacts.py` / `run_hdmm_on_hipporag2_bench.py` 一致 |
| `OUT_SUFFIX` | `_NV-Embed-v2` | 插入 `eval_gamma{g}_sq{sq}_n{N}` **与** `.json` 之间，见部署手册 |
| `FORCE_BUILD` | `1`（首次换嵌入） | 嵌入维数变则必须重建 `pass_emb.npy` 等 |

**评测 JSON 命名示例**：

`data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2.json`

（若脚本实现为 `n1000` + suffix + `.json`，以仓库实际 `glob` 为准；原则：**后缀可一眼区分嵌入**。）

---

## 3. 一键命令（预留，待 GPU 就绪）

```bash
cd 任务一实验
# 首次：强制重建 artifacts + 全量 eval
FORCE_BUILD=1 EMBEDDER="nvidia/NV-Embed-v2" OUT_SUFFIX=_NV-Embed-v2 ./run_all_bench.sh
# 或仅 MuSiQue
DATASETS="musique" FORCE_BUILD=1 EMBEDDER="nvidia/NV-Embed-v2" OUT_SUFFIX=_NV-Embed-v2 ./run_all_bench.sh
```

单数据集仅 eval（artifacts 已为 NV-Embed 建好时）：

```bash
.venv_eval/bin/python experiments/run_hdmm_on_hipporag2_bench.py --dataset musique \
  --embedder nvidia/NV-Embed-v2 --output-suffix _NV-Embed-v2
```

---

## 4. 与主表 / baseline sheet 的绑定

- 在 `baseline-reference-sheet.md` §1 三行中，为 NV 链增加 **独立一行** `reported_reference`（论文 Table 1 同数据集同嵌入）。
- 在 `2026-04-14-baseline-fidelity-master-table.md` 的 Official Benchmark 小节，NV 链达标后可标注为 **论文嵌入对齐**（仍可能不含 recognition memory，须脚注）。

---

## 5. Gate 检查清单（跑完必填）

- [ ] `aggregate.embedder`（或等价字段）为 `nvidia/NV-Embed-v2`
- [ ] `build_info.json` 与 eval JSON 同目录可追溯
- [ ] 与 MiniLM 行 **不混写** 于同一句「与论文表逐字一致」
- [ ] `summarize_official_bench.py --gate-deltas` 在 NV 链上通过（若采用）

---

## 6. 相关文档

- `2026-04-15-cloud-bench-deployment.md` — 主部署、OUT_SUFFIX、vipserver007 现状  
- `2026-04-15-official-hipporag2-reproduction.md` — 上游 `main.py` 论文级复现  

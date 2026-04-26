# HotpotQA — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py`（容差 1e-3）  
> **格式化绑定**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 位有效数字）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（独立小节）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **强基线论文**：Gutiérrez et al., *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models*, **arXiv:2502.14802v2**（HippoRAG 2）。
- **可对标的文献表**：**Table 3**；**Appendix Table 9**。**勿**误引文内 Table 1。
- **已证实 reported 数字（R@2 / R@5）**：见 `docs/plans/baseline-reference-sheet.md` §1.1 **HotpotQA** 表块。
- **R@4 / R@10（文献侧）**：**无 canonical aggregate（该 k）**；**禁止**补写 reported 或宣称与 HippoRAG 2 同设定 **逐格**文献汇总。

## value_source

- 主文 **ours**（PPR / H2-proxy / HDMM 及 aggregate）唯一审计路径：
  - **绝对路径**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json`
  - **仓库相对路径**：`data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json`
- **构建产物**：本仓库当前未在本地落盘 `data/official_bench/hotpotqa/` 下的 artifacts；评测产物来自远程一次性运行（`*.remote.json` 后缀）。

## frozen_aggregate_numbers

> 来源：`docs/plans/2026-04-16-main-text-tables-freeze.md` §Table 1 HotpotQA 行；**经 `format_verifier.py` 镇压后**（3 位有效数字）的本仓库 `aggregate` 现值与 frozen 之差均 < `1e-3`（`audit_table_consistency.py` 验证通过）。

| 行 | R@2 | R@4 | R@5 | R@10 |
| --- | ---: | ---: | ---: | ---: |
| PPR | 0.192 | 0.301 | 0.359 | 0.549 |
| H2-proxy | 0.366 | 0.476 | 0.506 | 0.590 |
| **HDMM** | **0.580** | **0.704** | **0.740** | **0.806** |
| Δ vs PPR | +0.388 | +0.404 | +0.381 | +0.257 |
| Δ vs H2-proxy | +0.214 | +0.229 | +0.234 | +0.216 |

## protocol_note

- 嵌入：`sentence-transformers/all-MiniLM-L6-v2`（**非** NV-Embed-v2）。
- **OpenIE**：仓库内**启发式 OpenIE**（`experiments/heuristic_openie_from_corpus.py`），与 MuSiQue 的预缓存 GPT-4o-mini OpenIE **非同质**。其余与 2Wiki 同脚注族。
- Official 上 HDMM **`m=0,v=1`** + 单 query **`sq` 常数** → γ/sq **ranking-equivalence**。

## Protocol Delta

> 与 HippoRAG 2 **同设定文献行**之间的偏离点；与附录 `2026-04-16-appendix-protocol-delta-skeleton.md` §A 一一对应。

| # | Delta 项 | 论文方 | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| A.1 | 嵌入模型 | NV-Embed-v2 | `all-MiniLM-L6-v2` | 绝对值不可逐字对齐；同 runner 下相对增益仍稳定 | 主文脚注 `fn_embed`；附录§A.1 |
| A.2 | OpenIE 来源 | Llama-3-8B-Instruct OpenIE（论文管线） | **启发式 OpenIE**（同 2Wiki） | OpenIE 异质性；与 MuSiQue 非同质 | 主文脚注 `fn_openie_heuristic`；附录§A.2 |
| A.3 | γ / sq 在 official trio 上的语义 | — | `m=0,v=1` 单 query `sq` 常数 → γ/sq 为 ranking-equivalence | 不能在 official trio 上做主文 γ/sq 消融 | 主文脚注 `fn_gamma_sq_official`；消融在 LongMemEval / arena 做 |
| A.4 | R@4 / R@10 文献缺失 | Table 3 / Appendix Table 9 仅报 R@2/R@5 | 本仓库报 R@2/R@4/R@5/R@10 | 文献侧无对齐 | 主文脚注 `fn_r4r10_absent`；R@4/R@10 列写 **无 canonical aggregate（该 k）** |

## allowed_main_text_claim

- 同 2Wiki：**同 runner** 相对增益 + **R@2/R@5** 文献锚点 + 启发式 OpenIE 披露。

## not_allowed_claim

- 三集「同一官方 OpenIE 管线」式绝对值混读。
- 文献 **R@4/R@10** 对标。
- 「官方完美复现 / faithful」类标签。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行；**严禁**任何 `<your_*>` 占位符。

**A. 一键全链路（含本地启发式 OpenIE 抽取 → 构建 artifacts → 评测 → 汇总，1000 题）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
DATASETS="hotpotqa" \
N_QUESTIONS=1000 \
GAMMA=1.0 \
SQ=0.6 \
EMBEDDER="sentence-transformers/all-MiniLM-L6-v2" \
VERIFY_BENCH=1 \
./run_all_bench.sh
```

> 注：`run_all_bench.sh` 默认仅当 `third_party/HippoRAG/outputs/hotpotqa/openie_results_ner_gpt-4o-mini.json` **存在时**才把 `hotpotqa` 加入默认 dataset 队列；本工作使用启发式 OpenIE 时，须显式 `DATASETS="hotpotqa"`。

**B. 显式启发式 OpenIE 抽取（artifacts 缺失时的前置步骤）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/heuristic_openie_from_corpus.py \
  --dataset hotpotqa
.venv_eval/bin/python experiments/build_bench_artifacts.py \
  --dataset hotpotqa \
  --embedder sentence-transformers/all-MiniLM-L6-v2
```

**C. 仅评测（artifacts 已就位时）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/run_hdmm_on_hipporag2_bench.py \
  --dataset hotpotqa \
  --n-questions 1000 \
  --gamma 1.0 \
  --sq 0.6 \
  --embedder sentence-transformers/all-MiniLM-L6-v2
```

**D. 增益门禁（CI / pre-commit）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/summarize_official_bench.py \
  --gate-deltas --datasets hotpotqa
```

**E. 证据格式化与冻结表对齐审计**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
```

## rar_audit_binding

- **格式化镇压**：`experiments/audit/format_verifier.py`。
- **冻结表对齐**：`experiments/audit/audit_table_consistency.py`（hardcoded Table 1 HotpotQA 行；容差 `1e-3`）。
- **同 runner 增益门禁**：`experiments/summarize_official_bench.py --gate-deltas --datasets hotpotqa`。

## appendix_pointer

- `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` — **§A.1–A.4**
- 脚注键：`fn_embed`、`fn_openie_heuristic`、`fn_gamma_sq_official`、`fn_r4r10_absent`

## open_risk

- 与 MuSiQue/2Wiki 的 OpenIE 与嵌入差异并存；主文须保持脚注一致，避免读者将 Hotpot 行误作「最可比」公开榜行。
- HotpotQA 在三集中 absolute recall 最高（HDMM R@5=0.740），但这部分受 corpus 难度（distractor 比 MuSiQue 少）影响；reviewer 若问"为何 Hotpot 比 MuSiQue 高"，应指向数据特性而非方法差异。

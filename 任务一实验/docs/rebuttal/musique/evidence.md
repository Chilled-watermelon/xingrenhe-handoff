# MuSiQue — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py`（容差 1e-3）  
> **格式化绑定**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 位有效数字）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（独立小节）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **强基线论文**：Gutiérrez et al., *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models*, **arXiv:2502.14802v2**（HippoRAG 2）。
- **可对标的文献表**：**Table 3**（passage Recall@5）；**Appendix Table 9**（Recall@2 / Recall@5 并列）。**勿**误引文内 **Table 1**（该表为 dataset statistics）。
- **已证实 reported 数字（R@2 / R@5）**：见 `docs/plans/baseline-reference-sheet.md` §1.1 **MuSiQue** 表块（NV-Embed-v2 与 HippoRAG 2 行）。
- **R@4 / R@10（文献侧）**：**无 canonical aggregate（该 k）** — Table 3 与 Appendix Table 9 **未**报告同设定 R@4 / R@10；**禁止**补写 HippoRAG 2 reported 值，也**不得**将本仓库 **ours** 的 R@4/R@10 与文献逐格对标。

## value_source

- 主文 **ours**（PPR / H2-proxy / HDMM 及 aggregate）唯一审计路径：
  - **绝对路径**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json`
  - **仓库相对路径**：`data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json`
- **构建产物（同目录，artifacts）**：`build_info.json`、`edges.json`、`passage_ids.json`、`passage_texts.json`、`pass_emb.npy`、`phrase_ids.json`、`phrase_texts.json`、`phrase_emb.npy`、`triple_meta.json`、`triple_emb.npy`

## frozen_aggregate_numbers

> 来源：`docs/plans/2026-04-16-main-text-tables-freeze.md` §Table 1 MuSiQue 行；**经 `format_verifier.py` 镇压后**（3 位有效数字）的本仓库 `aggregate` 现值与 frozen 之差均 < `1e-3`（`audit_table_consistency.py` 验证通过）。

| 行 | R@2 | R@4 | R@5 | R@10 |
| --- | ---: | ---: | ---: | ---: |
| PPR | 0.0715 | 0.121 | 0.148 | 0.278 |
| H2-proxy | 0.231 | 0.300 | 0.318 | 0.368 |
| **HDMM** | **0.303** | **0.359** | **0.376** | **0.425** |
| Δ vs PPR | +0.232 | +0.239 | +0.227 | +0.147 |
| Δ vs H2-proxy | +0.0724 | +0.0589 | +0.0577 | +0.0565 |

## protocol_note

- 嵌入：`sentence-transformers/all-MiniLM-L6-v2`（**非**论文 NV-Embed-v2）。
- OpenIE：仓库**预缓存 `gpt-4o-mini`**（`third_party/HippoRAG/outputs/musique/openie_results_ner_gpt-4o-mini.json`），与 Hotpot/2Wiki 的启发式 OpenIE **非同质**。
- Official 语料上 HDMM 静态 **`m=0,v=1`** 且单 query 下 **`sq` 为常数** → γ / `sq` 仅 **ranking-equivalence**；**不作**主文 γ/sq 消融证据。

## Protocol Delta

> 与 HippoRAG 2 **同设定文献行**之间的偏离点；与附录 `2026-04-16-appendix-protocol-delta-skeleton.md` §A 一一对应。

| # | Delta 项 | 论文方 | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| A.1 | 嵌入模型 | NV-Embed-v2 | `all-MiniLM-L6-v2` | 绝对值不可逐字对齐；同 runner 下相对增益仍稳定 | 主文脚注 `fn_embed`；附录§A.1 给出嵌入降级理由（资源约束） |
| A.2 | OpenIE 来源 | Llama-3-8B-Instruct OpenIE（论文管线） | 预缓存 `gpt-4o-mini` OpenIE | OpenIE 异质性；与 2Wiki/Hotpot **不同质** | 主文脚注 `fn_openie_heuristic`（仅 2Wiki/Hotpot 适用）；附录§A.2 |
| A.3 | γ / sq 在 official trio 上的语义 | — | `m=0,v=1` 单 query `sq` 常数 → γ/sq 为 ranking-equivalence | 不能在 official trio 上做主文 γ/sq 消融 | 主文脚注 `fn_gamma_sq_official`；消融在 LongMemEval / arena 做 |
| A.4 | R@4 / R@10 文献缺失 | Table 3 / Appendix Table 9 仅报 R@2/R@5 | 本仓库报 R@2/R@4/R@5/R@10 | 文献侧无对齐 | 主文脚注 `fn_r4r10_absent`；R@4/R@10 列写 **无 canonical aggregate（该 k）** |

## allowed_main_text_claim

- 在已披露协议下，**同 runner** 内相对 **PPR** 与 **HippoRAG2 proxy** 的稳定增益。
- 可诚实引用文献 **Table 3 / Appendix Table 9** 中 **R@2 / R@5** 作**锚点对照**（非全链路逐字复现）。

## not_allowed_claim

- 与 HippoRAG 2 论文 **NV-Embed + Llama OpenIE** 全链路 **逐字一致**。
- 对标文献的 **R@4 / R@10**（须写 **无 canonical aggregate（该 k）**）。
- 将 **γ/sq** 在 official trio 上当作主消融。
- 使用「官方完美复现 / faithful」等标签指代 proxy 基线（见 `2026-04-13-paper-claims-freeze.md`）。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行；**严禁**任何 `<your_*>` 占位符。

**A. 一键全链路（构建 artifacts → 评测 → 汇总 → 门禁，1000 题）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
DATASETS="musique" \
N_QUESTIONS=1000 \
GAMMA=1.0 \
SQ=0.6 \
EMBEDDER="sentence-transformers/all-MiniLM-L6-v2" \
VERIFY_BENCH=1 \
./run_all_bench.sh
```

**B. 仅评测（artifacts 已就位时；推荐用于快速复现）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/run_hdmm_on_hipporag2_bench.py \
  --dataset musique \
  --n-questions 1000 \
  --gamma 1.0 \
  --sq 0.6 \
  --embedder sentence-transformers/all-MiniLM-L6-v2
```

输出：`data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json`（`*.remote.json` 后缀仅当远程产物落盘时启用）。

**C. 增益门禁（仅核对，0 题量；CI / pre-commit 钩子可挂）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/summarize_official_bench.py \
  --gate-deltas --datasets musique
```

**D. 证据格式化与冻结表对齐审计（不依赖 GPU；本页主入口）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
```

## rar_audit_binding

- **格式化镇压**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 sig figs，原地覆盖，备份 `*.fmt-bak`）。
- **冻结表对齐**：`experiments/audit/audit_table_consistency.py`（hardcoded Table 1 MuSiQue 行；容差 `1e-3`；任一 mismatch 即 `exit 1`）。
- **同 runner 增益门禁**：`experiments/summarize_official_bench.py --gate-deltas --datasets musique`。

## appendix_pointer

- `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` — **§A.1**（MiniLM vs NV-Embed）、**§A.2**（与 2Wiki/Hotpot OpenIE 异质性）、**§A.3**（γ/sq ranking-equivalence）、**§A.4**（R@4/R@10 文献缺失）
- 脚注键：`fn_embed`、`fn_gamma_sq_official`、`fn_r4r10_absent`（定义见 `2026-04-16-main-text-tables-freeze.md`）

## open_risk

- 嵌入与 OpenIE 与论文表 **不对齐**，绝对值仅作同 runner 相对叙事；审稿人若要求与 NV-Embed 全链路对齐，需单独分支证据（见规划文档中的 NV-Embed bench 说明，非本页承诺）。
- `format_verifier.py` 的 3 sig figs 镇压使 aggregate 数字与原 15 位浮点一致到 < `1e-3`；如审稿人要求 5 位以上小数，可执行 `python3 experiments/audit/format_verifier.py --restore` 从 `.fmt-bak` 全量还原。

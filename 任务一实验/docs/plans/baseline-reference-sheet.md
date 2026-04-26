# Baseline Reference Sheet（文献锚点 × 协议 × 本仓库产物）

**用途**：为 `2026-04-14-baseline-fidelity-master-table.md` 与主文 Table 提供 **reported reference** 的一页索引；与 `2026-04-14-long-term-repro-baseline-unified-evidence-roadmap.md` 表 A 对齐。

**更新规则**：每补一条「论文/官方 README 明确数字」或「本仓库新跑 json」，在本表对应行更新 **reported** / **ours** / **gap note**。

**状态标签**：**已证实** = 论文/HTML 可核对；**待验证** = 需二次打开 PDF 核对排版或跨版本；**无 canonical aggregate** = 文献中不存在与本工作当前协议/度量可逐格对齐的单一汇总行；**extension-only** = 本工作协议为改编，仅能作为扩展证据，与同协议基线对照。

---

## 1. Public multi-hop trio（official reproduce 协议）

**强基线论文（检索数字来源）**：Gutiérrez et al., *From RAG to Memory: Non-Parametric Continual Learning for Large Language Models*, **arXiv:2502.14802v2**（HippoRAG 2；文内主结果表 **Table 3** 为 passage **Recall@5**；附录 **Table 9** 为 **Recall@2 / Recall@5** 并列，Llama-3.3-70B + NV-Embed-v2 设定）。官方代码 [`OSU-NLP-Group/HippoRAG`](https://github.com/OSU-NLP-Group/HippoRAG)，本仓库钉 commit 见 `patches/hipporag2_osu/PINNED_COMMIT.txt`。

**说明（避免误引）**：文内 **Table 1** 为 *Dataset statistics*，**不是**检索性能表；对标 HippoRAG2 报告值时请引 **Table 3**（主文）或 **Appendix Table 9**（R@2 与 R@5）。

**本仓库 runner 指标**：Recall@k（k=2,4,5,10），与上游 `retrieval_eval` 一致；gold 为官方 `reproduce/dataset/{dataset}.json` 中标注的支持文档集合。

| Benchmark | Split / 规模 | 文献/官方 reported 锚点 | Metric | 本仓库 official-bench 产物（MiniLM） | 协议备注 |
| --- | --- | --- | --- | --- | --- |
| **MuSiQue** | 官方 `reproduce/dataset/musique.json`（**N=1000** 与仓库一致） | 见 §1.1 **已证实** 行 | R@k | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` | OpenIE：仓库预缓存 `gpt-4o-mini`；嵌入 **MiniLM**，非论文 NV-Embed |
| **2WikiMultihopQA** | 同上 `2wikimultihopqa` | 见 §1.1 | R@k | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` | OpenIE：**启发式** `heuristic_openie_from_corpus.py`，与 MuSiQue 非同质 |
| **HotpotQA** | 同上 `hotpotqa` | 见 §1.1 | R@k | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` | 同上（启发式 OpenIE） |

### §1.1 Multi-hop trio：逐条字段（citation × reported × split × metric × 产物 × gap）

以下为 **HippoRAG 2** 中与 **NV-Embed-v2（7B）** 及 **HippoRAG 2（Llama-3.3-70B-Instruct OpenIE）** 对应的 **已证实** 文献数字（来源：arXiv:2502.14802v2 HTML；百分比即文内 0–100 标度，与本文 json 中 0–1 需读者自行换算）。文内 **未报告** 同设定下的 **Recall@4**、**Recall@10** 于 Table 3 / Appendix Table 9；统一标注为 **无 canonical aggregate（该 k）**，且 **禁止补写 reported value**。

#### MuSiQue

| 字段 | 内容 |
| --- | --- |
| **citation（数据集）** | Trivedi et al., *MuSiQue: Multihop Questions via Single-hop Question Composition*, **TACL 10**:539–554, 2022. [ACL Anthology](https://aclanthology.org/2022.tacl-1.31/) |
| **citation（检索基线）** | Gutiérrez et al., arXiv:2502.14802v2，Table 3 & Appendix Table 9 |
| **reported_reference（已证实）** | **Table 3**：NV-Embed-v2 **R@5 = 69.7**；HippoRAG 2 **R@5 = 74.7**（passage recall@5，1k 子集设定见论文 §4 与 Table 1 统计）。**Appendix Table 9**：NV-Embed-v2 **R@2 = 52.7 / R@5 = 69.7**；HippoRAG 2 **R@2 = 56.1 / R@5 = 74.7**。 |
| **reported_reference（无 canonical）** | **无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4 / R@10**；**禁止补写 reported value**。 |
| **split** | 与 HippoRAG 2 一致：从 MuSiQue **随机抽 1,000 条** query（论文 §3）；官方 reproduce json 全量对齐本仓库 `musique.json` 规模约定见 `reproduce/`。 |
| **metric** | 论文主表：**Passage Recall@5**；附录：**Passage Recall@2 / @5**。本仓库：**Recall@2, @4, @5, @10**（@4/@10 无比对文献行）。 |
| **our json path** | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` |
| **protocol gap note** | 嵌入 **MiniLM** vs 文献 **nvidia/NV-Embed-v2**；OpenIE **gpt-4o-mini 预缓存** vs 文献 **Llama-3.3-70B**；故绝对值不对齐，仅作同 runner 内相对增益与脚注。 |

#### 2WikiMultihopQA

| 字段 | 内容 |
| --- | --- |
| **citation（数据集）** | Ho et al., *Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps*, **COLING 2020**, 6609–6625. [ACL Anthology](https://aclanthology.org/2020.coling-main.580/) |
| **citation（检索基线）** | Gutiérrez et al., arXiv:2502.14802v2，Table 3 & Appendix Table 9 |
| **reported_reference（已证实）** | **Table 3**：NV-Embed-v2 **R@5 = 76.5**；HippoRAG 2 **R@5 = 90.4**。**Appendix Table 9**：NV-Embed-v2 **R@2 = 67.1 / R@5 = 76.5**；HippoRAG 2 **R@2 = 76.2 / R@5 = 90.4**。 |
| **reported_reference（无 canonical）** | **无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4 / R@10**；**禁止补写 reported value**。 |
| **split** | 随机 **1,000** 条 query（论文 §3）。 |
| **metric** | 同上；本仓库 R@4/@10 无比对文献行。 |
| **our json path** | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| **protocol gap note** | 在 MuSiQue gap 基础上，本集 **OpenIE 为启发式** `heuristic_openie_from_corpus.py`，与论文 Llama OpenIE **非同质** → 仅 extension / 同 runner 相对值。 |

#### HotpotQA

| 字段 | 内容 |
| --- | --- |
| **citation（数据集）** | Yang et al., *HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering*, **EMNLP 2018**. [ACL Anthology](https://aclanthology.org/D18-1259/) |
| **citation（检索基线）** | Gutiérrez et al., arXiv:2502.14802v2，Table 3 & Appendix Table 9 |
| **reported_reference（已证实）** | **Table 3**：NV-Embed-v2 **R@5 = 94.5**；HippoRAG 2 **R@5 = 96.3**。**Appendix Table 9**：NV-Embed-v2 **R@2 = 84.1 / R@5 = 94.5**；HippoRAG 2 **R@2 = 83.5 / R@5 = 96.3**。 |
| **reported_reference（无 canonical）** | **无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4 / R@10**；**禁止补写 reported value**。 |
| **split** | 随机 **1,000** 条 query（论文 §3）。 |
| **metric** | 同上。 |
| **our json path** | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| **protocol gap note** | 同 2Wiki：**启发式 OpenIE** + MiniLM；不得与 MuSiQue 行混读为「三集官方 OpenIE 绝对值」。 |

**对齐状态（事实）**：

- 数据划分与评测脚本与官方 `reproduce/` 一致。
- **未对齐**：嵌入（MiniLM vs NV-Embed-v2）、Hotpot/2Wiki 的 OpenIE 管线。主文须脚注；声称与论文表 **逐字一致** 需待 NV-Embed 全链路复现（见 `2026-04-15-nv-embed-official-bench-branch.md`）。

---

## 2. Memory-family（LongMemEval / LoCoMo / LaMP-QA）

**共同说明**：本块多为 **改编评测协议**（长记忆图、个性化检索等），与「多跳公开榜单一键复现」不同；主文必须配合 `protocol_note` 与附录 Protocol Delta。

### §2.1 LongMemEval

| 字段 | 内容 |
| --- | --- |
| **citation（benchmark）** | Wu et al., *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*, **arXiv:2410.10813**（文内注明 **ICLR 2025**）。仓库：[xiaowu0162/longmemeval](https://github.com/xiaowu0162/longmemeval)。 |
| **reported_reference** | **无 canonical aggregate（extension-only）**：Wu et al., arXiv:2410.10813 **未提供**与本工作 **postgt 支持集 R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。本行仅可作为 **extension-only** 证据。 |
| **split / 规模（本工作）** | 严格重建：`100q` / `100k`；主文候选 **postgt**。 |
| **metric（本工作）** | R@2, R@4（支持集按 postgt 规则收紧）。 |
| **our json path** | `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`；`data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json`；loose GT：`data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`（附录/诊断） |
| **protocol gap note** | 与 LongMemEval 原任务 **非同构**；主叙事以 postgt 为准；loose GT 须在附录说明支持集过宽导致的度量污染。 |

### §2.2 LoCoMo

| 字段 | 内容 |
| --- | --- |
| **citation（benchmark）** | Maharana et al., *Evaluating Very Long-Term Conversational Memory of LLM Agents*, **ACL 2024**（长文页与 arXiv:2402.17753 一致）。项目页：[snap-research.github.io/locomo](https://snap-research.github.io/locomo/)。 |
| **reported_reference** | **无 canonical aggregate（extension-only）**：Maharana et al., ACL 2024 **未提供**与本工作 **100k 改编检索协议 R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。本行仅可作为 **extension-only** 证据。 |
| **split / 规模（本工作）** | `data/locomo_100k_report_*` 对应 **100k** 规模。 |
| **metric（本工作）** | R@2, R@4。 |
| **our json path** | `data/locomo_100k_report_ppr_fixed06.json`；`data/locomo_100k_report_hipporag2proxy_fixed06.json` |
| **protocol gap note** | 改编检索协议；与 LoCoMo 原生评测 **不对齐**，主表 role 为 **near-main / extension**，依赖同协议强基线对照。 |

### §2.3 LaMP-QA

| 字段 | 内容 |
| --- | --- |
| **citation（benchmark）** | Salemi & Zamani, *LaMP-QA: A Benchmark for Personalized Long-form Question Answering*, **arXiv:2506.00137**（**EMNLP 2025** 主会收录，见 ACL Anthology `2025.emnlp-main.60`）。系列前置：Salemi et al., *LaMP: When Large Language Models Meet Personalization*, arXiv:2304.11406。 |
| **reported_reference** | **无 canonical aggregate（extension-only）**：Salemi & Zamani, arXiv:2506.00137 / EMNLP 2025 **未提供**与本工作 **检索 R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。本行仅可作为 **extension-only** 证据。 |
| **split / 规模（本工作）** | `lamp_qa_sc_100k` 改编行。 |
| **metric（本工作）** | R@2, R@4。 |
| **our json path** | `data/lamp_qa_sc_100k_report_ppr_fixed06.json`；`data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` |
| **protocol gap note** | 非 LaMP「非个性化主赛道」的 canonical 设置；主文 role = **extension**，与个性化检索叙事一致时引用 Salemi & Zamani (2025)。 |

**写作约束（与 `2026-04-15-memory-family-quant-summary.md` 一致）**：

- **LongMemEval**：主叙事以 **postgt** 行为准；**loose GT** 必须在附录保留并解释支持集过宽导致的度量污染。
- **LoCoMo / LaMP-QA**：标注为 **extension evidence**；benchmark-native 聚合 reported 行缺失时，主表仍可用但须 **role = extension / near-main**。

---

## 3. 快速引用键（与主表字段对应）

| 字段 | 含义 |
| --- | --- |
| `reported_reference` | 论文表号/官方 README 数字 + 引用键（BibTeX key） |
| `split` | train/dev/test 或本仓库固定子集名 |
| `metric` | 如 R@2、R@4、EM、F1 |
| `citation` | 主论文 + 基准数据论文（若多条） |

---

## 4. 相关文档

- `2026-04-14-baseline-fidelity-master-table.md` — 主 fidelity 表与 gate 规则  
- `2026-04-14-benchmark-panel-freeze.md` — 冻结面板  
- `2026-04-15-cloud-bench-deployment.md` — official trio 运行与脚注模板  
- `2026-04-15-official-hipporag2-reproduction.md` — 上游 `main.py` 论文级复现  
- `2026-04-15-longmemeval-postgt-protocol.md` — LongMemEval postgt 附录短文  

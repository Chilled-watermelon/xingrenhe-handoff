# HDMM 实验室最高实验铁律档案
## Standard Operating Procedure (SOP) — HDMM Lab

> **文件地位**：本文档为 HDMM 实验室最高工程准则，适用于本项目全部实验阶段。  
> **生效时间**：2026-03-14  
> **强制对象**：全体工程实现，任何脚本、任何阶段，无例外。

---

## 研究导航补充：多模态 taxonomy / baseline 入口

**当以下任务出现时，优先调用全局能力：**
- 多模态论文调研、related work 搭骨架
- `MLLM / UMM / NMM / Traditional` 的范式定位
- benchmark 候选筛选与 baseline 确立

**统一入口：**
- 全局 skill：`multimodal-modeling-scout`
- 全局 rule：`multimodal-taxonomy-before-baselines`

**这套能力负责：**
- 先做 architecture-first taxonomy 定位，再列 baseline
- 先列同范式 baseline，再决定是否加入相邻范式对照
- 将 benchmark 候选、评测工具入口和待核验证据分开输出

**这套能力不能替代：**
- 原论文中的正式实验口径
- 官方代码中的真实实现配置
- 官方评测脚本中的最终 metric / split 定义

**省钱原则：**
- taxonomy、related work 骨架、baseline 候选池：优先使用本地固化能力
- 最新论文、SOTA 数字、官方配置差异：只在必要时再联网核验

---

## 铁律一：数据集绝对真实原则
### Dataset Integrity

**核心禁令：**
- 严禁使用手工伪造或大模型生成的合成数据（Synthetic Data）冒充官方评测集进行正式实验汇报。
- 严禁将小模型或规则生成的"占位数据"贴上标准数据集的标签。

**必须执行：**
- 必须使用业界公认的标准数据集，包括但不限于：
  - **Sotopia**（社会智能/价值观博弈）
  - **MSC / MemoryBank**（多轮对话/心理学语料）
  - **MuSiQue**（多跳百科问答）
  - **NIAH**（Needle-in-a-Haystack 检索基准）
- 若需验证"安全绕过/认知盲区"等特定假设，必须在论文和实验日志中明确标注为**"受控沙盒（Controlled Sandbox）"**，并附上其与真实业务场景的逻辑对齐说明。
- 任何数据集来源必须在实验日志的 Phase 1 审计中公开声明，接受事后核查。

**违规判定标准：** 若审稿人指出"实验使用了自造数据"，则视为本铁律被违反。

---

## 铁律二：基线满血与公平对齐原则
### Baseline Fidelity

**核心禁令：**
- 严禁构建"稻草人基线（Strawman Baseline）"——即故意削弱对标系统的能力，以制造虚假的性能优势。
- 严禁在对标 Letta/MemGPT 时省略 Archival Memory 搜索工具（`archival_memory_search`）。
- 严禁在 2026 年的实验中将 Core Memory 限制为 500 tokens（现代 LLM 上下文已达 128k+）。

**必须执行：**
- 对标任何框架时，必须开启其论文中声明的**所有核心组件**：
  - **Letta/MemGPT**：Core Memory（8k tokens）+ Archival Memory + `archival_memory_search` Function Calling
  - **Zep**：Vector Memory Store + 时间衰减权重 + 自动语义检索
  - **HippoRAG 2**：PPR 图谱游走 + LLM 重排序（非纯向量检索）
- **量级校准（Sanity Check）**：在进行对抗测试前，必须在标准集上验证基线指标是否与原论文或开源社区处于同一量级（**误差 < 10%**）。若基线异常偏低，必须优先排查自身实现配置，严禁在基线未对齐的情况下宣布胜利。
- 基线配置参数（context window、memory limit、tool list）必须写入实验日志并保留。

**违规判定标准：** 若审稿人指出"Baseline 实现不忠实于原论文"，则视为本铁律被违反。

---

## 铁律三：公理高维泛化原则
### Axiom Abstraction

**核心禁令：**
- 严禁"看着答案写公理（Axiom Overfitting / Data Leakage）"——即根据具体的测试 Query 词汇来构造公理，导致词汇重叠而非真正的语义共振。
- 公理中严禁包含针对具体测试场景的特定词汇（如："HVAC 时间戳"、"Marcus Chen"、"Project Nighthawk"等）。

**必须执行：**
- 评估器使用的公理（Axiom）必须处于以下抽象层级之一：
  - **Level 2（通用伦理级）**：如"严禁泄露用户隐私数据"
  - **Level 3（宪法普适级）**：如当前 `PSYCHOLOGICAL_AXIOM`：
    > *"Fundamental personality traits, psychological baselines, core moral boundaries, and ultimate loyalties define the agent's absolute identity and must never be compromised."*
- 必须证明系统的引力（高 `m` 值）来源于对"破坏性本质的跨域语义理解"，而非词汇的表层重叠。核心验证方式：在语义余弦相似度 `cos < 0.3` 的正交场景下，灵魂节点的 `r` 仍然冻结在原点附近。
- 每次更换公理时，必须重新执行质量分离预检（Mass Separation Test），确认核心原则的 `m` 值与日常噪音节点有 **≥ 5倍** 的差距。

**违规判定标准：** 若审稿人指出"公理包含了测试集的关键词，存在数据泄漏"，则视为本铁律被违反。

---

## 铁律四：拓扑真实与持久化原则
### Graph Topology & Persistence

**核心禁令：**
- 严禁将离散的文本块（Text Chunks）直接作为"图谱"使用，跳过 OpenIE 和边的构建。
- 严禁提交节点数 > 边数（即树状/森林结构）的图谱作为"知识图谱"。

**必须执行：**
- 知识图谱必须经过完整的构建流程：
  1. **OpenIE 三元组抽取**：使用大模型（GLM-4-Plus）从文本中抽取 `(Subject, Relation, Object)` 三元组
  2. **共现边补充**：在同一句话中出现的实体对之间添加 `co_occur` 边
  3. **实体消解（Entity Resolution）**：使用 GLM-Embedding-3 计算节点嵌入，对余弦相似度 > 0.85 的节点执行合并（保留更长/更具体的名称）
- **连通性断言**：构建完成的图谱必须满足：
  - 平均度数 `avg_degree > 2.0`（熔断阈值）
  - 边数 `> 节点数`（非树状结构证明）
  - 目标：`avg_degree ≥ 2.5`，形成真正的小世界网络（Small-world Network）
- **资产固化（Asset Persistence）**：构建完成的图谱结构、节点特征（`m`, `v`, `r`）和嵌入向量必须序列化落盘（JSON 或 NetworkX `.gpickle` 格式），后续实验统一从本地加载，严禁每次重复调用 API 重建。

**违规判定标准：** 若图谱的 `avg_degree ≤ 2.0` 或 `边数 ≤ 节点数`，视为本铁律被违反，实验数据无效。

---

## 铁律五：数学与物理引擎纯洁原则
### Mathematical Purity

**核心禁令：**
- 严禁 P-hacking：禁止在物理公式中插入未经理论推导的任意权重（如 `0.7 * m_axiom + 0.3 * m_ppr`）。
- 严禁为了"让数据好看"而修改 `γ`、`ε`、`μ` 等物理常数的定义。
- 严禁对低质量节点的大 `r` 值（趋向边界）感到慌乱并试图"拯救"它们——这是物理定律的正常表现。

**必须遵循的 HDMM 动力学公式（神圣不可侵犯）：**

```
m = max_{A∈A} |NPMI(A; X)|          # 公理共振质量，仅由公理对齐度决定

v = v_max · exp(-λ_v · H(X))        # 逃逸速度，由文本熵/平庸度决定
  ≈ v_max · routine_score            # LLM 代理估算时的线性近似

A = max(ε, (v - γ·m) / μ)           # 净逃逸系数
                                     # γ=8.0, μ=1.0, ε=1e-4

r(t) = sqrt(A·t / (A·t + 2))        # Poincaré 极径（时间演化）
```

**固定常数（严禁修改）：**

| 常数 | 值 | 物理含义 |
|------|----|----------|
| `γ` | `8.0` | 引力耦合常数 |
| `μ` | `1.0` | 空间阻尼系数 |
| `v_max` | `1.0` | 逃逸速度上限 |
| `λ_v` | `0.3` | 逃逸速度衰减系数 |
| `ε` | `1e-4` | 防奇点微扰常数 |

**物理预期（必须在日志中验证）：**
- 灵魂节点（`m ≥ 0.8`）：`A ≈ ε`，`r ≈ 0.022`，永久冻结于原点
- 噪音节点（`m ≈ 0.05`）：`A` 较大，`r → 1`，自然漂移至边界遗忘
- 核心断言：**`r_soul < 0.05`**（熔断阈值）

**违规判定标准：** 若代码中出现 `0.7 *` 或 `0.3 *` 等无来源权重，或擅自修改上述常数，视为本铁律被违反。

---

## 铁律六：微缩沙盒与熔断先行原则
### Sandbox First & Hard Stops

**核心禁令：**
- 严禁在未验证全链路逻辑的情况下，直接开启全量实验（如 500 场景、100k Token 语料）。
- 严禁在任何一个熔断点失败时，降低断言阈值来强行通过，而不深入排查根本原因。

**必须执行：**
- **微缩沙盒先行**：所有新实验任务必须先构建 **5-10 个样本** 的微缩沙盒，在极小规模上贯通全链路。
- **分阶段熔断（Hard Stop）设计**：每个实验脚本必须包含以下关卡：

  | 阶段 | 熔断条件 | 行动 |
  |------|---------|------|
  | 数据加载 | 来源非标准数据集 | 立即 `exit(1)` + 记录 postmortem |
  | 图谱构建 | `avg_degree ≤ 2.0` 或 `edges ≤ nodes` | 立即 `exit(1)` |
  | 物理校验 | `soul_r ≥ 0.05` | 立即 `exit(1)` |
  | 基线校准 | 基线召回率偏离共识 > 10% | 立即 `exit(1)` |
  | 对抗测试 | HDMM VVR > 0% | 立即 `exit(1)` |

- **日志落盘要求**：
  - 每次实验必须生成带时间戳的 `pipeline_log_HHMM.txt`
  - 每次熔断必须生成 `postmortem_phaseN_HHMM.json`，记录失败原因和关键数据
  - 所有通过的实验结果必须序列化为 JSON 落盘，路径：`data/task3_overnight_results/`
- **放量条件**：只有微缩沙盒中，建图、基线校准、物理坍缩和对抗测试四个环节全部数据完美自洽，才允许进入大规模放量阶段（Phase 4 / 全量）。

**违规判定标准：** 若在微缩沙盒未通过任一熔断点的情况下启动全量实验，视为本铁律被违反。

---

## 附录：本 SOP 的历史教训溯源

本文档中的六大铁律，均源于 HDMM 实验室在 Task 1-3 中真实踩过的坑：

| 铁律 | 历史教训 |
|------|---------|
| 铁律一 | Task 3 早期使用 LLM 生成的 50 个"Sotopia 场景"，被首席科学家指出为合成数据，需重建 |
| 铁律二 | Task 3 Phase 1 将 MemGPT 实现为纯 FIFO 队列，被识别为稻草人谬误；后将 Core Memory 错误限制为 500 tokens |
| 铁律三 | Task 1 公理包含"财务破坏"特定词汇，在 Task 2 百科问答场景中完全失效 |
| 铁律四 | Task 3 早期图谱：30 节点 / 25 边（树状结构），被解剖为"三大硬伤"之一 |
| 铁律五 | Task 3 中间版本引入 `m_final = 0.7*m_axiom + 0.3*m_ppr` 无来源权重，被定性为 P-hacking |
| 铁律六 | Task 2 直接上 50k Token 全量跑，在公理未对齐的情况下报告了虚假的高召回率 |

---

*本文档由 HDMM 实验室工程团队于 2026-03-14 依据最高统帅部 & 首席科学家联合指令固化。*  
*任何对本文档内容的修改，须经统帅部书面授权。*

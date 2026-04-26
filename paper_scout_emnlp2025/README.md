# EMNLP 2025 调研与 EMNLP 2026 起步包

最新主文件：

- `emnlp2026_evidence_chain_v2_public_consensus.md`
- `emnlp2026_evidence_chain_v1.md` 为旧版收敛稿，可作对照

## 1. 当前论文定位

基于 `0311 理论完备版1.0.docx`，你这篇稿子当前最像一篇：

- `长程记忆 + 图检索 + 个性化/价值驱动更新` 的 LLM/Agent memory 方法论文
- 不是纯 benchmark 论文，也不只是一个工程系统
- 最近邻工作簇主要落在：
  - 长程对话记忆：`MemoryOS`、`MemoryBank`、`Mem0`、`LoCoMo`
  - 图记忆/GraphRAG：`HippoRAG`、`PropRAG`、`ReGraphRAG`、`BYOKG-RAG`
  - 个性化回答/对话：`LaMP-QA`、`Personalized QA with User Profile Generation and Compression`

你的草稿里已经有四块核心机制：

1. 价值/冲击度量 `m`
2. 遗忘/漂移速度 `v`
3. 应力累积触发的记忆更新
4. 基于图游走的检索

问题不在“有没有想法”，而在“实验故事线还没冻结”。

## 2. 已下载论文

PDF 已整理到 `paper_scout_emnlp2025/pdfs/`。

### 第一优先级：最相关

- `01_memoryos_emnlp2025.pdf`
  - `Memory OS of AI Agent`
  - EMNLP 2025 main
  - 关键词：分层记忆、动态更新、LoCoMo、AI agent memory

- `02_byokg-rag_emnlp2025.pdf`
  - `BYOKG-RAG: Multi-Strategy Graph Retrieval for Knowledge Graph Question Answering`
  - EMNLP 2025 main
  - 关键词：KGQA、图检索、多策略检索、跨图泛化

- `03_lamp-qa_emnlp2025.pdf`
  - `LaMP-QA: A Benchmark for Personalized Long-form Question Answering`
  - EMNLP 2025 main
  - 关键词：个性化 QA、long-form answer、benchmark

- `05_proprag_emnlp2025.pdf`
  - `PropRAG: Guiding Retrieval with Beam Search over Proposition Paths`
  - EMNLP 2025 main
  - 关键词：multi-hop retrieval、path reasoning、RAG

- `07_regraphrag_findings2025.pdf`
  - `ReGraphRAG: Reorganizing Fragmented Knowledge Graphs for Multi-Perspective Retrieval-Augmented Generation`
  - EMNLP 2025 Findings
  - 关键词：fragmented KG、graph reorganization、multi-perspective retrieval

- `11_locomo_acl2024.pdf`
  - `Evaluating Very Long-Term Conversational Memory of LLM Agents`
  - ACL 2024
  - 关键词：LoCoMo、超长对话记忆、QA/摘要/多模态对话

- `12_hipporag_neurips2024.pdf`
  - `HippoRAG`
  - NeurIPS 2024
  - 关键词：KG + PPR + 多跳检索、长期记忆

- `14_mem0_2025.pdf`
  - `Mem0`
  - 2025
  - 关键词：生产级长期记忆、graph memory、LoCoMo

### 第二优先级：补实验叙事

- `04_saki-rag_emnlp2025.pdf`
  - 长文档 RAG 的上下文碎片化问题

- `06_mebench_emnlp2025.pdf`
  - 跨文档多实体问答 benchmark

- `08_personalized-qa_findings2025.pdf`
  - 用户画像生成与压缩，适合作为轻量个性化 baseline

- `09_generational-dialogue_findings2025.pdf`
  - 个性化对话风格 benchmark/data 构建思路

- `10_ragferee_emnlp2025.pdf`
  - RAG 专用 reward/evaluation 思路

- `13_memorybank_aaai2024.pdf`
  - 经典长期记忆系统 baseline

## 3. 从对标论文学到的最关键东西

对标 `终极对标论文.pdf` 的强点不只是“方法新”，而是实验骨架非常完整：

- 先定义一个清晰、可观测的 failure：`output layer is suboptimal`
- 再给出机制解释：`visual attention re-sinking`
- 方法很克制：一个参数无关框架
- 实验很铺开：
  - `5` 个任务大类
  - `20` 个 benchmark
  - 多个 backbone
  - 统一训练数据池
  - 有效率分析
  - 有 layer-level ablation

这给你的启发是：

- EMNLP/ICLR 级别论文不怕方法模块少，怕的是 `证据链不完整`
- 你的稿子当前相反：`理论模块很多，但实验链条还没锁死`

## 4. 你现在和可投稿版本的差距

### 已确认事实

- `0311` 已经有较完整的方法叙事，但还没有冻结最终任务定义。
- 你目前想覆盖的内容同时包括：
  - 长程记忆保留
  - 个性化/价值驱动记忆
  - 图检索
  - 多跳推理
  - 动态更新/冲突修复
- 文稿中已经明确把 `HippoRAG / PPR` 当成核心对照对象。
- 文稿中提到的任务组是：`NIAH`、`MemoryBank+MSC`、`EpBench`、`MEMTRACK`。

### 待验证假设

- `EpBench`、`MEMTRACK` 是否足够主流、可复现、容易被审稿人立即识别。
- 四任务并列是否会让论文主张过散。
- 你的“价值驱动 + 双曲动力学 + 图游走 + 应力更新”是否需要一次性全上主实验。

### 我认为最危险的点

- 不是方法不够新，而是 `claim 太大`
- 如果你试图一次性证明：
  - 更像人类记忆
  - 更强个性化
  - 更强多跳检索
  - 更强动态更新
  - 更强长上下文事实保留
  - 还更有理论完备性
- 审稿人会问：`到底主任务是什么？`

## 5. 数据集差距

你现在最需要的不是再想新公式，而是先把数据集角色定清楚。

### 推荐保留为主证据的数据

#### A. 长程对话记忆主线

- `LoCoMo`
  - 强，主流，可直接对应“长期记忆”
  - 包含 QA、事件总结、多模态对话生成

- `LaMP-QA`
  - 强，EMNLP 2025 主会
  - 直接对应“个性化 long-form QA”

#### B. 图检索 / 多跳推理主线

- `HotpotQA / 2Wiki / MuSiQue`
  - 这是 `HippoRAG`、`PropRAG` 一类方法的共识战场
  - 如果你要证明“图游走不是包装，而是真提升 multi-hop retrieval”，这组很关键

- `MEBench`
  - 可以作为补充，突出跨文档多实体整合

#### C. 动态更新 / 冲突修复主线

- 若没有强公共 benchmark，建议先做 `小而硬的 synthetic update set`
  - 用户画像被更新
  - 旧事实与新事实冲突
  - 需要保留时间顺序和价值优先级

### 不建议直接当主证据的

- 这轮快速检索里，`EpBench`、`MEMTRACK` 的主流性我还没有确认到足够强的投稿共识
- 它们可以先保留，但不要在第一版实验设计里当唯一支柱

## 6. 任务差距

你当前最容易犯的错误，是把“系统所有能力”都当作一篇论文必须证明的任务。

### 更合理的任务收缩

建议只保留 `3` 条主任务线：

1. `长期个性化记忆`
   - 证明你比 MemoryOS / MemoryBank / Mem0 更会记住“对用户重要”的东西

2. `图上的多跳检索与噪音过滤`
   - 证明你比 HippoRAG / PropRAG 更会在有干扰项时检索

3. `动态更新与冲突修复`
   - 证明你不是静态 memory store，而是会根据新证据重写记忆

### 不建议在首稿主实验里硬塞的

- 全套“认知相变”长篇证明
- 过多神经科学映射实验
- 太多自造任务

这些可以放：

- 机制分析
- 附录
- 后续版本

## 7. baseline 差距

你现在最缺的是 `baseline family`，不是 baseline 名字。

### 投稿版至少需要这 5 类

1. `Full-context baseline`
   - 不做外部记忆，直接喂长上下文

2. `Summary memory baseline`
   - `MemoryBank`
   - `MemoryOS`

3. `Vector / vanilla RAG baseline`
   - dense retrieval
   - sentence/chunk retrieval

4. `Graph memory baseline`
   - `HippoRAG`
   - `PropRAG`
   - `ReGraphRAG`
   - 若任务是 KGQA，可加 `BYOKG-RAG`

5. `Production memory baseline`
   - `Mem0`

### 你自己的 ablation 也必须成体系

建议至少做：

- `w/o value scoring`
- `w/o hyperbolic decay`
- `w/o graph walk`
- `flat PPR instead of curved walk`
- `w/o stress-based update`
- `random / semantic-only memory retention`

如果没有这一组，审稿人会说你只是“堆概念”。

## 8. 我建议的投稿故事线

### 最推荐：方法论文

一句话主张可以收成：

`现有长期记忆/GraphRAG 方法主要按语义相关性或拓扑连通性存取记忆，缺乏对“用户价值重要性、时间遗忘与冲突更新”的统一建模；我们提出一个价值驱动的动态记忆检索框架，在长期个性化记忆、多跳检索与动态更新任务上优于现有 memory/RAG baselines。`

这个版本最稳。

### 不推荐：一稿三吃

不要同时试图把它写成：

- 纯理论论文
- 新 benchmark/resource 论文
- 工程系统论文

EMNLP 更偏好 `问题定义清楚 + 实证闭环强`。

## 9. 最小实验矩阵

### Track A: 长期个性化记忆

- 数据：
  - `LoCoMo`
  - `LaMP-QA`
  - 可选：`Personalized QA with User Profile Generation and Compression` 的设定

- baseline：
  - full context
  - MemoryBank
  - MemoryOS
  - Mem0

- metric：
  - F1 / BLEU / judge
  - personalization consistency
  - temporal correctness

### Track B: 图检索 / 多跳推理

- 数据：
  - `2Wiki`
  - `HotpotQA`
  - `MuSiQue`
  - 可补 `MEBench`

- baseline：
  - vanilla dense RAG
  - HippoRAG
  - PropRAG
  - ReGraphRAG
  - KGQA 任务时再加 BYOKG-RAG

- metric：
  - answer EM/F1
  - retrieval recall
  - supporting evidence hit
  - hard-negative robustness

### Track C: 动态更新 / 冲突修复

- 数据：
  - 先做一个小型 synthetic benchmark
  - 样例形式：
    - 用户旧偏好 -> 新偏好
    - 旧事实被新事实推翻
    - 高价值旧记忆与低价值新记忆冲突

- baseline：
  - MemoryOS
  - Mem0
  - summary-only baseline
  - vector memory baseline

- metric：
  - update precision
  - stale-memory rate
  - contradiction rate

## 10. 下一步最该做什么

按优先级：

1. 冻结论文主 claim，只选 `3` 条主任务线
2. 冻结 benchmark 套件，不要再扩
3. 冻结 baseline family
4. 先做一个 `小 pilot`
   - LoCoMo / LaMP-QA / 2Wiki
   - 先只打 `MemoryOS + HippoRAG + Mem0 + full context`
5. pilot 通了以后，再决定是否把 stress-update 作为主模块加入

## 11. 我这轮的明确判断

### 已证据支持

- 你的题最接近的 2025 近邻不是泛泛的“agent memory”，而是：
  - `MemoryOS`
  - `LaMP-QA`
  - `PropRAG`
  - `BYOKG-RAG`
  - `ReGraphRAG`
  - `Mem0`
  - `HippoRAG`
  - `LoCoMo`

- 你的最大短板不是理论，而是：
  - benchmark 套件未冻结
  - baseline family 未冻结
  - 方法 claim 过宽

### 待验证

- `NIAH / MemoryBank+MSC / EpBench / MEMTRACK` 这套是否真是你投稿版的最优组合
- “双曲 + 价值 + 应力 + 图游走”是否需要一次性全部上主实验

### 人类判断

- 这篇稿更像一篇 `强方法论文`，不是资源论文
- 真正能拉开差距的地方，不是再加理论，而是把 `价值优先级` 和 `动态更新` 做成别人没有的可测优势

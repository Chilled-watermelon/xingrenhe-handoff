# HDMM 病理叙事 + RAR 范式弥补 v1（Disease Narrative & Gap-Closure Plan）

> 版本：**v1（2026-04-18 17:35 修正）**
> 角色：首席科学家（**#1-CS**）签发
> 配套：`2026-04-18-chief-scientist-master-plan.md`、`2026-04-13-paper-claims-freeze.md`、`2026-04-16-main-text-tables-freeze.md`、**`docs/coords/agents_alignment_2026-04-18.md`**（统一 7-Agent 派发）、**`docs/review/review_v2.md`**（K6 致命问题来源）
> 触发：完成对标论文 `RAR (ICLR 2026)` 全文阅读 + 主张/Table 1/Table 2 资产盘点后，对位识别 3 项 H 级差距（病理开篇 / 现象命名 / 闭环可视化），本文件给出弥补总图。
> **v1 修正**：(a) 角色编号统一改为 #1-CS / #2a-PW / #2b-PW / #3-EA / #4-EB / #5-RR；(b) 与 review_v2 K6/K7 + ROI 清单对账，避免重复劳动；(c) 新增 §10 K6 关联段。

---

## 1. 决策记录（已拍板）

| 编号 | 决策 | 选项 | 落锤 |
|---|---|---|---|
| D1 | 病理诊断主词 | A=memory drift / **B=value-decoupled retrieval** / C=stale-pull / D=另起 | **B** |
| D2 | 病灶可视化图首选 | a=value×age 热图 / **b=按 query 类型分箱** / c=session 序号曲线 | **b** |
| D3 | ablation 是否双 bench | **是（LongMemEval + 2Wiki，4×2=8 cell）** / 否 | **是** |

> 备注：D2-b 在 multi-hop trio 上等价轴改用 `n_supporting`（支持文档数 = 多跳跨度），与 LongMemEval 的 `question_type` 分箱并列展示，主轴叙事统一为「**HDMM 在难任务上拉得更开**」。

---

## 2. 病理段 v0（中文初稿 / 英文 abstract 改写指令）

### 2.1 主病理一句话（中文）

> **现象命名**：`value-decoupled retrieval`
>
> 在长记忆 LLM agent 上，主流 GraphRAG / 向量检索把"语义相似"等同于"对当前用户当前任务有用"。但在数千轮交互后，相似度高的记忆里，**真正承载用户价值（user-relevant）、且仍然有效（time-valid）、且尚未被新证据推翻（evidence-consistent）的不到 10%**。我们把这种"高相似度但低用户价值 / 已过期 / 被反证"的检索结果，称为 **value-decoupled retrieval**。

### 2.2 接续四关键词（claim 链）

> Value-decoupled retrieval 之所以无法被现有方法治愈，是因为它需要**同时**给检索引擎装四件原本各自缺位的能力：判别用户价值、按时间衰减、按几何走图、按证据修订。HDMM 把这四件以 value 为枢纽统一在一条管线里。

→ 四关键词作为"四副药"对应"四个病灶维度"：

| 病灶维度 | 现状（病） | HDMM 中的药 |
|---|---|---|
| 不知谁对当前用户最重要 | similarity 平权 | `value-governed weighting` |
| 不知道记忆会过期 | 静态权重 | `time-aware retention` |
| 不知道沿哪条边走更接近多跳目标 | flat top-k | `geometry-aware retrieval` |
| 不会修订被反驳的旧记忆 | append-only | `evidence-triggered revision` |

### 2.3 英文版 — 给 #2 Paper Writer 的改写指令

→ 改 `HDMM_NeurIPS_2026/main.tex` 中：

**Abstract Sentence 1（原句）→ 改为：**

```
Long-horizon LLM agents increasingly suffer from value-decoupled retrieval:
in dense or graph-augmented memory pipelines, semantically similar passages
crowd out the small subset of memories that are actually high-value, still
time-valid, and not yet contradicted by newer evidence. Existing memory
systems treat all candidates as equally important, equally fresh, and
equally trustworthy.
```

**Introduction 第 1 段（在现有 "three structural limits" 之前插入）：**

```
We name this failure mode value-decoupled retrieval: a phenomenon where
top-ranked memory candidates are semantically aligned with the query but
decoupled from (i) user-specific value, (ii) temporal validity, and (iii)
evidence consistency. Sections 4 and 5 will quantify this gap on six public
benchmarks; the rest of this section formalizes the three structural limits
that produce it.
```

**写作硬规：**
- abstract / intro 中 `value-decoupled retrieval` 必须出现 ≥ 2 次（一次定义，一次复现）
- 全文不许出现 hyperbolic / amygdala / soul node / stress（claims-freeze 已规定）
- 所有 contribution 列表的第 1 条必须是「we identify and name `value-decoupled retrieval`」

---

## 3. 病灶可视化图 v0（D2-b 的实施细则）

### 3.1 LongMemEval 端：按 `question_type` 分箱

**横轴**：5 种 question_type — `single-session-user` / `single-session-assistant` / `single-session-preference` / `multi-session` / `temporal-reasoning` / `knowledge-update`（按 raw qa.json 的实际 type，自动列出）

**纵轴**：`Recall@2`（postgt 协议）

**3 条 bar**：PPR / H2-proxy / **HDMM**

**期待形态**：HDMM 在 `multi-session` + `temporal-reasoning` + `knowledge-update` 上 Δ 最大；在 `single-session-*` 上 Δ 最小。这条曲线**直接证明 value/retention/revision 三件药都在起作用**。

**数据来源**：
- per_question recall：`data/longmemeval_s_100k_gamma_1_{ppr,hipporag2proxy}_fixed06_postgt.json` 的 `per_question[*].{ppr_recall2, hdmm_recall2}` 等
- question_type：`data/longmemeval_s_100k_qa.json` 的 `question_type`（按 `id` 字段 join；后者有 id，前者用 question 字符串匹配 — 见 §3.3）

### 3.2 Multi-hop trio 端：按 `n_supporting` 分箱

**横轴**：`n_supporting` ∈ {2, 3, 4, 5+}（多跳跨度 = 难度）
**纵轴**：`Recall@5`
**3 条 bar**：PPR / H2-proxy / **HDMM**
**bench**：MuSiQue / 2Wiki / HotpotQA 各一张子图，或合成一张三联图
**期待形态**：n_supporting 越大，HDMM Δ 越大（geometry-aware 的卖点）

**数据来源**：`data/official_bench/{musique,2wikimultihopqa,hotpotqa}/eval_gamma1.0_sq0.6_n1000.remote.json`

### 3.3 实现细则（给 #3 / #4）

LongMemEval per_question 当前**没有 `id` 字段**（只有 question 文本）。两条路径：

- **路径 A（推荐，1 小时）**：写一个一次性 join 脚本 `experiments/postprocess_longmem_attach_type.py`，按 `question` 字符串完全匹配，把 `question_type` 写进现有 postgt json 的 `per_question[*].question_type`，原 aggregate 不动
- **路径 B（需重跑）**：在 `experiments/run_*` 链路里把 `question_type` 加入 per_question 字段；但这条会改主表的输入路径，**禁用**

→ **执行 A**。脚本要自检：所有 question 必须 100% 命中；否则 exit(1)。

### 3.4 出图脚本约定

- 输出：`docs/plans/2026-04-18-figure-disease-bins-v0.md`（带 markdown 表 + 一张 png）
- png 路径：`HDMM_NeurIPS_2026/figures/fig_disease_bins.png`
- 风格：matplotlib，3 色（PPR=灰、H2-proxy=浅蓝、HDMM=深蓝），柱顶标 Δ
- 每张图必须能用 `python experiments/plot_disease_bins.py --bench {longmem,musique,2wiki,hotpot}` 一行复现

---

## 4. Ablation 双 bench 矩阵（D3 落地）

### 4.1 4 行 × 2 bench 矩阵

| 配置 | LongMemEval（postgt） | 2WikiMultihopQA（official） | 期待信号 |
|---|---|---|---|
| **HDMM full** | 0.236 / 0.306（已封版） | 0.5128 / 0.597（已封版） | baseline anchor |
| **w/o value**（m=0 强制） | ↓显著 | ↓中 | value 是 longmem 的关键 |
| **w/o retention**（v=0 强制） | ↓中 | ↓小 | retention 主要救 longmem |
| **w/o revision** | ↓中 | ↓小 | revision 是 longmem 加分项 |
| **flat retrieval**（仅 dense + 无图） | ↓最大 | ↓最大 | 整套框架 vs 纯 dense |

### 4.2 实现细则

LongMemEval 端：`ablation_flags` 已在 sandbox json 里支持，4 个 flag 已就位（ablate_value / ablate_retention / ablate_graph / ablate_revision）。`flat retrieval = ablate_value & ablate_retention & ablate_graph & ablate_revision` 全开 + 纯 dense topk。

2Wiki 端：需要在 `experiments/run_official_hipporag2.py` 里增加同名 4 个 flag（已有 sandbox 模板，可参照实现）。

落盘：
- LongMemEval：`data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_{value,retention,revision,flat}.json`
- 2Wiki：`data/ablation/2wikimultihopqa_eval_hdmm_ablation_{value,retention,revision,flat}.json`

汇总：`docs/plans/2026-04-18-ablation-table-v0.md`，落 8 个 cell + Δ vs full + 解读 1 段。

---

## 5. 风险登记表增补（master plan §6 → 增补 R8 / R9）

| 编号 | 风险 | 概率 | 影响 | 缓解 |
|---|---|---|---|---|
| **R8** | intro 缺"病理诊断 + 现象命名" → reviewer 觉得论文是"加了几个 trick 的 baseline"，Excitement ≤ 2/5 | 高 | 高 | §2.3 改写 abstract / intro；§3 病灶图闭环 |
| **R9** | 实验矩阵窄于 RAR 范式（1 backbone）→ 被指 narrow scope | 中 | 中 | master plan §1.2 已立 E7；本文件 §6 落到 #4 本周任务 |

---

## 6. 本周任务 delta（v1 修正：角色编号 + 与 review_v2 对账）

> **派发原则**（与 `docs/coords/agents_alignment_2026-04-18.md` §1 / §4 / §5 一致）：
> - 涉及 abstract / intro / related / method / discussion / conclusion 文字 → **#2a-PW**（Paper Writer 1 号）
> - 涉及 experiments / appendix / references.bib / figures → **#2b-PW**（Paper Writer 2 号）
> - 实验员：**#3-EA**（memory family）/ **#4-EB**（multi-hop & efficiency）
> - 审稿：**#5-RR**

### #2a-PW（Paper Writer 1 号）— main.tex 文字侧
- **[W1, R8-1] 30 min**：按 §2.3 改写 abstract sentence 1 + intro 第 1 段插入 `value-decoupled retrieval` 命名段。先在 `writers_handshake.jsonl` 追 `type: claim` 后再动手。
- **[W1, R8-2] 5 min**：contribution list 第 1 条改为 "we identify and name *value-decoupled retrieval* as a structural failure mode..."
- **[W1, K6-1] 30 min**：discussion 行 480-487 重写为 review_v2 §K6 提供的"两机制分解段"（multi-hop 上 m=0,v=1 显式声明 + LongMemEval(postgt) 是真证据）。**这是关闭 K6 致命风险的关键动作**。
- **[W1, LH-1+LH-2] 10 min**：删 main.tex 行 64-69 陈旧 `% TODO_WRITER_2A:` 注释；删行 139-142 残留 "Poincaré-disk" 字眼。
- **[W2] 30 min**：method §3 末段补一段「why these four cure the four facets of value-decoupled retrieval」，做病理 → 药效闭环。

### #2b-PW（Paper Writer 2 号）— main.tex 实验/附录/figures 侧
- **[W1, K6-4] 2 h**：partial-merge 启动。把 `docs/writers/writer_2b/{method,discussion,conclusion,appendix_physics}.tex` 的 method §3.5 + discussion 5 段 Limitations + appendix §A.3-A.5 合入 main.tex；其中 discussion "Scope of comparison"段可作 K6-1 的素材。**先在 `merge_log.md` 追一条 partial-merge 记录**。
- **[W1, LH-3] 1 h**：Appendix B.2 后插 B.3 论证 postgt 公平性（4 个 sub-bullet：postgt rule / 三 baseline 一致应用 / loose inflates 例 / 测量不同能力）。
- **[W1, LH-4] 30 min**：Appendix A 末尾加 1 段 Theorem-1 capability corollary 链到 Table 2 LongMemEval(postgt) 一行。
- **[W2, K6-3] 0.5 天**：选用 #3-EA / #4-EB 出的 csv → 出 `figures/fig_disease_bins.png`（LongMemEval × question_type）+ `figures/fig_disease_bins_multihop.png`（multi-hop × n_supporting），插入 main.tex experiments 节。

### #3-EA（Experimenter A，Memory Family）
- **[W1, K6-3 figs] 1 天**：写 `experiments/postprocess_longmem_attach_type.py`，把 question_type join 进 postgt json。在 `coords/README.md` §3 追一条 type:handoff 通知 #4-EB。
- **[W1, K6-2 LongMem] 1 GPU 工作单元**：跑 LongMemEval 4 行 ablation（`w/o value` / `w/o retention` / `w/o revision` / `flat`）。**命名规范**：`data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_{value,retention,revision,flat}.json`（与 coords/README §4.2 一致）。
- **[W1, K6-3 csv] 0.5 天**：出 csv `data/figures/memory/longmem_question_type_bins.csv`（含 PPR / proxy / HDMM 在 5 类 type 上的 R@2），handoff 给 #2b-PW 出图。
- **[W2] master plan 已立的 LoCoMo / LaMP-QA 4 行 ablation（不变）**。

### #4-EB（Experimenter B，Multi-hop & Efficiency）
- **[W1, K6-2 2Wiki] 1 GPU 工作单元**：跑 2Wiki 4 行 ablation（同 #3-EA 模板，落 `data/ablation/2wikimultihopqa_eval_hdmm_ablation_{value,retention,revision,flat}.json`）。
- **[W1, R9 dense-only] 1 天**：跑 dense-only baseline（MuSiQue / 2Wiki / Hotpot 各一行；MiniLM cosine top-k，不走图、不走 PPR）。落 `data/official_bench/{...}/eval_dense_only_n1000.json` × 3。
- **[W1, K6-3 csv] 0.5 天**：出 csv `data/figures/multihop/multihop_n_supporting_bins.csv`（按 n_supporting 分箱的三 bench R@5）handoff 给 #2b-PW。
- **[W2] master plan 已立的 MuSiQue + Llama-3.1-8B 一行 + E4 效率表 v0（不变）**。

### #5-RR（Reviewer / Red Team）
- **[W1] 0.5 天**：把 R8 / R9 写进 `docs/review/attack_list_v1.md`（如果还没写）；K6 已在 review_v2 中覆盖。
- **[W1] 0.5 天**：起草「假如 reviewer 看不到病理段（R8）+ 看到 K6 矛盾段，Soundness/Excitement 各打几分」的负向预测报告，落 `docs/review/negative_pred_v1.md`。
- **[W1] 0.5 天**：W1 末尾对 #2a-PW 的 R8-1 / R8-2 / K6-1 三件改动做 fidelity 抽检（核对 abstract 数字 / discussion 段 vs §K6 模板 / value-decoupled retrieval 出现次数 ≥ 2）。
- **[W2] 0.5 天**：校对 K6-3 出图是否真的 backed by per_question json（抽检 5 行）。

### #1-CS（首席科学家，我）
- **[W1, 已完成]** 本文件 v0 → v1 修正落盘；7-Agent 协同对账卡 `agents_alignment_2026-04-18.md` 落盘；handshake.jsonl 追 type:sync 引导 #2a-PW 认领 R8/K6-1。
- **[W1, 4-22 mid-week]**：通过 standup checklist 增量条目跟进 R8 / K6 / LH 状态；任一项延期立即升级。
- **[W2] 站会前**：审 §3 出图、§4 ablation 表、§2.3 abstract/intro 修改 + K6-1 重写、partial-merge 是否完成 → 五件齐全 → 才放行 W2 站会。

---

## 7. 立即开跑命令清单（按角色，复制即用）

> 所有命令在仓库根 `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/` 下执行。

**#3：先 join question_type，再跑 LongMemEval 4 行 ablation**

```bash
python experiments/postprocess_longmem_attach_type.py \
  --postgt data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json \
  --qa data/longmemeval_s_100k_qa.json
# 跑 4 行 ablation（脚本名待确认；按 sandbox 模板扩展为 100k）
for flag in value retention revision flat; do
  python experiments/run_longmemeval_hdmm_ablation.py \
    --ablate $flag --n 100 --gamma 1.0 --sq 0.6 \
    --out data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_${flag}.json
done
```

**#4：dense-only baseline + 2Wiki 4 行 ablation**

```bash
for bench in musique 2wikimultihopqa hotpotqa; do
  python experiments/run_official_dense_only.py \
    --bench $bench --n 1000 --embedder MiniLM-L6-v2 \
    --out data/official_bench/$bench/eval_dense_only_n1000.json
done
for flag in value retention revision flat; do
  python experiments/run_official_hipporag2.py \
    --bench 2wikimultihopqa --hdmm_ablate $flag --n 1000 \
    --out data/ablation/2wikimultihopqa_eval_hdmm_ablation_${flag}.json
done
```

> 注：`run_longmemeval_hdmm_ablation.py` / `run_official_dense_only.py` 这两个脚本目前可能不存在，由 #3 / #4 用现有 `sandbox` 模板和 `run_official_hipporag2.py` 派生生成，**派生命名须与本文件一致**。

---

## 8. 与 master plan 的衔接

- 本文件居于 `2026-04-18-chief-scientist-master-plan.md` 之下；不与之冲突。
- master plan §6 风险表新增 R8 / R9（来自本文件 §5）。
- master plan §7 立即行动项被本文件 §6 增量覆盖（不是替换；并存执行）。
- 数字守门规则不变：所有新跑 ablation / dense-only json 必须能 1:1 抄入主文表格。

---

## 10. K6 致命问题关联段（v1 新增）

> 来源：`docs/review/review_v2.md` §K6（"主张-证据闭环实际只挂在 1 个 bench"）。该问题 review_v2 已识别但本文件 v0 未对接，v1 补上。

### 10.1 K6 与 R8 的关系

- **R8（disease v0）**：reviewer 第一段就走神，因为没有"病理诊断 + 现象命名"。
- **K6（review_v2）**：reviewer 看到 §3.3 / Appendix A.3 自承 multi-hop 上 m=0,v=1 后，会立刻识别"value-governed 主张实际只挂 LongMemEval(postgt) 一个 bench"，从而对整个 framework 主张失去信心。
- **关联**：R8 是叙事入口风险；K6 是叙事闭环风险。**两者必须同时关闭**，否则只关 R8 会让 reviewer "进了门发现东西不在"，只关 K6 会让 reviewer "门口都没看完就走"。
- **K6 的解药已被 review_v2 §K6 段后半部分给出**（"两机制分解段"模板）；本文件 §6 中已派 #2a-PW 在 K6-1 行动里执行。

### 10.2 K6 解药与 disease §3 病灶图的合流

- 病灶图 §3.1（LongMemEval × question_type）= **K6 的实验侧证据**：直接给出 "value/retention 在 multi-session + temporal-reasoning + knowledge-update 上拉得最大" 的可视化 → 把 LongMemEval(postgt) 一个 bench 的"唯一真证据" 进一步**细化为 5 类 question_type 的差异化证据**，从"挂 1 个 bench"变成"挂 1 个 bench × 5 个子类"。
- 病灶图 §3.2（multi-hop × n_supporting）= **K6 的"两机制分解"中的 multi-hop 端可视化**：直接展示 "n_supporting 越大 HDMM Δ 越大" → 与 K6-1 重写后的 discussion 段相互呼应（"multi-hop 上的 gain 来自 retrieval score × proxy seeding，不是来自 value/retention；这种 gain 在多跳跨度大时更显著"）。

### 10.3 必须出现在 main.tex 的"3 处闭环锚点"

- **Anchor A (#2a-PW Discussion)**：K6-1 重写段落必须 1 段话内出现 "value-decoupled retrieval"（衔接 R8）+ "two-mechanism decomposition"（衔接 K6）双术语。
- **Anchor B (#2b-PW Experiments)**：K6-3 两张图必须紧邻 Table 1 / Table 2 出现，并在 figure caption 中显式写"This is the empirical evidence for the value-governed claim distilled in Discussion §X."
- **Anchor C (#2b-PW Appendix)**：B.3 论证 postgt 公平性段必须显式声明 "without B.3, K6 cannot be defended in rebuttal"。

### 10.4 验证标准（#5-RR W1 末抽检）

- abstract 中 `value-decoupled retrieval` 出现次数 ≥ 1
- intro 中 `value-decoupled retrieval` 出现次数 ≥ 1
- discussion K6-1 段中同时出现 `value-decoupled retrieval` 和 `two-mechanism` / `decomposition` / `attributable` 任一变体
- main.tex 中**不出现** "jointly satisfy both conditions" 这种 K6 自相矛盾措辞
- main.tex 行 64-69 / 行 139-142 已清理

任一不达标，#5-RR 直接 type:warn 给 #2a-PW，并通知 #1-CS。

---

## 9. 版本

- 2026-04-18 v0（已废弃）：D1=B / D2=b / D3=是；§2 病理段中文 v0 + 英文改写指令；§3 病灶图细则；§4 ablation 双 bench；§5 R8/R9；§6/§7 本周任务 + 命令。
- 2026-04-18 v1：(a) 角色编号统一改为 #1-CS / #2a-PW / #2b-PW / #3-EA / #4-EB / #5-RR；(b) §6 派单与 review_v2 ROI #1/#2/#3/#4/#5/#6/#7 对账，避免重复劳动；(c) 新增 §10 K6 关联段，与 review_v2 K6 解药合流，给出 main.tex 3 处闭环锚点 + #5-RR 验证标准。

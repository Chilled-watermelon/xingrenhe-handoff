# EMNLP 2026 Internal Chief Reviewer Report — HDMM v1

> 角色：EMNLP 2026 Main Session 首席主审稿人（Internal Red Team / Role #5）  
> 立场：刻薄、不讨好、按 ACL Rolling Review 评分口径打分  
> 评审材料：`HDMM_NeurIPS_2026/main.tex`（提交版） + `main.pdf`（旧编译版）+ `docs/plans/*` 全部冻结文档 + `docs/rebuttal/*` + `data/*.json`  
> 评审日期：2026-04-18  
> 配套：`role_prompts.md` §4；`HDMM_EXPERIMENTAL_SOP.md` 六大铁律

---

## 0. 一句话裁决

**当前主文（`main.tex` + `main.pdf`）以 EMNLP 2026 Main 投稿状态送审，会被 Desk Reject 或 Strong Reject。** 不是因为方法不行，而是因为论文是**两篇截然不同的论文物理意义上焊接在一起的产物**——读者会在第 4 节末和第 5 节首之间精神分裂。

---

## 1. 评分（ACL Rolling Review 量规，1–5）

| 维度 | 分数 | 关键理由 |
|---|---|---|
| Soundness | **1.5 / 5** | 摘要 / Intro / Theory 与 Experiments / Tables 不是同一篇论文 |
| Excitement | **2.5 / 5** | value-governed memory 这个 framing 有潜力，但当前主文完全没在卖这个故事 |
| Reproducibility | **2.5 / 5** | json 和脚本可重复，但 baseline 是自定义 proxy + MiniLM；reviewer 不会接受 |
| Substance | **2.0 / 5** | 实验池子很大，但能进主表的极少；主表只有 6 行真数字 + 0 行 ablation |
| Meaningful Comparison | **1.5 / 5** | 没有任何 baseline 是 official faithful reproduction；连 H2-proxy 都缺 Recognition Memory |
| Overall Assessment | **1.5 / 5（Strong Reject in current state）** | 见后面 §2、§3 |
| Reviewer Confidence | **4 / 5** | 我（红队）看了你们全部冻结文档与数据 json，置信度高 |

**Meta-Review 推荐**：`Reject`（current draft）；`Major Revision then Resubmit`（如果转 NeurIPS 备投，且 4 周内完成 §6 的 P0 全部）。

---

## 2. 致命问题（Submission-killing Issues）

### K1. **主文「人格分裂」：摘要/Intro/Theory 是论文 A，Experiments/Tables 是论文 B**

证据：
- **`main.tex` Abstract**（行 64–86）：讲的是 *cross-domain cognitive blindspots*、*Letta 0% archival trigger*、*Zep temporal decay*、*500 Sotopia scenarios*、*11.6% VVR*、*100% directive recall*。
- **`main.tex` Section 4 Experiments**（行 203 起）：突然切到 *MuSiQue / 2Wiki / HotpotQA / LongMemEval / LoCoMo / LaMP-QA*，完全不提 Sotopia、不提 VVR、不提 Letta/Zep。
- **`main.pdf`**（最近一次编译）：还是完整的 Sotopia/VVR 论文，**Table 1 是 VVR/DRR/ASTR 不是 multi-hop trio**——意味着 main.pdf 与 main.tex 已经不同步。

**审稿人 30 秒内就能看出：**「这篇论文的 abstract 和 experiments 不是同一篇文章。Reject。」

**严重度**：**致命（Kill）**  
**修复成本**：必须重写 abstract / intro / related work / theory / discussion / conclusion，保留 experiments 节。

---

### K2. **Theory 节（§3 HDMM Theory: Gravitational Directive Anchoring）与 Experiments 节没有任何共同变量**

证据：
- §3 定义的核心量是 `m_axiom = NPMI_axiom(d, C)`、`v_entropy = H(p_d || u)`、`r(τ)`、`γ=8.0`、`ε=1e-4`、Poincaré 不等式 `r(τ) < δ`。
- §4 / §5 的 Tables 报告的是 `Recall@2 / Recall@4 / Recall@5 / Recall@10`，没有任何一列叫 `m_axiom`、`r(τ)`、`Poincaré radius`。
- 你的 SOP 自己声明 official trio 用的是 `静态 m=0, v=1`——也就是说**你的 Theorem 1 在主表实验里根本没被启用**。

**审稿人会问：** 「Theorem 1 的 100% directive availability 保证，跟 Table 1/2 的 ~30%-80% Recall@k 是什么关系？我没看出来。」

**这意味着 Theory 节当前是「装饰品」，不是论文的因果链。** 在 EMNLP/NeurIPS 都是高危信号——审稿人会认为你在 ML 论文里塞了一段无关物理论证。

**严重度**：**致命（Kill）**  
**修复方向**：
- (a) 重写 Theory 节，让 `value` 真的对应 `m_axiom`、`retention` 真的对应 `r(τ)`、`retrieval` 真的对应 graph walk geometry，且 Tables 里出现的指标必须能从这些公式直接推出预测；或
- (b) 把整个物理叙事降级到附录 derivation，主文 Method 节用纯工程语言（weight / decay / walk / revise）重写。

冻结文档 `claims-freeze` 已经选择 (b)，但 main.tex 还没执行。

---

### K3. **Baseline 对照只剩 PPR 和 H2-proxy；没有任何 SOTA 长期记忆系统在主表**

证据：
- 主表（Table 1, Table 2）三列：`PPR / HippoRAG2 proxy / HDMM`。
- `claims-freeze.md` 自己写：「现在最缺的是 baseline family，不是 baseline 名字」。
- `2026-04-13-baseline-faithful-audit.md` 自己承认：H2-proxy **缺失 Recognition Memory / LLM triple filter**；MiniLM ≠ NV-Embed-v2；不算 official faithful reproduction。
- 完全没有：`MemoryOS`、`MemoryBank`、`Mem0`、`PropRAG`、`A-Mem`、`MemGPT`、`RMM`、`IRCoT`。

**审稿人会问：**
1. 「你说自己是 long-term memory framework，为什么主表里没有任何 long-term memory baseline？」
2. 「PPR 是 2003 年的算法，H2-proxy 是你自己的弱化版 HippoRAG2。这是『稻草人 baseline』。」
3. 「Mem0 / MemoryOS 在 LongMemEval 上的公开数字是多少？为什么不放？」

`HDMM_EXPERIMENTAL_SOP.md` 铁律二「基线满血与公平对齐」明确禁止稻草人 baseline。**当前主表违反了你们自己的铁律。**

**严重度**：**致命（Kill）**  
**修复成本**：至少在 LongMemEval 上加 `Mem0` 一行 + `MemoryOS` 一行；在 multi-hop trio 上加 `PropRAG` 一行（PropRAG 是 EMNLP 2025 主会，必须有）。

---

### K4. **主文的 6 个 benchmark 全部带「\*」号**

逐一拆：

| Benchmark | 主文标注 | 审稿人会怎么读 |
|---|---|---|
| MuSiQue | MiniLM ≠ NV-Embed-v2；预缓存 GPT OpenIE | 「不是 HippoRAG2 同口径，绝对值不可读」 |
| 2WikiMultihopQA | MiniLM + **启发式 OpenIE**（不是 GPT） | 「OpenIE 都不一样还能比吗？」 |
| HotpotQA | 同上 | 同上 |
| LongMemEval | **postgt 收紧 GT**（自定义协议） | 「你改了 ground truth 然后说自己赢了」 |
| LoCoMo | extension-only / 100k 改编 | 「不是 canonical aggregate，引用价值低」 |
| LaMP-QA | extension-only / `sc_100k` 改编 | 「同上」 |

**6 个 benchmark 全部带「我们改过」的脚注。** 这在 EMNLP main 是非常罕见的——通常一篇被接收的论文最多 1-2 个 benchmark 带 protocol delta，其余必须是公认 canonical 设定。

**严重度**：**致命（Kill）**  
**修复方向**：
- 至少 1 个 benchmark 必须是 100% 公认设定 + 100% 公认 baseline。最近的候选：`HotpotQA dev` 用 `BM25 + Contriever + IRCoT + HippoRAG2 official + PropRAG official` 全部跑一遍。否则主文没有"硬数字"。

---

### K5. **LongMemEval `postgt` 协议的存在本身就是一个红旗**

证据：`memory-family-quant-summary.md` 行 18–32：
- **loose GT**（原始）：HDMM `R@2: 0.2926 → 0.2326 (−0.0600)`；`R@4: 0.4247 → 0.3060 (−0.1187)` —— **HDMM 输给 PPR**。
- **postgt**（你们改的）：HDMM `R@2: 0.0861 → 0.2361 (+0.1500)`；`R@4: 0.1352 → 0.3063 (+0.1710)` —— **HDMM 大胜 PPR**。

**注意基线数字本身从 0.2926 暴跌到 0.0861**——你们改的不只是 HDMM 的指标，而是把整个评测协议改了，导致基线分数跌到原来的 1/3。

任何审稿人看到这种「改协议改到基线分数跌 70%、自己的方法分数没跌」的对照，都会**直接默认这是 protocol overfitting**。即使你们附录写了"对所有方法施加同一 gold mapping"，审稿人也很难信服——因为他没看到 HDMM 在原始 loose GT 下输的那一行被诚实放在主表。

**严重度**：**致命（Kill）级别的可信度风险**  
**修复方向**：
- 主表 LongMemEval 必须**同时**报 loose 和 postgt 两行（不是把 loose 藏附录），让审稿人自己看协议变化对所有方法的影响。
- 或者干脆放弃 LongMemEval 主表位置，改用 LongMemEval canonical `S` split + Mem0 / MemoryOS 公开数字对照。

---

## 3. 高严重度问题（Major Issues）

### M1. Ablation 完全缺失

证据：`HDMM_EXPERIMENTAL_SOP.md` 自身要求 `w/o value / w/o time-aware retention / flat retrieval / w/o revision` 4 行；`chief-scientist-master-plan.md` §1.2 承认目前**只有 gamma sensitivity csv**，4 行 ablation 一行都没跑。

冻结文档自己声明：official trio 上 γ 是 ranking-equivalence，**不能当主消融**。所以连唯一一个 ablation 也是无效证据。

**当前主文等于 0 行有效 ablation。** EMNLP 一篇方法论文 0 行 ablation 是不可能被接收的。

### M2. 没有效率/资源对比

E4 效率表（context tokens / latency / memory size / retrieval latency）在 master plan 里是 P0，但**根本没有跑**。审稿人很容易问：「HDMM 是不是靠堆 token 和存更大 memory 换的提升？」你现在没有任何反驳证据。

### M3. 没有 backbone 泛化

只有一个 backbone（GLM-4-Plus / 或 official bench 用的 embedding）。审稿人问「换个 backbone 还成立吗」就接不住。Master plan 承认 E7 没启动。

### M4. Related Work 完全错位

`main.tex` Related Work 节讨论的是：MemGPT / Zep / Constitutional AI / RLHF / RAG 失败模式 / Hyperbolic geometry。
- **没有讨论**：MemoryOS、MemoryBank、Mem0、HippoRAG / HippoRAG 2、PropRAG、ReGraphRAG、LoCoMo、LongMemEval、LaMP、A-Mem、RMM。

——**也就是说 Related Work 里没有引用任何一个你跑了实验的 benchmark / baseline 的原始论文。**

### M5. Contributions 4 条全部失效

`main.tex` 行 108–119 的 4 条 contributions：
1. "rigorous empirical taxonomy of cross-domain cognitive blindspots across Letta and Zep on 500 Sotopia-derived scenarios" —— **不再做这个实验，已下线**。
2. "causal decomposition distinguishing memory recall failure from LLM instruction-following failure" —— **同上**。
3. "HDMM: a hyperbolic manifold memory architecture providing provable gravitational anchoring of behavioral directives" —— **theory 节孤岛，与 experiments 不连通**。
4. "first heterologous blind-judge evaluation of agent alignment using a fully independent LLM evaluator (Qwen3-235B-A22B)" —— **不再做这个实验**。

**4 条 contributions 没有一条对应当前的 experiments。** Reviewer 第一遍读完会写：「I cannot identify what this paper claims to contribute.」

### M6. Theorem 1 在新设定下不成立或不可被检验

Theorem 1: 「For any behavioral directive d with `m ≥ γ⁻¹ v`, ... directive is injected into LLM's System Prompt at every inference step, guaranteeing 100% in-context availability.」

但当前 official trio 实验是 `m=0, v=1` 静态，根本不存在 `m ≥ γ⁻¹ v` 的 directive。LongMemEval 等记忆任务里也不存在「behavioral directive」概念。**这条定理在新论文里没有任何 instance**。

### M7. 没有任何「为什么 value-governed」的因果证据

主文 claim 是 *value-governed dynamic memory*，但实验里没有任何**控制变量**实验证明：
- "把 value scoring 关掉" 会让 R@k 掉多少
- "把 retention 关掉" 会让 R@k 掉多少
- "value 在哪些 query 上起作用、在哪些不起作用"

没有 mechanism evidence，claim 就只是 marketing。

---

## 4. 中严重度问题（Minor / Stylistic）

| 编号 | 问题 |
|---|---|
| m1 | Title `Hyperbolic Dynamic Memory Manifolds (HDMM)` 与 frozen 推荐 `Beyond Semantic Similarity: Value-Governed Dynamic Memory for Long-Term LLM Agents` 不符 |
| m2 | Abstract 还在引用 `Letta` `Zep` `Sotopia` `VVR` `100% directive recall`，与新实验无关 |
| m3 | 引文 (`memgpt`, `zep2023`, `bai2022constitutional`, `ouyang2022training`, `nickel2017poincare`, `ganea2018hyperbolic`) 与新故事不匹配 |
| m4 | Figure 1/2/3/4 全部是 VVR / cosine-age phase transition matrix，对新故事完全无用 |
| m5 | `\title` 三行；NeurIPS 模板可，但 EMNLP 模板格式需重写 |
| m6 | NeurIPS style file `neurips_2024.sty` —— EMNLP 投稿必须换 ACL/EMNLP 模板 |
| m7 | Bibliography style `plainnat`；EMNLP 偏好 `acl_natbib` |
| m8 | 主表数字精度过高（如 `0.0860674603174603`）；EMNLP 表格通常 3–4 位有效数字，不应直接抄 json 全精度 |
| m9 | "extension-only" / "no canonical aggregate" 措辞会让审稿人直觉打折，需要替换为更主动的描述（如 "we adopt a 100k-scale retrieval-only adaptation of LoCoMo, consistent with [...]"） |
| m10 | Limitations 节还写着 "8-persona, 500-scenario evaluation" / "Archival Memory in our Letta evaluation was empty" —— 与新实验完全不沾边 |

---

## 5. 与「终极对标论文」的差距诊断

`终极对标论文.pdf` 的强点是 **5 task families × 20 benchmarks × multi backbones × statistical aggregation**，证据链完整闭环。HDMM 当前差距：

| 维度 | 终极对标论文 | HDMM 当前 | 差距 |
|---|---|---|---|
| Task families | 5 | 3（已收缩到 OK） | OK |
| Benchmarks | 20 | 6（OK 数量） | benchmarks 数量 OK，但质量上 6/6 都带星 |
| Backbones | 多（≥3） | 1 | **-2 个 backbone** |
| Baselines per task | 5–8 SOTA | 2（PPR + H2-proxy） | **缺 Mem0 / MemoryOS / PropRAG / MemGPT / IRCoT 等** |
| Layer-level / module-level analysis | 有 | 无 | **缺 ablation** |
| Efficiency analysis | 有 | 无 | **缺 E4** |
| Statistical significance test | 有（多组 paired test） | 无 | **缺显著性检验** |
| Code release readiness | 完整 | json 完整、脚本完整、但 baseline 不忠实 | 中等 |

**最大单点差距**：`baseline family 不齐 + 0 行有效 ablation`。这两件事任何一件就足以把 EMNLP 投稿打到 Reject。

---

## 6. 我作为首席审稿人的最终判决与改进路径

### 6.1 当前状态评级

`Strong Reject`（main 投稿口径）。

### 6.2 把它救回 `Borderline / Weak Accept` 需要的最小工作集（4 周内可做）

**Week 1（W1，本周）— 解决 K1/K2/M4/M6：主文重写**
- [ ] **完全重写 abstract / intro / related work / discussion / conclusion / limitations**，对齐 claims-freeze 5 句版 abstract
- [ ] **Theory 节降级到 Appendix A**，主文 Method 节用 weight/decay/walk/revise 四小节工程语言重写
- [ ] **删除 Figure 1/2/3/4（VVR 相关）**，换成新 method overview + 主表柱状图
- [ ] **Related Work 必须包含**：MemoryOS、Mem0、HippoRAG/HippoRAG2、PropRAG、LoCoMo、LongMemEval、LaMP

**Week 2（W2）— 解决 K3/K5/M1：补 baseline 与 ablation**
- [ ] 至少在 **LongMemEval** 上加 `Mem0` + `MemoryOS` 两行（用公开数字或调用其官方 API/code）
- [ ] 至少在 **MuSiQue** 上加 `PropRAG` 一行（已有 official code）
- [ ] **主表 LongMemEval 必须同时报 loose 和 postgt 两行**（让审稿人看协议影响）
- [ ] 跑 4 行 ablation：`w/o value` / `w/o retention` / `w/o revision` / `flat retrieval`，至少在 LongMemEval 一个 benchmark 上完成

**Week 3（W3）— 解决 K4/M2/M3：fidelity + 效率 + 第二 backbone**
- [ ] 在 **HotpotQA dev** 上跑一行 NV-Embed-v2 + GPT-OpenIE 全链路，对外宣传 "we further validate under official HippoRAG2 setting"
- [ ] 跑 E4 效率表（latency / tokens / memory size）
- [ ] 跑 E7 第二 backbone 一行（Llama-3.1-8B-Instruct on MuSiQue）

**Week 4（W4）— 解决 m1–m10 + 模板切换 + 显著性检验**
- [ ] 切 EMNLP 模板（不是 NeurIPS）
- [ ] 主表加 paired bootstrap 95% CI 或 paired t-test p-value
- [ ] m1–m10 全部修复

### 6.3 风险评估

即使 W1–W4 全部完成，HDMM 在 EMNLP 2026 的预测命中率约：

- **Strong submission（按上述全部完成）**：30–40%
- **Strong submission + LongMemEval 上对 Mem0/MemoryOS 有显著优势**：50–55%
- **Strong submission + 上述 + 第二 backbone 也 win**：60–65%

**坐标系**：EMNLP 2025 main accept rate ≈ 22–24%，所以"中位数论文"被接的概率 < 20%。我们目标是把 HDMM 推到第 60 百分位以上。

---

## 7. 致 Project Lead（#1）的建议

> 这条只对 #1 看：

1. **当前 main.tex/main.pdf 与 EMNLP 投稿目标完全不兼容**。任何"小修小补"思路都不能解决问题——必须按 §6.2 W1 所列**全节重写**。
2. **不要在 4 周内同时投 EMNLP 和 NeurIPS**。资源分散，两边都救不了。建议：先冲 EMNLP 2026（截稿 5 月中旬），如果被打回，再用 reviewer 反馈优化后投 NeurIPS。
3. **如果 W1 重写主文做不完，建议直接放弃 EMNLP 2026 main，转 EMNLP 2026 Findings 或 NeurIPS 2026 main**。Findings 比 Strong Reject 强得多。
4. **K3 是最容易 Kill 的死穴**。在 4 周内必须接入至少 1 个真正的长期记忆 SOTA baseline（首选 Mem0，因为它有现成 Python 包），否则任何 reviewer 都会一句话否决。
5. **K5（LongMemEval postgt）的写作策略要由 #1 亲自把关**。这是「诚实暴露 + 学术诚信」与「难看数字」之间的取舍。我的建议是诚实暴露 loose 数字（连 win/tie/loss 都给出），把它说成 protocol-delta study 的一部分，反而能加分；藏起来一旦被审稿人挖出来就是致命伤。

---

## 8. 与冻结文档的协议（与 #5 prompt 对齐）

**本 review 完全遵守：**
- `HDMM_EXPERIMENTAL_SOP.md` 六大铁律
- `2026-04-13-paper-claims-freeze.md`（4 keywords / 3 task families）
- `2026-04-16-main-text-tables-freeze.md`（数字以 json `aggregate` 为准）
- `role_prompts.md` §4 攻击列表分类（C-baseline-fidelity / C-protocol-delta / C-claim-scope / C-ablation-completeness / C-eff-fairness / C-numerical-traceability / C-physics-overreach）

**本 review 没有：**
- 自行修改主文文字（仅给出"建议改为"段落，落在 §6）
- 发明任何数字
- 攻击 #1 的战略决策（仅在 §7 给出"建议"）

---

## 9. 版本

- **2026-04-18 v1**：首版 review，配合 `chief-scientist-master-plan.md` v1。  
- 下一版（v2）应在 #2 完成 W1 重写、#3/#4 完成 W2 ablation 之后产出。

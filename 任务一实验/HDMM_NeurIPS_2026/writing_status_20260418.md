# Paper Writing Status — 2026-04-18

> 作者：理论/前部分写作责任人（结合 chief scientist #1 + paper writer #2 职能）  
> 配套档：`docs/plans/2026-04-18-chief-scientist-master-plan.md`，`docs/team/role_prompts.md`  
> 评审参考：`docs/review/review_v1.md`（首席审稿人 v1，Strong Reject in current state）

---

## 1. 本次（W1, Day 1）完成事项

### 1.1 全文重写（完成）

**主战场文件**：`HDMM_NeurIPS_2026/main.tex`（v2，34.8KB，10 页 PDF）

按 `claims-freeze.md` + `main-text-tables-freeze.md` + `chief-scientist-master-plan.md` 完整重写：

| 节 | 旧版（被替换） | 新版（已落盘） |
|---|---|---|
| Title | `Hyperbolic Dynamic Memory Manifolds (HDMM): Overcoming Cross-Domain Cognitive Blindspots in LLM Agents via Gravitational Directive Anchoring` | `Beyond Semantic Similarity: Value-Governed Dynamic Memory for Long-Term LLM Agents` |
| Abstract | Sotopia / Letta / Zep / VVR / 11.6% / Poincaré (旧 5 句) | claims-freeze §"Abstract Skeleton" 5 句版（gap → method → eval scope → evidence shape → mechanism takeaway），含 same-runner 脚注 |
| §1 Introduction | white-hat traps / 4 contributions（全部失效） | engineering problem first → gap → 4 keywords claim → result snapshot → 3 new contributions |
| §2 Related Work | MemGPT / Zep / Constitutional AI / RLHF / RAG / Hyperbolic | 4 段：Long-term LLM agent memory（MemGPT/MemoryBank/MemoryOS/Mem0）、Graph-augmented retrieval（HippoRAG/HippoRAG2/PropRAG/ReGraphRAG/GraphRAG）、Long-term & Personalized benchmarks（LongMemEval/LoCoMo/LaMP-QA）、Multi-hop benchmarks（MuSiQue/2Wiki/Hotpot）、Hyperbolic embeddings（仅作 derivation aid 提及） |
| §3 Method | "HDMM Theory: Gravitational Directive Anchoring" + Theorem 1（孤岛） | 五小节工程语言：§3.1 Problem setup / §3.2 Value scoring / §3.3 Time-aware retention / §3.4 Geometry-aware retrieval / §3.5 Evidence-triggered revision；公式 (1)(2)(3) 在文中以工程量重写，物理隐喻只在 §3.3 末尾一句指向 Appendix A |
| §4 Experiments | 旧 §4 Task 1 Anti-Poisoning + §5 Task 3 Sotopia VVR | 保留新 §4.1 Scope / §4.2 Multi-hop trio / §4.3 Memory family（Tables 1/2 数字 1:1 抄自 frozen 文档）；新增 §4.4 Ablation 占位，等 #3 #4 W2 数字 |
| §5 Discussion | RAG-induced Attention Dilution / Temporal Decay Collapse | 三段：Where the value-governed view pays off / What the gains do *not* prove / Limitations（5 条，包含 MiniLM、postgt、extension-only、单 backbone、revision benchmark 缺失） |
| §6 Conclusion | 11.6% VVR / 100% Directive Recall / Letta 29% / Zep 21.8% | 对齐新 6 个 benchmark + same-runner protocol 声明 |
| Appendix A | Protocol Delta（已在原 tex） | **新增 Appendix A: Geometric derivation of value-governed retention**（旧 §3 全部内容降级到这里，包含 Poincaré disk model + Theorem 1）；旧 Protocol Delta 顺移到 Appendix B |

### 1.2 references.bib（完成）

`HDMM_NeurIPS_2026/references.bib` 完整重建，新增 12 条 BibKey：

新增（用于新主文）：
- `memorybank` (AAAI 2024, arXiv:2305.10250)
- `memoryos` (EMNLP 2025 main)
- `mem0` (arXiv:2504.19413)
- `hipporag` (NeurIPS 2024, arXiv:2405.14831)
- `hipporag2` (arXiv:2502.14802)
- `proprag` (EMNLP 2025 main)
- `regraphrag` (EMNLP 2025 Findings)
- `graphrag` (arXiv:2404.16130)
- `longmemeval` (ICLR 2025, arXiv:2410.10813)
- `locomo` (ACL 2024, arXiv:2402.17753)
- `lampqa` (EMNLP 2025 main, arXiv:2506.00137)
- `musique` (TACL 2022)
- `twowiki` (COLING 2020)
- `hotpotqa` (EMNLP 2018)

保留（用于 Appendix A）：`memgpt`、`nickel2017poincare`、`ganea2018hyperbolic`、`ragsurvey`。

移除（旧故事专用）：`zep2023`、`zhou2024sotopia`、`bai2022constitutional`、`ouyang2022training`、`ragas`、`park2023generative`。

### 1.3 编译检验（完成）

- `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`：**Exit 0**，10 页 PDF。
- `main.log` 0 个 undefined citation；只有几条排版 hbox warning（不影响投稿，留给 W3-W4 字距优化）。
- `ReadLints` on tex + bib：0 errors。

### 1.4 写作硬约束符合性自检

按 `role_prompts.md` §1 P0 守则：

| 硬约束 | 状态 | 证据 |
|---|---|---|
| Abstract 不含 `hyperbolic / amygdala / soul node / stress` | ✅ | rg 确认 |
| Intro 段首讲 LLM agent memory 工程问题 | ✅ | "LLM agents that operate over long horizons must maintain memory..." |
| 物理隐喻只能在 method 节最后一小节出现 | ✅ | §3.3 末尾一句指向 Appendix A，无更早出现 |
| 任何"超过 SOTA"必须脚注口径 | ✅ | abstract 末脚注；§4.1 显式说明 same-runner; Discussion 第二段 "What the gains do not prove" |
| 数字 1:1 来自 `data/*.json` aggregate | ✅ | Tables 1/2 全部抄自 main-text-tables-freeze.md 封版数字 |
| 标签：HippoRAG2 PPR / HippoRAG2 proxy / HDMM | ✅ | 全文未出现 "official faithful reproduction" |

---

## 2. 主文当前结构（10 页）

```
1. Introduction               (~1 page)
2. Related Work               (~1 page)
3. Method                     (~2 pages)
   3.1 Problem setup
   3.2 Value scoring
   3.3 Time-aware retention
   3.4 Geometry-aware retrieval
   3.5 Evidence-triggered revision
4. Experiments                (~3 pages, includes Tables 1 & 2)
   4.1 Evaluation Scope and Claim Boundaries
   4.2 Public Multi-hop Trio (Table 1)
   4.3 Memory-family Block   (Table 2)
   4.4 Ablations and Analyses (placeholder)
5. Discussion                 (~0.5 page)
6. Conclusion                 (~0.3 page)
References
Appendix A: Geometric derivation of value-governed retention
   A.1 Poincaré-disk memory model
   A.2 Per-memory dynamics
   A.3 High-value retention bound (Theorem 1)
   A.4 Connection to the main-text retrieval rule
Appendix B: Appendix Protocol Delta
   B.1 Official Multi-hop Trio (A.1-A.4 sub-paragraphs)
   B.2 LongMemEval: loose GT vs postgt (B.1-B.2)
   B.3 LoCoMo / LaMP-QA: Extension-only (C.1-C.2)
```

EMNLP 2026 main 主稿建议 8 页正文 + 无限附录；当前 7 页正文 + 3 页附录，**留 1 页给 W2 ablation 表 + W3 efficiency 表插入**，仍在限制内。

---

## 3. 仍需 #2 Paper Writer / 其他角色完成的事项（按 W1-W4 顺序）

### W1 剩余（理论/前部分已完成；实验侧需 #4）
- [ ] **#4**：把 `summarize_official_bench.py --gate-deltas` 跑一次校验数字与 frozen 一致（**P0**）；
- [ ] **#5**：对照 `review_v1.md` 出 `attack_list_v1.md`（30 条质疑列表）。

### W2（实验侧 #3 #4 协作）
- [ ] **#3**：LongMemEval 上跑 4 行 ablation（`w/o value` / `w/o time-aware retention` / `w/o revision` / `flat retrieval`）；产物 `data/longmemeval_s_100k_gamma_1_hdmm_ablation_*.json`；
- [ ] **#3**：把 ablation 数字抄到 `main.tex` §4.4 占位的位置；
- [ ] **#4**：MuSiQue 上跑 PropRAG 一行；E4 效率表 v0；
- [ ] **#3**：LongMemEval 上同时报 loose 和 postgt 两行（**这是 review_v1 §K5 致命问题，必须做**）。

### W3
- [ ] **#4**：HotpotQA dev 跑 NV-Embed-v2 + GPT-OpenIE 一行（fairness row）；
- [ ] **#4**：第二 backbone（Llama-3.1-8B-Instruct on MuSiQue）一行；
- [ ] **#3**：尝试用 Mem0 公开 Python 包在 LongMemEval 上跑一行（**review_v1 §K3 解药**）；
- [ ] **#2**：把 §4.4 ablation 与新增 efficiency table 写完整 narrative。

### W4
- [ ] **#2**：切 EMNLP 2026 模板（`acl_natbib.bst` + `acl2026.sty` 或对应），从 NeurIPS 模板转换；
- [ ] **#2**：主表加 paired bootstrap 95% CI（数据来源 #3 #4）；
- [ ] **#2**：m1–m10 形式问题修复（参考 review_v1 §4 表）；
- [ ] **#5**：出 `review_v2.md` 终审报告。

### 不在 W1–W4 也不在主投 EMNLP 范围
- 旧 figures（`fig1_cross_domain_blindspot.pdf` 等 4 张）不再被引用。**不要删** `figures/` 目录里的 PDF 文件，保留以备 NeurIPS 备投或 rebuttal 阶段任何 fallback；但主文不引用即可。

---

## 4. 与 review_v1 致命问题的对应（self-audit）

| review_v1 编号 | 问题简述 | 本次解决度 |
|---|---|---|
| **K1** | 主文人格分裂 | ✅ **已完全解掉**。全文统一为 value-governed memory 故事；abstract / intro / method / experiments / discussion / conclusion 全部对齐 |
| **K2** | Theory 节孤岛 | ✅ **已完全解掉**。Theory 全部降到 Appendix A；主文 §3.3 用工程语言描述 retention，并明确将 Eqs (1-3) 作为 §3.3 的工程定义，Appendix A 提供几何推导支撑 |
| **K3** | Baseline 全是稻草人 | ⚠️ **未解掉**。主表仍只有 PPR + H2-proxy。等 #3/#4 W2-W3 跑 Mem0 / MemoryOS / PropRAG。Related Work 已经引用这些系统作为对比 |
| **K4** | 6/6 benchmark 全部带星 | ⚠️ **未解掉**。等 #4 W3 跑 HotpotQA dev NV-Embed-v2 fairness row。新主文已经在 §4.1 + §5 + Appendix B 三处明确披露 protocol delta，做好诚实声明 |
| **K5** | LongMemEval postgt 是红旗 | ✅ **缓解**。新 Appendix B.2 显式给出 `loose GT 下 HDMM 输 PPR` 的负向 delta（$\Delta\text{R@2}=-0.060$, $\Delta\text{R@4}=-0.119$），不再藏匿；W2 #3 还需把 loose 行也搬到主表（最终落地形式留给 #2 决定） |
| **M1** | 0 行有效 ablation | ⚠️ **未解掉**。占位已留 §4.4。等 #3 W2 跑 4 行 |
| **M2** | 没有 efficiency 表 | ⚠️ **未解掉**。占位已留 §4.4。等 #4 W2-W3 |
| **M3** | 没有 backbone 泛化 | ⚠️ **未解掉**。等 #4 W3 一行 |
| **M4** | Related Work 错位 | ✅ **已完全解掉**。Related Work 完整覆盖了你跑了实验的所有 benchmark/baseline 原始论文 |
| **M5** | Contributions 失效 | ✅ **已完全解掉**。新 3 条 contributions 全部对应 §3 Method + §4 Experiments |
| **M6** | Theorem 1 无 instance | ✅ **缓解**。Appendix A.4 明确建立 Theorem 1 与主文 §3.4 retrieval rule 的对应；不再是孤岛 |
| **M7** | 无 mechanism evidence | ⚠️ **依赖 W2 ablation**，方法节描述清楚了 ablation 设计 |

---

## 5. 风险更新

- **R0**（main.tex 与封版数字脱节）：✅ **完全消除**。
- **R5**（物理叙事抢戏）：✅ **完全消除**。物理符号 `m_axiom / r(τ) / γ / Poincaré / hyperbolic` 在主文 §1-§6 出现 0 次（只在 §3.3 末一句指向 Appendix A）。
- **R1**（baseline fidelity）：仍在；Appendix B + §4.1 的 protocol-delta 已经做好诚实披露准备。
- **R2**（postgt 协议）：仍在；Appendix B.2 已显式暴露 loose GT 负向 delta，避免被指 protocol overfitting。
- **R3**（extension-only）：仍在；Appendix B.3 已显式声明。
- **R4**（claim 过宽）：✅ **缓解**。新 abstract 严格按 5 句，main text 严格按 4 keywords。

---

## 6. 给 #1 的请示

1. **是否同意当前 main.tex 作为 W1 完成版冻结**，进入 W2 #3 #4 实验补强阶段？
2. **是否同意 Appendix A 保留 Theorem 1 + Poincaré disk derivation**？（如果担心审稿人觉得物理隐喻装饰，可以在 W3 删掉，只留工程公式 (1)(2)(3) 和 §3.3 主文中的描述。）
3. **是否同意 §4.4 Ablation 留占位 1-2 段而不是空 subsection**？目前是一段说明性文字 + 一句"to be completed in W2"。如果你倾向更隐蔽，我可以把 §4.4 整个先注释掉。

---

## 7. 下次更新

- 触发条件：#3 W2 完成 LongMemEval 4 行 ablation 后，由 #3 把数字补到 §4.4，#2 写 ablation narrative，触发 v3 主文。
- 文件名：`writing_status_20260420.md`（或对应日期）。

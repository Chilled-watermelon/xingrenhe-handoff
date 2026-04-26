# Appendix Protocol Delta（骨架，HDMM 发文执行）

**用途**：主文只保留 headline 数字与最短声明；**协议差异、非 canonical 边界、诊断性设定**一律在附录展开。本文件为 **可直接扩写成附录正文** 的骨架（小节标题 + 必写 bullet + 指针）。**禁止发明数字**；细节以对应 json / `baseline-reference-sheet.md` 为准。

**与主文关系**：主文 Table 1 / Table 2 冻结见 `2026-04-16-main-text-tables-freeze.md`。

---

## A. Official multi-hop trio（与 HippoRAG 2 论文表对齐口径）

### A.1 嵌入：MiniLM vs NV-Embed-v2

- 本仓库 official reproduce 使用 **`sentence-transformers/all-MiniLM-L6-v2`**。
- 文献报告检索数字来自 **Gutiérrez et al., arXiv:2502.14802v2** 的 **Table 3** 与 **Appendix Table 9**，设定为 **NV-Embed-v2** 等；**不得**声称与论文表 **逐字绝对值一致**，直至 NV-Embed 全链路对齐行补齐。
- **reported_reference** 仅用于对照与诚实披露；**ours** 行以 `data/official_bench/.../eval_gamma1.0_sq0.6_n1000.remote.json` 为准。

### A.2 OpenIE：MuSiQue vs Hotpot / 2Wiki

- **MuSiQue**：仓库 **预缓存** `gpt-4o-mini` OpenIE（无在线 OpenIE API 的 official run）。
- **HotpotQA / 2WikiMultihopQA**：使用 **`heuristic_openie_from_corpus.py`** 生成启发式 OpenIE（字段如 `openie_source` 可区分）。
- **结论**：三集 **非同质 OpenIE**；**禁止**将 Hotpot/2Wiki 与 MuSiQue 的绝对值混读为「同一官方 OpenIE 管线」。

### A.3 γ / sq 与 official trio 上 HDMM 的 ranking-equivalence

- Official 三集语料上 HDMM 使用 **静态 `m=0, v=1`**，且单 query 下 **`sq` 为常数**。
- 在此设定下，**γ 与 `sq` 的变动仅对应于对同一 cosine 得分的单调变换**，**不改变排序**（**ranking-equivalence**）。
- **写作约束**：official trio **不作** γ/sq 主文消融；γ/sq 扫描更适合作 **回归一致性** 或在 **`m≠0`** 的设定（如 LongMemEval / arena）中讨论。

### A.4 R@4 / R@10 文献侧缺失

- HippoRAG 2 **Table 3** 与 **Appendix Table 9** **未报告**同设定 **R@4 / R@10**。
- 附录句：**`无 canonical aggregate（该 k）`**；**禁止补写 reported value**。本仓库仍可报 **ours** 的 R@4/R@10，但不得与文献逐格对标。

---

## B. LongMemEval：loose GT vs postgt

### B.1 主文只报 postgt

- **主文 headline**：**postgt** 支持集下的 R@2 / R@4（见 `longmemeval_s_100k_gamma_1_*_postgt.json`）。
- **postgt 定义短文**：可直接粘贴 `2026-04-15-longmemeval-postgt-protocol.md` 中英块。

### B.2 附录保留 loose GT

- **loose GT** 产物（示例）：`data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`（及同设定 proxy 文件）。
- **说明要点**：支持集过宽 → Recall 高估「易命中」→ 与强图基线对照时易出现 **负向**；该块为 **protocol-delta 诊断**，**非**主结论 headline。
- **透明度**：postgt 对 **PPR / HippoRAG2-proxy / HDMM** 使用 **同一** gold 映射规则。

---

## C. LoCoMo / LaMP-QA：extension-only，非 canonical aggregate

### C.1 LoCoMo

- 本工作使用 **100k 改编检索协议**（见 `data/locomo_100k_report_*.json`）。
- **声明**：**`无 canonical aggregate（extension-only）`** — Maharana et al., ACL 2024 **未提供**与本工作 **R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。
- **可 claim 边界**：同协议下与 PPR / H2-proxy 的相对结果；**不可 claim** 官方 LoCoMo 排行榜式 canonical 聚合。

### C.2 LaMP-QA

- 本工作使用 **`lamp_qa_sc_100k`** 改编行（见 `data/lamp_qa_sc_100k_report_*.json`）。
- **声明**：**`无 canonical aggregate（extension-only）`** — Salemi & Zamani (2025) **未提供**与本工作检索 R@2/R@4 可逐格对齐的单一汇总；**禁止补写 reported value**。
- **可 claim 边界**：个性化 / 长表扩展证据；**不可 claim** LaMP 非个性化主赛道 canonical 表。

---

## D. 相关文档索引

| 主题 | 文档 |
| --- | --- |
| 文献锚点 × 协议 × 产物 | `baseline-reference-sheet.md` |
| Fidelity / official 数值块 | `2026-04-14-baseline-fidelity-master-table.md` |
| LongMemEval postgt 短文 | `2026-04-15-longmemeval-postgt-protocol.md` |
| Memory 族定量摘要 | `2026-04-15-memory-family-quant-summary.md` |
| 封装清单 | `2026-04-15-paper-packaging-checklist.md` |

---

## 版本

- **2026-04-16**：初版骨架（A/B/C 全覆盖；与主表冻结一致）。

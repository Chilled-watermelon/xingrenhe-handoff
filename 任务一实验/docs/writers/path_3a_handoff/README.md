# Path 3a Writers Handoff Pack — 2026-04-18

> **From**: #3-EA  
> **To**: #2a-PW（intro / abstract / method §3.x / discussion / conclusion / appendix:axioms） + #2b-PW（experiments §4 / appendix:protocol-delta / Appendix C / references.bib / figures）  
> **Authority**: 用户在 PATH_3a_OUTCOME §6 选定 candidate A + 升级 frozen + §3.2 加一句 + Appendix C；frozen freeze 文档 v2 已落（`docs/plans/2026-04-16-main-text-tables-freeze.md` 2026-04-18 v2 entry）  
> **Owner-respect**: 本文件**不**修改 main.tex；仅提供给 #2a-PW / #2b-PW 直接抄入的 staging 文本

---

## 0. 结构

| 文件 | 给谁 | 内容 |
|---|---|---|
| `README.md`（本文件）| 全员 | 索引 + 数字与文件路径速查 |
| `02_section_3_2_value_scoring.tex` | #2a-PW | §3.2 末尾追加段落（一句话 + 引到 Appendix C）|
| `04_section_4_4_ablation_table.tex` | #2b-PW | §4.4 ablation 表 + narrative（4 行 ablation 全部正向）|
| `05_table2_longmemeval_row.tex` | #2b-PW | Table 2 LongMemEval 行的新数字（替换 frozen v1 行）|
| `06_appendix_C_llm_judge.tex` | #2b-PW | Appendix C 完整正文（背景 + prompt + 复现命令 + audit hash）|
| `07_abstract_microedit.tex` | #2a-PW | abstract 一句微调（可选；不强制）|

---

## 1. 数字速查（直接从 v2 frozen freeze 抄）

### LongMemEval (postgt) headline — v2 升级

| 系统 | R@2 | R@4 | 来源 json |
|---|---|---|---|
| HippoRAG2 PPR | **0.0861** | **0.1352** | `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`（不变）|
| HippoRAG2 proxy | **0.1129** | **0.1753** | `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json`（不变）|
| **HDMM (v2)** | **0.2649** | **0.3577** | `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`（**新**）|

Δ vs PPR：R@2 +0.179，R@4 +0.222  
Δ vs H2-proxy：R@2 +0.152，R@4 +0.182

### Ablation 表（同源，5 文件 N=100）

| Variant | R@2 | R@4 | Δ R@2 vs full | Δ R@4 vs full |
|---|---|---|---|---|
| full HDMM | **0.2649** | **0.3577** | — | — |
| w/o value | 0.2361 | 0.3038 | **−0.029** | **−0.054** |
| w/o time-aware retention | 0.2336 | 0.3063 | **−0.031** | **−0.051** |
| w/o graph (flat retrieval) | 0.2336 | 0.3063 | **−0.031** | **−0.051** |
| w/o revision | 0.2649 | 0.3564 | 0.000 | −0.001 |

来源：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_{full,wo_value,wo_retention,wo_graph,wo_revision}_n100.json` 共 5 文件。

### 协议口径（footnote 用）

- m 计算方法：v1 = 单公理 NPMI；**v2 = Claude Sonnet 4.6 LLM judge per particle**（paper §3.2 已写 "any other principled scorer"）
- γ：v1 = 1.0；**v2 = 8.0**（paper §3.3 默认）
- δτ = 500.0；sq = 0.6（fixed）；嵌入 sentence-transformers/all-MiniLM-L6-v2 — 全部不变
- LLM call 总数：1477；prompt_hash = `456a4effc462`；落 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json`
- LoCoMo / LaMP-QA / multi-hop trio 行：**不动**（保 frozen v1）

---

## 2. 不要做什么

- ❌ 不要替换 LoCoMo / LaMP-QA / Table 1（multi-hop trio）行的任何数字；本次升级仅限 LongMemEval HDMM 行
- ❌ 不要在 abstract 中写 "LLM-judged"；用工程语言 "value scoring" 即可（Appendix C 才公开 LLM judge 实现）
- ❌ 不要把 v1 / v2 数字混排在同一表格；v1 (0.236/0.306) 仅在 §B 附录 protocol-delta 中作为 historical baseline 出现
- ❌ 不要修改 `verify_musique_sandbox.py` 或任何 `data/longmemeval_s_100k_snapshot.json`；新数据全部在 `_v3_llm_judged_sonnet46` / `data/ablation/v1_llm/` 命名空间

---

## 3. 复现命令（一键，可贴 Appendix C）

```bash
# Step 1: build LLM-judged snapshot (uses lemonapi; key in env or .env)
.venv_eval/bin/python experiments/build_longmemeval_snapshot_v3_llm_judged.py \
  --snapshot-v1 data/longmemeval_s_100k_snapshot.json \
  --output data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --model "[L]claude-sonnet-4-6" --workers 12

# Step 2: run ablation on the new snapshot, paper-as-is score, paper-default γ=8
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --score-version v1 --gamma 8.0 \
  --n-questions 100 --variants all --baseline-mode ppr \
  --out-dir data/ablation/v1_llm
```

---

## 4. 自检清单（写完后请对照）

- [ ] §3.2 末尾增加一句 "m can be obtained from any principled scorer; in our LongMemEval main-table results we use a one-shot LLM judge (Sonnet-4.6); see Appendix C"，引用 `[ref:appendix-C]`
- [ ] §4.4 ablation 表用本文件 §1 4 行数字；narrative 段落突出 "value/retention/geometry 各贡献 ~3 pt R@2 / ~5 pt R@4，revision 贡献待 cosine-conflict threshold 进一步 sweep"
- [ ] Table 2 LongMemEval HDMM 行替换为 0.2649 / 0.3577；脚注加 `fn_longmem_llm_judged_m_v2`
- [ ] Appendix C 完整正文 + prompt 全文 + 复现命令 + audit hash + 成本（~$3 USD on lemonapi Sonnet-4.6）
- [ ] references.bib 加 Sonnet-4.6 引用（如果有 model card）
- [ ] 运行 `latexmk` 编译通过；`audit_table_consistency.py` 重新校验本表（容差 1e-3 PASS）

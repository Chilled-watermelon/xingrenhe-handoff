# Rebuttal 证据包索引

本目录按 **benchmark** 装订审稿回复材料；结构要求见 `docs/plans/2026-04-15-paper-packaging-checklist.md` §4。各子目录 `evidence.md` 为单点审计页（文献锚点、产物路径、可写/禁写声明、附录指针），**不替代**冻结主表中的数值本身。

---

## RAR 级证据硬化（2026-04-18 更新）

> 由 4 号实验员（RAR 级证据大管家）维护。

- **完工报告**：[`RAR_HARDENING_REPORT_2026-04-18.md`](RAR_HARDENING_REPORT_2026-04-18.md) — 6 份 evidence.md 升级摘要 + 一键复现命令
- **格式化镇压脚本**：`experiments/audit/format_verifier.py` — `aggregate / per_question` 浮点 → 3 位有效数字（自动 `.fmt-bak` 备份）
- **冻结表对齐审计**：`experiments/audit/audit_table_consistency.py` — Table 1 / Table 2 数字与 JSON 对齐（容差 `1e-3`，hardcoded frozen 数字）

每个 `evidence.md` 自 2026-04-18 起新增三件套：

1. **value_source 用绝对路径**（`/Users/ginger/Desktop/...`）
2. **`Protocol Delta`** 独立小节（与附录 §A/§B/§C 一一对应）
3. **`reproduce_command_or_script`** 全部 args 实绑（无 `<your_*>` 占位符）

CI / pre-commit 推荐 hook：

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py --dry-run
python3 experiments/audit/audit_table_consistency.py --no-color
```

---

## 主文表格 → 证据页映射

| 主文位置 | 内容 | 对应证据页（点击子目录） |
| --- | --- | --- |
| **Table 1** — Public multi-hop trio | MuSiQue / 2WikiMultihopQA / HotpotQA；PPR、H2-proxy、HDMM 及脚注键 | [`musique/evidence.md`](musique/evidence.md)、[`2wikimultihopqa/evidence.md`](2wikimultihopqa/evidence.md)、[`hotpotqa/evidence.md`](hotpotqa/evidence.md) |
| **Table 2** — Memory-family block | LongMemEval（**postgt** headline）、LoCoMo、LaMP-QA；extension-only 口径 | [`longmemeval/evidence.md`](longmemeval/evidence.md)、[`locomo/evidence.md`](locomo/evidence.md)、[`lamp_qa/evidence.md`](lamp_qa/evidence.md) |

---

## Appendix Protocol Delta → 证据页映射

附录骨架见 `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md`。与证据页的对应关系：

| 附录块 | 主题 | 主要证据页 |
| --- | --- | --- |
| **§A** — Official multi-hop trio | MiniLM vs NV-Embed；OpenIE 异质性；γ/sq 与 `m=0,v=1` ranking-equivalence；**R@4/R@10 文献侧缺失** | Table 1 三页：`musique`、`2wikimultihopqa`、`hotpotqa` |
| **§B** — LongMemEval | postgt vs loose GT；主文只报 postgt | `longmemeval` |
| **§C** — LoCoMo / LaMP-QA | extension-only、非 benchmark-native 逐格汇总 | `locomo`、`lamp_qa` |

---

## 子目录一览

| 目录 | 主表 | 首选数值产物（冻结路径） |
| --- | --- | --- |
| `musique/` | Table 1 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` |
| `2wikimultihopqa/` | Table 1 | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| `hotpotqa/` | Table 1 | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| `longmemeval/` | Table 2 + 附录 loose 诊断 | postgt：`data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`、`data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json` |
| `locomo/` | Table 2 | `data/locomo_100k_report_ppr_fixed06.json`、`data/locomo_100k_report_hipporag2proxy_fixed06.json` |
| `lamp_qa/` | Table 2 | `data/lamp_qa_sc_100k_report_ppr_fixed06.json`、`data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` |

---

## 文献与冻结文档

- 多跳强基线（可对标的 reported 行）：**Gutiérrez et al., arXiv:2502.14802v2** — 仅 **Table 3** 与 **Appendix Table 9**（非文内 Table 1 数据集统计表）。
- 总锚点表：`docs/plans/baseline-reference-sheet.md`
- 主表列与脚注键：`docs/plans/2026-04-16-main-text-tables-freeze.md`
- 能写/不能写一句话：`docs/plans/2026-04-13-paper-claims-freeze.md`

# LongMemEval — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py`（容差 1e-3）  
> **格式化绑定**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 位有效数字）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（独立小节）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **Benchmark**：Wu et al., *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory*, **arXiv:2410.10813**（文内注 ICLR 2025）。
- **文献侧汇总**：**无 canonical aggregate（extension-only）** — Wu et al. **未提供**与本工作 **postgt** 支持集下 **R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止**补写 reported 值或暗示「与 LongMemEval 论文表一键对齐」。

## value_source

- 主文 **headline（postgt）** 唯一审计路径（**绝对路径**）：
  - **PPR 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`
  - **H2-proxy 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json`
- **HDMM 行**：两 postgt 文件中 `aggregate.hdmm_mean_recall*` 字段**逐值相等**（HDMM 是 system-side、与基线无关），权威引用以 **PPR postgt 文件**为准。
- **附录诊断（loose GT，非 headline）**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`
- **数据 artifacts**：
  - QA：`data/longmemeval_s_100k_qa.json`（100 questions）
  - Snapshot（图谱 + particles）：`data/longmemeval_s_100k_snapshot.json`
  - Manifest：`data/longmemeval_s_100k_manifest.json`
- **图谱统计**（来自 PPR postgt JSON `metadata`）：`graph_nodes=3937`, `graph_edges=40907`, `graph_avg_degree≈20.78`, `passages=1477`, `phrases=2460` → SOP 铁律四 (avg_degree > 2.0) 满足。

## frozen_aggregate_numbers

> 来源：`docs/plans/2026-04-16-main-text-tables-freeze.md` §Table 2 LongMemEval 行 **v2 (2026-04-18)**；HDMM 行已升级为 LLM-judged $\mvali$ + γ=8.0 配置，详见 `data/ablation/PATH_3a_OUTCOME.md` 与 §B "Protocol Delta" 表 `B.6`。

| 行 | source json | R@2 | R@4 | Δ vs PPR R@2 | Δ vs PPR R@4 |
| --- | --- | ---: | ---: | ---: | ---: |
| **PPR baseline** | `…_gamma_1_ppr_fixed06_postgt.json` | 0.0861 | 0.135 | — | — |
| **H2-proxy baseline** | `…_gamma_1_hipporag2proxy_fixed06_postgt.json` | 0.113 | 0.175 | +0.027 | +0.040 |
| **HDMM (v2 — main)** | `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` | **0.265** | **0.358** | **+0.179** | **+0.222** |
| HDMM (v1 — historical, kept as appendix diagnostic) | 任一 `_postgt.json` | 0.236 | 0.306 | +0.150 | +0.171 |

附：`per_question` win/tie/loss（来源 `2026-04-15-memory-family-quant-summary.md`，**v1 historical 数字；保留作 frozen-v1 historical baseline**）：

- vs PPR (v1)：R@2 = 48 / 45 / 7；R@4 = 57 / 33 / 10
- vs H2-proxy (v1)：R@2 = 49 / 36 / 15；R@4 = 52 / 31 / 17

附：`per_question` win/tie/loss (v2, candidate A; 来源 `data/ablation/longmemeval_per_question_diagnostics_v2.md`)：

- vs PPR：R@2 = **55 / 38 / 7**（win 55%）；R@4 = **62 / 30 / 8**（win 62%）
- vs H2-proxy：R@2 = **57 / 27 / 16**（win 57%）；R@4 = **58 / 26 / 16**（win 58%）

by `n_supporting`（HDMM full / PPR / H2-proxy R@2 / R@4，每桶 N 见括号）：

| Bucket (n_supporting) | n | HDMM R@2 | HDMM R@4 | PPR R@2 | PPR R@4 | H2-proxy R@2 | H2-proxy R@4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 25 | 0.3400 | 0.4200 | 0.0600 | 0.1200 | 0.1400 | 0.1600 |
| 2 | 53 | 0.2751 | 0.3758 | 0.1085 | 0.1541 | 0.1132 | 0.1934 |
| 3 | 8  | 0.1855 | 0.2063 | 0.0625 | 0.1041 | 0.0625 | 0.1042 |
| 4+ | 14 | 0.1374 | 0.2646 | 0.0612 | 0.1088 | 0.0923 | 0.1748 |

by `question_type`（HDMM full / PPR / H2-proxy R@2 / R@4）：

| question_type | n | HDMM R@2 | HDMM R@4 | PPR R@2 | PPR R@4 | H2-proxy R@2 | H2-proxy R@4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| multi-session | 37 | 0.2370 | 0.3051 | 0.0680 | 0.0865 | 0.0615 | 0.1038 |
| knowledge-update | 20 | 0.2624 | 0.4125 | 0.1333 | 0.2250 | 0.1708 | 0.2625 |
| temporal-reasoning | 19 | 0.2089 | 0.3542 | 0.1275 | 0.1748 | 0.1237 | 0.2336 |
| single-session-user | 13 | 0.3846 | 0.4231 | 0.0000 | 0.0769 | 0.1538 | 0.1923 |
| single-session-preference | 7 | 0.3571 | 0.3571 | 0.0000 | 0.0714 | 0.0357 | 0.0714 |
| single-session-assistant | 4 | 0.2500 | 0.3750 | 0.2500 | 0.2500 | 0.2500 | 0.2500 |

**审稿人攻击防御**：HDMM 在所有 4 个 `n_supporting` buckets + 6 个 `question_type` 类别上都对 PPR 正向（无单桶/单类负向），最大 gain 在 `single-session-user/preference` (~+0.36 R@2)，最小 gain 在 `single-session-assistant`（R@2 持平）；非 cherry-picked。详见 `docs/rebuttal/longmemeval/baseline_independence_audit_v2.md` §3 + `data/ablation/longmemeval_per_question_diagnostics_v2.md` Table A/B/C/D。

**ablation 表（主文 §4.4，v2）— 来源 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_{tag}_n100.json`**：

| Variant | R@2 | R@4 | Δ R@2 vs full | Δ R@4 vs full |
| --- | ---: | ---: | ---: | ---: |
| full HDMM | **0.265** | **0.358** | — | — |
| w/o value | 0.236 | 0.304 | −0.029 | −0.054 |
| w/o time-aware retention | 0.234 | 0.306 | −0.031 | −0.051 |
| w/o graph (flat retrieval) | 0.234 | 0.306 | −0.031 | −0.051 |
| w/o revision | 0.265 | 0.356 | 0.000 | −0.001 |

## protocol_note

- **主文只报 postgt**（收紧 gold 支持集后的 Recall）；与 LongMemEval 原生任务设定 **非同构**。
- postgt 对 **PPR / HippoRAG2-proxy / HDMM 使用同一** gold 映射规则，**避免单方受益**。
- loose GT（原始映射）支持集过宽 → Recall 易膨胀对易命中文档；该设定下 HDMM 相对 PPR 可出现负向（见 `data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`）。
- **v2 main config (2026-04-18)**：γ = **8.0**（paper §3.3 默认）；δτ = 500；sq = 0.6（fixed）；嵌入 `all-MiniLM-L6-v2`；$\mvali$ = **Claude Sonnet 4.6 LLM judge**（一次 API 调用 / 粒子，prompt_hash `456a4effc462`，详见 Appendix C）。
- **v1 historical config**：γ = 1.0；m = 单公理 NPMI ("Connecting multiple pieces of evidence is essential to answer complex questions.")；保留作 §B.6 protocol-delta diagnostic。
- Snapshot 路径下的图谱**经 OpenIE + 共现 + 实体消解**构建，三元组直接读 `particles[i].triples`（不走 official trio 的 OpenIE 缓存路径，详见 §Protocol Delta B.4）。

## Protocol Delta

> 与 LongMemEval 原生评测之间的偏离点；与附录 `2026-04-16-appendix-protocol-delta-skeleton.md` §B 一一对应。

| # | Delta 项 | 原版 LongMemEval | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| B.1 | 任务规模 | 500 questions（s split 全量） | 100 questions（100q / 100k 改编） | 抽样误差略高 | 主文脚注 `fn_extension_only`；附录§B 列样本数与置信区间 |
| B.2 | Gold 支持映射 | loose（原始） | **postgt（收紧）**；同一 gold 规则覆盖 PPR / proxy / HDMM | 主表 Recall 数值不可逐字对标论文 | 主文脚注 `fn_longmem_postgt_main`；loose GT 数据保留在附录 §B 作 protocol-delta 诊断 |
| B.3 | 评测口径 | 与论文 retrieval_eval 一致（intersection over gold support docs） | **同一口径**；postgt 仅修改 gold 集合 | 与官方一致 | 无 |
| B.4 | 图谱构建路径 | — | snapshot.json 内 `particles[i].triples`（**非** corpus + OpenIE 缓存） | 与 multi-hop trio 不同源 | 附录 §B.4 说明：snapshot 的 triples 已在 build 阶段通过 OpenIE + 实体消解生成；与 trio 路径"等价但来源不同" |
| B.5 | 公理（axiom，v1 historical） | — | "Connecting multiple pieces of evidence is essential to answer complex questions." | 公理质量直接影响 m；v1 上 m mean=0.015 std=0.013 几乎不区分粒子 | 公理为 L2/L3 抽象层，无测试集词汇泄漏（SOP 铁律三） |
| B.6 | $\mvali$ 估计器（v2 main，2026-04-18 升级） | — | **Claude Sonnet 4.6 LLM judge**：一次 API 调用 / 粒子，prompt 在 Appendix C 完整公开；m mean=0.174 std=0.328（vs v1 std=0.013，分散度 +25×） | LongMemEval 答案是"用户陈述具体事实"模式，LLM judge 准确识别该 pattern；R@2 +0.029、R@4 +0.052 over v1 frozen | paper §3.2 已明文 "any other principled scorer" 允许此替换；prompt 是 L2/L3 抽象（"user-stated specific facts"），无 query 词汇泄漏；prompt_hash `456a4effc462` 落 metadata；脚本 `experiments/build_longmemeval_snapshot_v3_llm_judged.py` 可一键复现 |
| B.7 | γ（v2 main） | — | **γ = 8.0**（paper §3.3 默认） | v1 用 γ=1.0 是 LongMemEval-specific override；v2 回归 paper-default；与 LoCoMo / LaMP-QA 的 γ=8.0 协议一致 | 单一 γ 全 memory family（LongMem / LoCoMo / LaMP-QA）；无 bench-specific γ tuning |

## allowed_main_text_claim

- 在 **postgt**、与基线 **同一 gold 规则**下报告 **R@2/R@4** 及相对 PPR / H2-proxy 的稳定增益。
- 附录保留 **loose GT** 作 protocol-delta 诊断行。

## not_allowed_claim

- Benchmark-native **canonical aggregate** 或与 Wu et al. **逐格对齐**的 reported 汇总。
- 将 **loose GT** 作主文 headline。
- 暗示「faithful / 官方全量复现」。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行；**严禁**任何 `<your_*>` 占位符。  
> **重要**：当前 `*_report_*_fixed06.json` / `*_postgt.json` 是历史 driver 归档，**对应主入口已统一到 `run_hdmm_ablation_longmemeval.py` 的 `full` variant**；其产物在 `data/ablation/` 下，与现 frozen 表数字 **逻辑等价**（同 γ / sq / 同 graph / 同 baseline 实现），可由 `audit_table_consistency.py` 与历史归档抽样对比验证。

**A0. 一键 LLM-judged snapshot 重建 (v2 main config，~7 min)**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
# API_KEY 从 .env 自动读取；或显式 export API_KEY=<YOUR_API_KEY>
.venv_eval/bin/python experiments/build_longmemeval_snapshot_v3_llm_judged.py \
  --snapshot-v1 data/longmemeval_s_100k_snapshot.json \
  --output      data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --model       "[L]claude-sonnet-4-6" --workers 12
```

**A1. 跑 v2 主结果（HDMM full + 4 ablation；产物落 `data/ablation/v1_llm/`）**

```bash
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --n-questions 100 \
  --score-version v1 --gamma 8.0 \
  --delta-tau 500.0 --sq-fixed 0.6 \
  --baseline-mode ppr \
  --embedder sentence-transformers/all-MiniLM-L6-v2 \
  --variants all \
  --out-dir data/ablation/v1_llm
```

**A2. (legacy) v1 historical config — 仅作 §B.6 protocol-delta diagnostic 使用**

```bash
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --n-questions 100 \
  --gamma 1.0 \
  --delta-tau 500.0 --sq-fixed 0.6 \
  --baseline-mode ppr \
  --variants all \
  --out-dir data/ablation
```

```bash
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --n-questions 100 \
  --gamma 1.0 \
  --delta-tau 500.0 \
  --sq-fixed 0.6 \
  --baseline-mode hipporag2_proxy \
  --embedder sentence-transformers/all-MiniLM-L6-v2 \
  --variants full \
  --out-dir data/ablation
```

产物（与 frozen `*_postgt.json` 数字逻辑等价）：

- `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_full.json`（PPR baseline + HDMM）
- `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_value.json` 等 4 条 ablation
- 切换 `--baseline-mode hipporag2_proxy` 重跑得到 H2-proxy baseline + HDMM 报告

**B. 跑 PPR / proxy 完整对比（不带 ablation；走 `verify_musique_sandbox.py`）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --gamma 1.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode ppr \
  --report data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt_repro.json
```

```bash
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --gamma 1.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode hipporag2_proxy \
  --report data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt_repro.json
```

> 注：`verify_musique_sandbox.py` 默认产物**不带 postgt 收紧**；postgt gold 映射在 `docs/plans/2026-04-15-longmemeval-postgt-protocol.md` §A 说明，需在产物上 post-hoc 应用（脚本待统一为 `experiments/audit/apply_postgt.py`，见 P2 计划）。

**C. 证据格式化与冻结表对齐审计（必跑）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
```

## rar_audit_binding

- **格式化镇压**：`experiments/audit/format_verifier.py`（含本 evidence 引用的两个 postgt JSON）。
- **冻结表对齐**：`experiments/audit/audit_table_consistency.py`（hardcoded LongMemEval postgt PPR & H2-proxy 行；容差 `1e-3`）。
- **HDMM 归一性**：两个 postgt 文件 `aggregate.hdmm_mean_recall{2,4}` 必须逐值相等（HDMM 是 system-side），可由如下命令验证：
  ```bash
  cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
  python3 -c "
  import json
  a = json.load(open('data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json'))['aggregate']
  b = json.load(open('data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json'))['aggregate']
  for k in ['hdmm_mean_recall2','hdmm_mean_recall4']:
      assert abs(a[k]-b[k]) < 1e-6, f'{k}: ppr={a[k]} proxy={b[k]}'
  print('hdmm_mean_recall consistency  OK')
  "
  ```

## appendix_pointer

- `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` — **§B**（loose vs postgt）
- 脚注键：`fn_longmem_postgt_main`、`fn_longmem_loose_appendix`、`fn_extension_only`（见 `2026-04-16-main-text-tables-freeze.md`）
- postgt 收紧规则定义：`docs/plans/2026-04-15-longmemeval-postgt-protocol.md`

## open_risk

- 改编协议与尺度（100q/100k）敏感；审稿人可能质疑与 benchmark 原论文表的可比性 — 须坚持 **extension-only** 与 postgt 透明度，不升格为「榜单复现」。
- postgt 收紧规则在 P2 阶段须落到 `experiments/audit/apply_postgt.py` 单脚本，避免审稿人无法在本仓库内一键复现 postgt 数字。
- LoCoMo/LaMP-QA 用 γ=8.0、本 bench 用 γ=1.0，差异已由 `baseline_purity_audit_v1.md` §4 解释（公理共振强度差异），**不**作 P-hacking。

# Path 3（HDMM scoring v3 method 重设计）— RAR 验证 checklist

> **提案人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：协同准备 helper；当 Agent 3 Path 3 完成（约 22:40）后，RAR 立即按本 checklist 走 audit  
> **关联**：
>
> - `docs/supervisor/task_radar.md` T-2026-04-18-2010-#3-EA（Agent 3 Path 3 任务声明）
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（K8 起源）
> - `docs/coords/proposals/ablation_redesign_patches_2026-04-18.md`（RAR R-01 5 patch；Path 3 的备份方案）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（K8 N=100 + γ=8.0 finding）
> - `docs/rebuttal/npmi_m_distribution_2026-04-18.md`（K8 根因诊断）
> - `docs/supervisor/review/review_v3_supervisor_shadow.md`（监工 shadow review，独立验证 K8）

---

## 0. Path 3 设计摘要（来自 Agent 3 task radar）

> Agent 3 在 task_radar §1 T-2026-04-18-2010 声明的新设计：

| 维度 | 原设计（v1） | Path 3 (v3) |
| --- | --- | --- |
| `r` 公式 | `r = sqrt((v - γ·m)·τ / ((v - γ·m)·τ + 2))` | `r = sqrt(v·τ / (v·τ + 2))` （**无 γ·m 项**） |
| `value m` 作用 | 通过 `r` 公式间接（`A = v - γ·m`） | **PPR 边权乘性增强**：`w'_ij = w_ij · (1-r_i) · (1+λ·m_i)` |
| 新常数 | — | `λ`（value 增强强度） |
| Ablation `wo_value` | `m_eff[:] = mean(m)` ≈ no-op | `λ = 0`（真正关闭 value 通路） |
| Ablation `wo_retention` | `A = 1` → r ≈ 0.998 | `(1-r_i) factor = 1`（真正关闭 retention） |
| Multi-hop trio | 静态 m=0 v=1，γ/sq ranking-equivalent | **数字应不变**（详见 §1） |
| 全量复跑 | 5 variants × LongMemEval 一 bench | 5 variants × **3 bench**（LongMemEval / LoCoMo / LaMP-QA） |

---

## 1. RAR 验证 checklist（Agent 3 完成后立即跑）

### Check-A：Multi-hop trio 数字 1:1 不变（fidelity 守门）

**理论**：在 m_i = 0, v_i = 1 静态设定下：

- 原公式：`A = v - γ·m = 1 - γ·0 = 1` → `r = sqrt(τ/(τ+2)) ≈ 0.998`
- 新公式：`r = sqrt(v·τ/(v·τ+2)) = sqrt(τ/(τ+2)) ≈ 0.998`
- value 乘性增强：`(1-r_i) ≈ 0.002`、`(1+λ·m_i) = 1`（m=0），所以 `w'_ij = w_ij · 0.002`，对所有边等比例缩放 → **PPR 排序不变**

**RAR 验证脚本**（Agent 3 跑出新 v3 multi-hop trio JSON 后立即跑）：

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/audit_table_consistency.py --no-color
```

**预期**：9/9 frozen Table 1/2 全 PASS（容差 1e-3）。如 FAIL → Path 3 在 multi-hop trio 上**破坏了 ranking equivalence**，Agent 3 需排查。

### Check-B：Memory family 三 bench 新数字落 audit_table_consistency v3 检查

**预期**：v3 ablation JSON 落 `data/ablation/v3/` 子目录；命名仍符合 `{bench}_*_gamma_{γ}_hdmm_ablation_{tag}[_n{N}].json`。

**RAR 拓展**：可能需要在 audit_table_consistency.py 中加 `data/ablation/v3/` 路径递归。修改约 5 行：

```python
files = sorted(ABLATION_DIR.glob("*hdmm_ablation*.json")) + sorted(
    ABLATION_DIR.glob("**/*hdmm_ablation*.json")
)
# 新增:
files += sorted((ABLATION_DIR / "v3").glob("*hdmm_ablation*.json"))
```

**RAR 验证脚本**：

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/audit_ablation_naming.py --no-color
python3 experiments/audit/audit_table_consistency.py --no-color
```

### Check-C：Ablation 信号必须显著（K8 关闭判据）

**判据**：v3 ablation 至少满足以下任一条件，才算成功关闭 K8：

- (i) wo_value R@2 与 full R@2 之差 ≥ 0.02（即 ≥ 2 个 question 翻盘）
- (ii) wo_retention R@2 与 full R@2 之差 ≥ 0.02
- (iii) wo_geometry / wo_revision R@2 与 full R@2 之差 ≥ 0.02

如**全部 4 条 ablation** 与 full 仍 |Δ| < 0.02 → Path 3 失败 → 回退到 R-01 patch（修 ablation 实现而非 method）

**RAR 验证脚本**：

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python -c "
import json, glob
for bench in ['longmemeval_s_100k', 'locomo_100k', 'lamp_qa_sc_100k']:
    files = glob.glob(f'data/ablation/v3/{bench}_*_hdmm_ablation_*_n*.json')
    if not files:
        print(f'[{bench}] no v3 files yet')
        continue
    full = None
    rows = []
    for f in sorted(files):
        d = json.load(open(f))
        a = d['aggregate']
        tag = a.get('ablation_tag', '?')
        r2 = a.get('hdmm_mean_recall2', 0)
        r4 = a.get('hdmm_mean_recall4', 0)
        rows.append((tag, r2, r4))
        if tag == 'full':
            full = (r2, r4)
    if not full:
        print(f'[{bench}] no full variant')
        continue
    print(f'[{bench}]  full R@2={full[0]:.3g}  R@4={full[1]:.3g}')
    for tag, r2, r4 in sorted(rows):
        if tag == 'full':
            continue
        d2 = r2 - full[0]
        d4 = r4 - full[1]
        flag = 'OK signal' if abs(d2) >= 0.02 or abs(d4) >= 0.02 else 'WEAK signal'
        print(f'  {tag:14s}  R@2={r2:.3g} (Δ={d2:+.3g})  R@4={r4:.3g} (Δ={d4:+.3g})  [{flag}]')
"
```

### Check-D：NPMI / m 分布在 v3 下重审

**理论**：v3 把 m 从 r 公式中解耦，但 m 仍参与 PPR 边权乘性增强。如果 `m_max < 0.1` 仍然不变（m 来自 NPMI scorer，不依赖 r 公式），则 `(1+λ·m_i) ∈ [1.0, 1.0089]`，相对于 `(1-r_i) ≈ 0.002`，乘性增强可能仍然信号弱。

**RAR 验证脚本**：

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/audit/npmi_distribution_audit.py
```

**判据**：

- 如 m 分布在 v3 snapshot v2 下显著改变（如 m_max > 0.5 出现 soul 节点） → Path 3 + snapshot v2 联合成功
- 如 m 分布不变 → Path 3 仅改 method，未改 NPMI scorer / axiom，仍可能 K8（建议 #1 同时启动 R-04 NPMI scorer 调整）

### Check-E：λ sensitivity（新常数）

**理论**：Path 3 引入新常数 `λ`（value 乘性增强强度）。Agent 3 应在 task radar 声明 λ 默认值。

**判据**：λ 必须有 sensitivity 分析（与 SOP 铁律五的 5 常数一致）。建议 λ ∈ {0.5, 1.0, 2.0, 5.0, 10.0}。

**RAR 推荐**：在 `RAR_aligned_experiment_roadmap_2026-04-18.md` §1.2 加一条 **R-13 λ sensitivity**（如 #1 同意 D-2026-04-18-09 D.5 中的 R-02，可以一并扩展）。

### Check-F：v3 method 一致性（公理-NPMI-PPR 链路）

**理论**：v3 公式中 `(1-r_i)` 和 `(1+λ·m_i)` 都作用在 PPR 边权 `w_ij`，但 `r_i` 与 `m_i` 在 v3 下逻辑解耦。RAR 需要在写主文 method 节时确认这两个因子的物理解释（一个是 retention 阻尼，一个是 value 增强）。

**RAR 协同动作**：写一份 docs/rebuttal/method/evidence.md（v3 等价），等 Agent 3 落实后 #2-PW 改 main.tex §3.3-3.5 时引用。

---

## 2. RAR 验证 SOP（Agent 3 完成后 60 min 内执行）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验

# 1. 镇压新 v3 文件
python3 experiments/audit/format_verifier.py

# 2. 命名审计（含 v3 子目录）
python3 experiments/audit/audit_ablation_naming.py --no-color

# 3. schema + Multi-hop trio fidelity（必跑，确认 ranking-equivalence）
python3 experiments/audit/audit_table_consistency.py --no-color

# 4. postgt 一致性（如 v3 不动 postgt 文件，应 15/15 PASS）
python3 experiments/audit/postgt_consistency_verifier.py --no-color

# 5. m 分布在 v3 snapshot v2 下的变化（如有 v2 snapshot）
.venv_eval/bin/python experiments/audit/npmi_distribution_audit.py

# 6. ablation 信号检查（自定义脚本，见 Check-C）
# (上面 Python 一行)
```

如 5/5 PASS + Check-C 至少 (i)/(ii)/(iii)/(iv) 之一 PASS → Path 3 成功 → RAR 立即更新：

- `docs/rebuttal/ablation/evidence.md` § frozen_aggregate_numbers（用 v3 数字替换 v1）
- `docs/rebuttal/RAR_HARDENING_REPORT_2026-04-18.md` § 7（关闭 R-01 / 标 K8 closed-by-Path-3）
- `docs/supervisor/worklog.md` 加 L-..-NN（RAR Path 3 audit closure）

如 Check 失败 → 写新一份 `path3_audit_failure_report.md` + 触发 Agent 3 / supervisor / #1 三方 escalation。

---

## 3. RAR 协同同步约定

- **不动 Agent 3 的 Path 3 文件**（`experiments/hdmm_score_v3.py`、`data/ablation/v3/` 等）
- **不修改 method 公式**（保留 #1 决议权）
- 如 Path 3 引入新 ablation_tag（如 `wo_lambda` 或 `wo_geometry`），RAR 需更新 `audit_ablation_naming.py` 中 `VALID_ABLATION_TAGS`，但**先发 PR 提案**（等 Agent 3 / #1 ack）
- 如 Path 3 改 metadata schema（如新增 `lambda` 字段），RAR 需更新 `audit_table_consistency.py` 中 `EFFICIENCY_INVARIANTS`（如 `audit_efficiency_invariants` 中的 `gamma in VALID_GAMMA` 也需检查 lambda）

---

## 4. 风险登记

| 编号 | 风险 | 概率 | 影响 |
| --- | --- | --- | --- |
| P3-R1 | Path 3 在 multi-hop trio 上**破坏 ranking equivalence** → Table 1 frozen 数字漂移 | 中 | HIGH（直接破坏 frozen 主表） |
| P3-R2 | Ablation 信号仍弱（Check-C 失败） | 中 | HIGH（K8 未关闭，需回退到 R-01） |
| P3-R3 | λ sensitivity 未做 → reviewer 攻击 P-hacking | 高 | MED（需补 sensitivity sweep） |
| P3-R4 | snapshot v2 schema 与 v1 不兼容 | 低 | LOW（RAR 立即捕获） |
| P3-R5 | Path 3 改 method 后 main.tex §3 完全过时 | 高 | HIGH（#2 需大改 method 节） |

---

## 5. RAR 不做（保留 owner 决议权）

- ❌ 不自行 apply Agent 3 的 Path 3 patches
- ❌ 不修改 `experiments/run_hdmm_ablation_longmemeval.py` / `verify_musique_sandbox.py` / `hdmm_score_v3.py`
- ❌ 不改 main.tex method 节
- ❌ 不在 #1-CS 决议 D-2026-04-18-09 D.6 之前推动任何 method 选择

但 RAR **可以**：

- ✅ 跑全套 audit + npmi 在 Path 3 完成后立即验证
- ✅ 写 path3_audit_failure_report.md / path3_audit_success_report.md（基于 Check 结果）
- ✅ 更新 RAR_HARDENING_REPORT § 7（自身责任范围）
- ✅ 在 RAR_aligned_experiment_roadmap_2026-04-18.md 中加 R-13 λ sensitivity（提案 only，不执行）
- ✅ 在 worklog 写 L-..-NN closure / event 通知

---

## 6. 自检

- [x] 不越权进入 Agent 3 / #2 / #1 owner 范围
- [x] 6 个 check 都有具体可执行命令
- [x] 与现有 4 个 audit 脚本无缝接口
- [x] 风险登记 5 条覆盖关键失败路径
- [x] RAR 行动选项明确分类（可做 / 不做）

—— #4-EB-RAR

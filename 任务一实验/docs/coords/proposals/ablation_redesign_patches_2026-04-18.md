# RAR R-01 — Ablation Redesign Patches（Agent 3 方案 A 5 个 patch 草案）

> **生成器**：`experiments/audit/ablation_redesign_spec.py`
> **类别**：spec only；**不**自动应用 patch；执行权归 Agent 3 / 监工 / #1-CS
> **目标文件**：`experiments/run_hdmm_ablation_longmemeval.py`
> **关联**：
>
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 escalation）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR N=100 + γ=8.0 补强）
> - `docs/rebuttal/npmi_m_distribution_2026-04-18.md`（RAR npmi 根因诊断）
> - `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md`（R-01）

## 0. TL;DR

5 个 patch 按 "硬剥离" 严重度排序：A1 (m=0) → A2 (r=1) → A3 (rename to ablate_geometry) → A4 (revision_tau=0.5) → A5 (NEW ablate_axiom)。
实施后预期：原 ablation 表上 5-tag 5 行间 max |Δ| 从 0.002 升到 ≥ 0.05，
为 K1 + K6 + K8 三重 reviewer 攻击提供实证防线。

---

## patch-A1：ablate_value: m_eff[:] = 0.0 (instead of mean(m))

- **target file**: `experiments/run_hdmm_ablation_longmemeval.py`
- **target function**: `compute_r_array`
- **approx line range**: 120-130
- **risk**: LOW — 仅修改 ablate_value 分支，不影响 full / 其他 ablation

### before
```python
    m_eff = m.copy()
    if cfg.ablate_value:
        m_eff[:] = float(m.mean()) if m.size else 0.0
```

### after
```python
    m_eff = m.copy()
    if cfg.ablate_value:
        # RAR R-01 patch-A1 (2026-04-18): hard zero, not mean.
        # mean(m) ≈ median(m) on memory-family snapshots
        # (npmi_distribution_audit.py: |Δ| < 0.005), so the
        # original mean(m) line is effectively a no-op.
        m_eff[:] = 0.0
```

### rationale

Agent 3 escalation_002 §4 + RAR npmi_distribution_audit.py 联合证据：
在 longmemeval / locomo / lamp_qa 三个 snapshot 上 |mean(m)-median(m)| < 0.005,
原 ablate_value 拉到 mean(m) 与不拉等价。改为 m_eff[:] = 0.0 真正消除 value 通路。

### expected effect

ablate_value R@2 应当显著低于 full（如 LongMemEval gold 的 NPMI 抽出 m_max=0.089 节点）；
若仍然与 full 相等 → 说明 value mechanism 在主 bench 上不只是 ablate 失效，而是从根本上不起作用。

---

## patch-A2：ablate_retention: r = 1.0 (drift to boundary), not A = 1

- **target file**: `experiments/run_hdmm_ablation_longmemeval.py`
- **target function**: `compute_r_array`
- **approx line range**: 120-130
- **risk**: MED — 改变 r 的 dtype / 大小，需确认下游 hdmm_distance 接受 r=1 不会触发数值问题

### before
```python
    if cfg.ablate_retention:
        # Paper §3.3: "w/o time-aware retention sets A_i ≡ 1"
        A = np.ones_like(v)
    else:
        A = np.maximum(eps, v - gamma * m_eff)

    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
    return r
```

### after
```python
    if cfg.ablate_retention:
        # RAR R-01 patch-A2 (2026-04-18): hard drift to boundary.
        # Original A = 1 still leaves r = sqrt(τ/(τ+2)) ≈ 0.997
        # at τ=500, which is barely distinguishable from r=1.
        return np.ones_like(v)
    A = np.maximum(eps, v - gamma * m_eff)
    r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
    return r
```

### rationale

review_v2 K8 (RAR ablation_findings §2)：γ=1.0 下 wo_retention R@2 = 0.234, full R@2 = 0.236, |Δ| = 0.002。原 A=1 设置下 r ≈ 0.997，与 full r 几乎一致 → ablate_retention 实际上只是把 r 微调一点点，不是真正去掉 retention。

### expected effect

ablate_retention 后 r 严格 = 1，所有 particle 漂到 Poincaré 边界，(1-r) 因子彻底失效；R@2 应当显著低于 full（理论预测应跌到接近 baseline_recall 水平）。

---

## patch-A3：ablate_geometry (rename from ablate_graph): skip arccosh, use cosine

- **target file**: `experiments/run_hdmm_ablation_longmemeval.py`
- **target function**: `hdmm_rank_ablated`
- **approx line range**: 180-220
- **risk**: LOW — 仅重命名 + 加注释；不改数字

### before
```python
    if cfg.ablate_graph:
        # flat retrieval: 完全旁路 Poincaré + graph; HDMM 列 = 纯 cosine
        cos = (q_emb @ pass_emb.T).reshape(-1)
        order = np.argsort(-cos)
        return [(passage_ids[i], float(-cos[i])) for i in order]
```

### after
```python
    if cfg.ablate_graph:
        # RAR R-01 patch-A3 (2026-04-18): renamed semantic from
        # 'ablate_graph' to 'ablate_geometry'. On memory-family
        # bench (snapshot.particles[i].triples=[] for 4-26%), graph
        # PPR is not the bottleneck; the geometry component
        # (Poincaré arccosh) is. Falling back to cosine isolates
        # the geometry contribution.
        cos = (q_emb @ pass_emb.T).reshape(-1)
        order = np.argsort(-cos)
        return [(passage_ids[i], float(-cos[i])) for i in order]
```

### rationale

RAR npmi_distribution_audit.py：LongMemEval 25.7%、LaMP-QA 13.7% 的 particles triples=[]。"graph PPR" 在大量节点上根本未启用，所以 ablate_graph 不能反映 graph 贡献，反映的是 geometry 贡献。重命名 + 文档化为 ablate_geometry 让 reviewer 理解。

### expected effect

ablation 表中 ablate_graph 列改名为 ablate_geometry，但数字不变；K8.5 reviewer 攻击 "graph PPR 在 LongMemEval 上根本未启用" 自动转化为方法学披露。

---

## patch-A4：ablate_revision: REVISION_TAU_CONFLICT = 0.5 (always trigger), not 0.85

- **target file**: `experiments/run_hdmm_ablation_longmemeval.py`
- **target function**: `module-level constant`
- **approx line range**: 63-67
- **risk**: MED — 引入新 CLI 参数 revision_mode；需要更新 add_ablation_args + main()

### before
```python
REVISION_TAU_CONFLICT = 0.85   # cos 相似度阈值
REVISION_V_BOOST = 1.5         # 旧粒子 v 提升倍数 (clip ≤ 1.0)
```

### after
```python
# RAR R-01 patch-A4 (2026-04-18): provide two regimes for ablation.
# 0.85 is the deployed default; 0.5 is for ablation 'always-trigger'
# stress test (K8.7 / Tier C #21).
REVISION_TAU_CONFLICT = 0.85   # deployed (rarely triggers on LongMemEval)
REVISION_TAU_CONFLICT_STRESS = 0.5  # for ablate_revision stress mode
REVISION_V_BOOST = 1.5         # 旧粒子 v 提升倍数 (clip ≤ 1.0)
```

### downstream change

在 hdmm_rank_ablated() 中：当 cfg.ablate_revision is False 但传入新参数
args.revision_mode=='stress' 时，使用 REVISION_TAU_CONFLICT_STRESS。
严格的 ablate_revision (skip revision step) 行为不变。

### rationale

Agent 3 escalation_002 §4：cos > 0.85 在 LongMemEval 几乎不触发；改为 0.5 让 revision 必触发，对照 full 看 revision 的真实贡献。

### expected effect

新跑 4 行 ablation：
  full(0.85) vs full(0.5) → 看 revision 在 always-trigger 时的真实贡献
  full(0.85) vs ablate_revision → 看 revision 在 rarely-trigger 时的贡献（即当前数据）

---

## patch-A5：(NEW) ablate_axiom: m_i = 0 + axiom embedding zero-out

- **target file**: `experiments/run_hdmm_ablation_longmemeval.py`
- **target function**: `AblationConfig + add_ablation_args + run_one_variant`
- **approx line range**: 73-100 + 240-280
- **risk**: MED — 新增 ablation tag，需更新 VALID_ABLATION_TAGS in audit_table_consistency.py

### before
```python
(see AblationConfig and add_ablation_args)
```

### after
```python
@dataclass(frozen=True)
class AblationConfig:
    ablate_value:     bool = False
    ablate_retention: bool = False
    ablate_graph:     bool = False
    ablate_revision:  bool = False
    ablate_axiom:     bool = False  # RAR R-01 patch-A5 (2026-04-18)
    
    def tag(self) -> str:
        ...

def add_ablation_args(p):
    g.add_argument('--ablate-axiom', action='store_true',
                   help='RAR R-01 patch-A5: m=0 + axiom embedding zero-out '
                        '(stronger value-off than ablate_value)')

# In run_one_variant():
if cfg.ablate_axiom:
    m_arr[:] = 0.0
    args.axiom = ''  # disables NPMI scoring upstream
```

### rationale

patch-A1 已经把 m_eff = 0；patch-A5 进一步在 axiom embedding 层 zero-out，完全消除 value 通路（包括 NPMI scorer 计算时的 axiom anchor）。为论文 §3.2 value 机制提供更激进的 ablation evidence。

### expected effect

新增 1 列 ablate_axiom；如果 ablate_axiom R@2 显著低于 ablate_value，说明 NPMI scorer 在 axiom anchor 上仍有残余信号；如果 ablate_axiom ≈ ablate_value → 说明 m_i 已完全 dominate value 通路。

---

## Total work estimate

- A1 + A2 + A3：共 ~30 LOC patch；< 30 min 编辑 + 单元测试
- A4 + A5：共 ~50 LOC patch；< 1 h 编辑 + 单元测试
- 5 个 patch 全部应用后：跑 `python experiments/run_hdmm_ablation_longmemeval.py --variants all` 重新生成 5 个 ablation JSON（约 16 min on Agent 3's PID 35717-class hardware）

## RAR 不做

- ❌ 不自行 apply 任何 patch（保留 Agent 3 / 监工 owner 范围）
- ❌ 不修改 frozen 脚本（SOP 守门规则）
- ❌ 不发起新实验（保留 #1-CS 决议权）

## 自检

- [x] 5 个 patch 都有清晰的 before / after / rationale / risk
- [x] 不改 main.tex / 不改 Table 4
- [x] 与 npmi_distribution_audit.py 报告 + Agent 3 escalation 一致
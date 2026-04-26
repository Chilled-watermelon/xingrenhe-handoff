# H-6 ｜ LoCoMo + LaMP-QA v3-LLM 拓展启动 helper（2026-04-18）

> **撰写人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：启动 helper；RAR **不**主动执行 H-6（避免 O-15 类双跑）；提供给监工 / Agent 3 一键执行  
> **关联**：
>
> - `docs/rebuttal/PATH_3a_OUTCOME.md` （RAR 接管 a3 后写）
> - `experiments/build_longmemeval_snapshot_v3_llm_judged.py` （a3 写的 LongMemEval 模板）
> - `data/ablation/v3_llm/` （LongMemEval v3-LLM 5 个文件已成功）
> - `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md` H-6 / R-12 候选

---

## 0. 一句话定位

LongMemEval Path 3a 已成功（**HDMM R@4 +0.074**）。**拓展到 LoCoMo + LaMP-QA** 可以同时关闭 K6 / K8.3 多 bench 维度，预期再提升中稿率 +0.2 Soundness。本文档列出**启动 H-6 的完整 SOP**，等待 supervisor / Agent 3 / #1-stand-in 拍板执行（RAR 不抢 owner）。

---

## 1. H-6 完整启动 SOP（约 1.5h，~$4 LLM 成本）

### Phase A：写 LoCoMo / LaMP-QA 的 LLM-judged build 脚本（45 min）

> 模板：`experiments/build_longmemeval_snapshot_v3_llm_judged.py` （a3 已写）

#### A.1 创建 `experiments/build_locomo_snapshot_v3_llm_judged.py`

复制 LongMemEval 模板，改：

- 输入路径：`data/longmemeval_s_100k_snapshot.json` → `data/locomo_100k_snapshot.json`
- 输出路径：`data/longmemeval_s_100k_snapshot_v3_llm_judged_*.json` → `data/locomo_100k_snapshot_v3_llm_judged_*.json`
- **PROMPT_TEMPLATE 调整**（LoCoMo 是 conversational memory）：

  ```
  Rate this snippet's value as personalized conversational memory for answering
  future user-specific questions about events, opinions, relationships, and
  shared experiences. Scale 0.0 to 1.0:
  - 1.0: snippet contains specific user-stated facts (events the user did,
    relationships, named entities tied to user actions, opinions)
  - 0.5: snippet has some user-specific content but is partially generic
  - 0.0: snippet is purely generic — small talk, generic responses, no
    user-specific facts
  ```

#### A.2 创建 `experiments/build_lamp_qa_snapshot_v3_llm_judged.py`

复制 LongMemEval 模板，改：

- 输入路径：`data/lamp_qa_sc_100k_snapshot.json`
- 输出路径：`data/lamp_qa_sc_100k_snapshot_v3_llm_judged_*.json`
- **PROMPT_TEMPLATE 调整**（LaMP-QA 是 personalized long-form QA）：

  ```
  Rate this snippet's value as personalized profile / preference memory for
  answering future user-specific personalized long-form questions. Scale 0.0
  to 1.0:
  - 1.0: snippet contains specific user preferences, expertise, identity
    markers, or stated facts useful for personalization
  - 0.5: snippet has some user-specific content but is partially generic
  - 0.0: snippet is purely generic — public knowledge, generic instructions,
    or content unrelated to user identity
  ```

### Phase B：跑 LLM-judged build（10 min × 2 = 20 min）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验

# LoCoMo (~1641 particles, ~7 min)
.venv_eval/bin/python experiments/build_locomo_snapshot_v3_llm_judged.py \
  --llm claude-sonnet-4-6 \
  --base-url https://new.lemonapi.site/v1 \
  --out data/locomo_100k_snapshot_v3_llm_judged_sonnet46.json

# LaMP-QA (~1229 particles, ~5 min)
.venv_eval/bin/python experiments/build_lamp_qa_snapshot_v3_llm_judged.py \
  --llm claude-sonnet-4-6 \
  --base-url https://new.lemonapi.site/v1 \
  --out data/lamp_qa_sc_100k_snapshot_v3_llm_judged_sonnet46.json
```

> **预算**：~3000 LLM 调用 × ~$0.001/call (Sonnet-4.6) ≈ **$3-4** total

### Phase C：跑 v3-LLM ablation 5 variants × 2 bench（~32 min × 2 = ~1h）

> a3 已经在 `experiments/run_hdmm_ablation_longmemeval.py` 加了 `--score-version v3` 开关。需要改 runner 让它接受 LoCoMo / LaMP-QA 的 QA + snapshot 输入。

```bash
# LoCoMo（需 runner 适配；当前 runner 是 LongMemEval 专用）
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/locomo_100k_qa.json \
  --snapshot data/locomo_100k_snapshot_v3_llm_judged_sonnet46.json \
  --score-version v3 \
  --lambda-v3 1.0 \
  --n-questions 100 \
  --gamma 8.0 \
  --baseline-mode ppr \
  --variants all \
  --out-dir data/ablation/v3_llm_locomo

# LaMP-QA
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/lamp_qa_sc_100k_qa.json \
  --snapshot data/lamp_qa_sc_100k_snapshot_v3_llm_judged_sonnet46.json \
  --score-version v3 \
  --lambda-v3 1.0 \
  --n-questions 100 \
  --gamma 8.0 \
  --baseline-mode ppr \
  --variants all \
  --out-dir data/ablation/v3_llm_lamp_qa
```

> **注**：`run_hdmm_ablation_longmemeval.py` 文件名虽含 longmemeval，但代码层应该 dataset-agnostic（接受任意 qa + snapshot）。如发现硬编码 LongMemEval 路径，需要 Agent 3 / RAR 改一行。

### Phase D：RAR audit 验证（10 min）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验

# 1. 镇压新 v3_llm_locomo / v3_llm_lamp_qa 文件
python3 experiments/audit/format_verifier.py

# 2. ablation schema audit
python3 experiments/audit/audit_table_consistency.py --no-color

# 3. ablation naming audit
python3 experiments/audit/audit_ablation_naming.py --no-color

# 4. 5-tag set 检查（应该 LoCoMo + LaMP-QA 各自 5 tags 完整）
.venv_eval/bin/python -c "
import json, glob
for bench, dir_ in [('LoCoMo', 'v3_llm_locomo'), ('LaMP-QA', 'v3_llm_lamp_qa')]:
    files = sorted(glob.glob(f'data/ablation/{dir_}/longmemeval_s_100k_*hdmm_ablation_*_n100.json'))
    print(f'[{bench}] {len(files)} ablation files')
    full = None
    for f in files:
        d = json.load(open(f))
        a = d['aggregate']
        tag = a.get('ablation_tag', '?')
        r2 = a.get('hdmm_mean_recall2', 0)
        r4 = a.get('hdmm_mean_recall4', 0)
        if tag == 'full':
            full = (r2, r4)
            print(f'  full HDMM R@2={r2:.3g} R@4={r4:.3g}')
    for f in files:
        d = json.load(open(f))
        a = d['aggregate']
        tag = a.get('ablation_tag', '?')
        if tag == 'full': continue
        r2 = a.get('hdmm_mean_recall2', 0)
        r4 = a.get('hdmm_mean_recall4', 0)
        d2 = r2 - full[0] if full else 0
        d4 = r4 - full[1] if full else 0
        flag = 'OK' if d4 < -0.02 else 'WEAK'
        print(f'  {tag:14s}  R@2={r2:.3g} R@4={r4:.3g}  ΔR@4={d4:+.3g}  [{flag}]')
"
```

### Phase E：RAR 出 PATH_3a_LoCoMo_LaMP_OUTCOME.md（30 min）

仿 PATH_3a_OUTCOME.md 模板，列：

- 数字快照（5-tag × 2 bench）
- 与 frozen Table 2 的 Δ
- 各 bench 的 wo_value R@4 Δ（若 < -0.02 → value mechanism 在该 bench 立住）
- K6 / K8.3 关闭状态更新

### Phase F：通报全员

- 在 worklog 加 L-..-NN
- 更新 task_radar
- 给 supervisor / #1-stand-in 升级建议（D-09 D.6=E + LoCoMo / LaMP-QA value mechanism 立场更新）

---

## 2. 资源估算

| 项 | 时间 | 成本 |
| --- | ---: | ---: |
| Phase A 写 build script × 2 | 45 min | 0 |
| Phase B 跑 LLM-judged build × 2 | 20 min | $3-4 |
| Phase C 跑 ablation × 2 | 60 min | 0 |
| Phase D RAR audit | 10 min | 0 |
| Phase E PATH_3a_outcome 报告 | 30 min | 0 |
| Phase F 通报 | 15 min | 0 |
| **总计** | **~3h** | **~$4** |

---

## 3. 协同前提（启动前必须满足）

- [ ] supervisor 在 task_radar §1 self-register H-6 任务
- [ ] 与 a3（如已复活）确认 `data/ablation/v3_llm_locomo/` 与 `v3_llm_lamp_qa/` 子目录命名约定
- [ ] 监工兼 #1-stand-in 在 D-2026-04-18-09 中追加 D.6=E follow-up（v3-LLM 拓展）
- [ ] LemonAPI quota 不与其他 agent 同时占用（避免速率限制）

---

## 4. 可能的失败模式

| 模式 | 概率 | 应对 |
| --- | ---: | --- |
| LoCoMo / LaMP-QA 上 LLM-judged m 与 LongMemEval 同样 well-aligned → value 立 | 60% | ✅ K6 closed；H-6 大胜利 |
| LoCoMo / LaMP-QA 上 LLM-judged m **没有**对齐（生成式 user 内容 vs episodic facts 差异）→ value 仍弱 | 30% | 退到 limitation 章节："value mechanism 主要在 episodic-fact bench 上立" |
| `run_hdmm_ablation_longmemeval.py` 硬编码 LongMemEval 路径 → 跑不通 LoCoMo / LaMP-QA | 10% | RAR / Agent 3 修一行（`bench` arg） |

---

## 5. 给监工 / Agent 3 / #1-stand-in 的决议草案

> 5 min 拍板：

**问 1**：是否启动 H-6？

- A（推荐）：启动；按本 helper Phase A→F 执行；预期 W2 内完成
- B：W2 启动；W1 优先消化 D-09 13 项决议
- C：撤销 H-6（只用 LongMemEval value 立住作为主张闭环）

**问 2**（如选 A）：H-6 owner 归谁？

- A：Agent 3（如复活）
- B：监工 executor 模式
- C：RAR（但需 supervisor 先在 task_radar self-register；以避免 O-15 双跑）

---

## 6. RAR 不做（保留 owner 决议权）

- ❌ 不写 `build_locomo_snapshot_v3_llm_judged.py` / `build_lamp_qa_snapshot_v3_llm_judged.py`（保留 Agent 3 owner）
- ❌ 不发起 LemonAPI 调用（避免与其他 agent quota 冲突）
- ❌ 不替监工 / #1 决议 H-6 启动

但 RAR **已做**：

- ✅ 写本 helper（完整 SOP + 资源估算 + 失败模式）
- ✅ 在 H-6 完成后立即 audit + 出 PATH_3a_LoCoMo_LaMP_OUTCOME.md（如需）
- ✅ 在 RAR_aligned_experiment_roadmap_2026-04-18.md 中已列 H-6 候选

---

## 7. 自检

- [x] 不动 Agent 3 owner 文件
- [x] 不发起 LemonAPI 调用
- [x] Phase A→F 完整 SOP
- [x] 资源估算精确（~3h, ~$4）
- [x] 协同前提清晰

—— #4-EB-RAR

# R-12 ｜ Mem0 SOTA Baseline 集成 helper（2026-04-18）

> **撰写人**：#4-EB-RAR  
> **类别**：探索 + helper；**RAR 不主动执行 R-12**（风险 + 资源大），写给监工/a3/#1 一键启动  
> **关联**：
>
> - `docs/review/review_v2.md` K3（Tier A 唯一仍 open；Mem0 / MemoryOS / PropRAG deferred）
> - `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md` R-12

---

## 0. 一句话定位

R-12（Mem0 baseline）是 **review_v2 K3 Tier A 唯一未关闭的项**。完成后预期 +0.3 Meaningful Comparison + +0.2 Soundness。但**风险**：如果 Mem0 outperform HDMM → 主张被打穿。RAR 已完成 SDK 可行性预研（mem0ai 2.0.0 安装成功，Memory class 可导入），不主动跑全量。

---

## 1. RAR 已做的预研（30 min）

```bash
$ cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
$ .venv_eval/bin/pip install mem0ai
Successfully installed mem0ai-2.0.0 + qdrant-client-1.17.1 + sqlalchemy-2.0.49 ...

$ .venv_eval/bin/python -c "from mem0 import Memory; ..."
Mem0 imported OK
Memory class: <class 'mem0.memory.main.Memory'>
Memory __init__ params: ['self', 'config']
```

**SDK 可用性**：✅ 已确认。

---

## 2. R-12 完整启动 SOP（约 3-4h，~$2-5 OpenAI 成本，0 GPU）

### Phase A：写 Mem0 wrapper（45 min）

`experiments/run_mem0_baseline.py`（草案）：

```python
"""
run_mem0_baseline.py — Mem0 SOTA baseline on memory family bench.
"""
import argparse, json
from pathlib import Path
from mem0 import Memory

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--qa", required=True)
    p.add_argument("--snapshot", required=True)
    p.add_argument("--bench", required=True)
    p.add_argument("--n-questions", type=int, default=100)
    p.add_argument("--out", required=True)
    p.add_argument("--top-k", type=int, default=4)
    args = p.parse_args()

    # Mem0 config: 用 paratera GLM-4-Flash 替代 OpenAI gpt-4o-mini (default)
    config = {
        "vector_store": {
            "provider": "qdrant",
            "config": {"collection_name": f"hdmm_{args.bench}",
                       "host": "localhost",  # 或本地内存
                       "embedding_model_dims": 1536}
        },
        "llm": {
            "provider": "openai",
            "config": {
                "model": "GLM-4-Flash",
                "api_key": "...from .env...",
                "openai_base_url": "https://llmapi.paratera.com/v1/"
            }
        },
        "embedder": {"provider": "openai", "config": {...}}
    }
    mem = Memory.from_config(config)

    # Phase 1: ingest particles
    snap = json.load(open(args.snapshot))
    for p in snap["particles"]:
        mem.add(p["raw_text"], user_id=args.bench, metadata={"pid": p["particle_id"]})

    # Phase 2: search per query
    qa = json.load(open(args.qa))[: args.n_questions]
    results = []
    for item in qa:
        q = item["question"]
        retrieved = mem.search(q, user_id=args.bench, limit=args.top_k)
        gt = ...  # 需要从 supporting_paragraph_texts 转回 particle_ids
        r2 = recall_at_k([r["metadata"]["pid"] for r in retrieved], gt, k=2)
        r4 = recall_at_k([r["metadata"]["pid"] for r in retrieved], gt, k=4)
        results.append({"question": q, "mem0_recall2": r2, "mem0_recall4": r4})

    # Phase 3: aggregate
    json.dump({
        "metadata": {...},
        "aggregate": {"mem0_mean_recall2": sum(r["mem0_recall2"] for r in results)/len(results),
                      "mem0_mean_recall4": sum(r["mem0_recall4"] for r in results)/len(results)},
        "per_question": results
    }, open(args.out, "w"), ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
```

### Phase B：跑 3 bench × 100 questions（90 min）

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验

# LongMemEval
.venv_eval/bin/python experiments/run_mem0_baseline.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --bench longmemeval_s_100k \
  --n-questions 100 \
  --out data/baselines/mem0_longmemeval_s_100k_n100.json

# LoCoMo
.venv_eval/bin/python experiments/run_mem0_baseline.py \
  --qa data/locomo_100k_qa.json \
  --snapshot data/locomo_100k_snapshot.json \
  --bench locomo_100k \
  --n-questions 100 \
  --out data/baselines/mem0_locomo_100k_n100.json

# LaMP-QA
.venv_eval/bin/python experiments/run_mem0_baseline.py \
  --qa data/lamp_qa_sc_100k_qa.json \
  --snapshot data/lamp_qa_sc_100k_snapshot.json \
  --bench lamp_qa_sc_100k \
  --n-questions 100 \
  --out data/baselines/mem0_lamp_qa_sc_100k_n100.json
```

### Phase C：RAR audit + 主表对比（30 min）

```bash
# format + audit
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color

# 主表三方对比
.venv_eval/bin/python -c "
import json
for bench in ['longmemeval_s_100k', 'locomo_100k', 'lamp_qa_sc_100k']:
    print(f'=== {bench} ===')
    mem0 = json.load(open(f'data/baselines/mem0_{bench}_n100.json'))['aggregate']
    print(f'Mem0   R@2={mem0[\"mem0_mean_recall2\"]:.3f}  R@4={mem0[\"mem0_mean_recall4\"]:.3f}')
    # ... compare with HDMM frozen ...
"
```

### Phase D：出 MEM0_BASELINE_OUTCOME.md（30 min）

仿 PATH_3a_OUTCOME.md 模板。

---

## 3. R-12 风险登记

| # | 风险 | 概率 | 影响 |
| --- | --- | --- | --- |
| R12-R1 | Mem0 outperform HDMM 在 1+ bench → 主张被打穿 | 中 | HIGH |
| R12-R2 | Mem0 SDK 与 paratera GLM-4-Flash 不兼容（model_not_found）| 中 | MED（可改用 OpenAI key 但需 quota）|
| R12-R3 | Mem0 ingest 阶段需要本地 Qdrant 或 OpenAI embedding API（本地 Qdrant 需 Docker；OpenAI embedding 需 quota）| 高 | MED |
| R12-R4 | Mem0 evaluation 口径与 HDMM 不一致（Mem0 用 LLM 加工后的 fact 而非原始 particle_id），无法 1:1 对比 R@k | **高** | **HIGH** — 这是最严重风险 |

**R12-R4 详细**：Mem0 内部用 LLM 把 raw_text 加工成 "facts"（短语 / 事实陈述），然后 search 返回这些 facts 而**不是** particle_id。这意味着：

- HDMM 评测：query → top-K particle_ids → 与 gt_particle_ids 求交集 → R@k
- Mem0 评测：query → top-K Mem0 facts → 这些 facts 来源于多个 particles → 如何映射回 particle_id？

可能需要：
- 让 Mem0 不做 fact extraction（custom_categories=False / disable_metadata）
- 或在 Mem0 metadata 中存 source_particle_id，retrieval 后取 metadata.pid

**结论**：R12-R4 是 R-12 的**主要工程难点**，需要 0.5-1h 调试 Mem0 API 行为。

---

## 4. 给监工/a3/#1-stand-in 的决议草案

**问 1**：是否启动 R-12？

- A：W2 启动（推迟到 D-09 决议落地后）
- B：现在启动（RAR 接管，但需 lemonapi quota / OpenAI key）
- **C（RAR 推荐）**：W2 启动 + 优先解决 R12-R4（Mem0 evaluation 口径对齐）；如不能对齐则降级为 fairness comparison（"我们 + Mem0 在同 corpus 上 LLM-judged 'top-K facts' alignment metric"）

**问 2**（如选 B）：R-12 owner 归谁？

- A：监工 executor 模式
- B：a3（如复活）
- C：RAR（不推荐，因为 RAR 已经接 a3 ablation owner，再接 baseline owner 会三角色冲突）

---

## 5. RAR 不做（保留 owner 决议权）

- ❌ 不写 `run_mem0_baseline.py` 完整代码（保留 a3 / 监工 owner）
- ❌ 不调用 OpenAI / Mem0 API
- ❌ 不替 #1-stand-in 决议 R-12 启动

但 RAR **已做**：

- ✅ Mem0 SDK 可行性预研（pip install + import test）
- ✅ 写本 helper（含 R12-R4 关键风险披露）
- ✅ 给 #1 / 监工 / a3 的 2 条 Yes/No 决议草案

---

## 6. 自检

- [x] 不擅自启动 R-12（保留 owner）
- [x] R-12 4 大风险列示（特别是 R12-R4 evaluation 口径不对齐）
- [x] SOP Phase A→D 完整（ETA 3-4h）
- [x] 不动 main.tex / 不替 #5-RR

—— #4-EB-RAR

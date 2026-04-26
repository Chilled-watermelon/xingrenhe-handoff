# HDMM LongMemEval 5-Task Split Audit (RAR R-07)

> 服务于 review_v2 Tier C #27（"5 task split 哪个最受益？"）+ K6 主张闭环 fine-grained 证据。
> 数据来源：`data/longmemeval_s_100k_qa.json` (n=100) + 多 variant ablation full JSON。

## 0. Question type 分布

| question_type | n | proportion |
| --- | ---: | ---: |
| `multi-session` | 37 | 37.0% |
| `knowledge-update` | 20 | 20.0% |
| `temporal-reasoning` | 19 | 19.0% |
| `single-session-user` | 13 | 13.0% |
| `single-session-preference` | 7 | 7.0% |
| `single-session-assistant` | 4 | 4.0% |

## Variant: `v1`

| task | n | PPR R@2 | PPR R@4 | HDMM R@2 | HDMM R@4 | Δ R@2 | Δ R@4 | win/tie/loss R@2 | win/tie/loss R@4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `knowledge-update` | 20 | 0.133 | 0.225 | 0.262 | 0.346 | +0.129 | +0.121 | 11/6/3 | 11/4/5 |
| `multi-session` | 37 | 0.068 | 0.0865 | 0.206 | 0.256 | +0.138 | +0.17 | 20/16/1 | 26/9/2 |
| `single-session-assistant` | 4 | 0.25 | 0.25 | 0.5 | 0.625 | +0.25 | +0.375 | 2/1/1 | 2/2/0 |
| `single-session-preference` | 7 | 0 | 0.0714 | 0.357 | 0.357 | +0.357 | +0.286 | 4/3/0 | 3/4/0 |
| `single-session-user` | 13 | 0 | 0.0769 | 0.192 | 0.269 | +0.192 | +0.192 | 5/8/0 | 6/6/1 |
| `temporal-reasoning` | 19 | 0.127 | 0.175 | 0.196 | 0.302 | +0.0683 | +0.127 | 6/11/2 | 9/8/2 |

## Variant: `v1_postgt_ppr`

| task | n | PPR R@2 | PPR R@4 | HDMM R@2 | HDMM R@4 | Δ R@2 | Δ R@4 | win/tie/loss R@2 | win/tie/loss R@4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `knowledge-update` | 20 | 0.133 | 0.225 | 0.262 | 0.346 | +0.129 | +0.121 | 11/6/3 | 11/4/5 |
| `multi-session` | 37 | 0.068 | 0.0865 | 0.206 | 0.256 | +0.138 | +0.17 | 20/16/1 | 26/9/2 |
| `single-session-assistant` | 4 | 0.25 | 0.25 | 0.5 | 0.625 | +0.25 | +0.375 | 2/1/1 | 2/2/0 |
| `single-session-preference` | 7 | 0 | 0.0714 | 0.357 | 0.357 | +0.357 | +0.286 | 4/3/0 | 3/4/0 |
| `single-session-user` | 13 | 0 | 0.0769 | 0.192 | 0.269 | +0.192 | +0.192 | 5/8/0 | 6/6/1 |
| `temporal-reasoning` | 19 | 0.127 | 0.175 | 0.196 | 0.302 | +0.0683 | +0.127 | 6/11/2 | 9/8/2 |

## Variant: `v3`

| task | n | PPR R@2 | PPR R@4 | HDMM R@2 | HDMM R@4 | Δ R@2 | Δ R@4 | win/tie/loss R@2 | win/tie/loss R@4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `knowledge-update` | 20 | 0.133 | 0.225 | 0.221 | 0.304 | +0.0875 | +0.0793 | 9/8/3 | 10/5/5 |
| `multi-session` | 37 | 0.068 | 0.0865 | 0.165 | 0.202 | +0.0967 | +0.116 | 17/18/2 | 18/17/2 |
| `single-session-assistant` | 4 | 0.25 | 0.25 | 0.5 | 0.625 | +0.25 | +0.375 | 2/1/1 | 2/2/0 |
| `single-session-preference` | 7 | 0 | 0.0714 | 0.357 | 0.357 | +0.357 | +0.286 | 4/3/0 | 3/4/0 |
| `single-session-user` | 13 | 0 | 0.0769 | 0.192 | 0.269 | +0.192 | +0.192 | 5/8/0 | 7/5/1 |
| `temporal-reasoning` | 19 | 0.127 | 0.175 | 0.148 | 0.267 | +0.0201 | +0.0917 | 5/10/4 | 7/10/2 |

## Variant: `v3_llm`

| task | n | PPR R@2 | PPR R@4 | HDMM R@2 | HDMM R@4 | Δ R@2 | Δ R@4 | win/tie/loss R@2 | win/tie/loss R@4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `knowledge-update` | 20 | 0.133 | 0.225 | 0.246 | 0.438 | +0.113 | +0.213 | 9/8/3 | 10/6/4 |
| `multi-session` | 37 | 0.068 | 0.0865 | 0.208 | 0.327 | +0.14 | +0.241 | 22/14/1 | 28/8/1 |
| `single-session-assistant` | 4 | 0.25 | 0.25 | 0.125 | 0.375 | -0.125 | +0.125 | 1/2/1 | 2/1/1 |
| `single-session-preference` | 7 | 0 | 0.0714 | 0.357 | 0.357 | +0.357 | +0.286 | 4/3/0 | 3/4/0 |
| `single-session-user` | 13 | 0 | 0.0769 | 0.346 | 0.462 | +0.346 | +0.385 | 7/6/0 | 9/4/0 |
| `temporal-reasoning` | 19 | 0.127 | 0.175 | 0.209 | 0.374 | +0.0815 | +0.199 | 6/11/2 | 9/8/2 |

---

## RAR 解读

- **task-level Δ R@4 显著差异 → reviewer 看到 fine-grained 证据**；不再是单一 aggregate 数字。
- 若某 task R@4 Δ > +0.20 → HDMM 在该 task 上特别强，可作为 paper §4 "benefits most when ..." 的具体支持。
- 若某 task R@4 Δ < +0.05 → HDMM 在该 task 上几乎无 gain → 应在 Limitations 显式声明。
- v1 frozen vs v3-LLM 在 per-task R@4 上的差异揭示 LLM-judged m 在哪些 task 上提供最大收益。

## 复现命令

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py
.venv_eval/bin/python experiments/audit/longmemeval_task_split_audit.py \
  --markdown --out docs/rebuttal/longmemeval_5task_split_2026-04-18.md
```
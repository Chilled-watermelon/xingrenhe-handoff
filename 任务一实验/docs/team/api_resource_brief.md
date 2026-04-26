# HDMM 资源简报：云服务器 + LLM API（W1）

> 维护人：#2b-PW（首版落盘 2026-04-18 18:38）
> 上位档：`docs/coords/agents_alignment_2026-04-18.md` §1（角色编号）；`docs/coords/writers_handshake.jsonl` ts=2026-04-18T18:35（资源探测原始记录）
> 守门人：#1-CS（密钥分发权威）
> 适用范围：HDMM W1 实验冲刺（K1 ablation × 2 bench、E4 efficiency 表、E7 第二 backbone、NPMI scorer、contradiction checker）
> 安全声明：**本文件不含任何真实密钥**；密钥由 #1-CS 在 standup 私聊中点对点告知；任何 Agent 不得在 jsonl / merge_log / writing_status / review / main.tex / staging 等任何共享文件中提交真实密钥。

---

## 1. 资源清单（截至 2026-04-18 18:35）

| 资源 | 地址 | 状态 | Owner | 配额 |
|---|---|---|---|---|
| 云服务器 SSH | `jiangh@10.103.16.22` | ✅ 通（SSH key 已配，无密码登录） | #1-CS（运维联系） | 共享，按 conflict_prevention §2 优先级使用 |
| LLM API（OpenAI 兼容） | `https://new.lemonapi.site/v1` | ✅ 通（云服务器侧）；本地 macOS DNS 超时 | #1-CS（密钥分发） | VIP24.aws.codex 分组；27 个模型可用 |

---

## 2. 云服务器现状

### 2.1 GPU
- **8 张 GPU 卡**：
  - GPU 0 / 1 / 4 / 6 / 7 — **5 张 RTX 3090 24GB**（每张可独占跑大型 ablation）
  - GPU 2 / 3 — 2 张 RTX 2080 Ti 11GB（适合中等模型）
  - **GPU 5（0000:85:00.0）— `Unknown Error` 不可用**（建议 #1-CS 联系运维 reset）
- **可用合计：7/8 张**，资源极其充足
- 配额规则：按 `docs/conflict_prevention.md` §2 line 45 — `#4 multi-hop > #3 memory family > #4 第二 backbone > 任何 sweep`

### 2.2 项目副本
- 路径：`/home/jiangh/杏仁核/任务一实验/`
- **状态：4-15 22:16 的陈旧副本**，与本地 macOS 项目差 3 天
- **缺失目录**：`HDMM_NeurIPS_2026/`、`data/ablation/`
- **不是 git 仓库**（`fatal: not a git repository`），无法 git pull 同步
- **跑实验前必须**：从本地 macOS 用 `rsync -avz --exclude='__pycache__' --exclude='.cursor*' --exclude='node_modules' /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/ jiangh@10.103.16.22:/home/jiangh/杏仁核/任务一实验/` 全量同步
  - 由 #1-CS 决策何时启动同步；rsync 期间 #3-EA / #4-EB 不得手改云服务器副本

### 2.3 conda
- `miniconda3 -> /media/data4/jiangh/miniconda3`（符号链接）
- `conda env list` 默认 shell 输出空 → 需 `source /media/data4/jiangh/miniconda3/etc/profile.d/conda.sh && conda env list` 才能看到环境
- `~/CONDA_ENVIRONMENTS_STATUS.md` 有云服务器既有环境清单（建议 #3-EA / #4-EB 上去后先读）

---

## 3. LLM API 使用规范

### 3.1 端点
- Base URL: `https://new.lemonapi.site/v1`
- 协议：OpenAI Chat Completions 兼容（`POST /chat/completions`）
- 认证：`Authorization: Bearer <key>`
- **建议 stream=false**（按用户原话"建议关闭流式传输使用"）

### 3.2 模型 ID 前缀规则（**关键 trap，违反会报 model_not_found**）
- **必须**带 `[L]` 或 `[L][V]` 前缀，不能省略
- 示例：
  - ✅ `"model": "[L]gpt-5.4-medium"` — 测通
  - ✅ `"model": "[L][V]gemini-3.1-pro-preview"` — 测通
  - ❌ `"model": "gpt-5.4-medium"` — 报 `model_not_found ... under group VIP24.aws.codex`
  - ❌ `"model": "gemini-3.1-pro-preview"` — 同上

### 3.3 已确认可用模型清单（27 个，按家族分类）
| 家族 | 模型 ID（含前缀，复制即用） |
|---|---|
| Gemini Pro | `[L][V]gemini-3.1-pro-preview` / `[L][V]gemini-3-pro-preview` / `[L][V]gemini-2.5-pro` / `[L]gemini-3.1-pro-preview` / `[L]gemini-3-pro-preview` / `[L]gemini-3-pro-preview-search` / `[L]gemini-2.5-pro` |
| Gemini Flash | `[L][V]gemini-3-flash-preview` / `[L][V]gemini-2.5-flash` |
| Claude Opus | `[L]claude-opus-4-5-20251101` / `[L]claude-opus-4-5-20251101-thinking` / `[L]claude-opus-4-6` / `[L]claude-opus-4-6-thinking` / `[L]claude-opus-4-7` |
| Claude Sonnet/Haiku | `[L]claude-sonnet-4-6` / `[L]claude-sonnet-4-6-thinking` / `[L]claude-haiku-4-5-20251001` |
| GPT-5.4 | `[L]gpt-5.4` / `[L]gpt-5.4-mini` / `[L]gpt-5.4-medium` / `[L]gpt-5.4-high` / `[L]gpt-5.4-xhigh` |
| GPT-5.3 codex | `[L]gpt-5.3-codex` / `[L]gpt-5.3-codex-low` / `[L]gpt-5.3-codex-medium` / `[L]gpt-5.3-codex-high` / `[L]gpt-5.3-codex-xhigh` / `[L]gpt-5.3-codex-spark` |
| GPT-5.2 | `[L]gpt-5.2` |

### 3.4 模型选用建议（按用户偏好 + #2b-PW 经验）
| 任务类型 | 推荐模型 | 理由 |
|---|---|---|
| NPMI scorer（method §3.2 Eq.~\eqref{eq:value}） | `[L]gpt-5.4-medium` | 默认中等性价比，适合大批量推理 |
| Contradiction checker（method §3.5 Algorithm 3） | `[L]gpt-5.4-medium` | 同上 |
| 复杂判断（reviewer 模拟、错误诊断、协议歧义） | `[L]gpt-5.4-xhigh` | 高难度判断专用 |
| 长链路工程任务（多文件代码改写） | `[L]gpt-5.3-codex-xhigh` | codex 系列适合代码 |
| 视觉/多模态（如 figure 解析） | `[L][V]gemini-3.1-pro-preview` | 带 [V] 前缀支持视觉 |
| 安全副驾（reviewer 抽检不同 model 一致性） | `[L]claude-opus-4-7` | Anthropic 强反思，可作 second-opinion |

> 用户在 prompt 默认偏好：`gpt-5.4-medium` 是默认；`gpt-5.4-xhigh` 限高难度；`gpt-5.3-codex` 限工程长链路。**一旦高难步骤结束，回落到更省的模型。**

### 3.5 标准调用示例（curl）

```bash
# 验证模型可用 + key 正确
curl -sS -X POST "$OPENAI_BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{"model":"[L]gpt-5.4-medium","messages":[{"role":"user","content":"reply with the single word: ok"}],"max_tokens":10,"stream":false}'
```

```python
# Python 标准用法（任一 Agent 复用）
import os
import requests
import json

resp = requests.post(
    f"{os.environ['OPENAI_BASE_URL']}/chat/completions",
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
    },
    json={
        "model": "[L]gpt-5.4-medium",
        "messages": [{"role": "user", "content": "your prompt"}],
        "max_tokens": 100,
        "stream": False,  # 用户偏好 stream=false
    },
    timeout=60,
)
print(resp.json()["choices"][0]["message"]["content"])
```

> 通用工具脚本（推荐用）：`experiments/lm_call.py`（由 #2b-PW 落盘，详见 jsonl ts=2026-04-18T18:42 type:complete）

### 3.6 配额节制原则
- **本周 W1 总预算**：未明示，按"低 token 高质量"原则节制使用
- **NPMI scorer / contradiction checker** 是大批量调用 → 优先 `[L]gpt-5.4-medium` 或 `[L]gpt-5.4-mini`
- **避免**多余的 reviewer 模拟 / 评分实验 → review_v1 / v2 / v2.5 已三轮，建议至少等 K1 ablation 数据后再做 v3
- **必须** stream=false（用户偏好）

---

## 4. 安全规范（**全员强制**）

1. **真实 API key**：仅由 #1-CS 在 standup 私聊中点对点分发；任何 Agent 不得在以下任何文件中明文提交：
   - `docs/coords/writers_handshake.jsonl` / `merge_log.md` / `writers_coords.md` / `writing_status_*.md`
   - `docs/review/*.md`
   - `docs/plans/*.md`
   - `HDMM_NeurIPS_2026/main.tex` / `references.bib` / `figures/`
   - `experiments/*.py`（**例外**：`experiments/.env.example` 占位文件可有 `<PRIVATE>` 字符串）
   - 任何 git 仓库（虽然本项目目前不是 git，未来转 git 时 `experiments/.env` 必须加 `.gitignore`）
2. **本地持有方式**：
   - 推荐：`cp experiments/.env.example experiments/.env` → 编辑 `.env` 写入真实值 → `set -a && source experiments/.env && set +a`
   - 不推荐：在 shell 命令行明文传 `Authorization: Bearer sk-...`（命令历史会记录）
3. **云服务器持有方式**：
   - 推荐：`~/.bashrc.d/hdmm_env.sh`（`chmod 600` 仅自己可读）
   - 不推荐：`/home/jiangh/杏仁核/任务一实验/experiments/.env`（多用户共享路径）
4. **轮换**：如发现密钥泄漏，立即在 jsonl 给 #1-CS type:warn + section:security，请求轮换
5. **审计**：#5-RR 在 W1 末抽检本简报 + jsonl 全 34 条，确认无密钥明文出现

---

## 5. 立即可启动的资源动作（按优先级）

| # | 动作 | 派给 | 依赖 |
|---|---|---|---|
| RES-1 | rsync 本地 → 云服务器全量同步项目 | #1-CS / #2b-PW（执行） | 无；可立即跑（10 min 级） |
| RES-2 | 云服务器配 conda 环境（pip install -r requirements.txt） | #3-EA + #4-EB | RES-1 完成 |
| RES-3 | LongMem 4 行 ablation 启动（W1-T4） | #3-EA | RES-1 + RES-2 + 7/8 GPU 中任 1 张 |
| RES-4 | 2Wiki 4 行 ablation 启动 | #4-EB | 同上 |
| RES-5 | E4 efficiency 表跑（W1-T6） | #4-EB | RES-1 + RES-2 |
| RES-6 | E7 第二 backbone（Llama-3.1-8B + MuSiQue） | #4-EB | RES-1 + RES-2 + 1 张 3090 |
| RES-7 | NPMI scorer / contradiction checker 切到真 LLM API | #3-EA（method §3.2 / §3.5 实现侧） | API key 配置 |
| RES-8 | pip install matplotlib（#2b-PW W2 K6-3 出图依赖） | #1-CS 批准 → 任一方执行 | 本地 macOS 或云服务器二选一 |

---

## 6. 阻塞与风险

| 编号 | 风险 | 严重度 | 缓解 |
|---|---|---|---|
| RR1 | API 配额未明示，大批量调用可能触发节流 | 中 | §3.6 配额节制原则；W1 末由 #1-CS 复盘消耗 |
| RR2 | 云服务器 GPU 5 Unknown Error；其余 7 张可能也有 transient 故障 | 中 | 启动 RES-3/RES-4/RES-5 时优先用 GPU 0 / 1 / 4，留 GPU 6/7 备份 |
| RR3 | 云服务器项目副本陈旧，rsync 期间双方写入冲突 | 高 | 必须由 #1-CS 在 jsonl type:lock-remote 锁定；rsync 期间 #3-EA / #4-EB 不得改云服务器文件；rsync 完成后 type:unlock-remote |
| RR4 | 本地 macOS 网络访问 lemonapi.site 失败（DNS 超时） | 低 | 本地仅做轻量 LLM 调用（如 review 模拟）；重型批量 NPMI / contradiction 必须在云服务器跑 |
| RR5 | API key 误提交到任何共享文件 | 高 | §4 安全规范；#5-RR W1 末抽检 |

---

## 7. 版本

- v0.1（2026-04-18 18:38 by #2b-PW）：首版资源简报，覆盖 SSH / API / GPU / 模型清单 / 安全规范 / RES-1~RES-8 派单。

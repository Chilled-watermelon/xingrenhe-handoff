# Invocation Prompts — 直接复制给各 Agent

> **用法**：用户在新 Cursor 窗口（或别的 Claude 入口）完整复制对应 `prompt_X.md` 内容粘贴 → agent 自动启动 + 读自己的 TODO + 开始干活
> **核心原则**：每个 prompt 都是 self-contained — agent 不需要读上下文，光看 prompt 就知道身份/任务/规则/输出位置/升级通道

| 谁 | 文件 | 何时给 |
|---|---|---|
| #2a-PW | `prompt_2a_writer.md` | 现在（最关键路径，optimization 出在 main.tex 上）|
| #3-EA | `prompt_3_experiment.md` | 现在（与 #2a-PW 并行）|
| #5-RR | `prompt_5_reviewer.md` | 现在（K10-K14 必须在 #2a-PW 改完前就有，作为 guard rail）|
| #1-CS | `prompt_1_chief.md` | 仅在你想换我或我"重启"时给；今天我已经在跑 |

---

## 给用户的复制流程（4 步）

1. 打开新 Cursor 窗口（或 Claude.ai / VSCode + Claude）
2. 复制 `prompt_2a_writer.md` **完整内容**（包括 markdown 标题）
3. 粘贴到对话框，回车
4. agent 会自动：
   - 读自己 TODO 文件
   - 读 D-2026-04-19-14 决议 + risk_register_v2 + handoff
   - 开始干活 + 每完成一项打 [x] + 跑 git tag 脚本
   - 遇阻自动写 blockers.md

并行启动 #3-EA + #5-RR 同样流程。

---

## 完成判定（怎么知道 agent 干完了）

每个 agent 完成时会：
1. 把自己 TODO 中所有 [ ] 改 [x]
2. 在 `docs/coords/README.md` §3.2 追加一条 `type: closure` 握手日志
3. （#2a-PW 特别）跑 `scripts/save_main_tex.sh` 留 git tag

你只需要看：
- `docs/todo/INDEX.md` 第 3 节"今日任务速查"被 agent 更新（已完成列变化）
- `paper_archive/RELEASE_NOTES.md` 增加 git tag
- 我（#1-CS）在 EOD 22:00 写 `docs/standup/standup_2026-04-19_eod.md` 给你看 6 项必达完成度

---

## 如果 agent 中途 freeze 或 misbehave

1. 看 `docs/todo/blockers.md` 有没有它写的阻塞
2. 看它对应的 `docs/todo/agent_X.md` 哪一项还是 [ ]
3. 把那一条直接复制 + "请继续 TX.Y"重新粘贴给它即可

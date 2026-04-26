# Scientist -> Engineer Handoff (cold-start fixed entry)

## 固定入口

- 科学家主入口：`docs/todo/scientist_to_engineer_handoff_coldstart.md`
- 三方协作固定清单：`docs/todo/k23_collab_triplet.md`
- 协作入口登记：`docs/todo/HANDOFFS.md`
- 决策升级入口：`docs/todo/agent_5_reviewer.md`

## 当前统一口径

- `main.tex` 当前 working copy 视为 **locked**
- `mock_v4.5-cold` 当前状态 = **EXECUTED / Reject-facing**（Overall `2 / 5`）
- `K23` 当前状态 = **COPY-READY but still headline blocker**
- `K23` 不是 pre-mock blocker，但也**不是** fair-close；在真实 parity 数字落地前只能算 camera-ready follow-through item
- `K50` / `K52` 当前状态 = **memo approved, but claim still not fully closed**

## 科学家 TODO

- [ ] 只用这 3 个固定入口发令：本文件、`k23_collab_triplet.md`、`HANDOFFS.md`
- [ ] 不再频繁改各角色 TODO 路径；后续只维护内容，不换位置
- [ ] 工程侧只保留 `K23 / NV-Embed-v2 + same OpenIE + same runner` 这 1 条主线
- [ ] 如果有人完成当前任务，要求他到 `docs/todo/HANDOFFS.md` 顶部写给下一人的 TODO，并明确对方固定路径
- [ ] 如果下一步需要拍板 / 决策，不挂在工程师 TODO 上，直接写到 `docs/todo/agent_5_reviewer.md`
- [ ] 立即统一口径：废止 `mock_v4.5-cold = READY` 旧说法；后续只允许写 `executed / reject-facing / K23 仍是 headline blocker`
- [ ] 在 `2026-04-26 12:00` 前给 `D-24.1` cloud A100 retest 明确 `go / no-go`；若超时无明示，直接按 `no-go + B 档 commitment` 执行，禁止 writer 暗示 fair retest 已完成
- [ ] 在吸收 `K50 / K52` memo 前先做 claim 收缩：几何表述不得再装作“深理论即强贡献”，value-estimator 不得再写成跨语料稳健原则，revision 继续维持 provisional / non-core

## 单工程师固定规则

- [ ] `#2a-PW`：只看 `docs/todo/k23_collab_triplet.md` 里的 writer 段
- [ ] 工程师当前只有 `#4-EB` 一人：只看 `docs/todo/k23_collab_triplet.md` 里的 engineer 段
- [ ] 工程师完成后，不口头交接；必须写 `docs/todo/HANDOFFS.md`

## 完成定义

- [ ] 科学家不再额外发散新入口
- [ ] 工程师只按固定清单推进
- [ ] 新的下一步任务都能在 `HANDOFFS.md` 顶部找到，并且带清楚路径

# K23 三方协作固定清单（#1-CS / #2a-PW / #4-EB）

> 固定主线：`K23 / NV-Embed-v2 + same OpenIE + same runner`  
> 固定 gate：`mock_v4.5-cold = READY`，`K23 = COPY-READY but not final close`  
> 固定规则：不频繁改路径；各自只看自己的固定入口；工程师当前只有 `#4-EB` 一人

---

## #1-CS（科学家）

- [ ] 只从 `docs/todo/scientist_to_engineer_handoff_coldstart.md` 和本文件发令
- [ ] 不再口头扩新任务；工程侧只保留 K23 主线
- [ ] 如果工程师下一步需要决策 / 拍板，直接写到 `docs/todo/agent_5_reviewer.md`
- [ ] 工程师完成后，要求其在 `docs/todo/HANDOFFS.md` 顶部写给下一人的 TODO + 对方固定路径
- [ ] **pending decision D-24.1（deadline 2026-04-26 12:00）**：cloud A100 go/no-go（NV-Embed-v2 real retest 批不批 $7–12 USD / 3.5–4.5 h wall）；背景 + 方案 + fallback 版本 → `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md §0`；工程侧 handoff → `docs/todo/HANDOFFS.md [2026-04-24 09:10] from #4-EB to #5-RR`；裁决登记 → `docs/todo/agent_5_reviewer.md §T-RR-24.5` D-24.1 行 status 列；**no-go default**：超过 deadline 无明示 → #4-EB 自动按 version I 保守 commitment 关闭并写 `blockers.md`

## #2a-PW（Writer）

- [ ] 只做 locked-working-copy QA：`typo / cross-ref / compile`
- [ ] 在收到正式交接前，不主动新增 K23 以外的 narrative 改写
- [ ] 收到可抄材料后，一次性吸收，不做零碎 patch
- [ ] 完成后去 `docs/todo/HANDOFFS.md` 顶部写给下一人的 TODO，并写清路径

## #4-EB（Engineer）

- [ ] 只保留 1 条工程主线：`NV-Embed-v2 + same OpenIE + same runner`
- [ ] 先做 `MuSiQue n=1000`；不要擅自扩到其他 benchmark
- [ ] 如果需要决策 / 资源批准，不在这里等待，直接写到 `docs/todo/agent_5_reviewer.md`
- [ ] 完成当前步骤后，去 `docs/todo/HANDOFFS.md` 顶部写给下一人的 TODO，并写清路径

---

## 固定交接规则

1. 每个人只看自己的固定文件。
2. 完成后，下一步交给别人做，就写 `docs/todo/HANDOFFS.md` 顶部。
3. `HANDOFFS.md` 里必须写清楚：
   - 交给谁
   - 对方下一步做什么
   - 对方固定 TODO 路径
4. 如果是“需要拍板 / 需要批准 / 需要仲裁”，直接写到：
   - `docs/todo/agent_5_reviewer.md`

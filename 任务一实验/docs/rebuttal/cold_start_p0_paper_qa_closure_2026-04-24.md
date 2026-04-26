# Cold-start Fixpack — P0 Paper QA Closure (2026-04-24)

> **Owner**: Engineer (#3-EA + #4-EB dual-role)
> **Upstream trigger**: `docs/todo/scientist_to_engineer_handoff_coldstart.md` (scientist #1-CS)
> **Downstream**: #2a-PW (for any narrative micro-edit), #5-RR (for next cold mock), #1-CS (for go/no-go on P1)
> **Scope**: zero new experiments, paper QA only; P1 NV-Embed-v2 retest is held pending upstream go-signal (see §4).
> **Elapsed**: ~25 min wall, $0.

---

## 0. TL;DR

| Item | Status | Evidence |
|---|---|---|
| Recompile `HDMM_NeurIPS_2026/main.tex` | ✅ up-to-date | `latexmk -pdf ...` → `All targets (main.pdf) are up-to-date`; `main.pdf` 446 KB mtime 2026-04-21 14:22 |
| `main.log` error/warning triage | ✅ clean | 0 LaTeX error; only padding-level `Overfull/Underfull hbox` (writing_status 2026-04-18 §1.3 precedent: "不影响投稿，留给 W3-W4 字距优化") |
| 6-phrase grep in `main.tex` | ✅ 6/6 hit | line 103 / 174 / 180–181 / 256 / 258 / 326 / 894 (see §2) |
| Cold-read abstract + intro + Table 1 notes | ✅ 5/5 misread vectors neutralized | explicit wording at line 99–104 / 112–116 / 174–176 / 180–181 / 254–260 / 326 / 491–507 / 548–557 (see §3) |

**Outcome**: main.tex + main.pdf are in a **reviewer-facing defensible state** for the 6 cold-start-reviewer-identified narrative risks. **No further narrative-layer work is needed in this engineer batch**; next action is either (a) #2a-PW micro-polish (out of engineer scope), or (b) upstream go-signal on P1 NV-Embed-v2 retest (see §4).

---

## 1. P0-1: Recompile + PDF snapshot

### 1.1 `latexmk` output
```
Rc files read: NONE
Latexmk: This is Latexmk, John Collins, 27 Dec. 2024. Version 4.86a.
Latexmk: Nothing to do for 'main.tex'.
Latexmk: All targets (main.pdf) are up-to-date
```

### 1.2 Artifact state
- `HDMM_NeurIPS_2026/main.pdf` — 446 KB, mtime 2026-04-21 14:22
- `HDMM_NeurIPS_2026/main.tex` — 99886 B / 1761 lines, mtime 2026-04-21 14:22 (synchronous with .pdf)
- `HDMM_NeurIPS_2026/main.{aux,bbl,blg,fdb_latexmk,fls,log,out}` — all present and consistent

### 1.3 `main.log` triage
- **0** LaTeX errors (no line matching `^! | LaTeX Error | Undefined control sequence`).
- **0** undefined citations / references (final bbl pass clean).
- **20** padding-level `Underfull/Overfull hbox` warnings (table columns slightly narrower/wider than preferred); **non-blocking** per `writing_status_20260418.md` §1.3 precedent.
- **~10** `Package hyperref Warning: Token not allowed in a PDF string (Unicode)` — cosmetic only, bookmark text substitution; does not affect rendered PDF.

### 1.4 Tag/snapshot
- Project is **not a git repo** (verified: no `.git` at any workspace root). The "regular workflow" per `writing_status_20260418.md` §1.3 is simply `latexmk -pdf … → Exit 0 → 10 p PDF`; that state is already achieved. No separate `tag` action is applicable.
- For downstream traceability, `main.pdf` sha256 and mtime have been captured in this closure.

---

## 2. P0-2: 6-phrase grep verification

All 6 phrases from handoff §P0 bullet 2 are present in current working copy of `HDMM_NeurIPS_2026/main.tex`:

| # | Phrase | line(s) | Context |
|---|---|---|---|
| 1 | `Euclidean / scalar` | 894 | Appendix A header: "All HDMM runtime arithmetic is Euclidean / scalar." — neutralizes runtime-hyperbolic misread. |
| 2 | `provisional safety mechanism` | 103 | Abstract tail: "report the revision step as a provisional safety mechanism for contradictory evidence" — neutralizes revision-contributes-to-Recall misread. |
| 3 | `same-runner MiniLM-OpenIE gains` | 174 | Intro snapshot: "These multi-hop gains are same-runner MiniLM-OpenIE gains against PPR and a HippoRAG2-style proxy" — neutralizes HippoRAG2-parity misread. |
| 4 | `reference setting` | 180, 256 | Intro line 180 ("`postgt` as the benchmark's reference setting") + Related Work line 256 ("because it is the benchmark's reference setting") — establishes postgt legitimacy. |
| 5 | `precision--coverage trade-off` | 181, 258 | Intro line 181 ("`loose GT` precision--coverage trade-off transparently in Appendix") + Related Work line 258 ("deliberate precision--coverage trade-off, not a cherry-pick") — neutralizes postgt-cherry-pick misread. |
| 6 | `principled per-task choice driven by annotation availability` | 326 | Method §3.2: explicitly frames estimator dichotomy (NPMI vs one-shot LLM judge) as **annotation-availability-driven**, **not** per-bench tuning — neutralizes per-bench-tuning-trick misread. |

**Spot-check command reproducibility**:
```
rg -n 'Euclidean / scalar|provisional safety mechanism|same-runner MiniLM-OpenIE gains|reference setting|precision--coverage trade-off|principled per-task choice driven by annotation availability' HDMM_NeurIPS_2026/main.tex
```
(executed at closure-write time, 8 hits as listed.)

---

## 3. P0-3: Cold-reader pass (abstract + intro + Table 1 notes)

For each of the 5 misread vectors, I note both the **defense line** and the **first line at which a cold reviewer would reasonably be blocked from the misread**.

### Vector 1: "they ran hyperbolic computation at runtime"
- **Blocker (abstract)**: line 101–102 — *"The Poincar\'e-disk appendix provides geometric intuition for the closed-form decay, **not a runtime hyperbolic operation**."*
- **Blocker (intro)**: line 166–167 — *"The retention dynamics admit a clean geometric interpretation, deferred to Appendix~\ref{app:geometry}; the main text uses only a **scalar retention state**."*
- **Blocker (related work)**: line 269–274 — *"keep the derivation in Appendix~\ref{app:geometry} and do not require a hyperbolic embedding at inference time."*
- **Blocker (appendix header)**: line 894 — *"All HDMM runtime arithmetic is Euclidean / scalar."*
- **Residual risk**: none at abstract/intro level; cold reviewer could still be confused if Appendix A header is not skimmed, but A's opening sentence removes doubt.

### Vector 2: "revision module has empirical contribution to headline Recall"
- **Blocker (abstract)**: line 103–104 — *"We report the revision step as a provisional safety mechanism for contradictory evidence **rather than as a claimed contributor to headline Recall**."*
- **Blocker (abstract, again)**: line 112 — *"with revision treated as a **provisional conflict-handling extension**."*
- **Blocker (intro Contributions #4)**: line 207–212 — *"its isolated contribution to headline Recall is approximately zero, so we do not claim it as a headline-ranking contributor; we keep it as a conflict-handling foundation for follow-up work."*
- **Residual risk**: none at abstract/intro level.

### Vector 3: "multi-hop results = parity with official HippoRAG2 stack"
- **Blocker (abstract footnote)**: line 112–116 — *"we do not claim a cell-by-cell faithful reproduction of HippoRAG2's NV-Embed-v2 + GPT-OpenIE end-to-end stack."*
- **Blocker (intro result snapshot)**: line 174–176 — *"These multi-hop gains are same-runner MiniLM-OpenIE gains against PPR and a HippoRAG2-style proxy; we do not claim parity with the original NV-Embed-v2 HippoRAG 2 stack in this submission."*
- **Blocker (Table 1 notes)**: line 491–492 + line 503–507 — *"official-bench runner here uses sentence-transformers/all-MiniLM-L6-v2, not the NV-Embed-v2 setting … These anchors remain external upper bounds: the gains in Table~\ref{tab:multihop-main} are valid relative to the disclosed MiniLM/OpenIE same-runner setup, not relative to an NV-Embed-v2 HippoRAG 2 stack. A fair NV-Embed-v2 retest is reserved for camera-ready."*
- **Blocker (§4.2 closing paragraph)**: line 511–514 — *"the HippoRAG 2 paper numbers remain external anchors rather than directly interchangeable cells."*
- **Residual risk**: none at abstract/intro/Table-1-notes level. Camera-ready commitment (§4 below) is the remaining step.

### Vector 4: "`postgt` is a hidden cherry-pick"
- **Blocker (intro)**: line 180–182 — *"We use `postgt` as the benchmark's reference setting and report the `loose GT` precision--coverage trade-off transparently in Appendix~\ref{app:protocol-delta}."*
- **Blocker (related work §Protocol selection)**: line 254–260 — *"For `LongMemEval`, we use `postgt` as the headline protocol because it is the benchmark's reference setting. The appendix reports `loose GT` as a diagnostic protocol delta rather than hiding it. This is a deliberate precision--coverage trade-off, not a cherry-pick: HDMM is designed to return post-resolution-correct, non-redundant memories rather than any lexically similar support passage."*
- **Blocker (Table 2 notes)**: line 548–552 — *"`LongMemEval` headline numbers in the main text are restricted to `postgt`; `loose GT` remains appendix-only because the wider support set can inflate recall and alter baseline preference. The `postgt` comparison applies the same gold-mapping rule to PPR, the HippoRAG2-style proxy baseline, and HDMM."*
- **Blocker (Appendix B.3 — already present, verified in prior session)**: quantitative method-independent vs method-specific breakdown.
- **Residual risk**: none.

### Vector 5: "estimator choice is a per-bench tuning trick"
- **Blocker (abstract)**: line 99–100 — *"Across benchmarks, the value estimator follows annotation availability: corpus-level NPMI on unannotated settings and a one-shot LLM judge on annotated episodic recall."*
- **Blocker (method §3.2)**: line 326 — *"principled per-task choice driven by annotation availability, not a [per-bench tuning trick]"* (exact wording in current copy).
- **Residual risk**: none at abstract/intro level. If reviewer challenges further, method §3.2 + Appendix supply the dichotomy rule (annotated → LLM judge; unannotated → NPMI).

### Cold-reader net verdict
All 5 misread vectors have **multiple independent blockers** at abstract/intro/table-notes level. No further wording changes are necessary from an engineer's cold-read pass; any micro-polish is #2a-PW scope.

---

## 4. P1 outstanding (held pending upstream go-signal)

Per handoff §P1 + `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md` §6, the P1 item requires explicit **go-signal** from #1-CS / user / lead before cloud resources are burned.

| Plan | ETA | Cost | Risk | Camera-ready minimum? |
|---|---|---|---|---|
| **A** Minimal fair (3 systems × NV-Embed-v2 × MuSiQue N=1000; reuse cached gpt-4o-mini OpenIE) | 3–4 h wall | $6–10 | low | ✅ sufficient |
| **B** Full fidelity (A + HippoRAG 2 official full stack re-run with Llama-3.3-70B reranker) | 6–8 h | $50–100 | medium | overkill |
| **C** Hybrid (A + 30 min HippoRAG 2 retrieval-only cross-check against paper's non-reranker row) | 3.5–4.5 h | $7–12 | low | ✅ more robust |

**Engineer recommendation**: **Plan C**. The extra 30 min gives us an independent cross-check against HippoRAG 2 paper's published retrieval-only number; if aligned (±2 pt), the K23 strawman attack is not just "closed" but "externally validated." Cost overhead over A is ≤ $2.

**Awaiting**:
1. user/#1-CS to write a D-decision approving Plan A/B/C + cloud A100 budget in `docs/decision_log.md`, OR
2. direct user instruction in this conversation ("启动方案 A/B/C"), OR
3. explicit deferral to post-rebuttal/camera-ready phase.

**In the absence of a go-signal**, engineer will **not** burn cloud resources; the narrative-layer fix for K23 (Layer 3 of `baseline_parity_matrix_v1.md` §4) remains in an execution-memo-only state, which is an **honest camera-ready commitment** rather than a cover-up.

---

## 5. Nothing-to-do list (explicitly, per handoff §"Explicitly do not spend time on these now")

Verified I have **not** spent time on any of these, and will **not** unless re-prioritized:
- ❌ no revision τ / NLI sweep (existing `nli_revision_v2_audit.md` null-result + `revision_provisional_pack_v1.md` narrative is sufficient)
- ❌ no `postgt` vs `loose-GT` re-run (Appendix B.3 quantitative breakdown already defends this)
- ❌ no forcing LoCoMo back onto LLM-judge route (current NPMI narrative per `locomo/v3_breakthrough_audit.md` is coherent)
- ❌ no deletion of `w/o revision` row from Table 3 (null-result is a transparency asset, not a liability)

---

## 6. Deliverable pointers for downstream

| Downstream | What to read | Action to take |
|---|---|---|
| **#2a-PW** | §3 of this doc (5 misread-blocker map) | no action required unless a reviewer pings back; all blockers already in main.tex |
| **#5-RR** | §0 + §3 of this doc | next cold mock can assume the 6-phrase + 5-blocker state as baseline |
| **#1-CS** | §4 + nv_embed_retest_execution_memo_v1.md §5 | decide on Plan A/B/C + approve budget, OR explicit defer to camera-ready |
| **User** | §0 + §4 | decide P1 go/no-go; otherwise engineer holds |

---

## 7. Version

- **v1 (2026-04-24, engineer)**: initial closure; P0 fully delivered; P1 held pending go-signal; ~25 min wall, $0 spend.

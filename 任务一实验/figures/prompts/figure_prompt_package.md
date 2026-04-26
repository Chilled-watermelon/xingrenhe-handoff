# Figure Prompt Package For Gemini / GPT Image Models

Date: 2026-05-15
Target paper: `paper/main.tex`

Use these prompts to generate clean vector-style figures. Do not include invented numbers beyond the source data listed here.

## V19 Amygdala / Hyperbolic-Memory Figure Strategy

These figures should make the claim boundary obvious within five seconds:
Amygdala's strongest mechanism evidence is on value-governed long-term memory, the
public multi-hop trio is a same-runner fidelity check with strict-NV stress-test
support, answer transfer is scoped to a fixed generator, and boundary/negative
results are disclosed rather than hidden. Figure 1 must now match the upgraded
Method section: Amygdala is a stateful memory retriever with memory states
`z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`, retention-weighted graph
diffusion, a PPR fixed point, geometry-aware ranking, and revision as an optional
safety hook outside the main retrieval algorithm.

## Figure 1: Amygdala Retrieval Architecture

### Purpose

Explain the upgraded method in one glance as a salience-gated hyperbolic memory
field rather than a generic pipeline. The figure should make the name Amygdala
visually meaningful through an abstract salience gate, make the Poincare disk a
central geometry rather than a small inset, and still preserve the retrieval
logic: dynamic memory states, value/retention shaping, graph diffusion, geodesic
ranking, and top-k memory output. Revision must appear only as a secondary safety
hook.

### Prompt

Create a publication-quality EMNLP / NeurIPS-style architecture diagram titled
"Amygdala Retrieval Architecture". Use a clean flat-vector style, rigorous
academic layout, generous whitespace, and a premium technical palette. The final
figure should look like a top-conference conceptual architecture figure, not a
slide workflow diagram.

Core visual concept: Amygdala is a salience-gated hyperbolic memory field. The
visual center must be a large 2D Poincare disk containing a structured memory
graph. Memory nodes closer to the center represent highly retained / high-value
memories; nodes near the boundary represent weaker or drifting memories. Use clean
curved geodesic paths and radial placement to make hyperbolic geometry visually
obvious.

At the center of the disk, draw a subtle abstract almond-shaped salience gate, not
anatomy. Label it "Salience gate" with a small sublabel "value m_i + retention
r_i(tau)". Use amber and teal highlights so the name Amygdala is visually
meaningful without drawing a brain.

Left side: use one compact input panel only: "Query q at time tau_q", "User
principles A = {a_1, ..., a_K}", and "standard encoder -> e_q". The query enters
the Poincare disk from the left boundary as a curved geodesic path. Do not
duplicate user-principle or input panels.

Inside the disk, show 12--18 memory nodes/cards with sparse graph edges. Include
one enlarged memory state label: "z_i = (x_i, e_i, t_i, c_i, m_i, v_i,
r_i(tau))". Use badges: amber = value m_i, teal = retention r_i(tau), navy edges
= graph connection w_ij. Avoid tangled decorative curves.

Around the disk, use exactly three compact callouts connected with thin lines:
1. "Value decides what survives: m_i = value(x_i, A)"
2. "Time decides what remains salient: r_i(tau) = sqrt(A_i tau / (A_i tau + 2))"
3. "Geometry decides what is reachable: S(q,i) = lambda_s s_i(q) + lambda_g
pi_i(q) - lambda_d d_geom(q,i)"

Right side: show "Top-k memories" as three highlighted memory cards pulled from
the disk. Add one very small dashed hook from "Top-k memories" back to the memory
field, labelled "Optional conflict revision" with subtext "safety hook, not main
ranking path". This hook must be secondary and must not cross the main disk.

Palette: deep navy #17233C for text and disk outline; muted blue #4C78A8 for
graph/retrieval flow; teal #72B7B2 for geodesic geometry; amber #F2C14E for
value/salience; pale gray-blue #F4F7FA for panels; rose-gray dashed line only for
optional revision.

### Caption Draft

Amygdala retrieves long-term memories through a salience-gated hyperbolic memory
field. Value and retention shape which memory states remain central, graph
diffusion propagates query evidence, and geodesic ranking selects top-k memories;
conflict revision is a secondary safety hook outside the main ranking path.

### Source Data

- `paper/main.tex`, Method `Problem setup`, `Geometry-aware retrieval`, and
  `Algorithm 1: Amygdala retrieval for a query q`
- Equations: `eq:memory-state`, `eq:value`, `eq:A`, `eq:r`,
  `eq:seed-distribution`, `eq:retention-transition`, `eq:ppr-fixed-point`,
  `eq:d-geom`, and `eq:rank-score`

### Do Not Draw

- Do not draw neurons, brains, gravitational fields, or black holes.
- Do not imply hyperbolic embedding training.
- Do not show revision as a fourth equal core mechanism.
- Do not make the figure a simple five-step pipeline; it should read as a model
  architecture centered on memory states and graph diffusion.

## Figure 2: Protocol And Baseline Honesty Map

### Purpose

Defuse K23 by visually separating same-runner evidence, completed strict-NV stress-test evidence, and external HippoRAG2 anchors.

### Prompt

Create a three-column academic diagram titled "Comparison scope". Left column: "Same-runner local evidence" with MiniLM/OpenIE runner, PPR, HippoRAG2-style proxy, Amygdala, and public benchmark results. Middle column: "Strict same-runner stress test" with NV-Embed-v2 + cached GPT-OpenIE and the full MuSiQue / 2Wiki / Hotpot trio gate-passed. Right column: "Published external anchors" with HippoRAG2 NV-Embed-v2 numbers as reference anchors only. Between local/stress-test evidence and published anchors, place a clear boundary line labelled "not cell-by-cell implementation reproduction". Use conservative gray/blue palette. Make the visual message honest and transparent, not promotional.

### Caption Draft

The multi-hop comparison is a disclosed same-runner evaluation. The completed strict NV-Embed-v2 stress test rules out a weak-embedder artifact within our evaluator, while published HippoRAG2 cells remain external anchors.

### Source Data

- Table `tab:multihop-main` in `paper/main.tex`
- K23 packet: `docs/rebuttal/musique/k23_writer_packet_v1.md`
- Strict-NV gate: `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`

### Do Not Draw

- Do not show Amygdala beating official HippoRAG2.
- Do not merge MiniLM/OpenIE and NV-Embed-v2 stacks into one path.

## Figure 3: Value Estimator Decision Tree

### Purpose

Defuse K52 by showing estimator choice is rule-based.

### Prompt

Create a compact decision tree for "Value estimator selection". Root question: "Are session-level user-stated episodic-fact annotations available and aligned?" YES leads to "One-shot LLM judge m_i" with example "LongMemEval postgt". NO leads to "Corpus-level NPMI m_i" with example "LoCoMo / multi-hop QA". A secondary branch for "Topical QA query supplies task focus" leads to "NPMI + query-aware mixing" with example "LaMP-QA". Include a small evidence strip at bottom: "entity-free prompt", "NPMI null", "cross-family Spearman rho 0.884-0.897". Use flat vector style and no decorative icons.

### Caption Draft

Amygdala selects the value estimator from annotation structure rather than from benchmark outcome. The LLM judge is used only when explicit episodic-fact annotations align with the target value concept.

### Source Data

- `paper/main.tex`, Appendix `app:value-estimator-rule`
- `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md`

## Figure 4: Ablation Summary

### Purpose

Show K12/K50/K52 evidence without overclaiming revision.

### Prompt

Create a minimalist horizontal bar chart style figure for "LongMemEval postgt ablation". Show Full Amygdala at R@4 0.358. Show w/o value at 0.304, w/o time-aware retention at 0.306, w/o geometry at 0.306, and w/o revision at 0.356. Use muted colors: full in blue, three persistent mechanism ablations in orange/gray, revision in light gray with label "near-null". Add a note: "paired bootstrap on R@4; three persistent mechanisms significant; revision provisional". Make it look like an ACL/EMNLP paper figure, not a marketing chart.

### Caption Draft

On LongMemEval postgt, removing value, retention, or geometry reduces R@4 by about five points, while the revision ablation is near-null under the current trigger.

### Source Data

- Table `tab:ablation-longmem` in `paper/main.tex`

### Do Not Draw

- Do not show revision as a positive contributor.
- Do not add p-values not shown in the paper.

## Figure 5: Evidence Boundary Matrix

### Purpose

Give reviewers a RAR-style evidence map: where Amygdala wins, where it is tied,
where another system is stronger, and where strict comparisons define the
allowed claim boundary.

### Prompt

Create a clean ACL/EMNLP-style matrix figure titled "Evidence boundary map".
Rows: "LongMemEval postgt", "LaMP-QA extension", "LoCoMo extension", "Public multi-hop trio", "MuSiQue PropRAG native setting", "MemoryOS atomic-recall boundary", "Strict NV-Embed-v2 retest", "Generated-answer transfer". Columns: "Protocol role", "Result", "Claim status". Use compact text, not a decorative infographic. Fill cells with these exact messages:
- LongMemEval postgt: "mechanism benchmark"; "Amygdala R@4 0.358; +0.223 vs PPR; ablations significant"; "headline value-governed evidence".
- LaMP-QA extension: "query-aware extension"; "R@2 0.461 vs 0.212 PPR"; "supporting, not leaderboard".
- LoCoMo extension: "same-protocol extension"; "R@4 0.360 vs 0.078 PPR"; "supporting, scoped".
- Public multi-hop trio: "same-runner retrieval fidelity"; "bge-m3 positive on MuSiQue/2Wiki/Hotpot"; "not official HippoRAG2 reproduction".
- MuSiQue PropRAG native setting: "graph-RAG native"; "PropRAG R@5 0.612 > Amygdala bge-m3 0.411"; "bench-fit boundary".
- MemoryOS atomic-recall boundary: "architecture mismatch"; "MemoryOS R@4 0.041 vs Amygdala 0.358"; "appendix boundary check".
- Strict NV-Embed-v2 retest: "strong-embedder same-runner stress test"; "MuSiQue / 2Wiki / Hotpot all gate-passed"; "same-runner strict-NV support; published HippoRAG2 cells remain external anchors".
- Generated-answer transfer: "fixed top-4 contexts"; "Amygdala EM/F1 0.130/0.208 vs PPR 0.030/0.060"; "scoped transfer, not generation leaderboard".
Use blue for completed positive evidence, gray for scoped/supporting evidence,
and amber for boundary/negative evidence. Include no red pending rows and
no extra numbers.

### Caption Draft

Amygdala's evidence chain combines positive mechanism tests, same-runner retrieval
checks, and explicitly scoped boundary results. The strongest claim is
value-governed long-term memory retrieval, not faithful reproduction of the
published NV-Embed-v2 HippoRAG2 stack.

### Source Data

- `paper/main.tex`, Tables `tab:memory-main`, `tab:ablation-longmem`, and Appendix `app:future-work-baselines`
- `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`
- `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`
- `docs/rebuttal/longmemeval/downstream_answer_audit_n100_sanitized_2026-05-13.md`
- `data/ablation/memoryos/_bootstrap_hdmm_vs_memoryos.json`

### Do Not Draw

- Do not imply Amygdala beats official HippoRAG2 NV-Embed-v2 cells.
- Do not present MemoryOS as a failed system generally; label it an atomic-recall boundary.
- Do not hide PropRAG's MuSiQue advantage.

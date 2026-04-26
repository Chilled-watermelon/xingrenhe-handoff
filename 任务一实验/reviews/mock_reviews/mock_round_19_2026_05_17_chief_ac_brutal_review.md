# Mock Round 19 — Chief AC Brutal Review

Date: 2026-05-17

Material reviewed:

- `Amygdala_EMNLP2026_V22_Stable95_Review_TikZFigure_Content8_2026-05-17.pdf`
- `Amygdala_EMNLP2026_V22_Stable95_Full_TikZFigure_Content8_2026-05-17.pdf`
- Page-image QA: `reviews/page_images_v21_stable95/`

Reviewer role: EMNLP 2026 chief meta-reviewer / area chair. This review is
deliberately severe and assumes the reviewer is skeptical of new memory-system
papers, LLM-judged value functions, post-hoc protocol choices, and "theory"
sections that may be mostly operational formalization.

## Overall Score

**Score: 4.0 / 5**

Interpretation: weak accept / accept-leaning, but **not a comfortable strong
accept** under the harshest reading. The paper is much stronger than an average
borderline submission, but the central novelty and evidence chain still have
several attack surfaces. I would not desk-reject or reject it, but I would push
hard in meta-review for clearer claim boundaries and stronger proof that the
method is more than a carefully engineered, benchmark-specific reranker.

Confidence: **4 / 5**.

## Dimension Scores

| Dimension | Score | Brutal judgment |
|---|---:|---|
| Originality | 3.7/5 | The framing is memorable, but many ingredients look like recombinations of PPR, value scoring, temporal decay, and reranking. |
| Technical soundness | 4.0/5 | Mostly sound, but the theory is not a correctness theorem and the LLM-judged value estimator remains a fragile component. |
| Empirical strength | 4.1/5 | Strong LongMemEval evidence; weaker multi-hop positioning and extension-only rows. |
| Baseline fairness | 3.8/5 | Much improved, but still complex and easy to misunderstand; HippoRAG2 and PropRAG comparisons remain delicate. |
| Presentation | 3.9/5 | Dense and defensive. Figure 1 is clean enough but not top-tier polished. |
| Reproducibility | 4.2/5 | Good artifacts, but dependency on third-party LLM value judgment weakens clean reproducibility. |
| Overall acceptance | 4.0/5 | Acceptable, but not immune to a strong reviewer saying "interesting engineering, insufficiently decisive novelty." |

## Fatal / Near-Fatal Issues

### Issue 1 — The Core Novelty Can Still Be Attacked As A Composite Reranker

**Reviewer attack.** The paper says "value decides what survives, time decides
what remains salient, geometry decides what is reachable," but a skeptical
reviewer can reduce this to: "They combine a value score, decay, PPR, and a
geodesic penalty." That is not automatically a new memory framework. It may read
as an engineered scoring function with a good name.

**Evidence in PDF.** Abstract and Introduction define the components clearly, but
the paper does not yet provide a single decisive example showing why the
combination is qualitatively different from existing reranking / graph diffusion
systems. The theory-prediction audit supports value-decoupled PPR-miss cases, but
the graph/time parts are mixed diagnostics.

**Why this hurts.** EMNLP reviewers reward clear mechanism novelty. If novelty is
perceived as "weighted sum of known signals," the paper drops from strong accept
to weak accept.

**To Do.**

- Add one concise "mechanism case study" in the main text or appendix showing a
  query where PPR retrieves semantically similar stale memory, value identifies
  high-value corrected support, retention suppresses stale support, and graph
  diffusion reaches the final support.
- The case must include the actual query, gold supports, PPR top-4, Amygdala
  top-4, and which component changes the ranking.
- Do not add a broad new experiment; use existing cached per-question outputs.

**Acceptance metric.**

- At least 1 case with full per-query trace.
- Case must show `PPR R@4 = 0` and `Amygdala R@4 >= 0.5`.
- The write-up must explicitly identify the component path: value, retention,
  graph, or geodesic.
- A reviewer should be able to verify the IDs in an artifact JSON.

### Issue 2 — The Theory Is Still Mostly A Framing, Not A Deep Result

**Reviewer attack.** The "theory" formalizes a dynamic state and gives a PPR
reduction / bounded retention view, but it does not prove answer correctness,
generalization, multi-hop reasoning, or even optimal retrieval. The strongest
prediction audit supports value-decoupled retrieval, while temporal and graph
path predictions are explicitly mixed.

**Evidence in PDF.** Method Section 3 says the design principle predicts gains
under high-value, temporally displaced, or retained-graph-path cases. Page 8 says
temporal and graph-path proxies are mixed diagnostics.

**Why this hurts.** A theory-focused reviewer may call the theory "post-hoc
interpretability" rather than a principled model.

**To Do.**

- Add a short "What the theory proves / does not prove" paragraph before or after
  Proposition 1.
- State explicitly: the formalism proves a reduction / bounded-availability
  relation, not retrieval optimality or answer correctness.
- Add a small table mapping theory prediction -> current evidence status:
  supported / mixed / future test.

**Acceptance metric.**

- Paragraph under 120 words.
- Table has exactly 3 rows: value-decoupling, temporal displacement, retained
  path reachability.
- No sentence uses "prove" for empirical performance.

### Issue 3 — The LLM-Judged Value Estimator Is A Major Fragility

**Reviewer attack.** The strongest LongMemEval result depends on an LLM-judged
value score. Even if the scorer is fixed before metric inspection, reviewers can
ask whether the LLM judge is simply detecting answer-bearing snippets in a way
that leaks benchmark structure.

**Evidence in PDF.** Abstract explicitly says LongMemEval uses an
annotation-driven LLM-judged value estimator. Appendix has prompt and agreement
checks, but the main text still relies heavily on this setting.

**Why this hurts.** LLM-as-judge methods are under intense scrutiny. If the value
estimator seems too close to the target answer annotations, the gain looks less
like memory modeling and more like supervised reranking.

**To Do.**

- Add an explicit leakage audit statement: value judge input must not include the
  question, answer, gold particle IDs, or retrieved candidates.
- Report an entity-free / answer-string-free sanity check in one sentence if the
  artifact already exists.
- Add a footnote in Section 3.2 linking scorer inputs to released prompt fields.

**Acceptance metric.**

- Main text must contain the phrase equivalent to "the value scorer sees memory
  text only, not query answers or retrieved candidates" if true.
- If not true, the paper must downgrade the LongMemEval claim to "supervised
  value-estimator setting."
- A reviewer can inspect a prompt artifact and confirm the input fields.

### Issue 4 — `postgt` Still Looks Convenient

**Reviewer attack.** The paper says `postgt` is the benchmark reference setting
and `loose GT` is diagnostic. A hostile reviewer may still interpret this as
choosing the protocol where Amygdala looks best.

**Evidence in PDF.** Main text repeatedly says `postgt` is the headline protocol.
Appendix explains loose-vs-postgt. But the abstract only reports the positive
postgt result.

**Why this hurts.** Protocol choice is one of the easiest ways to attack a paper.

**To Do.**

- Add a one-sentence abstract or intro caveat: "We treat loose-GT as a
  precision-coverage diagnostic and report it in the appendix."
- Ensure the appendix table clearly shows whether loose-GT hurts or helps.
- In the rebuttal packet, prepare a 5-line explanation of why postgt is not a
  cherry-picked protocol.

**Acceptance metric.**

- The word `loose GT` appears in the main text before experiments or in the
  abstract/introduction, not only in appendices.
- Appendix contains exact loose-GT numbers for PPR, H2-proxy, Amygdala.
- Rebuttal answer fits under 120 words.

### Issue 5 — Multi-Hop Results Are Over-Complicated And May Distract

**Reviewer attack.** The public multi-hop trio is not where the value mechanism
is active, and the paper repeatedly warns that it is same-runner, MiniLM/OpenIE,
not HippoRAG2 reproduction. This is scientifically honest but rhetorically messy.
It risks making reviewers feel the paper is defending a weak comparison rather
than leading with its true memory contribution.

**Evidence in PDF.** Pages 5--7 spend substantial text on same-runner scope,
published anchors, bge-m3, strict NV, PropRAG, and external anchors.

**Why this hurts.** Reviewers have limited patience. Too much defensive baseline
language can make the paper seem less confident.

**To Do.**

- Shorten the multi-hop narrative by 15--20%.
- Move redundant same-runner caveats to one table note and one limitations item.
- Reframe the multi-hop trio as "retrieval-fidelity sanity check," not a major
  result.

**Acceptance metric.**

- Section 4.2 reduced by at least 80 words.
- No more than 2 main-text paragraphs discuss HippoRAG2 anchor caveats.
- Table 1 note remains complete enough to prevent misinterpretation.

### Issue 6 — Mem0 Being Statistically Tied Weakens The Claimed Practical Win

**Reviewer attack.** If Mem0 infer=True gets R@4 = 0.355 and Amygdala gets 0.358
with p = 0.94, then Amygdala is not empirically better than a production memory
baseline on the core memory benchmark. The paper claims interpretability and no
retrieval-time LLM cost, but the headline metric is tied.

**Evidence in PDF.** Page 5 states Amygdala is statistically tied with Mem0 on
both metrics. Table 2 shows almost identical LongMemEval R@4.

**Why this hurts.** A reviewer may ask: why accept this if Mem0 already does the
job?

**To Do.**

- Add a small "Amygdala vs Mem0" comparison row in appendix or rebuttal:
  metric tie, cost, interpretability, ablatability, reproducibility, failure mode.
- Avoid saying "beats Mem0."
- Emphasize the scientific contribution: decomposed mechanisms rather than
  absolute performance dominance.

**Acceptance metric.**

- Table has at least 4 columns: R@4, API ingest cost, retrieval-time cost,
  mechanism ablation availability.
- The text explicitly says "statistically tied" and "not a Mem0 defeat."

### Issue 7 — Revision Is A Dead Module In The Current Evidence

**Reviewer attack.** Revision is presented in the framework, figure, and
contributions, but the ablation is null. It may look like a contribution included
for conceptual completeness rather than evidence.

**Evidence in PDF.** Table 3: w/o revision R@4 drop is -0.001. Limitations state
revision is provisional.

**Why this hurts.** Null components make reviewers suspicious of method bloat.

**To Do.**

- Demote revision further in Figure 1 and contributions: "optional future-state
  hook" rather than "component."
- Move detailed revision mechanics to appendix if space is needed.
- Add a dynamic-update pilot only if cached contradictory examples exist; do not
  invent one.

**Acceptance metric.**

- Contribution 4 uses the word "optional" or "provisional."
- Figure labels do not visually place revision at equal weight with value,
  retention, and geometry.
- If a pilot is added, it must have at least 20 contradiction/update examples and
  report pre/post correction retrieval.

### Issue 8 — Figure 1 Is Clearer Now But Still Not A Top-Conference Figure

**Reviewer attack.** The TikZ figure is legible and page-compliant, but it looks
like an explanatory sketch rather than a polished top-conference architecture
figure. It does not visually create a "wow" moment.

**Evidence in PDF.** Page 2 Figure 1 is small, clean, and functional. It is not
visually comparable to high-end NeurIPS/CVPR-style figures.

**Why this hurts.** Not fatal, but first impression matters. A polished figure
could raise perceived maturity.

**To Do.**

- Produce one manually polished vector version after scientific text freezes.
- Keep the same content and size; do not enlarge unless content page boundary is
  preserved.
- Export as PDF/SVG or high-resolution PNG with all labels readable at 100% zoom.

**Acceptance metric.**

- At 100% PDF zoom, all figure labels readable without zooming.
- Conclusion still fully ends on page 8.
- Figure uses no biological brain/amygdala imagery.

### Issue 9 — The Paper Is Too Dense And Defensive

**Reviewer attack.** The paper reads like it has been patched against many
reviewer attacks. It is honest, but the flow is heavy: many caveats, many
protocol notes, many appendix references. A reviewer may lose the main story.

**Evidence in PDF.** Pages 5--8 contain dense tables, long notes, multiple
scope disclaimers, and repeated external-anchor language.

**Why this hurts.** Dense presentation can lower clarity and excitement even when
the evidence is strong.

**To Do.**

- Compress repeated caveats and replace some prose with a concise "Claim scope"
  table.
- Make the first two pages carry the main story without needing appendix trust.
- Reduce defensive language where the limitation is already in table notes.

**Acceptance metric.**

- Remove at least 150 words of repeated caveats from Sections 4.1--4.3.
- Add or preserve one compact scope table / matrix.
- No loss of required caveats in limitations or table notes.

### Issue 10 — The Absolute Downstream Answer Scores Are Still Low

**Reviewer attack.** Fixed-answer EM/F1 improves from PPR/H2, but Amygdala still
gets EM/F1 = 0.130/0.208. That is not high answer quality. The result supports
retrieval-to-answer transfer, not a strong agent outcome.

**Evidence in PDF.** Page 6 reports fixed-answer EM/F1 and properly scopes it.

**Why this hurts.** Reviewers may ask whether improved retrieval matters if
downstream answers remain poor.

**To Do.**

- Add a small interpretation sentence: "absolute answer scores remain low because
  the generator and context budget are fixed; the purpose is controlled transfer,
  not end-to-end QA optimization."
- If possible, report answerability / insufficiency rate more prominently because
  it is easier to interpret.

**Acceptance metric.**

- Main text contains the "absolute scores remain low" caveat.
- Insufficient-answer rate is reported next to EM/F1.
- No claim of end-to-end generation SOTA.

### Issue 11 — N=100 Mechanism Ablations Are Still A Sample-Size Weakness

**Reviewer attack.** The main ablation table is N=100. N=500 confirms full vs PPR
but not necessarily every mechanism. This is good but not perfect.

**Evidence in PDF.** Table 3 is N=100; footnote says N=500 confirms full vs PPR.

**Why this hurts.** A statistically conservative reviewer may want mechanism
ablation robustness at larger N.

**To Do.**

- Add a one-line limitation that N=500 confirms overall lift, not all mechanism
  rows.
- Prepare a rebuttal table explaining why N=500 mechanism rows are coarse-snapshot
  caveats.

**Acceptance metric.**

- The limitation is visible in main text or appendix.
- No text implies all N=100 mechanism ablations are replicated at N=500.

### Issue 12 — The Evidence Boundary Matrix Is In Appendix, Not In The Main Story

**Reviewer attack.** The paper's biggest strength is honesty about positive,
scoped, negative, and boundary rows. But the evidence-boundary matrix lives in
appendix. Reviewers may not read it.

**Evidence in PDF.** Main text references Appendix D, but the matrix is not in
the 8-page content.

**Why this hurts.** The paper's trust-building structure may be invisible to
reviewers who only read main pages.

**To Do.**

- Add a one-sentence pointer in Discussion: "Appendix D provides an evidence
  boundary matrix separating positive, scoped, and negative rows."
- Already partly present; make sure it is not buried.

**Acceptance metric.**

- Discussion contains explicit "positive/scoped/negative/boundary" phrase.
- Appendix table has all rows aligned with main text claims.

### Issue 13 — Reproducibility Depends On Third-Party LLM APIs

**Reviewer attack.** LLM-judged value and Mem0 fact extraction use third-party
models. Even with caches, exact external reproduction may be difficult.

**Evidence in PDF.** Appendix mentions Claude Sonnet and prompt hash. Main text
emphasizes released artifacts.

**Why this hurts.** Reproducibility standards are stricter for LLM pipeline
papers.

**To Do.**

- State that all reported table numbers are reproducible from released cached
  snapshots without re-calling third-party APIs.
- Separate "rebuild from scratch" from "verify reported numbers."

**Acceptance metric.**

- Reproducibility section has two modes: cached verification and full rebuild.
- Cached verification command exists and does not require paid API access.

### Issue 14 — The Name "Amygdala" Still Carries Biological Risk

**Reviewer attack.** Even with a disclaimer, "Amygdala" invokes cognitive /
neuroscience framing. HippoRAG already uses neurobiological inspiration; this may
look like branding rather than substance.

**Evidence in PDF.** Page 1 has a disclaimer, which helps. But the title and name
still prime biology.

**Why this hurts.** A reviewer hostile to metaphor-heavy papers may penalize the
name.

**To Do.**

- Keep the disclaimer.
- Do not add any additional biology language.
- If possible, frame the name in camera-ready only as "salience-gated metaphor."

**Acceptance metric.**

- Grep active paper: no "brain", "neuron", "synapse", "biological" except the
  disclaimer.
- Figure contains no biological imagery.

### Issue 15 — The Paper Still Does Not Show An End-To-End Agent Task

**Reviewer attack.** This is a memory retrieval paper for LLM agents, but the
main evidence is retrieval recall, answerability, and fixed-answer transfer. It
does not show a live long-horizon agent improving over time in an end-to-end
interactive task.

**Evidence in PDF.** Benchmarks are retrieval / memory QA / fixed-answer transfer.

**Why this hurts.** The title says "Long-Term LLM Agents"; reviewers may expect
agent-level outcomes.

**To Do.**

- Add a limitation: "We evaluate retrieval-centered memory behavior, not a full
  deployed agent loop."
- Do not run a heavy new agent benchmark unless already cached.
- If a cached mini agent trace exists, include it only as qualitative support.

**Acceptance metric.**

- Limitation explicitly says "retrieval-centered evaluation."
- No title/abstract sentence implies deployed agent performance.

## Prioritized Action Plan

### P0 — Must Fix Before Submission

1. Add leakage-audit sentence for LLM-judged value.
2. Add "absolute answer scores remain low" caveat beside EM/F1.
3. Add a clear cached-verification vs full-rebuild reproducibility statement.
4. Ensure Figure 1 remains readable and page 9 starts with Limitations.

### P1 — Strongly Recommended

1. Add one mechanism case study with actual particle IDs.
2. Add prediction/evidence-status mini-table for theory claims.
3. Compress multi-hop defense text by at least 80--150 words.
4. Add Amygdala-vs-Mem0 practical comparison table.

### P2 — Optional Polish

1. Manual Illustrator redraw of Figure 1 without changing layout footprint.
2. Move some repeated caveats into a claim-scope table.
3. Prepare rebuttal snippets for postgt, Mem0 tie, and LLM judge leakage.

## Acceptance Bar

The paper becomes robust against a harsh 4/5 review when:

- No core claim depends on a hidden protocol choice.
- LongMemEval value-score input fields are auditable.
- Mem0 tie is framed as mechanism interpretability / cost, not performance win.
- One concrete mechanism case demonstrates why the method is more than reranking.
- Page 9 begins with Limitations and all content ends on page 8.
- Figure 1 is readable at 100% zoom.

## Final Brutal Verdict

This is a good paper, not yet an unquestionable paper. The biggest remaining risk
is not missing experiments; it is whether reviewers believe the contribution is a
principled memory framework rather than an effective but benchmark-tailored
reranker. The current package is likely accept-leaning, but to survive a hostile
reviewer, it needs sharper leakage control, one concrete mechanism trace, and
cleaner explanation of why a Mem0-tied method is still scientifically valuable.


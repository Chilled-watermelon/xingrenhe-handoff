# 2026-05-16 Issue Resolution Matrix

This file converts the chief-reviewer problem list into scientist-facing
solutions and executable tasks. The goal is to improve acceptance probability
without adding unsupported claims or heavy experiments.

## 1. Figure 1 Missing / Weak First Impression

Reviewer attack: the first page is text-heavy and the method is not visually
legible within five seconds.

Scientific solution: use a HippoRAG-style narrative architecture figure: concrete
retrieval failure -> Amygdala memory graph -> retrieval computation/output. Do
not insert low-quality generated figures.

Execution:

- [x] Archive weak candidates and rejected drafts.
- [x] Prepare V22 prompt: `figures/prompts/figure1_architecture_prompt_v22_hipporag_style.md`.
- [x] Mark Figure 1 as paused in `figures/README.md` and submission docs.
- [x] When Banana/high-quality image path is available, generate or manually draw
  a candidate and run visual QA.
- [x] Insert only if Conclusion remains on page 8.

Status: **inserted and page-compliant**. Remaining risk is manual formula and
typography polish before final upload.

## 2. Theory Is Coherent But Not Deeply Predictive

Reviewer attack: the formalism is operational but does not prove answer
correctness, multi-hop reasoning, or generalization.

Scientific solution: explicitly frame theory as retrieval-mechanism formalization,
not a performance guarantee. Keep PPR reduction conservative.

Execution:

- [x] Method already states the claim is scoped to retrieval over the defined
  state space.
- [x] Add / preserve language that the PPR reduction is a relation to graph
  retrievers, not a reproduction or guarantee.
- [x] After any future theory edits, grep for overclaim terms.

Status: **upgraded and pilot-backed on 2026-05-16**. The manuscript now adds a
compact design principle and cached-artifact audit: value-decoupled PPR-miss
cases show mean $\Delta$R@4 $=+0.333$ versus $+0.023$ for other queries.
Temporal and graph-path proxies are deliberately scoped as mixed diagnostics.

## 3. Amygdala Naming Risk

Reviewer attack: the name implies biological modeling or cognitive/neural claims.

Scientific solution: Amygdala is a salience-gated memory metaphor only. It should
not appear as an anatomical or neuroscience claim.

Execution:

- [x] Main text includes a boundary sentence: "salience-gated memory metaphor, not
  a claim about biological neural modeling."
- [x] Figure prompts explicitly ban brain, biological amygdala, neurons, and
  eye-like salience gates.
- [ ] Final figure caption must avoid biology language.

Status: **closed in text; pending final figure/caption**.

## 4. HippoRAG2 / Same-Runner Fairness Risk

Reviewer attack: local results are not a faithful HippoRAG2 implementation
reproduction.

Scientific solution: keep the distinction between same-runner retest and
published external anchors. The strict NV run answers weak-embedder concerns, not
every implementation-detail concern.

Execution:

- [x] Abstract, table note, limitations, and conclusion state published HippoRAG2
  cells are external anchors.
- [x] Strict NV-Embed-v2 is described as same-runner retest.
- [ ] Any future figure/caption must not imply official HippoRAG2 defeat.

Status: **closed unless future text drifts**.

## 5. LongMemEval Is The Main Evidence, Multi-Hop Is Support

Reviewer attack: the paper might be overselling graph-RAG / multi-hop QA results.

Scientific solution: make LongMemEval the mechanism benchmark and multi-hop the
retrieval-fidelity / robustness check.

Execution:

- [x] Abstract and contributions identify LongMemEval postgt as central
  value-governed evidence.
- [x] Experiments section says multi-hop trio measures same-runner fidelity and
  extension rows are not leaderboard claims.
- [ ] In final talk track / rebuttal, lead with LongMemEval, not MuSiQue.

Status: **closed in manuscript**.

## 6. Value Scorer Robustness / Bias Risk

Reviewer attack: LLM-judged value may be prompt-specific, benchmark-specific, or
tuned to outcomes.

Scientific solution: pre-specify scorer choice by annotation availability and
query structure; expose prompt, parser, agreement checks, and entity-free checks;
avoid implying the LLM judge is universal.

Execution:

- [x] Method states the scorer is selected by a pre-specified annotation/query
  rule.
- [x] Appendices provide prompt, parser, decision rule, cross-family agreement,
  and entity-free checks.
- [x] Add explicit main-text sentence that scorer choice is fixed before metric
  inspection and not tuned per outcome.

Status: **closed after main-text patch**.

## 7. Revision Contribution Is Weak

Reviewer attack: why include revision if ablation shows almost no ranking gain?

Scientific solution: revision is not a ranking module; it is a future-state
maintenance hook for contradiction handling in persistent memory.

Execution:

- [x] Method says revision is safety mechanism, not ranking optimizer.
- [x] Contributions label it provisional.
- [x] Add main-text sentence clarifying that the reason to retain it is persistent
  memory maintenance, not one-shot recall improvement.

Status: **closed after main-text patch**.

## 8. Table / Result Density

Reviewer attack: the paper is dense and tiring to parse.

Scientific solution: do not hide caveats, but avoid adding more dense text unless
it closes a real attack. Use Figure 1 later for compression rather than more
paragraphs.

Execution:

- [x] Current pages compile with Conclusion on page 8.
- [x] No overfull hbox / undefined references.
- [x] Do not add nonessential text before Figure 1 is solved.
- [x] After any figure insertion, re-render page images.

Status: **stable after Figure 1 and theory-prediction audit insertion**; no
further main-text expansion recommended.

## 9. Fixed-Answer Transfer Is Auxiliary

Reviewer attack: N=100 fixed generator is not a benchmark-native generation
leaderboard.

Scientific solution: keep it as scoped evidence that better retrieval can improve
answer-bearing contexts under fixed top-4 contexts and one deterministic answer
model.

Execution:

- [x] Experiment text already says it is not a benchmark-native generation
  leaderboard claim.
- [x] Add slightly tighter wording: this check does not establish generation
  generality across models.

Status: **closed after main-text patch**.

## 10. Portal / Delivery Risk

Reviewer/desk-reject attack: format, appendices, venue selection, anonymity, or
reviewer-registration obligations are mishandled.

Scientific solution: use official sources and maintain an upload checklist.

Execution:

- [x] Confirm official ARR / EMNLP deadlines and rules.
- [x] Restore official ACL style header.
- [x] Confirm A4 size, page counts, appendices after references, limitations
  placement, single-PDF requirement, software/data 200MB archive limit.
- [x] Write `submission/upload_checklist_2026-05-16.md`.
- [ ] At actual submission, select EMNLP 2026 in ARR May 2026 and make sure all
  authors complete reviewer registration by 2026-05-27 AoE.

Status: **documentation closed; actual portal action pending**.

## Verification After Stable-9 Patch Set

Applied manuscript patches:

- Value scorer: main text now states the scorer family is fixed before metric
  inspection and not tuned separately for a benchmark outcome.
- Revision: main text now explains why the hook remains useful for persistent
  contradiction state despite near-zero same-query ranking gain.
- Fixed-answer transfer: main text now states this is not a generator-agnostic QA
  generality claim.
- Figure 1: best Banana-generated architecture figure is inserted and the review
  build remains page-compliant.
- Theory-prediction pilot: cached LongMemEval analysis supports the central
  value-decoupled PPR-miss prediction and scopes weaker probes honestly.

Build check:

- `paper/main.pdf`: 21 pages, A4.
- `paper/main_review.pdf`: 10 pages, A4.
- Conclusion begins and ends on page 8; page 9 starts with Limitations and later
  References.
- No `Overfull`, undefined citation/reference, or LaTeX error matches were found
  in the latest logs.

Current conclusion: **the main scientific attack surface is reduced without
adding heavy runs**. Fresh stable-95 review now estimates 4.70--4.80/5
(internal 95--96/100 for manuscript dimensions). Remaining blockers are human
portal confirmation and optional figure polish.


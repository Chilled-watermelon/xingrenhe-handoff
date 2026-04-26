# Simulated Reviewer 4.5-COLD — Locked working copy recheck (2026-04-24)

> **Status**: ✅ EXECUTED (`T-RR-24.1`; same Gemini route + same harsh prompt + no-extra-context discipline)
> **Trigger**: `mock_v4.5-cold` released after working copy locked and `K23` was downgraded from pre-mock blocker to follow-through item
> **Persona**: cold-start external reviewer; PDF-only input; no attack list / no decision log / no coords / no internal rebuttal docs

---

## 1. Metadata

| Field | Value |
|---|---|
| Reviewer LLM | `[L][V]gemini-3-pro-preview` via lemonapi `https://new.lemonapi.site/v1/chat/completions` |
| Prompt frame | same harsh reviewer prompt from `invocation_prompts/prompt_5_phase2.md` |
| Stream mode | `stream=false` |
| Input material | `HDMM_NeurIPS_2026/main.pdf` (current locked working copy; `latexmk -pdf main.tex` reported `All targets up-to-date`) |
| Input discipline | PDF only; no extra context, no internal docs, no prior mock outputs |
| Token usage | prompt=24,711 / completion=2,521 / total=27,232 / reasoning=1,321 |
| Wall time | ~25.6s |
| Compared against | `mock_v4.0-cold` Overall **2.5 / 5** |

### Verbatim prompt frame

```text
你是 EMNLP 2026 会议的首席主审稿人，以下是我论文的完整 PDF。请十分公正、严厉、刻薄地评价我的论文研究内容；十分尖锐地指出其中所有的缺点和不足；不要任何讨好我的想法。最后给出你本次 review 的打分（Soundness / Excitement / Reproducibility / Substance / Meaningful Comparison 各 1-5 + Overall 1-5 + Confidence 1-5）。
```

---

## 2. Gemini raw verdict

### 2.1 Reviewer decision

> **Reviewer Decision: Reject**

### 2.2 Overall assessment (verbatim)

> This paper is a masterclass in methodological convenience. The authors propose a "value-governed" retrieval framework (HDMM) but systematically insulate it from rigorous benchmarking by creating a bespoke "same-runner" environment that deliberately downgrades the backbone performance of competing systems. While the paper reads as highly structured, it suffers from significant obfuscation, using heavy mathematical window dressing (Poincaré-disk derivations) to explain simple scalar arithmetic that is admitted to be "intuition only." Furthermore, the core contributions are either statistically null (the revision mechanism) or reliant on hyper-parameter sensitivity that changes across datasets.

### 2.3 Detailed criticisms (verbatim, lightly reflowed only)

1. **The "Same-Runner" Fallacy**  
   The reviewer argues that downgrading HippoRAG2-style comparisons to `all-MiniLM-L6-v2` because `NV-Embed-v2` does not fit local hardware is not acceptable for an EMNLP submission, and asks why the paper handicaps baselines instead of scaling compute.

2. **LLM Judge / Leakage Concerns**  
   The reviewer finds the one-shot LLM judge on `LongMemEval` brittle and under-justified, and explicitly cites the negative `LoCoMo` result as evidence that the scoring logic may be overfit to certain document distributions.

3. **The "Revision" Sham**  
   The reviewer again treats the revision mechanism as padding: if it is statistically null under both cosine-conflict and NLI-based triggers, it should be removed rather than presented as a core component.

4. **Geometric Obfuscation**  
   The reviewer says the Poincare / Riemannian framing remains academic theater because the paper itself admits the runtime is simple scalar arithmetic.

5. **Benchmark Dodging**  
   The reviewer reads the repeated "extension-only" / "diagnostic" caveats as evidence that the method does not really beat SOTA under benchmark-native conditions.

### 2.4 Specific questions for the authors (verbatim)

- **Re: Protocol Delta:** If the official HippoRAG2 stack were run on a cloud A100 instance, how much of the multi-hop gain would disappear?
- **Re: LLM Scoring:** Was the judge evaluated under an entity-blinded prompt, and how do the authors prove it is not relying on entity frequency rather than "value"?
- **Re: Cross-bench consistency:** If the organizing principle is so strong, why does it fail on `LoCoMo` and appear brittle across corpora?

---

## 3. #5-RR mapping to current attack surface

| Reviewer issue | Current attack mapping | Current status after `mock_v4.5-cold` | Owner | Deadline | 1-line action |
|---|---|---|---|---|---|
| Same-runner fallacy / downgraded baselines | `K23` | **STILL HARD OPEN** | `#1-CS` + `#4-EB` | `D-24.1` 2026-04-26 12:00 | decide cloud go/no-go; otherwise ship explicit blocker + commitment |
| LLM judge brittleness / leakage concern | `K52` + legacy `K10` flavor | **REOPENED / still salient** | `#1-CS` + `#3-EA` standby | verdict +60 min for memo decision | approve principled-rule memo unless science side can rebut from existing appendix only |
| Revision sham / padding | `K12` | **STILL OPEN** despite provisional demotion | `#2a-PW` | already landed; next = post-mock owner follow-up | keep provisional framing; do not re-upgrade revision claim |
| Geometric obfuscation | `K50` | **REOPENED / still salient** | `#2a-PW` + `#1-CS` | verdict +60 min for memo decision | approve supplementary memo if needed; current disclaimer did not fully neutralize reviewer skepticism |
| Benchmark dodging / protocol delta | `K49` + `K23` spillover | **STILL OPEN** | `#2a-PW` + `#4-EB` | 2026-04-26 EOD | keep reference-setting wording and pair with K23 packet |
| Pretentious jargon | `K51` | **NOT re-opened in top-line verdict** | `#2a-PW` | none immediate | no extra memo now |

---

## 4. Scores

| Dimension | Score | Basis |
|---|---|---|
| Soundness | **2 / 5** | geometry-runtime disconnect + brittle judge + null revision |
| Excitement | **2 / 5** | useful framing, but reviewer sees mostly weighted PageRank with heuristics |
| Reproducibility | **2 / 5** | same-runner/protocol-delta story still blocks claim-level reproducibility |
| Substance | **2 / 5** | one core mechanism null; multi-bench story narrowed by many caveats |
| Meaningful Comparison | **1 / 5** | reviewer rejects proxy-vs-official baseline framing as insufficient |
| **Overall** | **2 / 5** | **Reject / Strongly reject** |
| Confidence | **5 / 5** | direct Gemini output |

### Delta vs `mock_v4.0-cold`

| Item | `mock_v4.0-cold` | `mock_v4.5-cold` | Delta |
|---|---:|---:|---:|
| Overall | 2.5 / 5 | 2.0 / 5 | **-0.5** |
| Primary blocker | K50 + K12 + K23 | **K23 still #1**, plus K50 / K52 persist | harsher |
| K51 jargon | explicit weakness | not top-line weakness | improved |
| Narrative fix effect | partial | insufficient for external reviewer | negative net verdict |

---

## 5. #5-RR post-mock decisions

1. **D-24.2 (K50 memo)**: **APPROVE**  
   The reviewer still treats the geometry framing as obfuscation even after the "intuition only / scalar runtime" disclaimer. A short, explicit K50 memo remains justified.

2. **D-24.3 (K52 memo)**: **APPROVE**  
   The reviewer directly re-attacked the LLM-judge path as brittle / potentially overfit. A principled-rule memo for estimator choice remains justified.

3. **D-24.1 (cloud A100 go/no-go)**: **now more urgent, not less**  
   The raw verdict makes K23 the surviving headline blocker. If there is any budget for same-runner `NV-Embed-v2 + GPT-OpenIE`, this is the one experiment with the highest rebuttal leverage.

---

## 6. Reviewer summary for coordinators

- `mock_v4.5-cold` did **not** validate the current "READY" optimism; the harsh external reviewer still sees the paper as structurally unfair on comparisons.
- The paper is now more honest than `mock_v4.0-cold` assumed, but honesty alone did not restore reviewer trust.
- `K23` remains the central blocker.
- `K50` and `K52` both still need follow-up memo-level reinforcement.
- `K51` appears materially de-risked.

### Bottom line

> **Current locked working copy is still Reject-facing under a cold-start external reviewer.**  
> The paper looks better organized and more honest than before, but the reviewer still does not buy the comparison story, the LLM-judge story, or the geometry story strongly enough to move out of rejection territory.

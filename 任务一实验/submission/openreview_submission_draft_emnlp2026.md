# EMNLP 2026 / ARR OpenReview Submission Draft

Date: 2026-05-21

## Official Links

- EMNLP 2026 official site: https://2026.emnlp.org/
- EMNLP 2026 main conference CFP: https://2026.emnlp.org/calls/main_conference_papers/
- ARR 2026 May OpenReview submission site: https://openreview.net/group?id=aclweb.org/ACL/ARR/2026/May
- ARR 2026 general OpenReview group: https://openreview.net/group?id=aclweb.org%2FACL%2FARR%2F2026
- EMNLP commitment link after ARR reviews/meta-review: https://openreview.net/group?id=EMNLP
- ARR submission-form fields: https://aclrollingreview.org/submissionform

Important EMNLP 2026 policy: for the ARR 2026 May cycle, select EMNLP 2026 as the intended conference at submission time. The CFP says this choice is binding for EMNLP 2026.

## File To Upload

Current OpenReview upload:

`/Users/ginger/Desktop/02_论文项目与论文工厂/01_当前论文项目/杏仁核/任务一实验/submission/final_pdf/Amygdala_EMNLP2026_submission_OpenReview_compressed_20260526_lock.pdf`

Current check: 24 pages, 1,448,146 bytes. Title/abstract match the revised memory-state retrieval version; the compressed PDF text scan contains no local path/TODO/unresolved-reference/author-leakage markers. This lock build standardizes bibliography metadata so published works use formal proceedings/venue records while arXiv formatting is reserved for preprints, preserves the stable table/figure layout, and keeps HippoRAG\,2 cited in the introduction, related work, experimental protocol, limitations, and appendix comparison notes. OpenReview API PDF path after upload: `/pdf/7bc4aff6cdb644486a7ff0d6d7a8a7ec31c3dda6.pdf` (verified online).

## OpenReview Fields

### Title

Amygdala: Value-Governed Memory State Retrieval for Long-Term LLM Agents

### Paper Type

Long paper

### Intended / Preferred Venue

EMNLP 2026

If the form asks for an acronym, use:

EMNLP

If the ARR May cycle form has a binding venue selector, select:

EMNLP 2026

### Primary Area

LLM Agents

### Secondary / Relevant Areas

Information Retrieval and Text Mining; Question Answering; Dialogue and Interactive Systems; Resources and Evaluation; Interpretability and Analysis of Models for NLP

### TL;DR

Amygdala is a value-governed memory-state retriever for long-term LLM agents that uses value, time-aware retention, and bounded availability ranking to recover high-value memories missed by similarity or graph retrieval.

### Abstract

Long-horizon LLM agents increasingly face value-decoupled retrieval: top-ranked memories can be semantically close to a query while missing what is important, current, or still available for the user. We study this failure regime as memory-state retrieval and introduce Amygdala, a training-free retriever that attaches value and time-aware retention states to memories, then ranks them by a bounded availability distance. On LongMemEval (postgt), Amygdala raises Recall@2 from 0.086 / 0.113 to 0.265 and Recall@4 from 0.135 / 0.175 to 0.358 over PPR / an H2-style proxy. The lift remains positive at N=500 over PPR (delta R@4 = +0.253, paired bootstrap p<1e-4), while same-snapshot module ablations at n=100 show that value scoring, time-aware retention, and bounded-state ranking each contribute under the main setting. A non-LLM NPMI value channel confirms the direction of the effect; a frozen LLM value annotation gives the headline magnitude without retrieval-time LLM calls. Compared with Mem0, Amygdala trades LLM fact extraction for a decomposed state mechanism: Mem0 is stronger on knowledge updates, while Amygdala is stronger on multi-session and temporal retrieval and exposes each ranking ingredient to ablation.

### Keywords

long-term memory; LLM agents; retrieval-augmented generation; graph retrieval; personalized memory; temporal retention; memory-state retrieval; value-aware retrieval; LongMemEval

### Contribution Type

Empirical methods / systems and evaluation paper.

Current OpenReview selected contribution types:

- NLP engineering experiment
- Data analysis

Suggested wording if the form asks for contribution summary:

This paper identifies value-decoupled retrieval as a failure regime in long-term LLM-agent memory and proposes Amygdala, a training-free value-governed retrieval framework with separable value, retention, and bounded-state reachability components. The main claim is supported by LongMemEval mechanism ablations, N=500 sample-size robustness, non-LLM scorer checks, Mem0 operating-regime analysis, and transfer/scope analyses.

## Authors Field

OpenReview backend should contain the real authors and emails. The PDF must remain anonymous.

Current OpenReview author order:

1. Hao Jiang (`~Hao_Jiang43`)
2. Jinhao Chen (`~Jinhao_Chen6`)
3. Kaiwen Deng (`~Kaiwen_Deng4`)
4. Yijie Sun (`~Yijie_Sun1`)
5. Houcai Shen (`~Houcai_Shen1`)
6. Wenming Yang (`~Wenming_Yang1`)

Author-change justification recorded on OpenReview:

Initial ARR submission metadata correction before the deadline: adding omitted coauthors Kaiwen Deng and Yijie Sun, placing Kaiwen Deng after Jinhao Chen and Yijie Sun between Kaiwen Deng and Houcai Shen.

Corresponding-author note:

The ARR/OpenReview submission form currently exposes no separate corresponding-author/contact-author field. Keep the blind PDF anonymous during review. For the non-anonymous/camera-ready version, mark Wenming Yang as the first corresponding author and Houcai Shen as the second corresponding author if the venue or publisher form supports multiple corresponding authors.

Do not put real names, affiliations, acknowledgments, non-anonymous repository URLs, or identifiable file paths in the PDF.

During EMNLP commitment, the CFP says author list additions/deletions are not allowed, though author order may be modified. Therefore, include every real author correctly at ARR submission time.

## Previous Submission / Resubmission Fields

If this is the first ARR submission:

- Previous URL: leave blank.
- Previous PDF: leave blank.
- Response PDF: leave blank.
- Reviewer/Editor Reassignment Request: leave blank.
- Reviewer/Editor Reassignment Justification: leave blank.

If this has a previous ARR OpenReview URL, fill it here before submission:

- Previous URL: not applicable for the current first-submission setting.
- Previous PDF: not applicable.
- Response PDF: not applicable.

## Preprint Fields

Recommended default:

- Existing non-anonymous preprints: None.
- Public anonymous ARR preprint: No, unless you intentionally want ARR to publish the anonymized submission publicly.

If there is already a public non-anonymous arXiv/GitHub/project page, list it truthfully in Existing Preprints and make sure the PDF is still properly anonymized.

## Software / Data Upload

Recommended default for first submission:

- Software: leave blank unless an anonymized `.zip`/`.tgz` artifact has been cleaned.
- Data: leave blank unless an anonymized `.zip`/`.tgz` artifact has been cleaned.

If uploading artifacts, make sure there are no real usernames, absolute local paths, API keys, hidden metadata, Git remotes, non-anonymous URLs, or author-identifying comments.

## Consent Fields

- Consent to Review: Yes. All listed authors must complete the ARR May author form by 2026-05-29 19:59 China Standard Time, as shown in the OpenReview Author Tasks panel.
- Consent to Share Data: author decision. Recommended: Yes if comfortable with anonymized metadata sharing; this does not include paper text, titles, review text, or names according to the ARR form.
- Author registration status checked from Hao Jiang's OpenReview account on 2026-05-26: global Tasks shows `0 pending tasks and 1 completed task`; the completed task is `Authors Submitted Author Form` / `Submitted Author Profile Form` signed by `~Hao_Jiang43` on 2026-05-24 20:45. This account does not expose per-coauthor completion status; coauthors should verify from their own OpenReview accounts.

## Responsible NLP Checklist Draft

Use this as a starting point; final answers must match the exact OpenReview checklist wording.

### Research Uses Human / User Data?

Yes, the paper evaluates long-term memory and personalized retrieval using public benchmarks such as LongMemEval, LoCoMo, and LaMP-QA. The submission does not introduce a newly collected human-subject dataset.

### New Dataset?

No. The paper uses existing public benchmarks and derived retrieval/audit artifacts.

### New Annotation?

Partially. The headline LongMemEval setting uses a one-time memory-state value annotation channel. The paper states that the scorer receives only memory snippets and not test questions, answers, gold IDs, retrieved candidates, or metric feedback. The value snapshot is reused for all queries and ablations.

### Model / API Use?

Yes. The paper reports use of existing embedding/retrieval stacks and a one-time LLM value judge for a memory-state annotation channel. Retrieval-time LLM calls are not used in the headline Amygdala inference after the value snapshot is built.

### Privacy / Sensitive Information?

The work evaluates on public benchmark data. It does not claim deployment on private user data. The limitations should preserve the boundary that real-world memory agents may require stronger privacy, consent, and deletion controls.

### Risks / Misuse

Potential risks include retrieval of stale or sensitive user memories, over-personalization, and misplaced trust in automatically scored memory value. The PDF now discusses this in the Limitations section, while scoping the work to offline public benchmarks and noting that real deployment would require consent, deletion, privacy, and auditing controls.

### Artifact Licenses / Terms

Yes. The PDF now states in the Limitations section that the work uses existing public research artifacts, cites their original creators, and leaves benchmark licenses and terms of use governed by the source datasets and systems. It does not release a new dataset.

### Limitations

The PDF includes a dedicated Limitations section before References. Key limitations include same-runner rather than full leaderboard reproduction for some benchmarks, extension-only LoCoMo/LaMP-QA settings, single backbone embedding stack for headline runs, benchmark-specific value scoring behavior, potential deployment risks for memory retrieval, artifact license/terms scope, and the absence of a dedicated dynamic-update benchmark for revision.

### AI Assistance / Paper Integrity

Suggested disclosure if the submission form asks:

The authors used AI assistance for language polishing, literature search support, and internal consistency checks. All claims, citations, experiments, and reference metadata were manually audited by the authors. The bibliography was checked for unresolved citations, duplicate keys, anonymous placeholders, local-file-only references, and hallucinated or unverifiable entries before submission.

## Final Pre-Submission Checklist

- Upload only the current OpenReview compressed PDF above unless a newer PDF is compiled.
- Confirm the PDF is anonymous.
- Confirm EMNLP 2026 is selected in the ARR May cycle venue selector.
- Confirm every real author is listed in OpenReview backend before submission.
- Confirm all authors know they must complete the ARR May author form by 2026-05-29 19:59 China Standard Time.
- Confirm there is no dual submission.
- Confirm no non-anonymous repo or artifact is uploaded.
- Submit at least one hour before the deadline.

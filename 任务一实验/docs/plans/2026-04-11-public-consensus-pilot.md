# Public-Consensus Pilot Execution Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build and run a first public-consensus pilot that maps the current HDMM codebase onto recognized benchmarks and strong baselines, producing a first usable evidence chain for EMNLP 2026.

**Architecture:** Reuse the existing `MuSiQue` graph-retrieval pipeline as the first runnable nucleus, then generalize the data loader / runner interface to cover `2WikiMultihopQA`, `LongMemEval`, and `LaMP-QA`. Keep all main results on public benchmarks only; synthetic tasks are appendix-only sanity checks.

**Tech Stack:** Python 3.10, Hugging Face datasets, OpenAI-compatible API, sentence-transformers, NetworkX, PyTorch, markdown + CSV result aggregation.

---

## Scope Freeze

### Main-track pilot benchmarks

- `MuSiQue`
- `2WikiMultihopQA`
- `LongMemEval`
- `LaMP-QA`

### Main-track pilot baselines

- Multi-hop retrieval:
  - `Contriever` or current dense retriever
  - `IRCoT` proxy or equivalent iterative baseline if implementation cost is acceptable
  - `HippoRAG 2`
  - `HDMM`

- Long-term memory / personalization:
  - `Long Context`
  - `RAG`
  - `MemoryBank` proxy if runnable
  - `MemoryOS` proxy if runnable
  - `Mem0` proxy if runnable
  - `HDMM`

### Appendix-only

- Synthetic mechanism sanity
- legacy Sotopia / whitehat / private arena results

---

## Deliverable A

### Pilot task list

#### Task 1: Audit runnable assets and freeze the pilot interface

**Files:**
- Read: `experiments/build_musique_sandbox.py`
- Read: `experiments/verify_musique_sandbox.py`
- Read: `memory/graph_builder.py`
- Read: `memory/build_trinity_cache.py`
- Write: `docs/plans/2026-04-11-public-consensus-pilot.md`

**Done when:**
- We know exactly which parts of the MuSiQue pipeline are reusable
- We define a single result schema shared by all pilot benchmarks

#### Task 2: Make the multi-hop pipeline benchmark-generic

**Files:**
- Create: `experiments/build_multihop_public_sandbox.py`
- Create: `experiments/run_multihop_public_pilot.py`
- Modify: `experiments/verify_musique_sandbox.py` only if refactoring reuse is cleaner than duplication
- Create: `data/public_pilot/`

**Goal:**
- Support `MuSiQue` and `2WikiMultihopQA` with one runner
- Emit the same metrics and output artifacts

**Hard requirement:**
- Must use public datasets only
- Must record benchmark source and split in every output JSON

#### Task 3: Add a `LongMemEval` pilot runner

**Files:**
- Create: `experiments/run_longmemeval_pilot.py`
- Create: `data/public_pilot/longmemeval_manifest.json`

**Goal:**
- Evaluate `Long Context`, retrieval baseline, and `HDMM`
- Report at minimum:
  - accuracy
  - Recall@k
  - knowledge-update subset accuracy if available from the benchmark labels

#### Task 4: Add a `LaMP-QA` pilot runner

**Files:**
- Create: `experiments/run_lampqa_pilot.py`
- Create: `data/public_pilot/lampqa_manifest.json`

**Goal:**
- Evaluate whether user-profile memory helps answer generation
- Produce a benchmark score plus a lightweight judge metric for personalization alignment

#### Task 5: Aggregate all pilot outputs

**Files:**
- Create: `experiments/aggregate_public_pilot.py`
- Create: `data/public_pilot/aggregate_results.json`
- Create: `data/public_pilot/aggregate_tables.md`

**Goal:**
- Convert raw JSON outputs into publication-shaped tables
- Separate:
  - main table
  - efficiency table
  - ablation table

#### Task 6: Run first smoke batch

**Order:**
1. `MuSiQue`
2. `2Wiki`
3. `LongMemEval`
4. `LaMP-QA`

**Stop conditions:**
- dataset load failure
- baseline fidelity clearly broken
- output schema mismatch
- API instability causing invalid comparison

#### Task 7: Run first full pilot batch

**Only after smoke passes.**

**Success condition:**
- At least one benchmark in each track yields valid, interpretable outputs
- No private / synthetic data leaks into the main result tables

---

## Deliverable B

### Run order

#### Phase 0: Environment and reproducibility

1. Sync current project to remote machine.
2. Use remote `vfmp_env`.
3. Install missing packages only:
   - `datasets`
   - any benchmark-specific extras
4. Export API variables on remote shell only:
   - `OPENAI_API_KEY`
   - `BASE_URL`

#### Phase 1: First runnable result

1. Build `MuSiQue` sandbox.
2. Build HDMM memory snapshot / graph assets needed for retrieval.
3. Run `MuSiQue` baseline vs HDMM pilot.
4. Verify output schema and metric sanity.

#### Phase 2: Second public multi-hop benchmark

1. Reuse the same runner on `2WikiMultihopQA`.
2. Compare trend against `MuSiQue`.
3. If both trends agree, multi-hop evidence chain is alive.

#### Phase 3: Long-term memory benchmark

1. Implement / run `LongMemEval`.
2. Focus first on:
   - overall accuracy
   - knowledge update
   - temporal reasoning

#### Phase 4: Personalization benchmark

1. Implement / run `LaMP-QA`.
2. Keep evaluation simple and reproducible in pilot:
   - benchmark-native score
   - one judge-based personalization score

#### Phase 5: Aggregate and decide whether to scale

Only scale when all are true:

- public datasets only
- strong baselines runnable
- output tables aligned
- at least one positive and interpretable trend in each main track

---

## Deliverable C

### Result table templates

#### Table 1: Main Pilot Results

| Track | Benchmark | Metric | Long Context | RAG | Strong Baseline | HDMM | Delta vs best baseline | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Long-term memory | LongMemEval | Accuracy | TBD | TBD | TBD | TBD | TBD | public benchmark |
| Long-term memory | LoCoMo | F1 / BLEU / judge | TBD | TBD | TBD | TBD | TBD | add only after pilot pass |
| Personalization | LaMP-QA | Benchmark score | TBD | TBD | TBD | TBD | TBD | public benchmark |
| Multi-hop retrieval | MuSiQue | QA F1 / Recall@5 | TBD | TBD | HippoRAG2 / PropRAG | TBD | TBD | public benchmark |
| Multi-hop retrieval | 2Wiki | QA F1 / Recall@5 | TBD | TBD | HippoRAG2 / PropRAG | TBD | TBD | public benchmark |
| Multi-hop retrieval | HotpotQA | QA F1 / support recall | TBD | TBD | HippoRAG2 / PropRAG | TBD | TBD | optional second batch |

#### Table 2: Baseline Fidelity Check

| Benchmark | Baseline | Our setting | Reported reference range | Our pilot value | Gap | Pass/Fail |
| --- | --- | --- | --- | --- | --- | --- |
| MuSiQue | HippoRAG2 | exact config note | TBD | TBD | TBD | TBD |
| LongMemEval | Long Context | exact config note | TBD | TBD | TBD | TBD |
| LongMemEval | RMM / strongest memory baseline if runnable | exact config note | TBD | TBD | TBD | TBD |
| LaMP-QA | non-personalized baseline | exact config note | TBD | TBD | TBD | TBD |

#### Table 3: Efficiency Table

| Benchmark | Method | Context tokens | Retrieved units | Avg latency | API calls | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| MuSiQue | baseline | TBD | TBD | TBD | TBD | |
| MuSiQue | HDMM | TBD | TBD | TBD | TBD | |
| LongMemEval | baseline | TBD | TBD | TBD | TBD | |
| LongMemEval | HDMM | TBD | TBD | TBD | TBD | |

#### Table 4: Ablation Table

| Benchmark | Full | w/o value | w/o time-aware retention | flat retrieval | w/o revision | Best |
| --- | --- | --- | --- | --- | --- | --- |
| LongMemEval | TBD | TBD | TBD | TBD | TBD | TBD |
| LaMP-QA | TBD | TBD | TBD | N/A | TBD | TBD |
| MuSiQue | TBD | TBD | N/A | TBD | N/A | TBD |
| 2Wiki | TBD | TBD | N/A | TBD | N/A | TBD |

#### Table 5: Evidence Chain Readiness Gate

| Requirement | Condition | Current status |
| --- | --- | --- |
| Public benchmark only | no synthetic in main tables | pending |
| Strong baseline only | baseline has public paper / public code / recent usage | pending |
| Reproducible | command and seed logged | pending |
| Cross-track | at least one valid result in memory / personalization / retrieval | pending |
| Publication-ready | table schema stable | pending |

---

## First commands to run

### Remote setup

```bash
python -m pip install -U datasets
```

### First smoke target

```bash
python experiments/build_musique_sandbox.py
python experiments/verify_musique_sandbox.py --help
```

### First success criterion

The first pilot is considered alive only if `MuSiQue` produces:

- a valid corpus file
- a valid QA file
- a valid metric table comparing baseline and HDMM

without synthetic data entering the main result path.

---

## Reporting rule

Do not report back to the user with "good news" until at least one of the following is true:

1. `MuSiQue + 2Wiki` both show valid public-benchmark improvements, or
2. `LongMemEval` shows a credible gain on update / temporal memory, or
3. all pilot tracks have valid outputs even if gains are mixed.

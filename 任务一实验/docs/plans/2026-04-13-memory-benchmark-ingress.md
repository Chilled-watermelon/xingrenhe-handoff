# Memory Benchmark Ingress Status

## Purpose

Record which target memory benchmarks are directly reachable from the current environment, and which ones are currently blocked at the dataset entry layer.

## Probe Script

Use:

- `experiments/probe_memory_benchmarks.py`

This script checks:

1. builder visibility
2. config visibility
3. sample loading
4. row schema or failure summary

## Current Status

| Benchmark | HF entry tried | Builder | Sample load | Current status |
| --- | --- | --- | --- | --- |
| `LongMemEval` | `xiaowu0162/longmemeval-cleaned` | `OK` | `FAIL` | `HF loader blocked, raw json now available locally` |
| `LongMemEval` alt | `xiaowu0162/longmemeval` | `FAIL` | `N/A` | `entry not valid` |
| `LoCoMo` | `Percena/locomo-mc10` | `OK` | `FAIL` | `HF loader blocked, raw json now available locally` |
| `LaMP-QA` | `alireza7/LaMP-QA` + `Society_and_Culture` | `OK` | `OK` | `ready` |

## Concrete Findings

### LongMemEval

- Builder can be discovered.
- The dataset tries to generate multiple internal splits.
- `longmemeval_m_cleaned` fails during generation.
- So this is not yet a reliable direct entry point for our pipeline.
- We bypassed the loader by downloading official raw files directly:
  - `data/longmemeval_oracle.json`
  - `data/longmemeval_s_cleaned.json`
- A local builder now exists:
  - `experiments/build_longmemeval_coverage.py`
- A compact pilot arena has already been built:
  - `data/longmemeval_s_20q_arena.txt`
  - `data/longmemeval_s_20q_qa.json`
  - `data/longmemeval_s_20q_manifest.json`

### LongMemEval alt

- `xiaowu0162/longmemeval` is not a valid usable entry in the current environment.
- This should not be used as the benchmark source.

### LoCoMo

- Builder is visible.
- The training split starts generating normally.
- Generation still ends with `DatasetGenerationError`.
- So it is currently blocked at ingestion, not yet ready for pipeline integration.
- We bypassed the loader by downloading the official raw file:
  - `data/locomo10.json`
- A local builder now exists:
  - `experiments/build_locomo_coverage.py`
- The first local arena has already been built:
  - `data/locomo_100k_arena.txt`
  - `data/locomo_100k_qa.json`
  - `data/locomo_100k_manifest.json`

### LaMP-QA

- Direct loading works.
- Current confirmed config: `Society_and_Culture`
- Sample schema:
  - `category`
  - `id`
  - `narrative`
  - `profile`
  - `question`
  - `rubric_aspects`
- A retrieval-style adaptation has now been built and evaluated:
  - `experiments/build_lamp_qa_coverage.py`
  - `docs/plans/2026-04-13-lamp-benchmark-result.md`

This is the only target memory benchmark currently confirmed both reachable and experimentally extended in the current environment.

## Immediate Implication

For the next stage of the paper:

- `LaMP-QA` is no longer only an entry point; it is already an extension result.
- `LongMemEval` and `LoCoMo` are no longer blocked at raw data access, but they still need snapshot + retrieval evaluation before they can be treated as paper evidence.

## Recommended Execution Order

1. Keep `LaMP-QA` as the first completed extension result.
2. Finish `LongMemEval` pilot snapshot and retrieval evaluation next.
3. Finish `LoCoMo` snapshot and retrieval evaluation after that.

## Decision

The paper can continue moving immediately, and all three target benchmark families now have a concrete local execution path. The remaining issue is no longer dataset access; it is finishing evaluation.

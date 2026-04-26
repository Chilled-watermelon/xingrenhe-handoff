# Robustness Notes

## Purpose

Record the robustness signals that are already supported by executed artifacts,
without overstating what they mean physically.

This file is a writing aid, not a protocol source of truth.

---

## A. Official Public Trio: `sq` Sweep at `N=200`

Source:

- remote sweep json:
  `data/official_bench/sweeps/sweep_musique-hotpotqa-2wikimultihopqa_n200_sqmulti_20260415T154216Z.json`
- remote eval files:
  `data/official_bench/{musique,hotpotqa,2wikimultihopqa}/eval_gamma1.0_sq{0.4,0.6,0.8}_n200.json`

### Observed results

#### MuSiQue

- `sq=0.4`: `R@2 0.0696 -> 0.2667`, `R@4 0.1304 -> 0.3267`
- `sq=0.6`: identical
- `sq=0.8`: identical

#### HotpotQA

- `sq=0.4`: `R@2 0.1750 -> 0.5600`, `R@4 0.2900 -> 0.7000`
- `sq=0.6`: identical
- `sq=0.8`: identical

#### 2WikiMultiHopQA

- `sq=0.4`: `R@2 0.1975 -> 0.5038`, `R@4 0.3063 -> 0.5887`
- `sq=0.6`: identical
- `sq=0.8`: identical

### Interpretation

Under the current official-bench runner:

- passages are treated as static particles with `m=0, v=1`
- for a given query, `sq` is a scalar constant shared by all passages
- the HDMM score becomes a monotone transform of the same cosine ranking

So:

- this `sq` sweep is useful as a **regression-consistency check**
- it is **not** evidence that `sq` is universally irrelevant
- it should **not** be written as a physical hyperparameter ablation in the paper

Writing rule:

- for official public trio, cite the `sq` / `gamma` sweep only to say
  "the static official runner is ranking-equivalent across these settings"
- reserve true `gamma` / `sq` discussion for tasks with non-zero mass field `m`

---

## B. Memory-Family Rows Already Quantified

Source:

- `docs/plans/2026-04-15-memory-family-quant-summary.md`

### LoCoMo

- vs `PPR`: `R@4 +0.2821`, question-level `58 / 37 / 5`
- vs `HippoRAG2 proxy`: `R@4 +0.2548`, question-level `54 / 40 / 6`

Takeaway:

- still the cleanest public long-memory extension row

### LaMP-QA

- vs `PPR`: `R@4 +0.2322`, question-level `57 / 38 / 5`
- vs `HippoRAG2 proxy`: `R@4 +0.2273`, question-level `56 / 38 / 6`

Takeaway:

- strong extension evidence
- keep wording as public personalization extension, not benchmark-native final proof

### LongMemEval (`100q / 100k`)

#### Loose GT

- vs `PPR`: `R@4 -0.1187`, question-level `17 / 38 / 45`

#### Postgt

- vs `PPR`: `R@4 +0.1710`, question-level `57 / 33 / 10`
- vs `HippoRAG2 proxy`: `R@4 +0.1310`, question-level `52 / 31 / 17`
- on matched questions, `(HDMM - baseline)` becomes more positive on
  `70 / 100` questions at `R@4`

Takeaway:

- the main story is not "HDMM always wins"
- the real story is:
  "under the larger strict setting, the conclusion is highly sensitive to how support sets are defined; after GT tightening, the advantage flips back in a broad question-level way"

---

## C. Existing Gamma Trend from Historical JSONs

Source files already present under `data/`

### LongMemEval `20q`

- `gamma=0.5, 1, 2, 4`: identical positive row
  - `R@2 0.1500 -> 0.4166`
  - `R@4 0.2025 -> 0.4603`
- `gamma=8, 12`: HDMM collapses to zero recall in the saved JSONs

Interpretation:

- this suggests a high-`gamma` failure regime on the pilot setup
- do **not** claim monotone "higher gamma is better" in memory settings

### LongMemEval strict `100q / 100k`, loose GT

- `gamma=0.25`: `R@4 0.4247 -> 0.3060`
- `gamma=1`: `R@4 0.4247 -> 0.3060`
- `gamma=2`: `R@4 0.4247 -> 0.3060`
- `gamma=4`: `R@4 0.4165 -> 0.3052`

Interpretation:

- before GT tightening, the strict negative row is robust to moderate gamma changes
- this strengthens the case that the later sign flip is mainly about protocol / GT definition, not a lucky gamma

### LoCoMo and LaMP-QA

Observed saved JSONs:

- LoCoMo: `gamma=0.5` and `gamma=1` give nearly identical HDMM values
- LaMP-QA: `gamma=0.5` and `gamma=1` give identical HDMM values in saved JSONs

Interpretation:

- within the currently saved range, these rows are not showing a strong gamma sensitivity story
- use them as stable positive evidence, not as hyperparameter-mechanism evidence

---

## Writing Guidance

Safe to say:

- public trio gains are stable under the current static official runner
- LoCoMo and LaMP-QA are stable positive extension rows
- LongMemEval postgt is the main-text memory row, with loose GT transparently retained in appendix

Unsafe to say:

- `gamma` or `sq` was broadly tuned and shown robust on official public trio
- higher `gamma` universally improves HDMM on memory tasks
- LongMemEval positive result is independent of GT definition

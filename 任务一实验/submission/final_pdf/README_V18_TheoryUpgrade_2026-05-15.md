# V18 Theory Upgrade PDF Package

Date: 2026-05-15

## Files

- Review-only candidate:
  `Amygdala_EMNLP2026_V18_ReviewOnly_10p_Content8_TheoryUpgrade_2026-05-15.pdf`
- Full-with-appendix evidence packet:
  `Amygdala_EMNLP2026_V18_FullWithAppendix_21p_Content8_TheoryUpgrade_2026-05-15.pdf`

Desktop user-facing copies:

- `/Users/ginger/Desktop/Amygdala_EMNLP2026_V18_ReviewOnly_10p.pdf`
- `/Users/ginger/Desktop/Amygdala_EMNLP2026_V18_Full_21p.pdf`

## What Changed Since V17

- Method now defines a unified dynamic memory state
  `z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`.
- Retrieval now uses dense seeding, retention-weighted transition matrix,
  PPR-style graph diffusion, and a final geometry-aware ranking score.
- A conservative PPR-style reduction proposition is included in the main Method,
  with the proof sketch moved to the appendix.
- Algorithm 1 now gives the main Amygdala retrieval procedure, while revision is
  explicitly kept as an optional safety hook.
- The geometric appendix has been de-physicalized into bounded-retention
  motivation.
- Figure 1 prompt has been upgraded to a model-architecture prompt aligned with
  Algorithm 1.

## Build Status

- `paper/main_review.pdf`: 10 pages.
- `paper/main.pdf`: 21 pages.
- Conclusion begins on page 8.
- Limitations and References begin on page 9.
- Logs are clean of overfull hbox warnings, undefined citations, and undefined
  references.

## Experiment Decision

No new heavy experiment is recommended at this stage. Lightweight evidence gates
pass for strong baselines, strict NV table values, and postgt consistency. The
remaining acceptance-sensitive work is figure/caption visual QA and final portal
packaging.


# Figure 1 Banana Generation Review — 2026-05-16

## Goal

Generate high-ceiling Figure 1 candidates for the Amygdala EMNLP 2026 paper using
the strongest available Banana-family models, while avoiding unnecessary API
spend.

## Prompts

- `figures/prompts/figure1_architecture_prompt_v23_topconf_banana.md`
- `figures/prompts/figure1_architecture_prompt_v24_pro_fix.md`

## Successful Candidates

| Candidate | Model | Prompt | Estimated price | Desktop copy | Judgment |
|---|---|---|---:|---|---|
| `figure1_v23_topconf_nano-banana-2-4k_2026-05-16.png` | `nano-banana-2-4k` | V23 | ~0.2 RMB | yes | Good central architecture, but Panel A duplicates cards. Not final. |
| `figure1_v23_short_topconf_nano-banana-pro-4k_2026-05-16.png` | `nano-banana-pro-4k` | V23 short retry | ~0.4 RMB | yes | Cleaner and no duplicate cards, but red cross obscures text and central architecture is too simple. Not final. |
| `figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png` | `nano-banana-pro-4k` | V24 fix pass | ~0.4 RMB | yes | Best current candidate: clean three-panel structure, no duplicate cards, red cross does not cover text. Usable as a manual cleanup base. |

## Failed / Uncertain Call

- One `nano-banana-pro-4k` call with the full V23 prompt ended with
  `RemoteDisconnected` before returning an image URL or usage. Treat cost as
  uncertain until checked in the provider's usage log.

## Cost Estimate

Successful Banana calls this round:

- `nano-banana-2-4k`: ~0.2 RMB
- `nano-banana-pro-4k` short retry: ~0.4 RMB
- `nano-banana-pro-4k` V24 fix pass: ~0.4 RMB

Estimated successful-call total: **~1.0 RMB**.

The failed disconnected call is not included because no image URL or usage was
returned.

## Current Recommendation

Use `figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png` as the current best
visual base. It is not perfect enough for direct camera-ready insertion because
small formulas may still need manual correction, but it is the first candidate
with acceptable top-conference structure:

- concrete retrieval failure on the left;
- bounded geodesic memory architecture in the center;
- retrieval computation and top-k output on the right;
- no biological amygdala / eye metaphor;
- optional conflict revision remains visually secondary.

Next action: if the user approves the direction, perform either manual cleanup
or one highly targeted edit/generation pass focused only on formula typography
and final polish.


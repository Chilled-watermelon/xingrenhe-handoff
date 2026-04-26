# LongMemEval Mechanism Casebook (2026-05-17)

Source: cached Gemini-3-Pro-judged LongMemEval n=100 ablation JSONs; no new model calls.

## Conditional diagnostics

| Bucket | n | mean ΔR@4 vs PPR | median | Δvalue | Δretention | Δgraph | all-three positive | complete recovery |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| H1 value-decoupled PPR miss | 60 | 0.333 | 0.250 | 0.046 | 0.042 | 0.042 | 10 | 5 |
| H1 + temporal/update typed | 41 | 0.316 | 0.250 | 0.055 | 0.049 | 0.049 | 8 | 2 |
| PPR miss with all three module deltas positive | 10 | 0.594 | 0.500 | 0.301 | 0.301 | 0.301 | 10 | 3 |
| Temporal/update with all three module deltas positive | 14 | 0.418 | 0.333 | 0.269 | 0.269 | 0.269 | 14 | 2 |
| Other queries | 40 | 0.023 | 0.000 | 0.031 | 0.031 | 0.031 | 7 | 0 |

## Signature cases

### value_salience: What size is my new Samsung TV?

- type: `single-session-user`; answer: `55-inch`
- PPR R@4=0.000; Amygdala R@4=1.000; w/o value=0.500; w/o retention=0.500; w/o graph=0.500
- gold mean m=1.000; PPR top4 mean m=0.125
- gold: `evt_1233, evt_1469`
- PPR top4: `evt_0226, evt_0229, evt_0915, evt_0168`
- Amygdala top4: `evt_1233, evt_1469, evt_0924, evt_0914`

### temporal_order: Which task did I complete first, fixing the fence or trimming the goats' hooves?

- type: `temporal-reasoning`; answer: `Fixing the fence`
- PPR R@4=0.000; Amygdala R@4=1.000; w/o value=0.667; w/o retention=0.667; w/o graph=0.667
- gold mean m=1.000; PPR top4 mean m=0.000
- gold: `evt_1236, evt_1474, evt_0733`
- PPR top4: `evt_0528, evt_0508, evt_0505, evt_0316`
- Amygdala top4: `evt_0733, evt_1474, evt_1236, evt_0736`

### knowledge_update: For the coffee-to-water ratio in my French press, did I switch to more water per tablespoon of coffee, or less?

- type: `knowledge-update`; answer: `You switched to less water (5 ounces) per tablespoon of coffee.`
- PPR R@4=0.000; Amygdala R@4=0.667; w/o value=0.333; w/o retention=0.333; w/o graph=0.333
- gold mean m=1.000; PPR top4 mean m=0.375
- gold: `evt_0718, evt_0680, evt_0165`
- PPR top4: `evt_0147, evt_0005, evt_0997, evt_1015`
- Amygdala top4: `evt_0718, evt_0805, evt_0680, evt_0996`

## Human-readable tracelets

These are the reviewer-facing readings of the three traces.

1. **Value salience / Samsung TV size.** PPR follows generic display and decor
   neighbors (`evt_0226`, `evt_0229`, `evt_0915`, `evt_0168`) and misses both
   gold support memories. Amygdala ranks `evt_1233` and `evt_1469`, both stating
   the Samsung 55-inch setup. Removing value, retention, or graph diffusion drops
   R@4 from `1.000` to `0.500`, so the recovery is not explained by one isolated
   weight.
2. **Temporal order / fence vs. goat hooves.** PPR retrieves wildlife/outdoor
   volunteer distractors and misses all farm-task support. Amygdala retrieves
   the fence event, the goat-hoof event, and the bridging support in top-4. Each
   persistent-module ablation drops R@4 from `1.000` to `0.667`, showing that
   ordering support depends on the combined state rather than dense similarity.
3. **Knowledge update / French-press ratio.** PPR retrieves unrelated or stale
   coffee-adjacent memories. Amygdala retrieves two of three supports, including
   the updated lower-water ratio. Removing value, retention, or graph diffusion
   drops R@4 from `0.667` to `0.333`, matching the update-sensitive failure mode.


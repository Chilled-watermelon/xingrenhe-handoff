# Mem0 Qualitative Failure Modes — LongMemEval(postgt) N=100

Date: 2026-05-18

Purpose: answer the reviewer question: if Amygdala / HDMM is statistically tied with Mem0 `infer=True` on R@4, why is Amygdala scientifically useful?

## Aggregate Anchor

- HDMM R@2/R@4: `0.265` / `0.358`.
- Mem0 `infer=True` R@2/R@4: `0.243` / `0.355`.
- Paired-bootstrap HDMM - Mem0 `infer=True`: R@2 `+0.022` with 95% CI `[-0.040, +0.085]`, p=`0.498`; R@4 `+0.002` with 95% CI `[-0.060, +0.064]`, p=`0.938`.

Conclusion: this is not a Mem0 defeat. The reviewer-facing distinction is interpretability / ablatability / no retrieval-time LLM calls, not raw R@4 dominance.

## Auditable Cases

### Amygdala win / Mem0 miss

- Question: I was thinking about our previous conversation about data privacy and security. You mentioned that companies use two-factor authentication to enhance security. Can you remind me what kind of two-factor authentication methods you were referring to?
- Type / answer: `single-session-assistant` / `I mentioned biometric authentication or one-time passwords (OTP) as examples of two-factor authentication methods.`.
- Gold IDs: `evt_1068, evt_1274`.
- Amygdala R@4 / top-4: `1.0` / `evt_1068, evt_1274, evt_1275, evt_0100`.
- Mem0 R@4 / top-4: `0.0` / `evt_1070, evt_1329, evt_0091, evt_0094`.
- Mem0 top facts:
  - `evt_1070`: User believes that two-factor authentication such as biometric authentication or one-time passwords enhances security by
  - `evt_1070`: User believes that storing data securely on secure cloud servers, encrypted hard drives, or secure data centers reduces 
  - `evt_1329`: User believes sharing their own experiences and workflows will create authenticity and transparency, helping build trust
  - `evt_0091`: User recently got a new phone case and is interested in exploring other phone accessories like phone wallets or screen p
- Interpretation: Amygdala places the exact support memories into top-4, while Mem0's fact extraction retrieves adjacent or generic facts. This supports the paper's mechanism-positioning claim: the value/retention/geometry state can expose why the support was retrieved and can be ablated.

### Mem0 win / Amygdala miss

- Question: What was the amount I was pre-approved for when I got my mortgage from Wells Fargo?
- Type / answer: `knowledge-update` / `$400,000`.
- Gold IDs: `evt_0432, evt_0196`.
- Amygdala R@4 / top-4: `0.0` / `evt_0171, evt_0851, evt_0841, evt_0495`.
- Mem0 R@4 / top-4: `1.0` / `evt_0432, evt_0196, evt_0835, evt_0850`.
- Mem0 top facts:
  - `evt_0432`: User is buying a house for $325,000 and received pre-approval for $350,000 from Wells Fargo
  - `evt_0196`: User is in the process of buying a home and is looking forward to having a backyard, having been pre-approved for a $400
  - `evt_0835`: User was advised to get pre-approved for a mortgage before starting their home search
  - `evt_0850`: User was advised that an FHA loan might be a good option for first-time homebuyers as it requires a lower down payment o
- Interpretation: Mem0 cleanly recovers both support IDs while Amygdala misses them. This is an important counterexample and prevents overclaiming: Mem0's LLM fact extraction is genuinely strong on some factual/update queries.

### Tie with different retrieval shape

- Question: Which task did I complete first, fixing the fence or trimming the goats' hooves?
- Type / answer: `temporal-reasoning` / `Fixing the fence`.
- Gold IDs: `evt_1236, evt_1474, evt_0733`.
- Amygdala R@4 / top-4: `1.0` / `evt_0733, evt_1474, evt_1236, evt_0736`.
- Mem0 R@4 / top-4: `1.0` / `evt_0733, evt_1236, evt_1474, evt_0508`.
- Mem0 top facts:
  - `evt_0733`: User fixed a broken fence on the east side of their property around late March 2026 where their goats graze, and feels r
  - `evt_1236`: User successfully trimmed their goat's hooves around early April 2026 with no mess
  - `evt_1474`: User successfully trimmed their goat's hooves around April 5, 2026 with no mess
  - `evt_0733`: User has goats that graze on the east side of their property
- Interpretation: Both systems reach full recall, but the top-4 evidence differs. This is useful for positioning: equal R@4 can hide different retrieval mechanisms and different audit surfaces.

## Manuscript Recommendation

Keep the main manuscript language as a statistical tie. Add only a compact appendix note/table if space permits: Amygdala is not sold as a Mem0 leaderboard win; it is sold as a decomposed, auditable memory-state mechanism that matches a strong LLM-fact-extraction memory baseline while exposing value / retention / geometry ablations.

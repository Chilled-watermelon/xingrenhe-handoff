# Round 22 Workplan — 9.7/10 Target, Water-Squeezed

Date: 2026-05-17

Goal: push the paper from the Round 21 estimate of 9.3--9.5/10 toward a colder,
stricter 9.7/10 by removing defensive prose, surfacing the strongest mechanism
evidence in the main text, and preserving clean build/page constraints.

## Fresh Strict Reviewer Problems

1. **Main text still feels defensive.**
   - Symptom: repeated same-runner / not-leaderboard / not-reproduction caveats.
   - Fix: compress repeated caveats into one precise boundary statement and use
     the saved space for positive mechanism evidence.
   - Acceptance: no repeated multi-hop caveat paragraphs; page 9 still starts
     with `Limitations`.

2. **Strong theory evidence is too appendix-hidden.**
   - Symptom: score-margin certificate and conditioned mechanism casebook are
     strong but not visible enough in the main story.
   - Fix: add short main-text pointers to the certificate and conditioned audit.
   - Acceptance: introduction/result snapshot and ablation discussion mention
     recovered PPR-miss cases and conditional mechanism deltas.

3. **H2/H3 risk being read as weak because earlier text said mixed.**
   - Symptom: coarse temporal/path probes were mixed, which sounds like partial
     failure.
   - Fix: distinguish coarse global probes from the sharper predicted-failure
     slice: value-decoupled temporal/update cases and recovered PPR misses.
   - Acceptance: paper says conditional support inside the predicted failure
     regime, not global proof.

4. **Mem0 tie still caps practical-win perception.**
   - Symptom: a leaderboard-oriented reviewer can still ask "why not Mem0?"
   - Fix: keep tie honest, but make the contribution read as interpretable,
     auditable, no retrieval-time LLM memory mechanism.
   - Acceptance: no "beats Mem0" wording; mechanism/cost/auditability framing
     remains visible.

5. **Figure 1 remains the biggest non-textual ceiling.**
   - Symptom: TikZ figure is clean but not visually excellent.
   - Fix in this two-hour block: do not enlarge or destabilize the page; keep
     figure stable and document that final human/Illustrator polish is the next
     highest-yield visual step.
   - Acceptance: no page-budget regression.

## Work Actually Started

- Compressed abstract and intro result snapshot.
- Surfaced conditioned audit numbers in the main text.
- Surfaced score-margin certificate from appendix into Method via a one-sentence
  pointer.
- Rewrote Discussion boundary paragraph to feel less defensive.


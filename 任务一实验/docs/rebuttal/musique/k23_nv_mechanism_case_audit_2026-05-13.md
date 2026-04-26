# Strict NV Mechanism Case Audit

## Purpose

This API-free audit samples strict `NV-Embed-v2` per-question wins and losses to explain whether HDMM's gains over the H2-proxy come from earlier hits, additional top-5 coverage, or boundary cases.

## Summary

- Sampled HDMM wins: `12`
- Sampled H2 wins: `6`
- Interpretable HDMM wins: `12`
- Pilot gate: `pass`
- Label counts: `{'earlier-hit': 11, 'additional-top5-coverage': 1, 'h2-better-boundary': 6}`

## Sampled Cases

### MuSiQue

- Total questions: `1000`
- HDMM wins at R@5: `352`
- H2 wins at R@5: `138`

#### HDMM Wins

- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: What company merged in 2002 with the CEMM developer?
  - A: `Hewlett Packard`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000
- **additional-top5-coverage** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: Who does the performer of Don't Be Cruel play in the wire?
  - A: `a Western District uniformed officer`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.500; H2 0.000/0.000/0.000; HDMM 0.000/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: The rapper who owns Aspiro was inspired by what when writing Song Cry?
  - A: `three different relationships he had in the past`; gold=2
  - R@2/R@5/R@10: PPR 0.500/0.500/0.500; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: What is the goal of the group that European Movement Germany is a member of?
  - A: `European integration`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000

#### H2 Wins / Boundary Cases

- **h2-better-boundary** | ΔR@5=-0.667, ΔR@10=-0.667
  - Q: How many times did the plague occur in the birth place of Concerto in C Major Op 3 6's composer?
  - A: `22`; gold=3
  - R@2/R@5/R@10: PPR 0.333/0.333/0.333; H2 0.333/0.667/0.667; HDMM 0.000/0.000/0.000
- **h2-better-boundary** | ΔR@5=-0.667, ΔR@10=-0.667
  - Q: Who owns the record label of the Another Page performer?
  - A: `Warner Music Group`; gold=3
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.333/1.000/1.000; HDMM 0.333/0.333/0.333

### 2WikiMultihopQA

- Total questions: `1000`
- HDMM wins at R@5: `257`
- H2 wins at R@5: `151`

#### HDMM Wins

- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+0.500
  - Q: Who is William Ii, Count Of Flanders's paternal grandmother?
  - A: `Mathilde of Bourbon`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.500; HDMM 0.500/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+0.500
  - Q: Who is the paternal grandfather of Reginald I Of Guelders?
  - A: `Gerard III, Count of Guelders`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.500; HDMM 0.500/1.000/1.000
- **earlier-hit** | ΔR@5=+0.750, ΔR@10=+0.750
  - Q: Which film has the director who died later, Airport 1975 or The Mad Doctor Of Blood Island?
  - A: `The Mad Doctor Of Blood Island`; gold=4
  - R@2/R@5/R@10: PPR 0.000/0.250/0.500; H2 0.250/0.250/0.250; HDMM 0.500/1.000/1.000
- **earlier-hit** | ΔR@5=+0.750, ΔR@10=+0.750
  - Q: Which film has the director born later, The Boss And The Worker or Claire'S Knee?
  - A: `Claire'S Knee`; gold=4
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.000; HDMM 0.500/0.750/0.750

#### H2 Wins / Boundary Cases

- **h2-better-boundary** | ΔR@5=-0.500, ΔR@10=-0.500
  - Q: What is the place of birth of the performer of song Changed It?
  - A: `Port of Spain`; gold=2
  - R@2/R@5/R@10: PPR 0.500/0.500/0.500; H2 1.000/1.000/1.000; HDMM 0.500/0.500/0.500
- **h2-better-boundary** | ΔR@5=-0.500, ΔR@10=-0.500
  - Q: What nationality is the director of film Blood Street?
  - A: `Chinese`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.500; H2 1.000/1.000/1.000; HDMM 0.500/0.500/0.500

### HotpotQA

- Total questions: `1000`
- HDMM wins at R@5: `551`
- H2 wins at R@5: `27`

#### HDMM Wins

- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: The View from the Bottom is the fifth studio album by an American rock band best known for what hit song?
  - A: `My Own Worst Enemy`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.000; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: What is the birthdate of this Norwegian professional footballer who plays as an attacking midfielder and who broke the record for the youngest player that has ever played in the Norwegian top league?
  - A: `17 December 1998`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.500/0.500; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: What former president of ABC television is a high ranking officer in the same company as Christine Mccarthy?
  - A: `Robert A. Iger`; gold=2
  - R@2/R@5/R@10: PPR 0.500/0.500/0.500; H2 0.000/0.000/0.000; HDMM 0.500/1.000/1.000
- **earlier-hit** | ΔR@5=+1.000, ΔR@10=+1.000
  - Q: Who was born earlier, Robert Mulligan or James Foley?
  - A: `Robert Patrick Mulligan`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.500/1.000; H2 0.000/0.000/0.000; HDMM 1.000/1.000/1.000

#### H2 Wins / Boundary Cases

- **h2-better-boundary** | ΔR@5=-0.500, ΔR@10=-0.500
  - Q: Who wrote Bring Me Sunshine and where did they write it?
  - A: `Bring Me Sunshine (1994) was originally a three-part retrospective in tribute to Eric Morecambe`; gold=2
  - R@2/R@5/R@10: PPR 0.000/0.000/0.500; H2 0.000/1.000/1.000; HDMM 0.000/0.500/0.500
- **h2-better-boundary** | ΔR@5=-0.500, ΔR@10=-0.500
  - Q: Who directed a 2006 film where Ron Perkins character plays the manager of a hotel?
  - A: `Christopher Nolan`; gold=2
  - R@2/R@5/R@10: PPR 0.500/0.500/0.500; H2 0.500/1.000/1.000; HDMM 0.500/0.500/0.500

## Allowed Claim

Allowed: strict-NV gains are not only aggregate; sampled wins usually reflect earlier gold hits or additional top-k coverage. Boundary cases are retained to avoid overclaiming universal dominance.

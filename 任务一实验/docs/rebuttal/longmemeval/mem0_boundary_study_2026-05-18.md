# Mem0 / Amygdala Boundary Study

## Purpose

This audit turns the statistical tie with Mem0 `infer=True` into a per-query boundary study. The claim is not that Amygdala beats Mem0; the claim is that it matches a strong LLM-fact-extraction memory baseline while exposing different, ablatable failure modes and avoiding retrieval-time LLM calls.

## Aggregate

- Mean Amygdala R@4: `0.358`
- Mean Mem0 R@4: `0.355`
- Mean Amygdala - Mem0 R@4: `+0.002`
- Boundary labels: `{'amygdala_win': 34, 'tie_same_support': 15, 'tie_different_evidence': 11, 'mem0_win': 31, 'both_fail': 9}`

## Type Breakdown

| question type | n | Amygdala R@4 | Mem0 R@4 | delta | label counts |
|---|---:|---:|---:|---:|---|
| knowledge-update | 20 | 0.412 | 0.571 | -0.158 | `{'amygdala_win': 5, 'mem0_win': 12, 'tie_different_evidence': 2, 'both_fail': 1}` |
| multi-session | 37 | 0.305 | 0.240 | +0.065 | `{'amygdala_win': 16, 'tie_different_evidence': 5, 'tie_same_support': 6, 'mem0_win': 8, 'both_fail': 2}` |
| single-session-assistant | 4 | 0.375 | 0.250 | +0.125 | `{'tie_different_evidence': 1, 'amygdala_win': 1, 'mem0_win': 1, 'both_fail': 1}` |
| single-session-preference | 7 | 0.357 | 0.429 | -0.071 | `{'tie_different_evidence': 1, 'mem0_win': 1, 'tie_same_support': 3, 'both_fail': 2}` |
| single-session-user | 13 | 0.423 | 0.423 | +0.000 | `{'tie_same_support': 4, 'tie_different_evidence': 1, 'mem0_win': 3, 'both_fail': 2, 'amygdala_win': 3}` |
| temporal-reasoning | 19 | 0.354 | 0.301 | +0.053 | `{'amygdala_win': 9, 'tie_different_evidence': 1, 'tie_same_support': 2, 'mem0_win': 6, 'both_fail': 1}` |

## Representative Boundary Examples

### amygdala_win

- Q: I was thinking about our previous conversation about data privacy and security. You mentioned that companies use two-factor authentication to enhance security. Can you remind me what kind of two-factor authentication methods you were referring to?
  - Type: `single-session-assistant`; delta R@4=+1.000
  - Gold: `['evt_1068', 'evt_1274']`
  - Amygdala R@4/top4: `1.000` / `['evt_1068', 'evt_1274', 'evt_1275', 'evt_0100']`
  - Mem0 R@4/top4: `0.000` / `['evt_1070', 'evt_1329', 'evt_0091', 'evt_0094']`
- Q: What was my previous personal best time for the charity 5K run?
  - Type: `knowledge-update`; delta R@4=+0.667
  - Gold: `['evt_0552', 'evt_0304', 'evt_0685']`
  - Amygdala R@4/top4: `1.000` / `['evt_0304', 'evt_0686', 'evt_0685', 'evt_0552']`
  - Mem0 R@4/top4: `0.333` / `['evt_0686', 'evt_0552', 'evt_0308', 'evt_0305']`
- Q: How many days before the 'Rack Fest' did I participate in the 'Turbocharged Tuesdays' event?
  - Type: `temporal-reasoning`; delta R@4=+0.500
  - Gold: `['evt_0687', 'evt_0552', 'evt_1121', 'evt_1340']`
  - Amygdala R@4/top4: `0.750` / `['evt_0687', 'evt_0304', 'evt_1121', 'evt_1340']`
  - Mem0 R@4/top4: `0.250` / `['evt_0687', 'evt_1346', 'evt_1122', 'evt_1126']`

### mem0_win

- Q: What was the amount I was pre-approved for when I got my mortgage from Wells Fargo?
  - Type: `knowledge-update`; delta R@4=-1.000
  - Gold: `['evt_0432', 'evt_0196']`
  - Amygdala R@4/top4: `0.000` / `['evt_0171', 'evt_0851', 'evt_0841', 'evt_0495']`
  - Mem0 R@4/top4: `1.000` / `['evt_0432', 'evt_0196', 'evt_0835', 'evt_0850']`
- Q: How many tops have I bought from H&M so far?
  - Type: `knowledge-update`; delta R@4=-0.667
  - Gold: `['evt_0100', 'evt_0099', 'evt_0718']`
  - Amygdala R@4/top4: `0.000` / `['evt_0861', 'evt_0130', 'evt_0568', 'evt_0688']`
  - Mem0 R@4/top4: `0.667` / `['evt_0718', 'evt_0099', 'evt_0883', 'evt_0538']`
- Q: What is the total number of days I spent in Japan and Chicago?
  - Type: `multi-session`; delta R@4=-0.667
  - Gold: `['evt_0651', 'evt_0720', 'evt_0002']`
  - Amygdala R@4/top4: `0.000` / `['evt_0721', 'evt_0934', 'evt_0098', 'evt_0049']`
  - Mem0 R@4/top4: `0.667` / `['evt_0002', 'evt_0651', 'evt_1129', 'evt_0808']`

### tie_same_support

- Q: What type of action figure did I buy from a thrift store?
  - Type: `single-session-user`; delta R@4=+0.000
  - Gold: `['evt_0723', 'evt_0593']`
  - Amygdala R@4/top4: `0.500` / `['evt_0723', 'evt_1058', 'evt_1262', 'evt_1253']`
  - Mem0 R@4/top4: `0.500` / `['evt_0723', 'evt_0892', 'evt_1058', 'evt_1055']`
- Q: How many hours did I spend watching documentaries on Netflix last month?
  - Type: `single-session-user`; delta R@4=+0.000
  - Gold: `['evt_0497', 'evt_0652']`
  - Amygdala R@4/top4: `0.500` / `['evt_0497', 'evt_1240', 'evt_0950', 'evt_0900']`
  - Mem0 R@4/top4: `0.500` / `['evt_0497', 'evt_0506', 'evt_0503', 'evt_0949']`
- Q: How many weeks did it take me to watch all the Marvel Cinematic Universe movies and the main Star Wars films?
  - Type: `multi-session`; delta R@4=+0.000
  - Gold: `['evt_0900', 'evt_0804', 'evt_0732', 'evt_0810']`
  - Amygdala R@4/top4: `0.250` / `['evt_0497', 'evt_1240', 'evt_0900', 'evt_1272']`
  - Mem0 R@4/top4: `0.250` / `['evt_0900', 'evt_0908', 'evt_0907', 'evt_0909']`

### tie_different_evidence

- Q: I'm planning a trip to Denver soon. Any suggestions on what to do there?
  - Type: `single-session-preference`; delta R@4=+0.000
  - Gold: `['evt_1123', 'evt_1342', 'evt_0726', 'evt_0108']`
  - Amygdala R@4/top4: `0.500` / `['evt_1342', 'evt_1123', 'evt_0003', 'evt_1467']`
  - Mem0 R@4/top4: `0.500` / `['evt_1123', 'evt_1352', 'evt_0726', 'evt_1348']`
- Q: How many model kits have I worked on or bought?
  - Type: `multi-session`; delta R@4=+0.000
  - Gold: `['evt_0592', 'evt_0021', 'evt_0734', 'evt_0806', 'evt_0900', 'evt_0353', 'evt_1081', 'evt_1288']`
  - Amygdala R@4/top4: `0.125` / `['evt_0602', 'evt_0609', 'evt_0625', 'evt_0734']`
  - Mem0 R@4/top4: `0.125` / `['evt_0592', 'evt_0595', 'evt_0593', 'evt_0596']`
- Q: How many days had passed since I bought my Adidas running shoes when I realized one of the shoelaces on my old Converse sneakers had broken?
  - Type: `temporal-reasoning`; delta R@4=+0.000
  - Gold: `['evt_0354', 'evt_0137', 'evt_0096', 'evt_0097']`
  - Amygdala R@4/top4: `0.500` / `['evt_0354', 'evt_0724', 'evt_0097', 'evt_0688']`
  - Mem0 R@4/top4: `0.500` / `['evt_0364', 'evt_0354', 'evt_0355', 'evt_0096']`

### both_fail

- Q: How much time do I dedicate to practicing violin every day?
  - Type: `single-session-user`; delta R@4=+0.000
  - Gold: `['evt_0172', 'evt_0137']`
  - Amygdala R@4/top4: `0.000` / `['evt_1080', 'evt_0115', 'evt_1066', 'evt_0302']`
  - Mem0 R@4/top4: `0.000` / `['evt_1290', 'evt_1288', 'evt_1289', 'evt_0652']`
- Q: My kitchen's becoming a bit of a mess again. Any tips for keeping it clean?
  - Type: `single-session-preference`; delta R@4=+0.000
  - Gold: `['evt_0727', 'evt_0690', 'evt_0899', 'evt_0901', 'evt_0729', 'evt_0100']`
  - Amygdala R@4/top4: `0.000` / `['evt_1234', 'evt_1471', 'evt_1416', 'evt_1440']`
  - Mem0 R@4/top4: `0.000` / `['evt_1213', 'evt_1217', 'evt_1449', 'evt_1150']`
- Q: What kitchen appliance did I buy 10 days ago?
  - Type: `temporal-reasoning`; delta R@4=+0.000
  - Gold: `['evt_0861', 'evt_1129']`
  - Amygdala R@4/top4: `0.000` / `['evt_0303', 'evt_0680', 'evt_0717', 'evt_1234']`
  - Mem0 R@4/top4: `0.000` / `['evt_0727', 'evt_0306', 'evt_0313', 'evt_0305']`

## Manuscript Positioning

Reviewer-facing conclusion: Mem0 is not a fatal comparison because it wins a non-trivial set of factual/update questions via LLM fact extraction, while Amygdala wins or ties in many long-horizon state-retrieval cases and remains decomposable into value, retention, and geometry components. The paper should state this as a boundary result, not a leaderboard win.

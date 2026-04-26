# LongMemEval Downstream Answer Audit — v1

> **Model**: `[L]gpt-5.4-medium`  
> **Question slice**: `20`  
> **Purpose**: test whether HDMM's retrieval gains transfer to downstream answer quality under a fixed answer generator.

## Aggregate

| System | EM | F1 | INSUFFICIENT rate |
|---|---:|---:|---:|
| `ppr` | 0.000 | 0.039 | 0.550 |
| `proxy` | 0.000 | 0.038 | 0.550 |
| `hdmm` | 0.000 | 0.121 | 0.150 |

## HDMM Delta

- vs `ppr`: Δ EM = `+0.000`, Δ F1 = `+0.082`
- vs `proxy`: Δ EM = `+0.000`, Δ F1 = `+0.083`

## Reading

- `EM` is strict and will under-credit long-form preference answers.
- `F1` is the main downstream metric in this audit.
- `INSUFFICIENT rate` helps identify whether the retriever gives enough answer-bearing context to the same generator.

## By Question Type

| Question type | System | EM | F1 | n |
|---|---|---:|---:|---:|
| `knowledge-update` | `ppr` | 0.000 | 0.000 | 4 |
| `knowledge-update` | `proxy` | 0.000 | 0.000 | 4 |
| `knowledge-update` | `hdmm` | 0.000 | 0.017 | 4 |
| `multi-session` | `ppr` | 0.000 | 0.030 | 8 |
| `multi-session` | `proxy` | 0.000 | 0.030 | 8 |
| `multi-session` | `hdmm` | 0.000 | 0.092 | 8 |
| `single-session-assistant` | `ppr` | 0.000 | 0.101 | 1 |
| `single-session-assistant` | `proxy` | 0.000 | 0.150 | 1 |
| `single-session-assistant` | `hdmm` | 0.000 | 0.190 | 1 |
| `single-session-preference` | `ppr` | 0.000 | 0.264 | 1 |
| `single-session-preference` | `proxy` | 0.000 | 0.230 | 1 |
| `single-session-preference` | `hdmm` | 0.000 | 0.118 | 1 |
| `single-session-user` | `ppr` | 0.000 | 0.000 | 3 |
| `single-session-user` | `proxy` | 0.000 | 0.000 | 3 |
| `single-session-user` | `hdmm` | 0.000 | 0.413 | 3 |
| `temporal-reasoning` | `ppr` | 0.000 | 0.057 | 3 |
| `temporal-reasoning` | `proxy` | 0.000 | 0.048 | 3 |
| `temporal-reasoning` | `hdmm` | 0.000 | 0.020 | 3 |

## Examples Where HDMM Helps Most vs PPR

- **Q**: How many hours did I spend watching documentaries on Netflix last month?
  - gold: `10`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `10 hours` (F1=0.667)
- **Q**: What type of action figure did I buy from a thrift store?
  - gold: `a blue Snaggletooth`
  - ppr: `<think>**Determining action figure info**

I see the user asking about what type of action figure they bought from a thrift store. However, the snippets only mention the thrift store in general terms and don't specify any purchase details. Since there's no concrete information about the action figure itself, I’ll have to conclude that there’s insufficient data to provide an answer. It looks like I can't give a helpful response on that!</think>

INSUFFICIENT` (F1=0.000)
  - proxy: `<think>**Inferring thrift store find**

I'm trying to recall what type of action figure I bought from a thrift store. The snippets mention thrift stores and reference vintage Star Wars action figures. Based on that, it seems likely that I bought a vintage Star Wars action figure. There’s something exciting about finding those unique pieces at thrift stores, isn’t there? It makes me curious about the adventures those figures might have had before landing in my collection!</think>

a vintage Star Wars action figure` (F1=0.000)
  - hdmm: `A rare blue Snaggletooth action figure.` (F1=0.571)
- **Q**: How many properties did I view before making an offer on the townhouse in the Brookside neighborhood?
  - gold: `I viewed four properties before making an offer on the townhouse in the Brookside neighborhood. The reasons I didn't make an offer on them were: the kitchen of the bungalow needed serious renovation, the property in Cedar Creek was out of my budget, the noise from the highway was a deal-breaker for the 1-bedroom condo, and my offer on the 2-bedroom condo was rejected due to a higher bid.`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `<think>**Counting property viewings**

I need to clarify how many properties I viewed before making an offer on the townhouse in Brookside. I liked a bungalow on January 22 and then fell in love with a condo on February 15, but my offer on that was rejected on February 17. Finally, I made an offer on the townhouse on February 25. So, before that date, I viewed two properties: the bungalow and the condo.</think>

2` (F1=0.397)

## Examples Where HDMM Hurts vs PPR

- **Q**: How many weeks in total do I spent on reading 'The Nightingale' and listening to 'Sapiens: A Brief History of Humankind' and 'The Power'?
  - gold: `2 weeks for 'The Nightingale', 4 weeks for 'Sapiens: A Brief History of Humankind', and 2 weeks for 'The Power', so a total of 8 weeks.`
  - ppr: `<think>**Assessing reading durations**

I need to answer the question about how many weeks I spent on "The Nightingale" and the audiobooks "Sapiens" and "The Power." However, I notice that I don't have enough information since the durations of "The Nightingale" and "The Power" aren't mentioned. Without those specific details, I can't accurately calculate the total time I spent reading and listening. That’s a limitation I need to acknowledge.</think>

INSUFFICIENT` (F1=0.171)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: I'm planning a trip to Denver soon. Any suggestions on what to do there?
  - gold: `The user would prefer responses that take into account their previous experience in Denver, specifically their interest in live music and memorable encounter with Brandon Flowers. They might appreciate suggestions that revisit or build upon this experience, such as revisiting the same bar or exploring similar music venues in the area. The user may not prefer general tourist recommendations or activities unrelated to their interest in live music.`
  - ppr: `<think>**Providing suggestions for Denver**

I need to respond based on what the user loves about Denver, particularly its music scene. Given that, I'll suggest they check out music venues or festivals in the city. I can’t make up specifics, so I’ll keep it concise in 1-3 sentences. Since the user enjoyed meeting Brandon Flowers after a concert, I might express that enthusiasm as part of the recommendation. Let's highlight how vibrant the music scene is!</think>

Since you loved Denver’s music scene on a previous visit, checking out live music venues or a festival there seems like a great fit. It also sounds like concert-related spots could be especially fun, given your great experience meeting Brandon Flowers after The Killers’ show.` (F1=0.264)
  - proxy: `<think>**Exploring music venues**

I need to come up with some suggestions for great music venues or festivals in Denver, especially since the user loves the music scene. They enjoyed The Killers concert and even met Brandon Flowers, which is pretty cool! While I don’t have specific venue names, I should focus on good music spots in the city. I'll keep it concise and centered on their preferences for a solid recommendation!</think>

Since you really enjoyed Denver’s music scene before, I’d focus on live music while you’re there. Checking out a good concert venue or timing your trip around a local music festival sounds like a great fit for you.` (F1=0.230)
  - hdmm: `Since you love Denver’s music scene, I’d make live music a priority—check out some local venues and see if any festivals are happening during your trip. Given how much you enjoyed The Killers concert there, that seems like a great fit.` (F1=0.118)
- **Q**: How many weeks did it take me to watch all the Marvel Cinematic Universe movies and the main Star Wars films?
  - gold: `3.5 weeks`
  - ppr: `<think>**Calculating movie viewing time**

I need to figure out how many weeks it took me to watch all the MCU movies and the main Star Wars films. I remember that it took me two weeks to go through the 22 MCU films, but I’m not sure about the Star Wars films. Hmm, it seems like I don’t have good snippets about that, so I might be running into some insufficient information here.</think>

INSUFFICIENT` (F1=0.028)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `<think>**Searching for MCU and Star Wars info**

I need to find answers about the Marvel Cinematic Universe and the main Star Wars films. I know there's a big event coming up related to the MCU in two weeks, but I feel like I'm missing the main Star Wars films. I’ll look for snippets to gather the essential information. It seems like I’m coming up short since I only found one Star Wars movie mentioned, which isn't enough.</think>

INSUFFICIENT` (F1=0.027)

## One-line Conclusion

Under the fixed answer model `[L]gpt-5.4-medium`, HDMM's retrieval gains do translate into downstream answer gains: HDMM reaches EM=0.000, F1=0.121, beating PPR by ΔF1=+0.082 and H2-proxy by ΔF1=+0.083.


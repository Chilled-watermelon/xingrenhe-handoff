# LongMemEval Downstream Answer Audit — v1

> **Model**: `[L]gpt-5.4-medium`  
> **Question slice**: `100`  
> **Purpose**: test whether HDMM's retrieval gains transfer to downstream answer quality under a fixed answer generator.

## Aggregate

| System | EM | F1 | INSUFFICIENT rate |
|---|---:|---:|---:|
| `ppr` | 0.030 | 0.075 | 0.500 |
| `proxy` | 0.020 | 0.067 | 0.460 |
| `hdmm` | 0.050 | 0.124 | 0.220 |

## HDMM Delta

- vs `ppr`: Δ EM = `+0.020`, Δ F1 = `+0.049`
- vs `proxy`: Δ EM = `+0.030`, Δ F1 = `+0.057`

## Reading

- `EM` is strict and will under-credit long-form preference answers.
- `F1` is the main downstream metric in this audit.
- `INSUFFICIENT rate` helps identify whether the retriever gives enough answer-bearing context to the same generator.

## By Question Type

| Question type | System | EM | F1 | n |
|---|---|---:|---:|---:|
| `knowledge-update` | `ppr` | 0.050 | 0.127 | 20 |
| `knowledge-update` | `proxy` | 0.050 | 0.134 | 20 |
| `knowledge-update` | `hdmm` | 0.100 | 0.164 | 20 |
| `multi-session` | `ppr` | 0.000 | 0.042 | 37 |
| `multi-session` | `proxy` | 0.000 | 0.038 | 37 |
| `multi-session` | `hdmm` | 0.000 | 0.066 | 37 |
| `single-session-assistant` | `ppr` | 0.000 | 0.025 | 4 |
| `single-session-assistant` | `proxy` | 0.000 | 0.038 | 4 |
| `single-session-assistant` | `hdmm` | 0.000 | 0.144 | 4 |
| `single-session-preference` | `ppr` | 0.000 | 0.110 | 7 |
| `single-session-preference` | `proxy` | 0.000 | 0.107 | 7 |
| `single-session-preference` | `hdmm` | 0.000 | 0.175 | 7 |
| `single-session-user` | `ppr` | 0.077 | 0.077 | 13 |
| `single-session-user` | `proxy` | 0.077 | 0.084 | 13 |
| `single-session-user` | `hdmm` | 0.231 | 0.331 | 13 |
| `temporal-reasoning` | `ppr` | 0.053 | 0.082 | 19 |
| `temporal-reasoning` | `proxy` | 0.000 | 0.032 | 19 |
| `temporal-reasoning` | `hdmm` | 0.000 | 0.032 | 19 |

## Examples Where HDMM Helps Most vs PPR

- **Q**: Where did I go on a week-long trip with my family?
  - gold: `Hawaii`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `<think>**Determining trip details**

I need to find out where the user went on a week-long trip with their family. Only snippet 1 mentions specific trip dates, April 15-22, confirming it's a week-long trip. It mentions a trip to Japan during those dates, but it doesn't confirm if the family was included. Other snippets refer to a work trip and a road trip to Asheville, which do not provide family context. Therefore, I have to conclude that I have insufficient information to confirm family involvement.</think>

INSUFFICIENT` (F1=0.000)
  - hdmm: `Hawaii` (F1=1.000)
- **Q**: Where did I buy my new bookshelf from?
  - gold: `IKEA`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `IKEA` (F1=1.000)
- **Q**: What day of the week do I take a cocktail-making class?
  - gold: `Friday`
  - ppr: `INSUFFICIENT` (F1=0.000)
  - proxy: `INSUFFICIENT` (F1=0.000)
  - hdmm: `Friday` (F1=1.000)

## Examples Where HDMM Hurts vs PPR

- **Q**: Where did I attend the religious activity last week?
  - gold: `the Episcopal Church`
  - ppr: `the Episcopal Church` (F1=1.000)
  - proxy: `<think>**Recalling religious activity**

I'm trying to remember where I attended a religious activity last week. My memory nudges me toward the Maundy Thursday service I went to at the Episcopal Church. So, it seems likely that I attended that service at the Episcopal Church. It's interesting to reflect on those moments of connection and community during these services!</think>

the Episcopal Church` (F1=0.069)
  - hdmm: `INSUFFICIENT` (F1=0.000)
- **Q**: What brand of BBQ sauce am I currently obsessed with?
  - gold: `Kansas City Masterpiece`
  - ppr: `Kansas City Masterpiece BBQ sauce` (F1=0.750)
  - proxy: `Kansas City Masterpiece BBQ sauce` (F1=0.750)
  - hdmm: `<think>**Finding BBQ Sauce Brand**

I'm trying to determine the brand mentioned in a snippet about Kansas City Masterpiece BBQ sauce. It's all about getting the right information since that's what the user wants. I want to make sure I'm being accurate. I need to zero in on what "current obsessed" refers to, too. Maybe it's about popular opinions or trends right now. Alright, let’s gather the details needed about that BBQ sauce brand!</think>

Kansas City Masterpiece BBQ sauce` (F1=0.079)
- **Q**: I've been thinking about ways to stay connected with my colleagues. Any suggestions?
  - gold: `The user would prefer responses that acknowledge their desire for social interaction and collaboration while working remotely, utilizing their previous experiences with company initiatives and team collaborations. They might prefer suggestions of virtual team-building activities, regular check-ins, or joining interest-based groups within the company. The user may not prefer generic suggestions that do not take into account their specific work situation or previous attempts at staying connected with colleagues.`
  - ppr: `<think>**Considering connection suggestions**

I need to provide suggestions about how to stay connected with colleagues. My memory only mentions teamwork feedback opportunities. I could infer brainstorming with my team on projects, like marketing strategy, and creating chances for colleagues to weigh in through social media or email collaboration. The question asks for any suggestions, so I'll focus on brief but impactful snippets that highlight these ideas clearly. Let's get this done!</think>

Brainstorm with your team on shared projects and create chances for everyone to weigh in, like through group discussions, social media updates, or email threads. Keeping collaboration active around common goals can help you stay connected.` (F1=0.174)
  - proxy: `<think>**Crafting connection suggestions**

I need to provide suggestions on how to stay connected with colleagues based only on my memory snippets. Collaborating with the team is important, like getting everyone involved in content creation, sharing ideas, and assigning tasks. Automation tools might be beneficial to streamline responsibilities. While group watching could work with friends, it might not apply here. I’ll aim to keep my answer concise and focused on these key points to help the user effectively.</think>

Try collaborating on projects together—share ideas and expertise, assign tasks and responsibilities, and work toward consistency as a team. You could also use automation tools like IFTTT or Zapier to streamline shared tasks and stay coordinated.` (F1=0.170)
  - hdmm: `INSUFFICIENT` (F1=0.000)

## One-line Conclusion

Under the fixed answer model `[L]gpt-5.4-medium`, HDMM's retrieval gains do translate into downstream answer gains: HDMM reaches EM=0.050, F1=0.124, beating PPR by ΔF1=+0.049 and H2-proxy by ΔF1=+0.057.


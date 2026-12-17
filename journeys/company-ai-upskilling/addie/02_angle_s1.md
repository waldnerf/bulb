---
session: S1
step: 4
step_name: angle
rev: v1
status: draft
method_done: "steps 1-3; step 4 angle chosen (A, enriched); order pending"
inputs:
  - addie/02_concept_map_s1.md
  - kb/evidence_s1.md
  - kb/course_benchmark.md
  - addie/01_analysis.md
updated: 2026-12-17
---

# Session 1 "AI in context": angle and hooks

Written by the `storyteller` agent. Proposal for the owner's choice. No screens or scripts.

**Source status.** Page fetching failed for the new hooks (`pewresearch.org` and `workday.com` did not resolve in this environment). Every external hook below is **search summary only**, not read on the page. Check wording on the page before any figure reaches a screen. Pages already opened in `kb/evidence_s1.md` count as read.

## 1. Through-line options

| # | Question the session answers | Audience terms | Fits the concept map |
|---|---|---|---|
| T1 | What is the tool doing when it writes, and what does that leave to the person? | "I type a request and words come back. Why do they sound so sure, and whose call is it?" | Carries all three objectives. Matches the map's arc line. **Recommended.** |
| T2 | Which of the tools in the working day are AI, and what kind? | "Is this search, a template, or AI?" | Carries objective 1 well. Objectives 2 and 3 become add-ons. |
| T3 | How far can these tools go on their own, and who answers for the result? | "If it can act, what stays mine?" | Carries objective 3. Objectives 1 and 2 become set-up. |

T1 holds T2 as its first part and T3 as its last.

## 2. Three angles

### Angle A: "The ChatGPT moment" (the owner's suggestion, tested)

- **Hook.** In late 2022 a chat tool reached a very large audience within weeks. One estimate put it at 100 million monthly users in two months, against about nine months for TikTok and about two and a half years for Instagram.
- **Evidence.**
  - UBS estimate reported by Reuters, early Feb 2023, using Similarweb data. UBS wrote: "In twenty years following the Internet space, we cannot recall a faster ramp in a consumer internet app." Search summary only. The figure counts estimated monthly active users, not retained users.
  - **Role test.** Pew (survey fielded Oct 2024, published Feb 2025) found 55% of US workers rarely or never use AI chatbots at work. About one in ten use them every day or a few times a week. Pew's June 2025 short read puts ChatGPT use for work at 28% of employed adults. Two surveys, not comparable. Search summary only. US figures; the audience's country is not stated in the analysis.
  - Microsoft's 2024 Work Trend Index (31,000 workers, 31 countries) reports 78% of AI users bringing their own AI tools to work. Vendor survey. Search summary only.
- **Fit.** Works for roles that have used a chatbot, such as analysts and some team leads. Misses roles that never used one (Pew's majority). That group may include customer-facing, case and document processing, and administration staff. This is a hypothesis to confirm in the needs poll. For these roles the hook says "everyone else already did", which reads as pressure. It also suggests that literacy means having a favourite product.
- **Risk.** A story about one product and one date, tied to a vendor and close to hype ("fastest growing"). It explains adoption, not how the tool works, so it does not carry objectives 1 or 3. The voice file bans hype words.
- **Return at the end.** One closing line: "the tool that arrived in 2022 now acts". Thin.
- **Verdict.** Usable as a one-line time marker in part 1. Not strong enough as the frame.

### Angle B: "The suggestion bar, grown up" (recommended)

- **Hook.** Most people have seen a phone keyboard or an email draft suggest the next word. A language model does the same job, picking a likely next piece of text. It reads far more context and writes far longer stretches. The same idea explains why the answer sounds sure, what the model can see, and why an agent is the next step: the suggestion becomes a whole action.
- **Evidence.**
  - Lookout blog compares an LLM to phone autocomplete: both estimate the likely next word from context; autocomplete leans on the preceding word, an LLM weighs the whole passage. Search summary only. Consumer security vendor, low authority.
  - A Towards AI essay argues "just autocomplete" is misleading, because the model builds a picture of topic and tone before each word. Opinion. Search summary only. A reason to use the analogy as a bridge and not as a definition.
  - Already opened: IBM, reasoning models ("applying algorithms to make predictions, like what word should come next"); OpenAI Help Center on tokens; Liu et al. on position in long input.
  - Everyday exposure: Pew (Sept 2025) says 62% of US adults say they interact with AI at least several times a week. Pew's 2022 six-question awareness test found only 30% answered all six right (published Feb 2023). Search summary only.
- **Fit.** Customer-facing, case and document, operations, analyst and lead roles all use email or a phone, so none is missed. Suits non-users because it starts from something already used. Gives analysts a reason to distrust fluent output without a warning. **Link to part 1 (course's own reading, not sourced):** predictive analytics predicts a score; a language model predicts the next piece of text, then repeats.
- **Risk.** Oversimplifying ("only autocomplete" under-sells it). Mitigation: use it as a bridge, say what is added (context, scale, length), name the debate. The phone keyboard may not look like AI to some learners; confirm in the poll. Not verified: that phone autocomplete is itself a small language model. Do not state it.
- **Return at the end.** Back to the suggestion bar. A suggestion has always been accepted or rejected by the person. An agent's suggestion is a whole step, possibly acted on before a person sees it. Who accepts, and when, is the person's call. Session 2 gives a repeatable way to make that call.

### Angle C: "Whose words are they?"

- **Hook.** A company's chatbot told a customer a refund was available when it was not. In Feb 2024 a British Columbia tribunal held that the company answered for what its chatbot said.
- **Evidence.** *Moffatt v. Air Canada*, 2024 BCCRT 149, decision 14 Feb 2024: the tribunal treated the chatbot as part of the website and held the airline responsible; it awarded $650.88 CAD plus interest and fees. Search summaries (ABA Business Law Today, McCarthy Tétrault, others). Primary decision not opened. *Mata v. Avianca* (sanctions order 22 Jun 2023) is a punishment story and is better left out.
- **Fit.** Customer-facing roles (the analysis names accuracy worry in service staff), case and document staff, and leads. Makes "what stays with the person" concrete.
- **Risk.** Failure stories drift into fear, which the owner excluded. Airlines and courts are far from most of the audience's work. It tells the end of the story (accountability) before the learner knows how the tool works. Works as one case in part 3, not as the opening frame.
- **Return at the end.** The same case, read with what the model sees and cannot check.

## 3. Recommended: Angle B, with A as a one-line marker and C as one case

| Part | How it opens | Question it raises | Link from the previous part |
|---|---|---|---|
| **1. Place it** | A short list of everyday tools: spam filter, search, a phone suggestion, a template, an assistant. Optional line: the chat assistant reached everyday work in late 2022 to early 2023 (UBS/Reuters, as a dated marker, not a record). | Which of these are AI, and which kind: a rule, a score, or new words? | Opening. Sets up the session question: "What is the tool doing when it writes?" Ends with "a score predicts, an assistant writes". |
| **2. How a model produces text, and what it sees** | The suggestion bar on a phone or email draft. A language model does that, with far more context and longer text. | If it only picks a likely next piece of text, why does it sound sure? What does it see when it picks, and what does it not see? | Part 1 ended on "it writes words". Part 2 explains how: one token at a time, inside a context window. Instructions, request and files all sit in that window. Model tiers by purpose appear as dated examples of "different engines". "Does it think?" is handled as "not the way people do, and debated". |
| **3. What changes next** | A suggestion that is a whole step: the assistant opens the file, drafts, sends. IBM's contrast is "reactive versus proactive". One dated case: *Moffatt v. Air Canada*. | When the suggestion is a whole step, what does the person still decide, and when? | Part 2 ended with "it sees only what it is given and does not check itself". An agent is given tools and permission, so more is done and fewer steps are seen. The answer is the decision and the accountability. Common questions about the role fold in here, if the owner confirms scope. |
| **4. Handoff to Session 2** | Back to the suggestion bar: the person accepts or rejects each suggestion. | What is a reliable way to make the accept call on the person's own work? | Part 3 ended with "the decision stays with the person". Part 4 states the habit as an open question and hands it to Session 2. The 4D names stay out. |

## 4. Check against the concept map

**The story needs, and the map lacks:**
1. "Score versus words" and "word after word": the bridge between predictive analytics and next-text prediction. Both ideas are in the map but not linked. Course's own reading.
2. "The suggestion the person accepts": the closing device, between "what stays with the person" and "oversight of agents". Course's own reading.
3. Everyday exposure to AI (a spam filter, a phone suggestion): the map starts with rule-based software and has no "AI already in the working day" idea. Confirm the examples in the needs poll.
4. A neutral accountability case: "what stays with the person" has no source in Session 1. *Moffatt v. Air Canada* could fill it after the decision is opened.

**In the map, the story cannot carry well:**
- Deep learning stays a trainer deep dive.
- Small language model, reasoning model, autonomy levels and provider tiers are a catalogue. One short pass each, as "different engines".
- The tools compared may need trimming.
- Load: objective 2 holds 20 of 36 ideas and sits in one part. Split part 2 (for example "how text is produced" and "what it sees") with a pause.

**Still unsourced:** system prompt in plain words, the plain meaning of large language model, and the Pew and UBS figures read on the page.

## 5. Sources (all search summary only, none opened on the page)

- Reuters via TechSpot, 2 Feb 2023, news: [UBS estimate, 100 million monthly users in two months](https://www.techspot.com/news/97486-chatgpt-adds-100-million-users-two-months-making.html); [The Register](https://www.theregister.com/2023/02/03/chatgpt_most_popular_apps/).
- Pew Research, 25 Feb 2025, survey: [workers' experience with AI chatbots in their jobs](https://www.pewresearch.org/social-trends/2025/02/25/workers-experience-with-ai-chatbots-in-their-jobs/).
- Pew Research, 25 Jun 2025, short read: [34% of US adults have used ChatGPT](https://www.pewresearch.org/short-reads/2025/06/25/34-of-us-adults-have-used-chatgpt/).
- Pew Research, 17 Sep 2025, survey: [AI in Americans' lives](https://www.pewresearch.org/science/2025/09/17/ai-in-americans-lives-awareness-experiences-and-attitudes/).
- Pew Research, 15 Feb 2023, survey: [public awareness of AI in everyday activities](https://www.pewresearch.org/science/2023/02/15/public-awareness-of-artificial-intelligence/).
- Microsoft and LinkedIn, 8 May 2024, vendor survey: [2024 Work Trend Index](https://blogs.microsoft.com/blog/2024/05/08/microsoft-and-linkedin-release-the-2024-work-trend-index-on-the-state-of-ai-at-work/).
- Lookout blog, 19 Nov 2025, vendor explainer (lookout.com/blog/large-language-model). Low authority.
- Towards AI essay, date not seen: [Why ChatGPT Is More Than Autocomplete](https://pub.towardsai.net/why-chatgpt-is-more-than-autocomplete-233d4c2f7605). Opinion.
- ABA Business Law Today, Feb 2024: [BC tribunal confirms companies remain liable](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/); [McCarthy Tétrault](https://www.mccarthy.ca/en/insights/blogs/techlex/moffatt-v-air-canada-misrepresentation-ai-chatbot). Decision not opened.
- Candidate hooks for part 3, not used yet: Workday 2026 vendor survey (38% say they understand "AI agent" well enough to explain it); BCG June 2026; Epoch AI/Ipsos July 2026. Search summaries only.
- Already opened in `kb/evidence_s1.md`: IBM reasoning model; IBM agentic vs generative; OpenAI Help Center tokens; Liu et al. TACL 2024; Anthropic, OpenAI and Google model pages.

## Chosen angle: A, the ChatGPT moment, enriched

The agent judged A thin as a frame: a one-product, one-date story that misses people who never used a chatbot, leans on growth figures close to hype, explains adoption and not how it works, and returns weakly at the end. The owner chose A. These changes address each risk.

| Risk the agent named | How the frame handles it |
|---|---|
| Misses roles that never used a chatbot, and reads as pressure | The moment is told as a change in what software does, not as who adopted it. Nobody needs to have used it. The trainer note adds that most workers use such tools rarely or never, which normalises the starting point and fits the familiarity framing. Pew figure is a US search summary, so confirm it on the page and its relevance to the audience's country before it reaches a screen. |
| Hype ("fastest growing") | No growth record. At most one dated line, such as the UBS estimate as a marker, in the voice. The point of the moment is what changed in kind: from software that scores, sorts and recommends to software that answers in sentences when asked in plain words. |
| Explains adoption, not how the tool works | The moment raises the question that part 2 answers: what is it doing when it writes? The suggestion-bar comparison from angle B is used inside part 2 as an explanation, not as the frame. |
| Thin return at the end | The session has two moments. Moment one, late 2022: the tool starts to write. Moment two, now: the tool starts to act. The closing returns to the first moment and shows the second as the next step, which carries objective 3. |

### The arc this gives

1. **Before the moment.** Most people met AI as scores, filters and recommendations: a spam filter, search, a suggestion.
2. **Moment one: it writes.** Late 2022 to early 2023, a tool answered in full sentences to a plain request. This is the generative AI change (the course's own reading).
3. **Under the hood.** How a model produces text, and what it sees.
4. **Moment two: it acts.** Agents plan and carry out steps. What stays with the person.
5. **Handoff.** The person has always decided what to accept. Session 2 gives a repeatable way to decide.

### What the map needs to add

- "Before the moment": AI already in the working day (spam filter, search, phone suggestion).
- "Two moments": writing, then acting, as a link between what generative AI changed and what agentic AI adds. Course's own reading.
- A dated marker for moment one (UBS/Reuters, search summary only) and, for moment two, a source on agents reaching everyday work (BCG, Epoch AI/Ipsos, Workday: search summaries only, not yet read).

### Still to verify before any figure is used

- Pew and UBS/Reuters pages (not opened). Pew and Workday hosts are not allowed in this environment.
- Moment two sources (BCG, Epoch AI/Ipsos, Workday).

## Decisions

| Date | Question | Options | Choice | Consequence |
|---|---|---|---|---|
| 2026-12-17 | Which angle? | A, B, C | A, the ChatGPT moment | Used as the frame, enriched as set out below. The agent's risks for A are handled in the enrichment. |

## Open points for the owner

1. Which order of parts goes with angle A? Option C in `02_sequencing_s1.md` (hook, then the ladder) fits it best.
2. Allow `www.pewresearch.org` and `www.workday.com` so the figures can be read on the page? Or drop the figures?
3. Split part 2 into two parts with a pause?

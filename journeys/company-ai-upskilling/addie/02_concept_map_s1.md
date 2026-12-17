---
session: S1
step: 1
step_name: objectives-and-concept-map
rev: v1
status: draft
method_done: "steps 1-4"
inputs:
  - kb/frameworks_and_assessment.md
  - kb/s1_ai_in_context.md
  - kb/s3_documents_models.md
  - kb/course_benchmark.md
  - addie/01_analysis.md
  - addie/02_blueprint.xlsx
updated: 2026-12-17
---

# Session 1 (AI in context): objectives, terms, skills and concept map

Method: step 1 redone, objectives first. Step 2 done (`kb/course_benchmark.md`). Steps 3 to 7 pending. Do not draft content from this file yet.

Framing set by the owner: familiarity, comfort and literacy, never fear. The analysis still says "fear" in HN4, goal 4 and G7; a late-feedback comment is logged and the wording awaits approval.

## The arc

AI is not new, but generative AI changed what it produces: words, not scores. That is why it sounds right without being checked. It can only work with what it sees, and agents extend it from answering to acting. A learner who understands this can place any tool, explain its answer, and say what a person still decides. What to do about it is the next session.

## Decisions from the owner (2026-12-17)

- Drop "what assistants can do" from Session 1.
- Defer everything from the 4D framework to Session 2: the working loop, the three quick checks, the four names, and writing a request.
- Add: common models and providers (as dated examples), context window, prompt and system prompt, tokens and why they matter.
- Frame positively: familiarity, comfort, literacy.

## Objectives, terms and skills

| Objective | Define and use | Recognise only | Skills (observable) | Anchor |
|---|---|---|---|---|
| **1. Place generative AI among other kinds of AI and software** | generative AI | AI, machine learning, predictive analytics, chatbot, rule-based software | Sorts a tool or a task into the right kind. Says what is different about generative AI. | Design table (skill: tell an assistant apart from search, office tools, automation). Long and Magerko "what is AI" theme: full list not opened yet. |
| **2. Explain how a language model produces text, what it sees, and what follows** | language model, token, context window, prompt, system prompt, hallucination | small language model, reasoning model, provider and model family (dated examples) | Explains why a fluent answer is not a supported one. Says what the model sees (instructions, prompt, files, all inside the context window) and why tokens matter (limits, cost, speed, long inputs). Says what "does it think" means and why it is debated. Tells model families apart by size, speed, data handling and a thinking option. | 4D: platform awareness (a sub-part of Delegation); Discernment on process, for the thinking question. |
| **3. Describe what agentic AI adds and what a person still decides** | AI agent | autonomy, agentic AI, oversight | Tells an assistant from an agent by what it does on its own. Names what stays with the person. | 4D: Delegation (what to hand over) and Diligence (accountability). |

Deferred to Session 2: the working loop, the three quick checks, the 4D names, the five parts of a request. Session 2's load must be checked before this is final.

Moved to Session 5 by the owner (2026-12-17): the common questions about the role (replacement, errors, safety, skill). Session 1 keeps "what stays with the person" only.

## The ideas, with what each depends on

Objective numbers show which objective each idea serves. "Found in" is a pointer to the knowledge base or benchmark; no page was opened for the evidence step.

| Idea | Plain definition (draft) | Depends on | Obj. | Role | Layer | Found in |
|---|---|---|---|---|---|---|
| Rule-based software | Follows steps a person wrote, so the same input gives the same output. | none | 1 | Enabling | 0 | `s1_ai_in_context.md` |
| Artificial intelligence | Software that does tasks that normally need human judgment. No single agreed definition. | Rule-based software | 1 | Enabling | 1 | `s1_concepts_evidence.md` |
| Machine learning | Software shown many examples that works out a pattern. | Rule-based software, AI | 1 | Enabling | 2 | `s1_concepts_evidence.md` |
| Training data and model | The examples are the training data. The pattern learned is the model. | Machine learning | 1, 2 | Enabling | 3 | `s1_concepts_evidence.md` (partly) |
| Deep learning | Machine learning with many layers. | Machine learning | none | Deep dive | 3 | `s1_concepts_evidence.md` |
| Predictive analytics | A model that forecasts an outcome or gives a score from past data. | Machine learning, Training data and model | 1 | Enabling | 4 | `course_benchmark.md` |
| Generative AI | A model that creates new content, such as text, from a prompt. | Training data and model, Predictive analytics | 1 | Target | 5 | `course_benchmark.md` |
| Chatbot | The chat interface. Scripted rules or built on generative AI. An interface, not a kind of AI. | Rule-based software, Generative AI | 1 | Enabling | 6 | `course_benchmark.md` (my reading of several pages) |
| Token | A piece of text a model reads and writes; about three quarters of a word in English. | Training data and model | 2 | Target | 4 | `course_benchmark.md` |
| Large language model | A generative model trained on a very large amount of text. | Generative AI, Token | 2 | Target | 6 | `s1_concepts_evidence.md` (partly) |
| Small language model | Smaller, more specialised, cheaper and faster, weaker on general knowledge. "Small" is relative. | Large language model | 2 | Recognise | 7 | `course_benchmark.md` (vendor blogs) |
| Next-text prediction | The model picks a likely next token, adds it and repeats. | Large language model, Token | 2 | Target | 7 | `s1_ai_in_context.md` |
| Context window | How much text the model can take in at once. Long inputs get less reliable, most in the middle. | Token, Large language model | 2 | Target | 7 | `s3_documents_models.md` |
| Why tokens matter | Tokens set limits on input and output, and drive cost and speed. | Token, Context window | 2 | Target | 8 | `course_benchmark.md` (OpenAI help page, summary only) |
| Prompt | What the learner gives the model. | Large language model | 2 | Target | 7 | `s1_ai_in_context.md` |
| AI assistant | A chat tool built around a model. Model and assistant are not the same. | Large language model, Prompt, Chatbot | 2 | Target | 8 | `s1_concepts_evidence.md` (trade press) |
| System prompt | Standing instructions set by the tool or the company before the learner types anything. | Prompt, AI assistant | 2 | Target | 9 | **Not found** |
| What the model sees | Instructions, prompt and files all sit inside the context window. Nothing else, unless connected. | System prompt, Prompt, Context window | 2 | Target | 10 | Built from other ideas |
| Provider and model family | Who makes the models behind assistants, and how families differ in size, speed, data handling and a thinking option. Names are dated examples. | Large language model, Small language model, AI assistant | 2 | Recognise | 9 | **Not found**; the knowledge base says teach the choice rule, names change fast |
| Plausible, not checked | Produces likely text. Fluent and confident does not mean supported. | Next-text prediction | 2 | Target | 8 | `s1_ai_in_context.md` |
| Hallucination | A plausible-sounding statement that no source supports. | Plausible, not checked | 2 | Target | 9 | `s1_ai_in_context.md` (vendor research view) |
| Variation between runs | The same question can give different answers. | Next-text prediction | 2 | Enabling | 8 | `s1_ai_in_context.md` |
| No lookup unless connected | Does not look facts up unless connected to a source. | Next-text prediction, AI assistant | 2 | Target | 9 | `s1_ai_in_context.md` |
| Connected sources and citations | Search or supplied documents can be attached. Errors still occur. | AI assistant, No lookup unless connected | 2 | Enabling | 10 | `s1_ai_in_context.md` |
| The tools compared | Rule-based software, web search, AI search, office tools and an assistant give different kinds of answer. | Rule-based software, AI assistant, Connected sources and citations | 1 | Target (design-table skill) | 11 | `s1_ai_in_context.md` |
| Does it think? | Language models do not think the way people do. They produce text that looks like thinking. Whether this counts as thinking is debated. | Next-text prediction, Plausible, not checked | 2 | Target | 9 | `course_benchmark.md` (blogs, preprints) |
| Reasoning models | Models that spend extra computation on steps before answering. The shown steps may not match what produced the answer. | Does it think?, Large language model | 2 | Recognise | 10 | `course_benchmark.md`; one finding second-hand |
| Autonomy | How much a system acts on its own: waits for a prompt, or plans and acts across steps. | AI assistant | 3 | Recognise | 9 | `course_benchmark.md` (arXiv survey, not a standard) |
| AI agent | A system that uses a language model as one tool to carry out several steps toward a goal. | AI assistant, Autonomy | 3 | Target | 10 | `course_benchmark.md` (IBM, vendor) |
| Agentic AI | The approach in which agents plan and act with some autonomy and hand back to a person where needed. | AI agent | 3 | Recognise | 11 | `course_benchmark.md` (vendors) |
| What stays with the person | The decision and the accountability. | Hallucination, Autonomy | 3 | Target | 10 | Not found in Session 1 notes |
| Oversight of agents | A person stays accountable for what an agent does, so oversight scales with how much it can do alone. | Agentic AI, What stays with the person | 3 | Recognise | 12 | `course_benchmark.md` (arXiv: oversight required by law) |
| Common questions about the role | Replacement, errors, safety, skill: plain, evidenced answers that build familiarity. **Moved to Session 5 (owner, 2026-12-17); not taught in Session 1.** | Plausible, not checked, What stays with the person | 3 | Target | 11 | Analysis only (indicative) |
| What generative AI changed | Anyone can work with language tasks by asking in plain words. The output is new content, not a score. It arrives fluent, without a check. | Generative AI, AI assistant, Plausible, not checked | 1, 2 | Target | 9 | **Not found** as one claim; the owner's framing |
| What agentic AI adds | The step from answering to acting: more done for the person, more that can go wrong unseen. | Agentic AI, What generative AI changed | 3 | Target | 12 | **Not found** as one claim |
| Why it matters in a working day | Where the learner meets these tools in their own work and what they now decide. | What generative AI changed, What agentic AI adds, What stays with the person | 3 | Target | 13 | Needs role evidence from the analysis |
| AI already in the working day | Spam filters, search and phone suggestions are AI the learner already meets, mostly as rules, scores or recommendations. | Rule-based software, Machine learning | 1 | Enabling | 3 | Course reading; examples to confirm in the starting poll |
| Score versus words | Predictive analytics outputs a score. A language model outputs words, one after another. The bridge between the two. | Predictive analytics, Next-text prediction | 1, 2 | Enabling | 8 | Course reading |
| The suggestion the person accepts | Every suggestion, from a phone keyboard to an agent's step, is accepted or rejected by a person. The closing idea. | What stays with the person, Autonomy | 3 | Target | 11 | Course reading |
| Two moments: it writes, then it acts | Late 2022: the tool starts to write. Now: the tool starts to act. | What generative AI changed, What agentic AI adds | 3 | Target | 13 | Course reading; moment two needs a source |

40 ideas. Every idea serves an objective, except deep learning, which stays a trainer deep dive.

## What the map shows

- **Objective 2 carries 21 of the 40 ideas.** It is the heart of the session and the part most at risk of overload. Step 4 must decide how it is split and paced.
- **Ideas with no source yet:** system prompt, provider and model family, what generative AI changed, what agentic AI adds. The first two need research. The last two are the owner's framing, to be sourced or labelled as the course's own reading.
- **The arc reads in order:** place it (objective 1), see how it works and what it sees (objective 2), see what changes next (objective 3). The "why it matters" idea closes the session.
- **Session 3 overlap:** tokens and the context window appear in both Session 1 and the Session 3 note. Session 1 gives the idea. Session 3 keeps the long-document habits.

## Open points for the owner

1. ~~Do the common questions about the role stay in Session 1?~~ Answered: moved to Session 5.
2. Can Session 2 take the working loop, the 4D names and writing a request? Its load is unchecked.
3. Is "does it think" taught as "not the way people do, and debated"?

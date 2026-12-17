# Session 1 (AI in context): concept map, revised scope

Method: step 1 revised to the new scope. Step 2 done (`kb/course_benchmark.md`, second pass). Steps 3 to 7 pending. Do not draft content from this file yet.

Framing set by the owner: familiarity, comfort and literacy, never fear. The analysis still says "fear" in HN4, goal 4 and G7; a late-feedback comment is logged and the wording awaits approval.

Scope set by the owner on 2026-12-17: what AI is and how it works; generative AI, large and small language models, tokens; the working loop; generative AI against a chatbot, predictive analytics, thinking and autonomy; what generative and agentic AI changed and why it matters for the learners. "What assistants can do" is dropped.

This file lists what a learner must understand and what each idea depends on. It sets no teaching order. Order is step 4.

## How to read it

- **Depends on:** ideas that must be understood first.
- **Layer:** length of the longest chain of prerequisites. A layer is not a teaching order.
- **Role:** *target* is named by the scope or the design table. *Enabling* is needed to understand a target. *Deep dive* stays with the trainer and opens on a question.
- **Found in:** where a source sits today. Search summaries only; no page was opened for step 3 yet. "Not found" means step 3 must search.

## Foundations

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| Rule-based software | Follows steps a person wrote, so the same input gives the same output. | none | Enabling | 0 | `s1_ai_in_context.md` |
| Artificial intelligence | Software that does tasks that normally need human judgment, such as recognising, predicting or writing. No single agreed definition. | Rule-based software | Target | 1 | `s1_concepts_evidence.md` (OECD, Elements of AI) |
| Machine learning | Software shown many examples that works out a pattern, instead of being given rules. | Rule-based software, Artificial intelligence | Target | 2 | `s1_concepts_evidence.md` (IBM) |
| Training data and model | The examples are the training data. The pattern learned from them is the model. | Machine learning | Target | 3 | `s1_concepts_evidence.md` (partly) |
| Deep learning | Machine learning with many layers; made image, speech and language tasks work well. | Machine learning | Deep dive | 3 | `s1_concepts_evidence.md` (IBM) |
| Predictive analytics | A model that forecasts an outcome or gives a score from past data, such as demand or a fraud flag. | Machine learning, Training data and model | Target | 4 | `course_benchmark.md`, `s1_concepts_evidence.md` |
| Generative AI | A model that creates new content, such as text, from a prompt. Contrasted with predictive analytics. | Training data and model, Predictive analytics | Target | 5 | `course_benchmark.md`, `s1_concepts_evidence.md` |
| Token | A piece of text a model reads and writes: a character, part of a word or a word. About three quarters of a word in English. | Training data and model | Target | 4 | `course_benchmark.md` (OpenAI, Microsoft, Harvard) |
| Large language model | A generative model trained on a very large amount of text. | Generative AI, Token | Target | 6 | `s1_concepts_evidence.md` (partly) |
| Small language model | A smaller, more specialised language model; cheaper and faster, weaker on general knowledge. "Small" is relative. | Large language model | Target | 7 | `course_benchmark.md` (vendor blogs) |
| Next-text prediction | The model picks a likely next token, adds it, and repeats. | Large language model, Token | Target | 7 | `s1_ai_in_context.md` |

## Interfaces and tools

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| Prompt | What is given to the model. | Large language model | Target | 7 | `s1_ai_in_context.md` |
| Chatbot | The chat interface. It can be scripted rules or built on generative AI, and can include predictive parts. An interface, not a kind of AI. | Rule-based software, Generative AI | Target | 6 | `course_benchmark.md` (my reading of several pages) |
| AI assistant | A chat tool built around a model, with instructions and sometimes search or documents. Model and assistant are not the same. | Large language model, Prompt, Chatbot | Target | 8 | `s1_concepts_evidence.md` (trade press) |
| The tools compared | Rule-based software, web search, AI search, office tools and an assistant give different kinds of answer, so each is checked differently. | Rule-based software, AI assistant, Connected sources and citations | Target (design-table skill) | 11 | `s1_ai_in_context.md` |

## Does it think?

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| Plausible, not checked | Produces likely text. Fluent and confident does not mean supported. | Next-text prediction | Target | 8 | `s1_ai_in_context.md` |
| Hallucination | A plausible-sounding statement that no source supports. | Plausible, not checked | Target | 9 | `s1_ai_in_context.md` (vendor research view) |
| Variation between runs | The same question can give different answers. | Next-text prediction | Target | 8 | `s1_ai_in_context.md` |
| No lookup unless connected | Does not look facts up unless connected to a source. | Next-text prediction, AI assistant | Target | 9 | `s1_ai_in_context.md` |
| Connected sources and citations | Search or supplied documents can be attached. Errors still occur, so cited answers are checked. | AI assistant, No lookup unless connected | Target | 10 | `s1_ai_in_context.md` (audit studies) |
| Does it think? | Language models do not think the way people do. They produce text that looks like thinking. Whether this counts as thinking is debated. | Next-text prediction, Plausible, not checked | Target (owner scope) | 9 | `course_benchmark.md` (blogs, preprints) |
| Reasoning models | Models that spend extra computation on steps before answering. The shown steps may not match what produced the answer. | Does it think?, Large language model | Target (owner scope) | 10 | `course_benchmark.md` (vendor, IEEE; one finding second-hand) |

## Autonomy and agents

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| Autonomy | How much a system acts on its own: waits for a prompt, or plans and acts across steps. | AI assistant | Target | 9 | `course_benchmark.md` (arXiv survey, not a standard) |
| AI agent | A system that uses a language model as one tool to carry out several steps toward a goal. | AI assistant, Autonomy | Target | 10 | `course_benchmark.md` (IBM, vendor) |
| Agentic AI | The approach in which agents plan and act with some autonomy and hand back to a person where needed. | AI agent | Target | 11 | `course_benchmark.md` (IBM, Salesforce: vendors) |
| Oversight of agents | A person stays accountable for what an agent does, so the checks scale with how much it can do on its own. | Agentic AI, What stays with the person | Target | 13 | `course_benchmark.md` (arXiv: oversight required by law, as the survey notes) |

## What changed and why it matters

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| What generative AI changed | Anyone can work with language tasks by asking in plain words. The output is new content, not a score. It arrives fluent, without a check. | Generative AI, AI assistant, Plausible, not checked | Target (owner scope) | 9 | Not found as one claim; built from other ideas |
| What agentic AI adds | The step from answering to acting: more done for the person, and more that can go wrong unseen. | Agentic AI, What generative AI changed | Target (owner scope) | 12 | Not found as one claim |
| Why it matters in a working day | Where the learner meets these tools in their own work and what they now decide. | What generative AI changed, What agentic AI adds, What stays with the person | Target (owner scope) | 13 | Needs role evidence from the analysis |

## Working with it

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| Three quick checks | Ask again, ask for the source, compare with a trusted document. | Plausible, not checked, Hallucination, Variation between runs, No lookup unless connected | Target | 10 | `s1_ai_in_context.md` |
| The working loop | Decide, describe, check, own, repeated when a check fails. | Three quick checks | Target | 11 | `frameworks_and_assessment.md` (vendor framework only) |
| The five parts of a request | Task, context, format, constraints, one example. | Prompt, The working loop | Target; **scope to confirm** | 12 | Not found in Session 1 notes |

## What stays human

| Idea | Plain definition (draft) | Depends on | Role | Layer | Found in |
|---|---|---|---|---|---|
| What stays with the person | The decision and the accountability. | The working loop | Target | 12 | Not found in Session 1 notes |
| Common questions about the role | Replacement, errors, safety, technical skill: plain, evidenced answers that build familiarity. | Plausible, not checked, What stays with the person | Target (need HN4, framed as familiarity, comfort and literacy); **scope to confirm** | 13 | Analysis only (indicative) |

## What changed from the earlier map

- **Removed:** what an assistant does with text, what it sees, starting safely, no company knowledge unless supplied, and the insurer example as a concept. Insurance stays as an example choice, about one in three.
- **Added:** predictive analytics, chatbot, small language model, does it think, reasoning models, autonomy, AI agent, agentic AI, oversight of agents, and the three "what changed" ideas.
- **Moved to deep dive:** deep learning only.

## What the map shows

- **34 ideas.** The earlier map had 28, and the new scope adds more than it removes.
- **The longest chains end in agents and in "why it matters".** Both sit at layer 13, after the working loop and what stays with the person. The scope asks for them to carry the session's point, so the end of the session needs the most careful planning in step 4.
- **Two ideas that I added are not found as claims anywhere:** what generative AI changed and what agentic AI adds. They are built from other ideas and are the owner's framing. Step 3 must either source them or label them as the course's own reading.
- **The common questions about the role and the five parts of a request are in the design table but not in the new scope.** They are marked "scope to confirm".

## Open points for the owner

1. Do the five parts of a request and the common questions stay in Session 1, or move to Session 2 and Session 5?
2. The word "token" is now in scope. Confirm the plain wording "a piece of text, about three quarters of a word".
3. Is "does it think" taught as "debated, and not in the human sense", or should the course take a firmer line?

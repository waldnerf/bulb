# Session 1 concept map

Step 1 of the content method. It records which concepts the audience needs and what each depends on. It does not set the order of teaching; sequencing is step 4.

Inputs read: Session 1 goal, skills and outcomes (`02_blueprint.xlsx`), objective O1 and its neighbours (`01_analysis.md`), `kb/s1_ai_in_context.md`, `kb/course_benchmark.md`, `style/voice_and_style.md`.

## How to read the table

- **Role:** *target* means a skill or outcome of the session names it. *Enabling* means it is only needed to understand a target concept. *Deep dive* means it stays with the trainer and is opened on a question.
- **Layer:** the number of concepts that must be understood before it, counted along the longest chain. Layer 0 has no prerequisite. A layer is not a teaching order.
- **Source:** *in KB* means the knowledge base has a usable fact. *Partial* means it has part of one. *Missing* means step 3 must find a source.

## Concepts

### Foundations: where assistants come from

| ID | Concept | Plain definition (draft) | Depends on | Role | Layer | Source |
|---|---|---|---|---|---|---|
| C1 | Rule-based software | Software that follows steps a person wrote, so the same input gives the same output. | none | Enabling | 0 | In KB (AI versus other tools) |
| C2 | Artificial intelligence | Software that does tasks that normally need human judgment, such as recognising, predicting or writing. | C1 | Enabling | 1 | Missing: no plain-language official definition retrieved |
| C3 | Machine learning | Software that is shown many examples and works out a pattern, instead of being given rules. | C1, C2 | Enabling | 2 | Missing in KB; covered by the IBM and Google courses in the benchmark |
| C4 | Training data and model | The examples are the training data. The pattern learned from them is the model, which can score or answer a new case. | C3 | Target (model is one of three target terms) | 3 | Partial |
| C5 | Deep learning and neural networks | Machine learning with many layers of pattern-finding, which made image, speech and language tasks work well. | C3 | Deep dive | 3 | Missing |
| C6 | AI already used in insurance | Scoring, triage and document-reading tools are machine learning already in use around claims and pricing. | C3, C4 | Enabling (relevance) | 4 | Partial: adoption figures in KB, tools not sourced |

### Generative AI and language models

| ID | Concept | Plain definition (draft) | Depends on | Role | Layer | Source |
|---|---|---|---|---|---|---|
| C7 | Predictive versus generative AI | A predictive model outputs a label or a number. A generative model outputs new content such as text, images or audio. | C3, C4 | Enabling | 4 | Missing in KB; covered by IBM in the benchmark |
| C8 | Large language model | A generative model trained on a very large amount of text. | C4, C7, C9 | Target | 6 | Partial |
| C9 | Piece of text (token) | The small unit a model reads and writes. Whether the word token is used is a scope decision, see open points. | C4 | Enabling | 4 | In KB; the KB defers the term to Session 3 |
| C10 | Next-text prediction | The model picks a likely next piece of text, adds it, and repeats. | C8, C9 | Target | 7 | In KB (CSET Georgetown, Raschka; simplified) |
| C11 | Prompt | What is given to the model. | C8 | Target term | 7 | In KB |
| C12 | AI assistant | A chat tool built around a model, with instructions and sometimes search or documents connected. The model and the assistant are not the same. | C8, C11 | Target | 8 | Partial |

### How an assistant behaves

| ID | Concept | Plain definition (draft) | Depends on | Role | Layer | Source |
|---|---|---|---|---|---|---|
| C13 | Plausible, not checked | It produces likely text. Fluent and confident does not mean supported. | C10 | Target | 8 | In KB |
| C14 | Hallucination | A plausible-sounding statement that no source supports. | C13 | Target term | 9 | In KB (OpenAI research view; vendor) |
| C15 | No lookup unless connected | It does not look facts up unless connected to a source. | C10, C12 | Target (misconception) | 9 | In KB |
| C16 | Connected sources | Search or supplied documents can be attached to the assistant. Errors still occur, so answers are checked. | C12, C15 | Target | 10 | In KB (Stanford HAI audit, Vectara, Tow Center) |
| C17 | Variation between runs | The same question can give different answers. | C10 | Target | 8 | In KB (practice: ask again) |
| C18 | No knowledge of the company unless supplied | A new chat starts blank. It knows what is in the prompt or connected. | C11, C12 | Target (misconception) | 9 | In KB |
| C19 | The tools compared | Rules-based software, web search, AI search, office tools and an assistant give different kinds of answer, so each is checked differently. | C1, C12, C15, C16 | Target (skill: tell tools apart) | 11 | In KB |

### Working with it

| ID | Concept | Plain definition (draft) | Depends on | Role | Layer | Source |
|---|---|---|---|---|---|---|
| C20 | Three quick checks | Ask again, ask for the source, compare with a trusted document. | C13 to C17 | Target | 10 | In KB |
| C21 | The working loop | Decide, describe, check, own, repeated when a check fails. | C20 | Target | 11 | In KB (AI Fluency framework; vendor) |
| C22 | The five parts of a request | Task, context, format, constraints, example. | C11, C21 | Target | 12 | In KB (official prompting guides; pointers, not a tested method) |
| C23 | What it does with text in hand, and what it sees | Rewrite, shorten, translate, summarise, critique. It sees only what is supplied or connected. | C12, C18 | Target | 10 | In KB (OpenAI usage research) |
| C24 | Starting safely | Harmless text, an employer-approved tool, a new chat per task, check one statement. | C20, C23 | Target | 11 | In KB; data rules wait for Session 4 |
| C25 | What stays with the person | The decision and the accountability. | C21 | Target | 12 | In KB (insurer statements) |

## Out of scope for Session 1

Agentic AI (appears in the IBM benchmark), bias and fairness, privacy and data rules, and detail of training such as parameters and feedback tuning. Each appears elsewhere in the journey or stays a deep dive.

## Source status at a glance

- In KB: 14 concepts.
- Partial: 4 concepts (C4, C6, C8, C12).
- Missing: 4 concepts (C2, C3, C5, C7). These form the first research list for step 3. All four sit in the foundation layers, which is where the current course is thinnest.

## Open points for the owner

1. **Scope.** The knowledge base advised only three terms in Session 1: model, prompt, hallucination. This map adds the foundation layers C1 to C7, as asked. Confirm that artificial intelligence, machine learning and generative AI are in scope as enabling concepts, and that deep learning stays a deep dive.
2. **The word token.** Keep it out and say "piece of text", or introduce it now?
3. **Insurance relevance (C6).** Keep as a bridge from machine learning to the assistant, or drop?

## Re-check against the employee's-seat storyline (draft 3)

Method: step 1 re-checked. Steps 2 to 7 pending for this storyline.

The storyline is organised around six questions an employee asks. The map was built before that framing, so each concept is placed against a question below. The map itself (concepts, dependencies, layers) is unchanged.

| Question | Concepts that answer it | Note |
|---|---|---|
| 1. Is this a threat to me? | C25 (what stays with the person) | The map has no concept for the worries themselves: replacement, errors in front of a customer, safety, skill. See gap A. |
| 2. What would it do for my work? | C23 (what it does with text in hand), C12 (assistant), C11 (prompt) | C23 sits at layer 10 in the map. The storyline shows it first, before C8 to C10 are taught. See decision B. |
| 3. Why does it sometimes get things wrong? | C1 to C4, C7 to C10, C13 to C15, C17 | The foundation climb (C1 to C4) now serves this question, not an opening definition. C5 and C6 stay deep dives. |
| 4. How do I stay in charge? | C20, C21, C24 | Matches the map. |
| 5. How do I ask so it works? | C22 | Matches the map. |
| 6. What does this change for me? | C25, plus the worries (gap A) | The first Monday step has no concept yet. See gap A. |

Not placed in any question: C16 (connected sources), C18 (no company knowledge unless supplied), C19 (the tools compared). The storyline drops them. Either they move to Session 2, or C18 returns inside question 4 as a check. Decision C.

### Gap and decisions for the owner

- **Gap A: the worries.** The storyline promises straight answers to four worries, but the map has no concept for them. Needed: a concept for what AI changes in a role (replacement, skill), and one for who is responsible when a sent reply is wrong. The analysis hypotheses (needs on confidence and worry) are the source to check; step 3 must find evidence.
- **Decision B: see before explain.** Showing the assistant at work (C23) before teaching how it works (C8 to C10) reverses the map's dependency order. It works if the demo needs only "a chat tool you give a task to" and the first doubt is left open on purpose. Step 4 (sequencing) must decide this.
- **Decision C: where C16, C18 and C19 go.** Keep out of Session 1, or fold C18 into the checks.
- The three open points above (scope, the word token, insurance relevance) are still open.

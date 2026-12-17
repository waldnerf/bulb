# Session 1 (AI in context): concept map

Method: step 1 done (concept map). Steps 2 to 7 pending. Do not draft content from this file yet.

Built fresh from the approved design table (`02_blueprint.xlsx`, Session 1 rows), the analysis (objective O1, needs HN4, HN7, HN8, HN9, HN2), the voice file, and `kb/s1_ai_in_context.md`. No earlier Session 1 draft was used.

This file lists what a learner must understand and what each idea depends on. It sets no teaching order. Order is step 4.

## How to read it

- **Depends on:** ideas that must be understood first.
- **Layer:** length of the longest chain of prerequisites. Layer 0 needs nothing. A layer is not a teaching order.
- **Role:** *target* is named by the design table's skills or outcomes. *Enabling* is needed to understand a target. *Deep dive* stays with the trainer and opens on a question.
- **Source:** based only on `kb/s1_ai_in_context.md`. "Yes" means that note holds a usable fact. "Partly" means part of one. "Not in note" means step 3 must check the rest of the knowledge base or search.
- **Table topic:** the design-table topic that already carries the idea.

## Foundations: where an assistant comes from

| Idea | Plain definition (draft) | Depends on | Role | Layer | Source | Table topic |
|---|---|---|---|---|---|---|
| Rule-based software | Follows steps a person wrote, so the same input gives the same output. | none | Enabling | 0 | Yes (contrast list) | Introduction to AI |
| Artificial intelligence | Software that does tasks that normally need human judgment, such as recognising, predicting or writing. | Rule-based software | Enabling | 1 | Not in note | Introduction to AI |
| Machine learning | Software shown many examples that works out a pattern, instead of being given rules. | Rule-based software, Artificial intelligence | Enabling | 2 | Not in note | Introduction to AI |
| Training data and model | The examples are the training data. The pattern learned from them is the model. | Machine learning | Target (model) | 3 | Partly | Introduction to AI |
| Predictive versus generative | A predictive model outputs a label or number. A generative model outputs new content such as text. | Machine learning, Training data and model | Enabling | 4 | Not in note | Introduction to AI |
| Piece of text (token) | The small unit a model reads and writes. | Training data and model | Enabling | 4 | Yes; the note defers the term to Session 3 | Introduction to AI |
| Large language model | A generative model trained on a very large amount of text. | Training data and model, Predictive versus generative, Piece of text | Target | 5 | Partly | Introduction to AI |
| Next-text prediction | The model picks a likely next piece of text, adds it, and repeats. | Large language model, Piece of text | Target | 6 | Yes | Introduction to AI |
| Prompt | What is given to the model. | Large language model | Target | 6 | Yes | Introduction to AI |
| AI assistant | A chat tool built around a model, with instructions and sometimes search or documents connected. Model and assistant are different things. | Large language model, Prompt | Target | 7 | Partly | Introduction to AI |
| Deep learning | Machine learning with many layers, which made image, speech and language tasks work well. | Machine learning | Deep dive | 3 | Not in note | none |

## How an assistant behaves

| Idea | Plain definition (draft) | Depends on | Role | Layer | Source | Table topic |
|---|---|---|---|---|---|---|
| Plausible, not checked | Produces likely text. Fluent and confident does not mean supported. | Next-text prediction | Target | 7 | Yes | Introduction to AI |
| Hallucination | A plausible-sounding statement that no source supports. | Plausible, not checked | Target | 8 | Yes (vendor research view) | Introduction to AI |
| Variation between runs | The same question can give different answers. | Next-text prediction | Target | 7 | Yes | Introduction to AI |
| No lookup unless connected | Does not look facts up unless connected to a source. | Next-text prediction, AI assistant | Target (misconception) | 8 | Yes | Introduction to AI |
| Connected sources and citations | Search or supplied documents can be attached. Errors still occur, so cited answers are checked. | AI assistant, No lookup unless connected | Target | 9 | Yes (audit studies in note) | Introduction to AI |
| No company knowledge unless supplied | A new chat starts blank. It knows only what is in the prompt or connected. | Prompt, AI assistant | Target (misconception) | 8 | Yes | What assistants can do |
| The tools compared | Rule-based software, web search, AI search, office tools and an assistant give different kinds of answer, so each is checked differently. | Rule-based software, AI assistant, Connected sources and citations | Target (skill: tell tools apart) | 10 | Yes | Introduction to AI |

## What an assistant can do

| Idea | Plain definition (draft) | Depends on | Role | Layer | Source | Table topic |
|---|---|---|---|---|---|---|
| What it does with text in hand | Rewrites, shortens, translates, summarises, critiques text supplied to it. | AI assistant, No company knowledge unless supplied | Target | 9 | Not in note | What assistants can do |
| What it sees | Only what is supplied or connected. | AI assistant, No company knowledge unless supplied | Target | 9 | Yes | What assistants can do |
| Starting safely | Harmless text, an employer-approved tool, a new chat per task, check one statement. | Three quick checks, What it does with text in hand | Target | 10 | Partly; data rules wait for Session 4 | What assistants can do |

## Working with it

| Idea | Plain definition (draft) | Depends on | Role | Layer | Source | Table topic |
|---|---|---|---|---|---|---|
| Three quick checks | Ask again, ask for the source, compare with a trusted document. | Plausible, not checked, Hallucination, Variation between runs, No lookup unless connected | Target | 9 | Yes | The working loop on one page |
| The working loop | Decide, describe, check, own, repeated when a check fails. | Three quick checks | Target | 10 | Not in note (framework in analysis) | The working loop on one page |
| The five parts of a request | Task, context, format, constraints, one example. | Prompt, The working loop | Target | 11 | Not in note | Writing a clear request |
| A prompt is not a magic phrase | Clear parts beat tricks. A short setup saves time later. | The five parts of a request | Target (objection) | 12 | Not in note | Writing a clear request |

## What stays human

| Idea | Plain definition (draft) | Depends on | Role | Layer | Source | Table topic |
|---|---|---|---|---|---|---|
| What stays with the person | The decision and the accountability. | The working loop | Target | 11 | Not in note | What stays human |
| The common worries | Replacement, errors, safety, technical skill: what the evidence says about each. | Plausible, not checked, What it does with text in hand, What stays with the person | Target (need HN4) | 12 | Not in note | What stays human |
| How insurers use AI with people in the decision | Scoring, triage and document reading support a person's decision. | Machine learning, What stays with the person | Enabling (industry example) | 12 | Not in note | What stays human |

## Not an idea, but measured

- The starting point (three ratings, five true/false statements) is a baseline, not content. It sits in the Starting point topic. The five statements come from the misconceptions in the note.

## Out of scope for Session 1

Agentic AI, bias and fairness, privacy and data rules (Session 4), training detail such as parameters and feedback tuning.

## What the map shows

- **More than half the ideas sit in Introduction to AI.** Of 28 ideas, 16 belong to that topic, and the table gives it 28 minutes of 90. It carries 16 ideas on the way to the three terms the note recommends (model, prompt, hallucination). That load is the first thing step 2 and step 4 must test.
- **The foundation ideas have thin sources.** Artificial intelligence, machine learning, predictive versus generative, and deep learning have no fact in the Session 1 note. Step 2 and step 3 must source them.
- **The worries have no source in the Session 1 note.** The need (HN4) rests on indicative evidence in the analysis. Step 3 must find evidence for each worry.
- **"What assistants can do" is not a prerequisite for anything.** Its ideas depend only on the assistant and on the blank-chat misconception. Nothing in the map forces it to sit after writing a request. Step 4 decides where it goes.

## Open points for the owner

1. **Scope of the foundations.** The note advised three terms. The analysis (HN7) and your earlier instruction ask for what AI is, how it differs from machine learning, and what a large language model is. The map includes them as enabling ideas, with deep learning as a deep dive. Confirm.
2. **The word "token".** Use it, or say "piece of text"?
3. **Insurance relevance.** Keep the insurer example in the last topic as one of the industry examples, or drop it?

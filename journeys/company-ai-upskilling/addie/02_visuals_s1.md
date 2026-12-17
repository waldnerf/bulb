---
session: S1
step: 7
step_name: visuals
rev: v1
status: in_review
method_done: "steps 1-6 (owner opinion given on scope, token wording, ratings, sources); step 7 list drafted, owner go pending"
inputs:
  - addie/02_narrative_s1.md
  - style/voice_and_style.md
  - packages/content-schema/src/index.ts
updated: 2026-12-17
---

# Session 1 visuals: AI in context

Every visual is interactive in the app, never an SVG on its own. The app already renders four kinds: `diagram`, `mock`, `bar_chart` and `figure_cards`. Two visuals need a new component. Wording follows the voice file: third person, no direct address. Each visual has alt text and does not rely on colour alone.

## Visual list

| Part | Idea | Visual | What it must make clear | What the learner does with it | Interactive type | Voice and accessibility check | App support |
|---|---|---|---|---|---|---|---|
| 1. The first moment | What generative AI changed | A chat window. A rough note to a colleague goes in. A full, polite reply comes back. Callouts mark which part nobody typed. | The tool wrote text, not a score. | Selects each callout to see what was typed and what was generated. | `mock` | Alt text lists both messages. Callouts readable without colour. | Exists |
| 2. Place it | Three kinds of AI; predictive against generative | Three cards: rules a person wrote, patterns learned from examples, new content. Each card lists the six tools from the vote and what the tool outputs (a yes or no, a score, a ranking, a suggestion, a text). | Each tool sorts into one kind, and some tools mix kinds. | Selects a card to see which tools sit under it and why. Used as the reveal after the vote. | `figure_cards` | Card text in plain words, no icons carrying meaning alone. | Exists |
| 2. Place it (deep dive) | AI, machine learning, deep learning nesting | Three nested groups. Trainer-only. | The words are layers, not rivals. | Trainer expands a layer when asked. | `diagram` | Group labels spelled out. | Exists |
| 3. How text is produced | Token | An interactive token view. A sentence from the working day ("The underwriter reviewed the subrogation claim and the policyholder's deductible") is cut into chunks. Learners type their own sentence. A label says the cuts are an illustration; the real cut comes from one named tool, checked before use. | A token is a chunk of text, often a word or part of a word. Short words stay whole; long insurance terms split. | Hovers a chunk, edits the sentence, sees the cut change. | New component (`token_view`) | The chunk outline uses a border as well as a tint. The count is read out as text. | To build |
| 3. How text is produced | Next-text prediction; variation | Four candidate endings to "The meeting was moved to Friday because the room was ___" with bars of relative likelihood. Marked schematic: the bars are an illustration, not measured values. | Several endings fit, and the model picks among them. | Reveals the bars after the poll vote and sees the group's pick next to them. | `bar_chart` with `schematic: true` | Axis labelled "relative likelihood (illustration)". Values listed in the alt text. | Exists |
| 4. What it sees | Context window; why tokens matter | A window drawn as a box. Three blocks sit inside: the system prompt, the request and the files. A fill bar shows how much of the window they use, and a second bar shows room left for the answer. | Instructions, request, files and answer share one window. Nothing outside it is seen. | Adds a long file and watches the room for the answer shrink. | New component (`context_window`), or `mock` as a static first version | Blocks labelled with text. Bar values read as numbers. The fill uses made-up token counts, labelled as an illustration. | To build (static `mock` exists) |
| 4. What it sees | Hallucination, spot the flaw | The meeting minutes and the summary side by side, as the content of the spot-the-flaw primitive. | The fluent summary contains an action nobody agreed. | Marks each statement; the reveal links each to the source line. | Primitive, not a graphic | Both texts shown in full as text. | Exists (primitive) |
| 5. The second moment | Autonomy; what stays with the person | A horizontal scale with three steps: answers, drafts and waits for approval, acts alone. A marker on each step shows where the person decides. | The more the tool does alone, the later the person sees it, and the more that decision counts. | Places each of five cases on the scale and sees the key. Used as the reveal for the sort. | `diagram` (left to right) | Steps and markers labelled in text. Order does not depend on colour. | Exists |
| 6. Handoff | Confidence, comfort and literacy | The three ratings from the start next to the three at the end, as the spread of the group. | Whether ratings moved. | Reads the change. | Result view of the closing poll | Values as numbers beside the bars. | To check: results view for the poll |

## What must be built

1. **`token_view`**: text input, a cut into chunks from one named tokeniser, chunk count, hover detail. Tokeniser: OpenAI's public tokeniser, named on screen (owner, 2026-12-17). The exact cut for each sample sentence is taken from that tokeniser and checked before use.
2. **`context_window`**: boxes, fill and remaining-room bars, a button to add a file. A static `mock` works if time is short.
3. **Poll results view**: confirm the app can show the starting and closing ratings side by side.

## Considered and left out

- A timeline of AI from the 1950s. It adds dates but no understanding, and sources were not opened.
- A chart of adoption figures. The Pew and Workday claims were dropped, and the other estimate is unsourced.
- A diagram of a language model's inner layers. It does not help a non-technical learner decide anything.
- An "agent loop" diagram. The loop belongs to Session 2 and the scale carries the point here.

## Decisions

| Date | Question | Choice |
|---|---|---|
| 2026-12-17 | Token visual | Interactive, insurance terms in the sample sentence (owner). |
| 2026-12-17 | Which tokeniser | OpenAI's public tokeniser, named on screen (owner). |

## Open points for the owner

1. Build the context window as a new component, or ship the static version first and build the component after the pilot?

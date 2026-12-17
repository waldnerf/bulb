---
session: S1
step: 7
step_name: visuals
rev: v1
status: in_review
method_done: "steps 1-7; token view and context window built in the app and wired into the publisher (2026-12-17); used in the Session 1 screens"
inputs:
  - addie/02_narrative_s1.md
  - style/voice_and_style.md
  - packages/content-schema/src/index.ts
updated: 2026-12-17
lineage:
  addie/02_narrative_s1.md: 04f30be62bf7
  style/voice_and_style.md: be7f0e6da8a2
---

# Session 1 visuals: AI in context

Every visual is interactive in the app, never an SVG on its own. The app already renders four kinds: `diagram`, `mock`, `bar_chart` and `figure_cards`. Two visuals need a new component. Wording follows the voice file: third person, no direct address. Each visual has alt text and does not rely on colour alone.

## Visual list

| Part | Idea | Visual | What it must make clear | What the learner does with it | Interactive type | Voice and accessibility check | App support |
|---|---|---|---|---|---|---|---|
| 1. The first moment | What generative AI changed | A chat window. A rough note to a colleague goes in. A full, polite reply comes back. Callouts mark which part nobody typed. | The tool wrote text, not a score. | Selects each callout to see what was typed and what was generated. | `mock` | Alt text lists both messages. Callouts readable without colour. | Exists |
| 2. Place it | Three kinds of AI; predictive against generative | Three cards: rules a person wrote, patterns learned from examples, new content. Each card lists the six tools from the vote and what the tool outputs (a yes or no, a score, a ranking, a suggestion, a text). | Each tool sorts into one kind, and some tools mix kinds. | Selects a card to see which tools sit under it and why. Used as the reveal after the vote. | `figure_cards` | Card text in plain words, no icons carrying meaning alone. | Exists |
| 2. Place it (deep dive) | AI, machine learning, deep learning nesting | Three nested groups. Trainer-only. | The words are layers, not rivals. | Trainer expands a layer when asked. | `diagram` | Group labels spelled out. | Exists |
| 3. How text is produced | Token | An interactive token view. A sentence from the working day ("The underwriter reviewed the subrogation claim and the policyholder's deductible") is cut into chunks. Learners type their own sentence. A label says the cuts are an illustration; the real cut comes from one named tool, checked before use. | A token is a chunk of text, often a word or part of a word. Short words stay whole; long insurance terms split. | Hovers a chunk, edits the sentence, sees the cut change. | New component `token_view` (built) | The chunk outline uses a border as well as a tint. The count is read out as text. | Built, tested in a browser |
| 3. How text is produced | Next-text prediction; variation | Four candidate endings to "The meeting was moved to Friday because the room was ___" with bars of relative likelihood. Marked schematic: the bars are an illustration, not measured values. | Several endings fit, and the model picks among them. | Reveals the bars after the poll vote and sees the group's pick next to them. | `bar_chart` with `schematic: true` | Axis labelled "relative likelihood (illustration)". Values listed in the alt text. | Exists |
| 4. What it sees | Context window; why tokens matter | A window drawn as a box. Three blocks sit inside: the system prompt, the request and the files. A fill bar shows how much of the window they use, and a second bar shows room left for the answer. | Instructions, request, files and answer share one window. Nothing outside it is seen. | Adds a long file and watches the room for the answer shrink. | New component `context_window` (built) | Blocks labelled with text. Bar values read as numbers. The fill uses made-up token counts, labelled as an illustration. | Built, tested in a browser |
| 4. What it sees | Hallucination, spot the flaw | The meeting minutes and the summary side by side, as the content of the spot-the-flaw primitive. | The fluent summary contains an action nobody agreed. | Marks each statement; the reveal links each to the source line. | Primitive, not a graphic | Both texts shown in full as text. | Exists (primitive) |
| 5. The second moment | Autonomy; what stays with the person | A horizontal scale with three steps: answers, drafts and waits for approval, acts alone. A marker on each step shows where the person decides. | The more the tool does alone, the later the person sees it, and the more that decision counts. | Places each of five cases on the scale and sees the key. Used as the reveal for the sort. | `diagram` (left to right) | Steps and markers labelled in text. Order does not depend on colour. | Exists |
| 6. Handoff | Confidence, comfort and literacy | The three ratings from the start next to the three at the end, as the spread of the group. | Whether ratings moved. | Reads the change. | Result view of the closing poll | Values as numbers beside the bars. | To check: results view for the poll |

## What was built

1. **`token_view`**: an editable sentence, cut into chunks by OpenAI's public `o200k_base` tokenizer running in the browser, with the token and character count and a tap on any chunk to select it. The tokenizer loads only when a page with this view opens (about 1.1 MB compressed), so other pages stay light. Checked with the sample sentence: 16 tokens for 81 characters, and "subrogation" cuts into "Sub", "rog", "ation".
2. **`context_window`**: one window bar, fixed blocks (standing instructions, the request), optional blocks the learner switches on (a policy document, a claim file), and a hatched share kept for the answer. When the blocks no longer fit, the bar turns red and the text says by how much. Sizes in the sample are made up and labelled as an illustration.
3. **Publisher:** the `token-view` and `context-window` graphic kinds are now read from screen files (see the markdown conventions). Seven graphics plus six tables are used in Session 1.
4. **Still to check:** whether the app can show the starting and closing ratings side by side.

Samples for both are in `packages/content-schema/samples/` and pass the content check.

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

1. Does the app show the starting and closing ratings side by side? If not, the closing poll shows the new ratings only, and the trainer reads the starting spread aloud.

## Speaker notes

Notes sit on the trainer screen behind each audience page. They are written to be said or done.

**Chat mock: the first moment (part 1).**
- Say: "A rough note went in. A full, polite reply came back in seconds. Which part of this reply did nobody type?" Wait for answers before opening the callouts.
- Open each callout in turn. Do not rush: the point is that the output is words, not a score.
- Watch for: answers that name the tool as "smart". Steer back to "it wrote".
- Do not show any usage figure here.

**Three kinds of AI (part 2).**
- Show only after the vote has closed. Read the group's split first.
- Say: "The word AI covers three behaviours. Rules a person wrote. Patterns learned from examples. New content." Select each card and say which of the six tools sits under it.
- Expect disagreement on the spreadsheet formula and on web search. Say that both are fair questions and do not mark anyone wrong.
- The nesting diagram stays hidden unless someone asks how AI, machine learning and deep learning relate.

**Token view (part 3).**
- Say: "A token is a small chunk of text, often a word or part of a word. This is the cut made by one public OpenAI tokenizer. Other tools cut text differently."
- Point at "sub", "rog", "ation". Say: "A long, rare word breaks into several chunks. A short common word stays whole."
- Invite one learner to type a sentence of their own and read the count aloud.
- Do not state a rule such as "three quarters of a word". The view shows the idea without a figure.
- If the page loads slowly on first use, say so and wait. It loads once.

**Next-text bars (part 3, after the predict poll).**
- Show after the vote. Say: "These bars are an illustration, not measured values. Several endings fit. The model picks among them."
- Link back: "That is why the same question can give different answers."

**Context window (part 4).**
- Say: "The model sees what is inside this box and nothing else. Standing instructions, the request and any files share the space, and room is kept for the answer."
- Switch the policy document on, then the claim file. Read the free space aloud each time. When the bar turns red, say: "Now something has to be cut."
- Say that the sizes are made up and that real windows are far larger and differ by model.
- Link to part 3: "Tokens are the unit the box is measured in."

**Reactive to acting scale (part 5, after the sort).**
- Read the key for each of the five cases. For each, point at where the person decides.
- Say: "The further right, the later the person sees the work, so the more that decision counts."
- Do not call any step wrong. Each is a design choice with a different place for the person to decide.

**Closing ratings (part 6).**
- Show the starting spread, then the closing ratings. Read the change plainly, including when a rating did not move.
- Read the five starting statements with their answers, one line each, naming the part that answered it.

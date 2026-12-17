# Wireframes v2

Made with `draft-wireframe` (text mode) after the recon in `recon.md`. They replace the single trainee-and-trainer sketch in `screen_wireframes.html`. Real copy is used for labels. Every interactive element is numbered and annotated.

## The jobs

| Screen | Job | Primary action | How it is reached |
|---|---|---|---|
| Audience page | Read one idea in full sentences, then act on it if it is an interaction. | Answer the interaction, or read. | Follows the trainer. No navigation. |
| Trainer cockpit | Run the session without hunting for controls. | Move to the next page. | Trainer opens `/trainer/<slug>`. |

## Pattern decisions

- **Audience page.** Following the plain presentation slide: one heading that states the point as a sentence, short paragraphs, one visual region, a quiet footer. Reason: the output is slide-like pages with no animation and full sentences. Nothing competes with the text.
- **Trainer cockpit.** Following the broadcast-control pattern (navigator left, live stage centre, notes right, one primary button). Reason: a trainer glances while talking. Rare and risky actions leave the main bar and ask before they act.

## Content hierarchy: trainer cockpit

1. What the room is seeing now, and where the session is.
2. The single move: next page.
3. The words to say next (script cues).
4. Who has answered, during an interaction.
5. Time: this page, this topic, the session.
6. Rare controls: pause, reset the timer, end, start over.

## 1. Audience page, three templates

All three share one frame. The heading is a sentence, not a label.

```
┌────────────────────────────────────────────────────────────────┐
│ My AI journey › AI in context › How text is produced           │ ← ①
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  A language model picks a likely next piece of text, adds it,  │ ← heading, a full sentence
│  and repeats.                                                  │
│                                                                │
│  The piece it picks is called a token. A token is a small      │
│  chunk of text, often a word or part of a word. The model      │ ← body, 2 to 4 sentences,
│  does not look the answer up. It continues the text.           │   about 60 words at most
│                                                                │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  [Token view: the underwriter reviewed the subrogation…] │  │ ← ② visual region, one only
│  └──────────────────────────────────────────────────────────┘  │
│                                                                │
├────────────────────────────────────────────────────────────────┤
│ 14 of 52 pages                                    [My notes] ③ │
└────────────────────────────────────────────────────────────────┘
```

**Interaction page** (same frame, the visual region becomes the interaction):

```
┌────────────────────────────────────────────────────────────────┐
│ My AI journey › AI in context › How text is produced           │
├────────────────────────────────────────────────────────────────┤
│  Which ending is the most likely?                              │
│  The meeting was moved to Friday because the room was ___.     │
│                                                                │
│   ( ) booked     ( ) too small     ( ) cold     ( ) painted    │ ← ④
│                                                                │
│                                          [Send my answer] ⑤    │
│  After sending: "Answer received. Results appear when the      │ ← ⑥
│  trainer reveals them."                                        │
├────────────────────────────────────────────────────────────────┤
│ 15 of 52 pages · Connected                        [My notes]   │
└────────────────────────────────────────────────────────────────┘
```

**Definition page:**

```
┌────────────────────────────────────────────────────────────────┐
│  Hallucination                                                 │ ← the term
│  A hallucination is a statement that sounds right and is       │ ← one plain sentence
│  false.                                                        │
│  ───────────────────────────────────────────────────────────── │
│  Example from the working day                                  │
│  An assistant summarises meeting minutes and adds an action    │
│  that nobody agreed. The summary reads well. The action is     │
│  not in the minutes.                                           │
│  ───────────────────────────────────────────────────────────── │
│  Why it happens                                                │
│  The model produces likely text. It does not check it.         │
└────────────────────────────────────────────────────────────────┘
```

① Breadcrumb: session and topic, read-only. Never a link, since the trainer moves everyone.
② Visual region: one graphic or one interaction per page. A second visual means a second page.
③ "My notes" opens the learner's own notes panel over the page. It does not change the page.
④ Choices are labelled radio buttons. The whole label is tappable and at least 44 px high, with 8 px between choices. Keyboard: arrow keys move, space selects. Any ranking or sorting page also needs up and down buttons as an alternative to dragging.
⑤ "Send my answer" is disabled until a choice is made. After sending, it is replaced by the confirmation text and the answer cannot be changed.
⑥ The confirmation says what happens next. Results stay hidden until the trainer reveals them.

## 2. Learner on a phone

Same page, one column, nothing moved off screen. The footer keeps notes within thumb reach.

```
┌──────────────────────────┐
│ AI in context ›          │
│ How text is produced     │
├──────────────────────────┤
│ Which ending is the      │
│ most likely?             │
│                          │
│ The meeting was moved to │
│ Friday because the room  │
│ was ___.                 │
│                          │
│ ( ) booked               │
│ ( ) too small            │
│ ( ) cold                 │
│ ( ) painted              │
│                          │
│ [   Send my answer   ]   │ ← full width, at least 48 px high
├──────────────────────────┤
│ 15 of 52 · Connected     │
│ [My notes]               │
└──────────────────────────┘
```

## 3. Trainer cockpit

One primary button. A status strip that never moves. The rare controls sit behind one menu and ask before acting.

```
┌───────────────┬─────────────────────────────────────────────┬─────────────────────────────┐
│ AI in context │ ● Live   23 connected      Page 3:10 / 4:00 │ [Script] [Engagement] [Deep │ ← ①
│               │ Topic 11:40 / 18 min  ·  Session 41:20 / 90 │  dive] [Cue] [Sources]      │
│ ▸ Starting    ├─────────────────────────────────────────────┤                             │
│   point  6m   │                                             │ 0:00  Say: "A rough note    │ ← ⑥
│ ▾ How text    │   ┌─────────────────────────────────────┐   │       went in. A full reply │
│   is produced │   │ What the room sees                  │   │       came back."           │
│   16m         │   │ (stage preview, live)               │   │ 0:40  Ask: "Which part did  │
│   · Token view│   │                                     │   │       nobody type?"         │
│   · Predict ● │   └─────────────────────────────────────┘   │ 2:00  Open the callouts.    │
│     poll      │   Learners see: the poll is open ②          │                             │
│   · Bars      │                                             │ ───────────────────────     │
│ ▸ What it     │                                             │ Engagement                  │ ← ⑦
│   sees  18m   │   [ ◀ Previous ]       [ Next: Bars  ▶ ] ③  │ 17 of 23 answered (74%)     │
│               │                          Up next: Next-text │ booked ███████ 9            │
│               │                          bars (2 min)       │ too small ███ 4             │
│               │   [Reveal results]  ④      [ Session ▾ ] ⑤  │ cold █ 1  painted ▏0        │
└───────────────┴─────────────────────────────────────────────┴─────────────────────────────┘
```

① Status strip: state, connected count, page time against the page budget, topic time against the topic budget, session time against the session budget. Turns amber when a budget is passed and then also says so in words ("Page over by 0:40"), since colour alone is not enough. Never hides. The strip is one status region: a change is read out as one complete phrase ("23 connected"), not as a bare number.
② A one-line statement of what learners see now, so the trainer knows whether the room and the learners differ ("the poll is open", "results are shown", "waiting").
③ "Next" is the only filled button. It names the next page and its minutes. "Previous" is quiet. Keyboard: right and left arrows.
④ "Reveal results" appears only on interaction pages. Disabled until the first answer arrives. After use, a short message confirms it ("Results are now shown to the room") and the button reads "Update shown results".
⑤ "Session" menu holds Pause, Reset timer, End session, Start over. "End session" and "Start over" open a confirmation that names what is lost ("23 learners will see the end screen"). "Start over" clears results and asks twice.
⑥ Script cues tick off as the page timer passes them. The current cue is highlighted. A tap marks a cue done.
⑦ The Engagement tab opens by itself when an interaction page becomes active. It returns to Script when the trainer moves on. Results are a count and a bar per option, with the number written beside each bar. Names are never shown. The answered count is read out as one phrase ("17 of 23 answered") when it changes, no more than once every few seconds.

## 4. States

**Waiting (room display):**

```
┌────────────────────────────────────────────────────────────────┐
│                                                                │
│                       My AI journey                            │
│                                                                │
│         The session starts when the trainer is ready.          │
│         23 people have joined.                                 │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

**Waiting (learner):** the same two lines, plus "Keep this page open. It moves on its own."

**Connection lost (learner and trainer):** a bar at the top of the page: "The connection was lost. Trying again. Your answers so far are kept." On the trainer cockpit the status strip shows "Connection lost" in place of "Live". The page below stays readable.

**Page failed to load (any screen):** "This page could not be loaded. [Try again]". This is a different message from "nothing here yet".

**Ended (learner):** "The session has ended. Thank you for taking part." Below it: "My notes" and "Download my notes", with the sentence "Notes can be downloaded until this page is closed."

## Checked against UI UX Pro Max

Run on 2026-12-17 with the `ux` domain and the quick-reference rules for accessibility and touch. Changes made to the wireframes above are marked in the annotations. Rules that did not apply (animation, carousels, gestures) are left out because the pages have no motion.

| Rule | Status | What changed or what to build |
|---|---|---|
| `color-contrast` 4.5:1, darker text on light | To check at build | Body text and the greyed breadcrumb need a contrast check in the Geist theme. |
| `color-not-only` | Changed | Budget overrun now has words, and result bars have numbers. |
| `keyboard-nav`, `focus-states` | Annotated | Tab order follows reading order: navigation, stage, controls, notes. Visible focus ring on every control. |
| `skip-links`, `heading-hierarchy` | To build | A "Skip to the page" link at the top of the cockpit. One `h1` per page: the sentence heading. |
| `touch-target-size`, `touch-spacing` | Changed | Choices and buttons at least 44 px, 8 px apart. |
| `dragging-alternative` | Added | Sorting pages offer up and down buttons. |
| `contextual-live-badge-updates` | Changed | One status region, complete phrases, throttled. |
| `focus-not-obscured` | Added | The "My notes" panel must not cover the control that has focus. It opens as its own panel and returns focus on close. |
| `escape-routes`, confirmation dialogs | Annotated | The "End session" and "Start over" dialogs focus "Cancel" first. |
| Success feedback | Changed | "Results are now shown to the room", "Answer received". |
| `reduced-motion` | Met | No animation anywhere in the pages. |
| Body 16 px, line height 1.5 to 1.75 | To build | Set in the page template. |

## Responsive behaviour

- **Audience page:** one column below 720 px. The visual region goes below the text. Body text never drops below 16 px.
- **Display:** scales to the room. Body text at least 28 px at 1080p. Visual region fills the width.
- **Trainer cockpit:** three columns above 1100 px. Between 720 and 1100 px the navigation panel becomes a drawer. Below 720 px the cockpit shows a notice, "Run the session from a laptop or tablet. This screen is for viewing only", with the status strip and the Next button still available.

## Done enough to build

```
[x] Primary job is served without hunting (Next, status strip)
[x] Primary action is the most prominent control on each screen
[x] Empty and waiting states have real copy
[x] Every interactive element has an annotation
[x] Validation: "Send my answer" disabled until a choice is made; double submit guarded
[x] A failed load is separate from an empty state, with a retry
[ ] State that should live in the URL: the current page for the trainer (needs a decision)
[x] Responsive behaviour stated
[x] Pattern decisions documented
```

## Open points

1. Should the trainer's current page be in the URL, so a reload returns to the same page? Today a reload relies on the stored session state.
2. Should learners see "My notes" during an interaction? It could pull attention away. Recommended: yes, but collapsed.
3. Does the room display show the connected count before the start? Recommended: yes, as drawn above.

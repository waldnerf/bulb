# Wireframes: the learner's view and the trainer's view, in context

Built on the recommended layout (split page, rail on laptops). The other layouts in `audience_options.md` change only the content area in the middle of the learner frame. Everything around it stays the same. Learner pages show no names and no direct address. Trainer screens show aggregates only, as the PRD requires.

## Learner

### L1. Laptop, the page in context

```
┌────────────────────────────────────────────────────────────────┐
│ My AI journey      AI in context › How text is produced        │
│                    ● Connected · The trainer is on page 14     │ ← ①
├───────────┬──────────────────────────────────┬─────────────────┤
│ SESSION 1 │ A model picks a likely next piece│ ┌─────────────┐ │
│ ✓ Starting│ of text, adds it, and repeats.   │ │ Token view  │ │
│   point   │                                  │ │ The under|  │ │
│ ✓ First   │ A token is a small chunk of      │ │ writer re…  │ │
│   moment  │ text, often a word or part of a  │ │ 16 tokens   │ │
│ ● How text│ word.                            │ └─────────────┘ │
│   is made │                                  │                 │
│ ○ What it │                                  │                 │
│   sees    │                                  │                 │
├───────────┴──────────────────────────────────┴─────────────────┤
│ Page 14 of 52 · Topic 3 of 6     [Pages so far]  [My notes]    │ ← ②
└────────────────────────────────────────────────────────────────┘
```

① The status line says who moves the page. It turns to "Connection lost. Trying again." when the link drops.
② "Pages so far" and "My notes" open as side panels that do not cover the control in focus.
The rail lists topics only, with ticks for done. It is read-only: the trainer sets the pace.

### L2. The same page, three states of an interaction

```
 BEFORE ANSWERING        AFTER SENDING          RESULTS SHOWN
 Which ending is likely? Which ending is likely? Which ending is likely?
 ( ) booked              (•) booked             booked     ███████ 9
 ( ) too small           ( ) too small          too small  ███     4
 ( ) cold                ( ) cold               cold       █       1
 ( ) painted             ( ) painted            painted    ▏       0
 [Send my answer]        ✓ Answer received.     Answer sent: booked
  (grey until a pick)    Results appear when    17 of 23 answered
                         the trainer reveals.
```

The answer cannot be changed after sending. The numbers sit beside the bars. Nothing shows who chose what.

### L3. Phone, the page and the two panels

```
┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐
│ How text is made   │  │ Pages so far    ✕  │  │ My notes        ✕  │
│ ● Connected        │  ├────────────────────┤  ├────────────────────┤
├────────────────────┤  │ 14 Tokens      ←now│  │ ┌────────────────┐ │
│ A model picks a    │  │ 13 Suggestion bar  │  │ │ Notes in own   │ │
│ likely next piece  │  │ 12 First moment    │  │ │ words…         │ │
│ of text, adds it,  │  │ 11 Poll results    │  │ └────────────────┘ │
│ and repeats.       │  │ …                  │  │ Commitments (1)    │
│ ┌────────────────┐ │  │ Reading an earlier │  │ [Download my notes]│
│ │ [Token view]   │ │  │ page does not move │  └────────────────────┘
│ └────────────────┘ │  │ the trainer.       │
├────────────────────┤  │ [Back to page 14]  │
│ 14/52 [Pages][Notes]  └────────────────────┘
└────────────────────┘
```

The bottom bar is always within thumb reach. Each button is at least 44 px high.

### L4. Looking back

"Pages so far" is read-only. A learner can reread any earlier page and its results. The trainer's position does not change. "Back to page 14" is the filled button. Pages the trainer has not reached are not listed.

### L5. Ended

The session-ended page keeps "My notes" and "Download my notes" and says how long the download stays available. It lists the commitments made in the session.

## Trainer

### T0. Before the session

```
┌────────────────────────────────────────────────────────────────┐
│ Trainer · My AI journey · Session 1: AI in context             │
├────────────────────────────────────────────────────────────────┤
│ Not started                                                    │
│                                                                │
│ Learner link    bulb.app/…/learner     [Copy]  [Show QR code]  │
│ Room display    [Open stage display ↗]                         │
│ Joined          23 connected  ████████████████░░░░░░           │
│                                                                │
│ Before starting                                                │
│  ✓ Stage display is open      ○ Display shared to the room     │
│  ○ Handout for part 4 shared                                   │
│                                                                │
│ 90 min · 7 parts · 7 interactions · 9 deep dives available     │
│                                       [ Start session ▶ ]      │
└────────────────────────────────────────────────────────────────┘
```

### T1. The cockpit, live

```
┌─────────────┬───────────────────────────────┬──────────────────────┐
│ AI in       │ ● Live  23 connected          │ [Script][Engagement ●]│
│ context     │ Page 3:10/4:00  Topic 11:40/18│ [Deep dive ◆1][Cue]   │
│ ✓ Start     │ Session 41:20/90              │ [Sources]            │
│ ✓ First     ├───────────────────────────────┤                      │
│ ● How text  │ ┌───────────────────────────┐ │ 0:00 Say: "A token is│
│   · Token ← │ │ Stage preview: what the   │ │      a small chunk…" │
│   · Poll    │ │ room sees                 │ │ 0:40 Ask: "Which ends│
│   · Bars    │ └───────────────────────────┘ │      the sentence?"  │
│ ○ What it   │ Learners see: this page       │ 1:30 Open the token  │
│   sees      │ [◀ Previous] [Next: Poll ▶]   │      view.           │
│ [Open map ▢]│ Up next: Predict poll (2 min) │ ◆ Deep dive ready:   │
│             │ [Session ▾]                   │   "Why rare facts…"  │
└─────────────┴───────────────────────────────┴──────────────────────┘
```

The ◆ on the tab shows that a deep dive exists for this page. The left panel is the short form of T2.

### T2. The navigation screen (session map)

Opens from "Open map", or the `M` key, over the cockpit.

```
┌────────────────────────────────────────────────────────────────────┐
│ Session map: AI in context     Planned 90:00 · used 41:20 · left 48:40│
│ At this pace the session ends 3 min late.  Suggest: hand out part 4.│
├────────────────────────────────────────────────────────────────────┤
│ PART                       PLAN   USED    PACE           STATE     │
│ 0 Starting point            6:00   6:10   ██████▌         ✓ done    │
│ 1 First moment              6:00   5:20   █████▌          ✓ done    │
│ 2 Place it                 18:00  19:30   ██████████▌     ✓ done    │
│ 3 How text is produced     16:00  11:40   ███████▏        ● now     │
│     ✓ Suggestion bar (2)    ● Token view (3)  ○ Predict poll (2) ●  │
│     ○ Next-text bars (2)    ○ Variation (3)   ○ Deep dive ◆ (3)     │
│ 4 What it sees             18:00     –                    ○ next    │
│ 5 The second moment        18:00     –                    ○         │
│ 6 Handoff                   8:00     –                    ○         │
├────────────────────────────────────────────────────────────────────┤
│ Click a page to jump.  Jumping back asks first: "Learners will     │
│ move to page 9." Skipped pages stay marked "skipped".  [Close]     │
└────────────────────────────────────────────────────────────────────┘
```

● marks an interaction page. The pace bar compares used time with planned time. Over plan shows an "over by" figure in words as well as colour. The suggestion line uses the order of pages marked as skippable in the content.

### T3. The KPI view during an interaction

Opens by itself on an interaction page. Aggregates only.

```
┌──────────────────────────────────────────────────────────────┐
│ Predict poll · open 1:20                                     │
│ 17 of 23 answered (74%) · median time to answer 0:48         │
│ Still answering: 6                       [Close the poll]    │
├──────────────────────────────────────────────────────────────┤
│ booked     ███████████ 9   (53%)                             │
│ too small  █████ 4         (24%)                             │
│ cold       ██ 1            (6%)                              │
│ painted    ▏ 0             (0%)                              │
│ not sure   ███ 3           (17%)                             │
├──────────────────────────────────────────────────────────────┤
│ Read this: Two answers above 20%. The room is split, so ask  │
│ one learner from each side before revealing.                 │
│ Senses: whether several endings look plausible before seeing │
│ the reveal.                                                  │
│ Trainer use: if one answer leads by far, say that fluent is  │
│ not the same as supported.                                   │
│                       [Reveal results to the room ▶]         │
└──────────────────────────────────────────────────────────────┘
```

"Senses" and "Trainer use" are written per page in the content. The "Read this" line is a rule on the counts, not a judgement on people.

### T4. The KPI view across the session

```
┌──────────────────────────────────────────────────────────────┐
│ Session 1 · engagement                    [Export as CSV]    │
├──────────────────────────────────────────────────────────────┤
│ Interactions     Answered   Median time   Split              │
│ Starting poll     22 / 23      1:50        –                 │
│ Which are AI?     21 / 23      0:40        high              │
│ Predict poll      17 / 23      0:48        high              │
│ Spot the flaw     19 / 23      3:10        low               │
│ Reactive/acting   20 / 23      1:20        medium            │
│ Closing ratings   (not yet)                                  │
├──────────────────────────────────────────────────────────────┤
│ Ratings, start → end                                         │
│ Confidence  3.1 → –      Comfort  3.4 → –      Literacy 2.6 → –│
├──────────────────────────────────────────────────────────────┤
│ Connected over time  ▂▄▆███████▇▇▇▆▆▆   (peak 23, now 23)    │
│ Time by part         part 2 over by 1:30                     │
└──────────────────────────────────────────────────────────────┘
```

### T5. Deep dives

On the page, the Deep dive tab:

```
┌──────────────────────────────────────────────────────────────┐
│ ◆ Deep dive for this page                                    │
│ Why a model trained on text can still be wrong on rare facts │
│ Use when: a learner asks why it makes up facts.   Adds ~3 min│
│                                                              │
│ Say: "Rare, arbitrary facts cannot be predicted from         │
│ patterns alone. The model still produces a fluent guess."    │
│ Example: a policy excerpt with an invented time limit.       │
│                                                              │
│ Sources: OpenAI, why language models hallucinate.            │
│ [Show on the room display]   [Mark as used]   [Skip]         │
└──────────────────────────────────────────────────────────────┘
```

Across the session, in the map: "Deep dives (9)", listed with their page, the question that triggers each, the minutes they add, and whether each was used. "Show on the room display" pushes a trainer-only page to the stage, and learners see it too. The learner view gets no deep dive unless the trainer shows it.

### T6. The cockpit as separate windows (multi-surface)

The PRD defines four synced windows. Each is its own address, so a trainer can place them on separate screens.

```
┌──────────────────┬──────────────────┐
│ STAGE MIRROR     │ NOTES AND CUES   │
│ what the room    │ script, deep dive│
│ sees, and the    │ facilitation cue,│
│ Next button      │ sources          │
├──────────────────┼──────────────────┤
│ NAVIGATOR        │ TELEMETRY        │
│ the session map  │ T3 and T4        │
│ (T2)             │                  │
└──────────────────┴──────────────────┘
```

A trainer with one screen uses T1. A trainer with a laptop and a tablet puts the stage mirror on one and notes on the other.

## What each screen needs from the content

| Screen | Content field it reads |
|---|---|
| Learner page | Attendee view, graphics, interaction |
| Learner rail and "pages so far" | Topic and page names |
| Cockpit script | Script cues with times |
| T3 "Senses" and "Trainer use" | Written per interaction page |
| T2 suggestions | A "skippable" flag on pages (new) |
| T5 deep dive | Deep dive text, trigger question, minutes added, sources (the trigger question and minutes are new fields) |
| T0 checklist | A short list per session, such as handouts to share (new) |

## Data the app does not record yet

Checked against `apps/training/src/lib/responses.ts` and `session.ts`. The app stores each answer with a timestamp and a tally per page. It does not yet store the following.

| Needed for | Missing data |
|---|---|
| T3 and T4: median time to answer | The time each page was opened. Answers carry a time, pages do not. |
| T4: connected over time | A history of the connected count. Only the live count exists. |
| T2: used time per page and part | Exists (`spent` per page). Per-part totals are a sum. |
| T4: ratings, start to end | Stored as answers. Needs a rule that matches the starting and closing poll. |
| T3: the "not sure" option | Content, not data. Add it to the poll items. |

## Open points

1. Does the room display show the learner rail, or only the page? Recommended: only the page.
2. Should learners be able to reread earlier pages? Recommended: yes, read-only (L4).
3. Do the checklist and the "skippable" flag in the content matter enough to add now? Recommended: add the "skippable" flag and the deep dive trigger question now. Leave the checklist for later.

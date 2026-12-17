# Five UI directions, each with five screens

Grounded in UI UX Pro Max (searches run 2026-12-17: `--design-system`, `--domain style`, and the style list in `data/styles.csv`). The skill's own top pick for "corporate training learning platform" was Claymorphism with a children's font and a landing-page pattern. That fits neither adults at work nor plain slide pages, so it is not used. The five directions below come from the styles in the data that fit trainer-led sessions for working adults. Palettes are hints from the skill. The real palette comes from each journey's theme file.

Screens in every direction: learner page in context (laptop), trainer cockpit, session map, KPI view, deep dive. Content is the same Session 1 page on tokens, so the directions compare fairly.

| Direction | Style source in the skill | Strength | Risk |
|---|---|---|---|
| A. Swiss clear | Minimalism & Swiss, Swiss Modernism 2.0 | Quiet, fast to read, closest to plain slides and to the current theme | Can feel plain |
| B. Inclusive room | Inclusive Design, Accessible & Ethical | Reads from the back of a room, works for the widest audience | Bigger type means less per page |
| C. Reading page | Editorial Grid, E-Ink / Paper | Best for full sentences and catch-up reading | Least like a slide |
| D. Soft and friendly | Soft UI Evolution | Welcoming for people new to AI | Softer look can read as less serious |
| E. Bento tiles | Bento Box Grid, Data-Dense Dashboard | Strongest trainer dashboards, clear modules | Busy for learners |

---

## A. Swiss clear

Grid, white space, hairline rules, one accent, no shadows. Body 18 px on laptop, 28 px on the room display. Contrast 4.5:1 minimum, with 7:1 for body text where the theme allows.

**Learner**
```
┌──────────────────────────────────────────────────────────────┐
│ My AI journey            How text is produced   ● Connected  │
├──────────┬─────────────────────────────┬─────────────────────┤
│ 1 Start  │ A model picks a likely next │                     │
│ 2 First  │ piece of text, adds it, and │   [ Token view ]    │
│ 3 How    │ repeats.                    │   The under|writer  │
│   text ← │ ─────────────────────────── │   16 tokens         │
│ 4 What it│ A token is a small chunk of │                     │
│   sees   │ text, often a word or part  │                     │
│          │ of a word.                  │                     │
├──────────┴─────────────────────────────┴─────────────────────┤
│ 14 of 52 · Topic 3 of 6                  Pages    My notes   │
└──────────────────────────────────────────────────────────────┘
```

**Cockpit**
```
┌────────────┬───────────────────────────────┬──────────────────┐
│ Session 1  │ Live · 23 connected           │ Script │ KPIs │ ◆│
│ 1 Start ✓  │ Page 3:10/4:00 · Topic 11:40  │ ────────────────│
│ 2 First ✓  ├───────────────────────────────┤ 0:00 Say: "A    │
│ 3 How text │ ┌───────────────────────────┐ │ token is a small │
│   · Token ←│ │ what the room sees        │ │ chunk…"          │
│   · Poll   │ └───────────────────────────┘ │ 0:40 Ask: …      │
│ 4 What …   │ [Previous]  [■ Next: Poll ▶]  │ ◆ Deep dive ready│
│ [Map]      │ Up next: Predict poll, 2 min  │                  │
└────────────┴───────────────────────────────┴──────────────────┘
```

**Session map**
```
┌──────────────────────────────────────────────────────────────┐
│ Session map                       41:20 used · 48:40 left    │
├──────────────────────────────────────────────────────────────┤
│ 2 Place it                  18:00   19:30   over by 1:30  ✓  │
│ 3 How text is produced      16:00   11:40   on pace       ●  │
│     Token view ●   Predict poll ○ ●   Bars ○   Deep dive ◆   │
│ 4 What it sees              18:00      –                  ○  │
│ ──────────────────────────────────────────────────────────── │
│ ● interaction  ◆ deep dive  ✓ done  ○ to come                │
└──────────────────────────────────────────────────────────────┘
```

**KPI view**
```
┌──────────────────────────────────────────────────────────────┐
│ Predict poll                  17 of 23 answered · open 1:20  │
├──────────────────────────────────────────────────────────────┤
│ booked      █████████████  9                                 │
│ too small   ██████         4                                 │
│ not sure    ███            3                                 │
│ cold        █              1                                 │
├──────────────────────────────────────────────────────────────┤
│ Two answers above 20%. Ask one learner from each side.       │
│                              [ Reveal results to the room ]  │
└──────────────────────────────────────────────────────────────┘
```

**Deep dive**
```
┌──────────────────────────────────────────────────────────────┐
│ ◆ Why a model can be wrong on rare facts          adds ~3 min│
│ Use when: a learner asks why it makes up facts.              │
│ ──────────────────────────────────────────────────────────── │
│ Say: "Rare facts cannot be predicted from patterns alone."   │
│ Source: OpenAI, why language models hallucinate.             │
│ [Show on the room display]   [Mark as used]   [Skip]         │
└──────────────────────────────────────────────────────────────┘
```

---

## B. Inclusive room

Contrast 7:1, body 20 px or more on laptop and 32 px on the display. Status always in words plus a symbol, never colour alone. Focus ring 3 to 4 px. Targets 48 px. Labelled buttons only, no icon-only controls.

**Learner**
```
┌──────────────────────────────────────────────────────────────┐
│ STATUS: Connected. The trainer is on page 14.                │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  A model picks a likely next piece of text,                  │
│  adds it, and repeats.                                       │
│                                                              │
│  A token is a small chunk of text, often a word              │
│  or part of a word.                                          │
│                                                              │
│  [ Token view ▸ open ]                                       │
│                                                              │
├──────────────────────────────────────────────────────────────┤
│ Page 14 of 52         [ Pages so far ]    [ My notes ]       │
└──────────────────────────────────────────────────────────────┘
```

**Cockpit**
```
┌──────────────────────────────────────────────────────────────┐
│ STATUS: Live.  23 people connected.                          │
│ This page: 3 min 10 s of 4 min.   Session: 41 min of 90.     │
├───────────────────────────────┬──────────────────────────────┤
│ What the room sees:           │ SAY NEXT                     │
│ ┌───────────────────────────┐ │ 1. "A token is a small chunk │
│ │ Token page                │ │    of text."                 │
│ └───────────────────────────┘ │ 2. Ask: "Which ending…?"     │
│ [ Previous ]                  │                              │
│ [ NEXT PAGE: Predict poll  ]  │ Deep dive ready: 1  [ Open ] │
│ [ Session menu ]  [ Map ]     │ Answers: 17 of 23 [ Open ]   │
└───────────────────────────────┴──────────────────────────────┘
```

**Session map**
```
┌──────────────────────────────────────────────────────────────┐
│ SESSION MAP        Used 41 min. Left 49 min.                 │
│ Pace: 3 minutes behind plan.  ▲ behind                       │
├──────────────────────────────────────────────────────────────┤
│ Part 2  Place it          Done.    1 min 30 s over plan  ▲   │
│ Part 3  How text is made  NOW.     On plan               ■   │
│ Part 4  What it sees      Next.    18 min planned        ○   │
│ Key: ■ now  ✓ done  ○ next  ▲ over plan  ● interaction       │
│ [ Go to part… ]                                              │
└──────────────────────────────────────────────────────────────┘
```

**KPI view**
```
┌──────────────────────────────────────────────────────────────┐
│ PREDICT POLL                                                 │
│ 17 of 23 people have answered. 6 are still answering.        │
├──────────────────────────────────────────────────────────────┤
│ booked      9 people     53 percent                          │
│ too small   4 people     24 percent                          │
│ not sure    3 people     18 percent                          │
│ cold        1 person      6 percent                          │
├──────────────────────────────────────────────────────────────┤
│ Two answers are above 20 percent. The room is split.         │
│ [ REVEAL RESULTS TO THE ROOM ]                               │
└──────────────────────────────────────────────────────────────┘
```

**Deep dive**
```
┌──────────────────────────────────────────────────────────────┐
│ DEEP DIVE (optional, about 3 minutes)                        │
│ Why a model can be wrong on rare facts                       │
│ Use it when a learner asks why it makes up facts.            │
│ Step 1  Say: "Rare facts cannot be predicted from patterns." │
│ Step 2  Show the policy excerpt.                             │
│ [ Show on the room display ]   [ Mark as used ]   [ Skip ]   │
└──────────────────────────────────────────────────────────────┘
```

---

## C. Reading page

Warm paper background, serif body at about 65 characters a line, margin column for secondary content. Optimised for full sentences and for reading after the session.

**Learner**
```
┌──────────────────────────────────────────────────────────────┐
│ How text is produced                          Page 14 of 52  │
├──────────────────────────────────────────┬───────────────────┤
│ A language model picks a likely next     │ In the margin     │
│ piece of text, adds it, and repeats. It  │ Token: a small    │
│ does not look the answer up.             │ chunk of text,    │
│                                          │ often a word or   │
│ The piece is called a token. A token is  │ part of a word.   │
│ a small chunk of text, often a word or   │                   │
│ part of a word. The view below cuts a    │ Earlier: page 12  │
│ sentence the way one public tokenizer    │ The suggestion    │
│ does.                                    │ bar.              │
│ ┌──────────────────────────────────────┐ │                   │
│ │ [Token view]                         │ │ [My notes]        │
│ └──────────────────────────────────────┘ │                   │
└──────────────────────────────────────────┴───────────────────┘
```

**Cockpit**
```
┌──────────────────────────────────────────────────────────────┐
│ Live · 23 connected · page 3:10 of 4:00                      │
├──────────────────────────────────┬───────────────────────────┤
│ THE SCRIPT (main column)         │ Stage preview (small)     │
│ 0:00  A rough note went in…      │ ┌───────────────────────┐ │
│ 0:40  Ask: "Which part did       │ │                       │ │
│       nobody type?"              │ └───────────────────────┘ │
│ 1:30  Open the token view.       │ Margin: deep dive ◆       │
│       Read the count aloud.      │ Margin: sources           │
│ [ Previous ]   [ Next ▶ ]        │ Answers: 17 of 23         │
└──────────────────────────────────┴───────────────────────────┘
```

**Session map**
```
┌──────────────────────────────────────────────────────────────┐
│ Contents                                  41:20 of 90:00     │
├──────────────────────────────────────────────────────────────┤
│ 2  Place it ........................ 18:00 plan   19:30 used │
│ 3  How text is produced ............ 16:00 plan   11:40 used │
│      3.1 The suggestion bar ......... done                   │
│      3.2 Tokens ..................... now                    │
│      3.3 Predict poll ............... next                   │
│ 4  What it sees ..................... 18:00 plan             │
└──────────────────────────────────────────────────────────────┘
```

**KPI view**
```
┌──────────────────────────────────────────────────────────────┐
│ Predict poll: summary                                        │
│ Seventeen of 23 learners have answered. The most common      │
│ answer is "booked" (9). Four chose "too small" and three     │
│ were not sure. The room is split between two answers, so     │
│ one learner from each side can explain the choice before     │
│ the results are shown.                                       │
│ ──────────────────────────────────────────────────────────── │
│ booked 9 · too small 4 · not sure 3 · cold 1 · painted 0     │
│ [Reveal results to the room]                                 │
└──────────────────────────────────────────────────────────────┘
```

**Deep dive**
```
┌──────────────────────────────────────────────────────────────┐
│ Margin note ◆  Why a model can be wrong on rare facts        │
│ (about 3 minutes, when a learner asks why it makes up facts) │
│                                                              │
│ A model trained on text learns patterns. A rare fact has no  │
│ pattern to learn from, so the model produces a fluent guess. │
│ [Show on the room display]  [Mark as used]                   │
└──────────────────────────────────────────────────────────────┘
```

---

## D. Soft and friendly

Rounded cards, gentle shadows, a calm teal or blue, generous spacing. Warm microcopy on states only, not in lesson content. No animation.

**Learner**
```
╭──────────────────────────────────────────────────────────────╮
│ My AI journey                         ● Connected            │
│ ▰▰▰▰▰▰▰▱▱▱▱▱ topic 3 of 6                                    │
├──────────────────────────────────────────────────────────────┤
│ ╭──────────────────────────────╮ ╭─────────────────────────╮ │
│ │ A model picks a likely next  │ │ Try it                  │ │
│ │ piece of text, adds it, and  │ │  The under|writer       │ │
│ │ repeats.                     │ │  reviewed the sub|rog…  │ │
│ │ A token is a small chunk of  │ │  16 tokens              │ │
│ │ text.                        │ ╰─────────────────────────╯ │
│ ╰──────────────────────────────╯                             │
│                                  ( Pages so far ) ( Notes )  │
╰──────────────────────────────────────────────────────────────╯
```

**Cockpit**
```
╭───────────╮ ╭─────────────────────────────╮ ╭────────────────╮
│ Session 1 │ │ ● Live · 23 here · 3:10     │ │ Script         │
│ ✓ Start   │ │ ╭─────────────────────────╮ │ │ 0:00 Say: …    │
│ ✓ First   │ │ │ what the room sees      │ │ │ 0:40 Ask: …    │
│ ● How text│ │ ╰─────────────────────────╯ │ │ ◆ Deep dive    │
│ ○ What it │ │ ( Previous ) ( Next: Poll ) │ │ ready          │
╰───────────╯ ╰─────────────────────────────╯ ╰────────────────╯
```

**Session map**
```
╭──────────────────────────────────────────────────────────────╮
│ Where the session is                  41 of 90 minutes used  │
│ ╭────────────╮ ╭────────────╮ ╭────────────╮ ╭────────────╮  │
│ │ 2 Place it │ │ 3 How text │ │ 4 What it  │ │ 5 Acts     │  │
│ │ done       │ │ now        │ │ sees       │ │            │  │
│ │ 1:30 over  │ │ on plan    │ │ next       │ │            │  │
│ ╰────────────╯ ╰────────────╯ ╰────────────╯ ╰────────────╯  │
╰──────────────────────────────────────────────────────────────╯
```

**KPI view**
```
╭──────────────────────────────────────────────────────────────╮
│ Predict poll                   17 of 23 have answered (74%)  │
│ ╭──────────────╮ ╭──────────────╮ ╭──────────────╮           │
│ │ booked   9   │ │ too small 4  │ │ not sure  3  │ …         │
│ ╰──────────────╯ ╰──────────────╯ ╰──────────────╯           │
│ The room is split. Ask one learner from each side.           │
│ ( Reveal results to the room )                               │
╰──────────────────────────────────────────────────────────────╯
```

**Deep dive**
```
╭──────────────────────────────────────────────────────────────╮
│ ◆ Optional: why a model can be wrong on rare facts   ~3 min  │
│ ▸ When to use it   ▸ What to say   ▸ Source                  │
│ ( Show on the room display )   ( Mark as used )              │
╰──────────────────────────────────────────────────────────────╯
```

---

## E. Bento tiles

A modular grid of tiles of different sizes. Dense where the trainer needs data. Tiles are static, no animation.

**Learner**
```
┌───────────────────────────────┬───────────────────┬──────────┐
│ A model picks a likely next   │ [Token view]      │ ● Online │
│ piece of text, adds it, and   │ The under|writer  │ Page 14  │
│ repeats.                      │ reviewed the sub| │ of 52    │
│                               │ rog|ation…        │          │
│ A token is a small chunk of   │ 16 tokens         ├──────────┤
│ text, often a word or part    ├───────────────────┤ Topic    │
│ of a word.                    │ Earlier: page 12  │ 3 of 6   │
│                               │ The suggestion bar├──────────┤
│                               │                   │ My notes │
└───────────────────────────────┴───────────────────┴──────────┘
```

**Cockpit**
```
┌──────────────┬──────────────┬─────────────┬─────────────────┐
│ ● Live       │ Page time    │ Topic time  │ Session time    │
│ 23 connected │ 3:10 / 4:00  │ 11:40 / 18  │ 41:20 / 90      │
├──────────────┴──────────────┼─────────────┴─────────────────┤
│ Stage preview               │ Script                        │
│ ┌─────────────────────────┐ │ 0:00 Say: "A token is…"       │
│ └─────────────────────────┘ │ 0:40 Ask: …                   │
│ [Previous] [Next: Poll ▶]   ├───────────────────┬───────────┤
│                             │ Answers 17 of 23  │ ◆ Deep    │
│                             │ ███████ ███ █     │ dive      │
└─────────────────────────────┴───────────────────┴───────────┘
```

**Session map**
```
┌────────────┬────────────┬────────────┬────────────┬──────────┐
│ 2 Place it │ 3 How text │ 4 What it  │ 5 It acts  │ 6 Hand-  │
│ 19:30/18   │ 11:40/16   │ sees 18    │ 18         │ off 8    │
│ ██████████▌│ ███████▏   │            │            │          │
│ over 1:30  │ now        │ next       │            │          │
├────────────┴────────────┴────────────┴────────────┴──────────┤
│ Pace: 3 min behind plan · suggestion: hand out part 4        │
└──────────────────────────────────────────────────────────────┘
```

**KPI view**
```
┌─────────────┬─────────────┬──────────────────────────────────┐
│ Answered    │ Median time │ booked      █████████ 9          │
│ 17 / 23     │ 0:48        │ too small   ████ 4               │
│ 74%         │             │ not sure    ███ 3                │
├─────────────┴─────────────┤ cold        █ 1                  │
│ Split: two answers > 20%  ├──────────────────────────────────┤
│ Ask one learner per side  │ [ Reveal results to the room ]   │
└───────────────────────────┴──────────────────────────────────┘
```

**Deep dive**
```
┌──────────────────────────────┬───────────────────────────────┐
│ ◆ Rare facts                 │ Say                           │
│ Why a model can be wrong     │ "Rare facts cannot be         │
│ Adds ~3 min                  │ predicted from patterns."     │
├──────────────────────────────┼───────────────────────────────┤
│ Use when                     │ [Show on room] [Used] [Skip]  │
│ a learner asks why it makes  │ Source: OpenAI                │
│ up facts                     │                               │
└──────────────────────────────┴───────────────────────────────┘
```

---

## Mix and match

The directions do not have to be used whole. The learner side and the trainer side can differ.

| Side | Recommended | Why |
|---|---|---|
| Learner page | A, with B's rules for contrast, symbols with words, and large type | Plain and readable. B's rules cost nothing in layout. |
| Room display | B | Needs to be read from the back of a room. |
| Trainer cockpit, map and KPI | E for the KPI and map, A for the cockpit frame | Tiles suit numbers. A keeps the script column calm. |
| Catch-up view after the session | C | Same content in full sentences, built later |
| Soft tone (D) | Only for state messages, such as waiting and ended | Lesson pages stay plain. |

## High-fidelity version

`docs/wireframes/directions.html` shows the same five directions as HTML and CSS mockups, with no animation and no SVG. Each direction has six frames: learner laptop, learner phone, trainer cockpit, session map, engagement figures and deep dive. `docs/wireframes/png/` holds one contact sheet per direction. Rebuild with `python3 docs/wireframes/build_directions.py`.

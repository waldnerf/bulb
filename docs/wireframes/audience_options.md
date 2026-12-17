# Audience page: five layout options

Same content in every option, so they compare fairly: the Session 1 page on how text is produced. The trainer cockpit stays as drawn in `wireframes_v2.md` for all five. Each option adapts to the room display, a laptop and a phone.

## Option 1. Classic slide

One column. Sentence heading, short body, visual below.

```
┌──────────────────────────────────────────────────────────┐
│ AI in context › How text is produced                     │
├──────────────────────────────────────────────────────────┤
│ A language model picks a likely next piece of text,      │
│ adds it, and repeats.                                    │
│                                                          │
│ The piece is called a token. A token is a small chunk    │
│ of text, often a word or part of a word.                 │
│                                                          │
│ ┌──────────────────────────────────────────────────────┐ │
│ │ [Token view: The underwriter reviewed the subrogation│ │
│ │  claim…]  16 tokens                                  │ │
│ └──────────────────────────────────────────────────────┘ │
├──────────────────────────────────────────────────────────┤
│ 14 of 52                                      [My notes] │
└──────────────────────────────────────────────────────────┘
```

Fits: the plain slide look you described. Easiest to build and to read aloud.
Costs: on a projector the visual sits low and gets small. Text and visual compete for height.

## Option 2. Split page

Text on the left, visual or interaction on the right. Stacks to one column on a phone.

```
┌──────────────────────────────────────────────────────────┐
│ AI in context › How text is produced                     │
├────────────────────────────┬─────────────────────────────┤
│ A language model picks a   │ ┌─────────────────────────┐ │
│ likely next piece of text, │ │ Token view              │ │
│ adds it, and repeats.      │ │                         │ │
│                            │ │ The under|writer        │ │
│ The piece is called a      │ │ reviewed the sub|rog|   │ │
│ token. A token is a small  │ │ ation claim…            │ │
│ chunk of text, often a     │ │                         │ │
│ word or part of a word.    │ │ 16 tokens, 81 letters   │ │
│                            │ └─────────────────────────┘ │
├────────────────────────────┴─────────────────────────────┤
│ 14 of 52                                      [My notes] │
└──────────────────────────────────────────────────────────┘
```

Fits: the room sees words and visual together at a readable size. Interactions have room.
Costs: the text column is narrow, so long sentences wrap a lot. Needs a cap of about 60 words.

## Option 3. Topic rail

A thin left rail shows where the page sits in its topic. The main area is Option 1 or 2.

```
┌────────────┬─────────────────────────────────────────────┐
│ HOW TEXT   │ A language model picks a likely next piece  │
│ IS PRODUCED│ of text, adds it, and repeats.              │
│            │                                             │
│ ✓ Suggestion│ The piece is called a token. A token is a  │
│   bar      │ small chunk of text, often a word or part   │
│ ● Tokens ← │ of a word.                                  │
│ ○ Next-text│                                             │
│   poll     │ ┌─────────────────────────────────────────┐ │
│ ○ Bars     │ │ [Token view]                            │ │
│ ○ Limits   │ └─────────────────────────────────────────┘ │
│            │                                             │
│ 11 of 18   │                                             │
│ min used   │                                             │
├────────────┴─────────────────────────────────────────────┤
│ 14 of 52                                      [My notes] │
└──────────────────────────────────────────────────────────┘
```

Fits: learners see where the idea sits and what is coming. Helps people who join late or look away.
Costs: the rail takes width. The trainer controls the pace, so the rail is read-only and could look clickable. Hidden on a phone.

## Option 4. Reading page

A scrolling page of full sentences with the interaction inline. Written for a learner reading on their own device. The room display shows one section at a time.

```
┌──────────────────────────────────────────────────────────┐
│ How text is produced                      ▼ 4 sections   │
├──────────────────────────────────────────────────────────┤
│ 1  A model picks a likely next piece of text             │
│    A language model picks a likely next piece of text,   │
│    adds it, and repeats. It does not look the answer up. │
│                                                          │
│ 2  The piece is called a token                           │
│    A token is a small chunk of text, often a word or     │
│    part of a word.                                       │
│    [Token view]                                          │
│                                                          │
│ 3  Which ending is the most likely?   ← now open         │
│    ( ) booked  ( ) too small  ( ) cold  ( ) painted      │
│                                       [Send my answer]   │
│                                                          │
│ 4  Why the same question can give different answers      │
│    (opens when the trainer reaches it)                   │
└──────────────────────────────────────────────────────────┘
```

Fits: the most text per page, so it suits full sentences and catching up after the session.
Costs: it stops looking like a slide. The trainer's page-by-page pace is weaker, and the room display needs its own rule for what to show.

## Option 5. One idea per card

A stage that shows one card at a time. Dots show the cards in the page. The trainer moves to the next card as well as the next page.

```
┌──────────────────────────────────────────────────────────┐
│ AI in context › How text is produced        ● ○ ○ ○      │
├──────────────────────────────────────────────────────────┤
│                                                          │
│                                                          │
│   A token is a small chunk of text, often a word or      │
│   part of a word.                                        │
│                                                          │
│   A language model picks a likely next token, adds it,   │
│   and repeats.                                           │
│                                                          │
│                                                          │
│                                           [Token view ▸] │
├──────────────────────────────────────────────────────────┤
│ 14 of 52                                      [My notes] │
└──────────────────────────────────────────────────────────┘
```

Fits: very large type, a single idea at a time, strong on a projector. The trainer controls pace tightly.
Costs: the most pages to write and click through. The visual sits one step away from its sentence.

## Recommendation

Option 2, the split page, with the rail from Option 3 on laptops only. It keeps words and visual in view together on the room display. A plain heading sentence still leads. It stacks to Option 1 on a phone. Option 4 is worth building later as a catch-up view of the same content, since the pages are already full sentences.

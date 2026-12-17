---
session: S1
step: 5
step_name: draft-checks
rev: v2
status: draft
method_done: "steps 1-5 (draft, checks, audience read); interaction pass added in v2, audience read not rerun"
inputs:
  - addie/02_narrative_s1.md
  - addie/02_concept_map_s1.md
  - style/voice_and_style.md
updated: 2026-12-17
---

# Session 1 draft: checks

## Voice

- Search of the draft for "you", "your", "we", "our", "us", "let's" and "I": no hits.
- Search for hype words (revolutionary, game-changing, magic, amazing, powerful, cutting-edge): none.
- Tone and person: third person, formal. The examples are email, minutes, documents, a spam filter and a phone suggestion bar, with two insurance examples (the triage score in part 2, and the claim-file agent in part 5, plus an optional policy excerpt as a deep dive). Insurance stays under one in three.
- Result: pass on the mechanical checks. A person still needs to read the wording for tone.

## Coverage

- A keyword search found every one of the 40 ideas in the draft. This is a text match, not a judgement that each idea is taught well. Deep learning appears only as a deep dive, as planned.
- Ideas that rest on a single sentence and may be thin: reasoning models, autonomy, the suggestion the person accepts, two moments.

## Density

| Part | Minutes | Ideas taught | Ideas per minute | Reading |
|---|---|---|---|---|
| 0. Starting point | 6 | 0 | 0 | Baseline only. |
| 1. The first moment | 6 | 2 | 0.33 | Light on purpose; the hook. |
| 2. Place it | 18 | 9 | 0.50 | Moderate. One vote. |
| 3. How text is produced | 16 | 7 | 0.44 | Moderate. |
| 4. What it sees and what follows | 18 | 13 | 0.72 | **Densest.** Thirteen ideas and one check in 18 minutes. |
| 5. The second moment | 18 | 10 | 0.56 | Dense, with one sort and a case. |
| 6. Handoff | 8 | 2 | 0.25 | Light. Recap. |

Reading: part 4 is the overload risk. Candidates to relieve it: move "the tools compared" to a deep dive or to the handoff, and cut provider names to one slide. Part 5 holds the common questions about the role, which may need their own time.

## Interaction share

- v2 pass: part 0 poll 6 min, part 2 vote 3, part 3 predict poll 2, part 4 spot-the-flaw 6, part 5 sort 3, part 6 closing ratings 1. Total 21 of 90 minutes, 23%. Informational. The method target is about 20%.
- Consolidation moments (parts 2 to 5): 14 min, 16%. Measurement moments (parts 0 and 6): 7 min, 8%.
- Placement rules: at most one per part (met), none used to introduce an idea (the part 3 predict poll follows the worked sentence), part 1 has none.
- If the owner wants 20%: drop the part 3 predict poll (19 min, 21%).

## Fluff

- Lines that carry no content: none removed so far. The wording in each part names a concrete idea or a concrete example.
- Hooks that depend on unsourced claims: the late-2022 marker, the Pew line, the Moffatt case, the moment-two evidence. Each is marked "to source" in the draft.

## Simulated audience read

Simulated. The scores are hypotheses to test with the starting poll and the pilot. Each cell is importance / satisfaction. Framing is fits (F), partly (P) or misses (M). Roles: customer-facing (CF), case and document (CD), operations and administration (OA), analyst and specialist (AS), team leads (TL).

| Part | CF | CD | OA | AS | TL | Median | Differs most | Fix |
|---|---|---|---|---|---|---|---|---|
| 1. The first moment | 3/3 F | 3/3 F | 4/4 F | 2/3 P | 3/3 F | 3/3 fits | AS | Analysts predict the reply before it appears. |
| 2. Place it | 3/3 P | 3/3 P | 2/2 P | 4/4 F | 3/3 P | 3/3 partly | OA | Use two or three daily-work tools; state which decision the sorting changes. |
| 3. How text is produced | 2/2 P | 3/3 P | 2/2 M | 4/4 F | 3/3 P | 3/3 partly | OA | Trim token and small-model detail to one line each. Lead with why it sounds sure and what to do. |
| 4. What it sees and what follows | 5/4 F | 5/4 F | 4/3 F | 4/3 F | 3/3 P | 4/3 fits | TL | Overloaded: move tiers and the comparison to a handout, lengthen the minutes exercise, add one review line for leads. |
| 5. The second moment | 3/3 P | 4/4 F | 5/4 F | 3/3 P | 5/4 F | 4/4 fits | CF | Lengthen the sort; add a case from customer-facing and analyst work. |
| 6. Handoff | 3/3 F | 3/3 F | 4/4 F | 3/3 F | 3/3 F | 3/3 fits | OA | None. |

Where each role family would feel lost, bored or pressured:
- **Customer-facing:** lost in part 3 (next-piece prediction does not link to a customer reply), bored in part 2, pressured in part 4.
- **Case and document:** engaged most in part 4 (long inputs are least reliable in the middle). Pressured in part 5 by the accountability line.
- **Operations and administration:** lost in parts 3 and 4 (token counts, tier names). Pressured in part 5, where the role questions must be plain and honest.
- **Analyst:** bored in parts 1 and 2. Engaged in parts 3 and 4. May want proof of where the tool fails on hard tasks.
- **Team leads:** never lost. Pressured in part 4, which gives no review lens. Part 5 works best.
- **Whole session:** learner doing is about 8 of 84 minutes in the panel's reading, against 18 minutes planned here. Part 1 has no hands-on step. Part 3 is the weakest part and carries most of the goal of making AI familiar.
- **Not checked:** the panel did not see the five poll statements, so it could not judge whether the handoff answers them.

Logged in `reviews/panel_runs.jsonl`.

## Shortfalls

1. Part 4 is dense, and parts 4 and 5 carry the most unsourced wording.
2. The system prompt line is the course's wording; only a developer page supports it.
3. Moment two has no read source yet.
4. Statement 5 of the poll ("AI is a new technology that arrived with chat assistants") is answered in parts 1 and 2 but never named again. Add it to the recap.

## Decisions

None yet.

## Open points for the owner

1. Relieve part 4 by moving the tools compared out, or leave the load and test it in the pilot?
2. Accept 20% interaction at the ceiling?

---
session: S1
step: 5
step_name: draft-checks
rev: v1
status: draft
method_done: "steps 1-4; step 5 checks run except the simulated audience read (running)"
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

- Poll 6 min, vote 4 min, supported-or-not check 5 min, reactive-or-acting sort 3 min: 18 of 90 minutes, 20%. This is informational. It sits at the ceiling set in the method.

## Fluff

- Lines that carry no content: none removed so far. The wording in each part names a concrete idea or a concrete example.
- Hooks that depend on unsourced claims: the late-2022 marker, the Pew line, the Moffatt case, the moment-two evidence. Each is marked "to source" in the draft.

## Simulated audience read

Pending. The `learner-panel` agent reads only the announced objective of each part, its content and the analysis persona table. Results are logged to `reviews/panel_runs.jsonl` and added here.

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

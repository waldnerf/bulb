# Topic crafting standard (Design step)

How every topic in `02_blueprint.xlsx` is written. Read with `style/learning_principles.md` (convictions), the journey's `style/voice_and_style.md`, `addie/01_analysis.md` (needs, role families), `kb/` (the only source of facts) and the approved session plan.

## The six steps per topic

| Step | Do | Blueprint column |
|---|---|---|
| 1. Claim | State what the learner can know or do afterwards, and how it will be seen. Type **Know** (explain in own words, predict, tell cases apart) or **Do** (carry out a task or decision). Know topics come before the Do topics that rest on them. | `learning_outcomes`, `assessment_plan`, need served in `reviewer_notes` |
| 2. Units | List the teachable units: one fact or rule each, with its KB source and strength (strong, indicative, vendor, assumed). Each unit must be nameable by a learner afterwards. Define every term before its first use. Write a leave-out list. No fixed count: about one unit per 3 to 6 minutes, at most about 4 new terms in a segment. | `core_content` |
| 3. Move | Choose the teaching move by type of knowledge (table below). | teaching rows: `primitive`, mode `teaching`, minutes |
| 4. Context | One constructed work document per session, reused by its examples. Examples tagged by role family. The industry overlay supplies the scene only; never real data. | `core_content` |
| 5. Consolidation | Add one interaction only where a learner could judge wrongly; otherwise none. Pick it by what must be judged. Write the items, the key, the feedback and what it senses. | `hands_on_type`, interaction rows, `primitive_purpose` |
| 6. Gates | Run the six gates below. | `reviewer_notes`, `Session_Budgets` |

## Teaching move by type of knowledge
| Type | Move |
|---|---|
| What something is | `mental_model_explainer` |
| Its parts | `anatomy_breakdown` |
| Good versus poor | `side_by_side_contrast` |
| A procedure | `guided_walkthrough` |
| How it goes wrong | `failure_mode_case` |
| A worry or misconception | `faq_or_objection_drill` |
| Close of a topic or session | `debrief_and_synthesis` only if it carries concrete rules |

## Consolidation by what must be judged
| Judgment | Interaction |
|---|---|
| Spot an error | `spot_the_flaw` |
| Improve something | `before_after_rewrite` |
| Choose an action | `decision_scenario` |
| Prioritise | `compare_and_rank` |
| Starting point | `diagnostic_poll` |
| Commit | `commitment_card` |

## Session shape
Concept, worked example, limits, decision rule. The last teaching segment states the rules; no generic recap. Later sessions reuse earlier terms inside examples. The foundation (loop and first prompt) comes right after the introduction, then each session deepens one part of the loop.

## The six gates
| Gate | Test | Pass |
|---|---|---|
| Voice | Matches `voice_and_style.md`: formal, third person, no "you", terms defined on first use, no hype words (script) | 0 violations |
| Coverage | Every need has its target minutes; every outcome has a unit; every KB fact is used or on the leave-out list | no unnamed gap |
| Density | Sourced units per 10 teaching minutes; each has source and strength tag (script) | at least 1.5 |
| Interaction share | At most 1 per topic, 20% per session, 25% per journey (script) | within limits |
| Fluff | No segment that only opens, recaps or fills | none |
| Audience fit | Run the `learner-panel` agent on the topic; fix every score under 3 or framing of "misses" | none left, or deferred to a named topic |

Thresholds are judgment; the journey may override them in `journey.yaml` under `recalibration`.

## Feedback loop (after delivery)
Handled by `addie-evaluate`: per-topic pulse (useful for my work, 1 to 5; what was unclear), share correct per interaction item, trainer notes, retake of the starting point. Triggers (defaults): importance or satisfaction under 3; fewer than 50% correct after teaching; overrun above 20%; a starting belief still held by more than 30%; real rating more than 1 point from the panel's. Each signal becomes a topic-level `eval_flag` comment flagged as late feedback, and the panel's assumptions are corrected from the difference.

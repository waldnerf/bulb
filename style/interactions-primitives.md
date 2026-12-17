# Interaction Primitives

Canonical `interaction_type` values for screens. They map one-to-one to the training app's templated primitives (`docs/prd/training-app.md`, section 7). Use these names in `03_screen_plan.xlsx`, screen frontmatter and `hands_on_type`.

## Interactive primitives
| Type | Use when the learner should... |
|---|---|
| `diagnostic_poll` | Show their starting expectation before the concept is explained |
| `decision_scenario` | Choose a path in a workplace situation and see consequences |
| `spot_the_flaw` | Flag hidden risks or faulty assumptions in an example or draft |
| `compare_and_rank` | Rank or pick the best fit against a concrete constraint |
| `before_after_rewrite` | Sharpen a rough or risky draft toward a clear goal |
| `tradeoff_slider_or_toggles` | Adjust parameters and watch outcomes shift |
| `copy_prompt_sandbox` | Copy a bracketed prompt into their own AI tool and report back |
| `live_prompt_chat` | Prompt an embedded chat and get prompt feedback |
| `commitment_card` | Pledge a real-work habit or check, with a trigger |

## Deep-dive primitives (read-only)
`story_beat`, `anatomy_breakdown`, `mental_model_explainer`, `failure_mode_case`, `side_by_side_contrast`, `guided_walkthrough`, `faq_or_objection_drill`, `debrief_and_synthesis`.

## Placement rules (content-led journeys, the default)
- Interactions consolidate teaching that has already happened (or take a baseline at the start). They are not how learners first meet an idea.
- A topic has no interaction or one, never more. Most topics have none.
- Use `story_beat` and `debrief_and_synthesis` only when they carry a teaching point; do not use them as openers or fillers.
- In a journey stated as exercise-led (`delivery_style: exercise_led`) these limits do not apply.

## Authoring rules
- One primary primitive per screen. Authored feedback (answer keys, explanations, consequences) belongs in the screen's content so the publisher can place it in the primitive.
- Interactive primitives count toward the reported active ratio; deep-dive primitives do not.
- Per-primitive field definitions (config, telemetry, KPIs) live in the PRD and `packages/content-schema`; keep this file to guidance.

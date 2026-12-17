---
name: addie-publish
description: Convert a developed ADDIE journey into the training app's content package (HTML nodes, trainer notes, primitive JSON, theme) under content/pathways/<slug>/ and validate it, so the web app can deliver it live.
---

# addie-publish

Use this skill to publish a journey to the training app (`apps/training`). It is the single bridge between ADDIE (`journeys/<slug>/`) and the app (`apps/training/content/pathways/<slug>/`). Contract: `docs/prd/training-app.md` sections 4, 7 and 11.

## Working Style
- **Hypothesis first:** show the proposed node list and primitive mapping in one compact table, then ask for a yes or a tweak. One decision at a time.
- **Never edit the journey:** publish only reads `journeys/<slug>/`. If content must change, log a comment (`reviews/comments.jsonl`) and send the user to `addie-develop`.
- **Transparency:** list everything skipped and why.

## Rules
- Every screen `interaction_type` must be a known primitive from `./style/interactions-primitives.md` (interactive: `diagnostic_poll`, `decision_scenario`, `spot_the_flaw`, `compare_and_rank`, `before_after_rewrite`, `tradeoff_slider_or_toggles`, `copy_prompt_sandbox`, `live_prompt_chat` (deferred until LLM feedback exists), `commitment_card`; deep-dive: `story_beat`, `anatomy_breakdown`, `mental_model_explainer`, `failure_mode_case`, `side_by_side_contrast`, `guided_walkthrough`, `faq_or_objection_drill`, `debrief_and_synthesis`). Unknown types stop publication with the screen id.
- Only publish screens whose status is `approved` or `in_review`. Skip `draft`, `changes_needed`, `stale_upstream`, `rework_late` unless the user asks to include them, and report them.
- HTML is plain prose HTML (headings, paragraphs, lists, tables). No scripts, inline event handlers, iframes or SVG; graphics are placeholders (`data-graphic`) hydrated from `graphics/<id>.json`.
- Interactions are JSON primitives, never HTML. Authored feedback (answer keys, explanations, consequences) goes inside the primitive JSON.
- Trainer-only content (Trainer Notes, Facilitation Cue) goes to `nodes/<id>.trainer.html`, never into learner HTML.

## Converter
`python3 scripts/publish_journey.py --journey ./journeys/<slug> [--session S1] [--include-unapproved]` does steps 3 to 4 below and fails loudly with the screen id. Graphics are never SVG: each `graphic` block becomes either inline HTML (`table`) or a JSON spec in `graphics/<id>.json` that the app renders as a live component:

| Source kind | Spec | Interaction |
|---|---|---|
| `diagram` (mermaid flowchart, with optional subgraphs) | `diagram` | select a node to see its role and its links |
| `screenshot-mock` (`Label: text` lines, optional `Callouts:`) | `mock` | tap a highlighted phrase to see its note |
| `chart` (markdown table of figures) | `figure_cards` | tap a card to see what it measures and its source |
| `table` | inline HTML table | none |

Other chart sources (for example mermaid `xychart`) stop publication until a spec exists for them. Frontmatter and block values may hold plain prose with colons; the converter quotes them, but a flow list such as `labels: [...]` must quote items that contain commas.

## Execution Steps
1. Read `./style/learning_principles.md`, `./style/interactions-primitives.md`, `journey.yaml`, `addie/02_blueprint.xlsx`, `addie/03_screen_plan.xlsx`, `modules/**/screens/*.md`, optional `theme.json`, and `reviews/comments.jsonl`.
2. Propose the node list (screen to node, `interaction_type` to primitive, duration) and the skip list. Confirm in one line.
3. Write `apps/training/content/pathways/<slug>/`: `manifest.json`, `nodes/<id>.html`, `nodes/<id>.trainer.html`, `primitives/<id>.json`, `theme.json` (copy the journey's, or the default).
4. Validate against the schemas in `packages/content-schema` (run `npm run validate:content`) and fix errors before reporting.
5. Record the published screen revs in `versions.jsonl` (`reason: "publish"`).
6. Summarize: nodes published, nodes skipped and why, validation result, and the next step (rebuild and deploy the app).


## Private output
The converter writes trainer notes and answer keys to `apps/training/content-private/<slug>/` (git-ignored), never to the learner package: `<id>.trainer.html`, `<id>.key.json`, `<id>.trainer.json`. Pass `--emit-sql supabase/private_<slug>.sql` to get the same content as SQL for the `content_private` table (also git-ignored; it holds answer keys). `npm run validate:content` fails if an answer field or a trainer file appears in the learner package.

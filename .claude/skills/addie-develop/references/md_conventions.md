# Markdown conventions for screens

The publisher reads these conventions mechanically. The navigation panel is never written in a screen: it is generated from node order, topic titles, minutes and `nav_label`.

## Frontmatter
`screen_id, session_id, topic_id, nav_label (max 40 characters), content_rev, approved_rev, status, interaction_type, screen_duration_min`.

## Graphics
One fenced block per graphic, referenced in the Attendee View as `{{fig:<id>}}`:

```graphic
id: next-word
kind: diagram | table | chart | screenshot-mock | token-view | context-window | icon
alt: text for a screen reader, one or two sentences
labels: [exact label text, in order]
source: mermaid | svg | markdown-table, followed by the source itself
```

`token-view` and `context-window` are interactive components. Their `source` is YAML. `token-view`: `tokenizer`, `sample`, `editable`, `caption`. `context-window`: `windowLabel`, `windowSize`, `answerReserve`, `blocks` (each `id`, `label`, `tokens`, `on`, `optional`), `caption`.

## Interactions
One fenced `interaction` block, YAML, under `### Interaction`. Common fields: `type` (a primitive name), `prompt`, `senses` (what is measured), `trainer_use` (what the trainer does with the result), `feedback: {mode: authored}`. Every option, item or flaw carries its own authored feedback.

| type | Fields |
|---|---|
| diagnostic_poll | `items` (each `id`, `text`, `kind: rating or true_false or choice`, `options`, `key` or `none`), `reveal: after_submit or trainer_reveals`, `anonymous: true` |
| decision_scenario | `situation`, `options` (each `id`, `text`, `consequence`), `rationale_prompt`. When the situation holds several decisions, use `items` (each `id`, `text`, `choices`, `key`, `consequence`) in place of `options`. |
| spot_the_flaw | `artifact` (text), `statements` (each `id`, `text`, `verdict: supported or unsupported`, `why`). Optional: `confidence: {scale: [1, 5]}` to rate confidence per statement, and `omissions` (each `id`, `prompt`, `key`) for something the text leaves out. |
| compare_and_rank | `items` (each `id`, `text`), `constraint`, `key` (order or pick), `why_per_item` |
| before_after_rewrite | `rough_draft`, `model_rewrite`, `checklist` (each `id`, `text`, `why`) |
| tradeoff_slider_or_toggles | `controls` (each `id`, `label`, `values`), `outcomes` (rule per setting) |
| copy_prompt_sandbox | `prompt` (bracketed), `report_back` (question) |
| commitment_card | `habit_prompt`, `trigger_prompt`, `example` |

Hands-off screens have no `interaction` block; `interaction_type` holds the deep-dive primitive.

## Trainer Notes subsections
`### Script`, `### Trainer screen`, `### Engagement KPIs`, `### Deep dive`, `### Sources and checks`. They stay inside Trainer Notes, so the four section names the publisher reads do not change.

## Rules checked by the validator
Each graphic has alt text; each option or item has authored feedback; interactive screens have an `interaction` block whose `type` matches `interaction_type`; every screen has `nav_label`; no direct address or hype words outside quotes in the Attendee View and the Script.

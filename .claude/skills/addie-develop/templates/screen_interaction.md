---
screen_id: S1-T2-01
session_id: S1
topic_id: S1.T2
nav_label: "Exact nav label from the page list"
content_rev: v1
approved_rev: ""
status: draft
interaction_type: diagnostic_poll
screen_duration_min: 2
from_narrative: addie/02_narrative_s1.md
page_hash: ""            # filled by the build from the page-list line; never edited by hand
---
# Exact title from the page list

<!-- STRUCTURE: interaction screen (form: the primitive's name). A prompt, the materials the learner needs on the page, and one
     fenced interaction block. The widget supplies the options, items, toggles and buttons, so the prose does not repeat them.
     Every item carries authored feedback and a key (or key: none for a poll). State what the interaction senses and what the
     trainer does with the result. Fields per primitive are in references/md_conventions.md. -->

## Attendee View

**Prompt in one sentence.**

Any source text, case or material the learner needs, in full. Button: **Submit**

## Displayed Elements

### Layout
template: interaction
regions: 1 prompt, 2 materials, 3 items from the widget, 4 button, 5 what appears after submit.

### Graphics
none

### Interaction
```interaction
type: diagnostic_poll
prompt: Same prompt as above.
anonymous: true
reveal: trainer_reveals
feedback: {mode: authored}
items:
  - {id: a1, text: "Item", kind: choice, options: ["One", "Two"], key: none, why: "Authored feedback for this item."}
senses: what the answers show
trainer_use: what the trainer does with the result
```

## Trainer Notes

### Script
[00:00] Word-for-word speaker text with timing marks, in the journey voice.

### Trainer screen
Panels shown beside the script and when to reveal anything hidden from attendees.

### Engagement KPIs
- Submitted: share of connected attendees. Trigger: under 60% at the halfway mark, so say \"one more minute\".
- Result: the split or the share matching the key. Trigger and trainer action.

### Deep dive
Trainer-only background, likely questions with short answers, evidence with sources.

### Sources and checks
Source tags from the page list, the misconception to watch for, and anything the sponsor must supply.

## Facilitation Cue

Timing, the question to ask, what to show or hide and when, and what to do if the group is quiet or ahead.

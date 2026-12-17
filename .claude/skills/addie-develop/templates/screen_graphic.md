---
screen_id: S1-T2-01
session_id: S1
topic_id: S1.T2
nav_label: "Exact nav label from the page list"
content_rev: v1
approved_rev: ""
status: draft
interaction_type: mental_model_explainer
screen_duration_min: 2
from_narrative: addie/02_narrative_s1.md
page_hash: ""            # filled by the build from the page-list line; never edited by hand
---
# Exact title from the page list

<!-- STRUCTURE: graphic screen (form: cards, diagram, chart, chat example, token view, context window). The graphic is the
     focus. Text is a headline above and one or two lines below. Interactive components only, never an SVG on its own.
     Kinds: diagram (mermaid flowchart), chart (markdown table for cards, or mermaid xychart bar), screenshot-mock,
     token-view, context-window. See references/md_conventions.md. -->

## Attendee View

**Headline that states the one idea.**

{{fig:graphic-id}}

One or two lines that say what to do with the graphic or what it shows.

## Displayed Elements

### Layout
template: full-graphic
regions: 1 headline, 2 graphic, 3 one or two lines below. State the mobile behaviour.

### Graphics
```graphic
id: graphic-id
kind: diagram
alt: Alt text that carries the same meaning for a screen reader.
labels: [Exact label, in order]
source: |
  flowchart LR
    A["First<br>detail"] --> B["Second<br>detail"]
```

### Interaction
none (hands-off screen)

## Trainer Notes

### Script
[00:00] Word-for-word speaker text with timing marks, in the journey voice.

### Trainer screen
Panels shown beside the script and when to reveal anything hidden from attendees.

### Engagement KPIs
- Viewed and completed by connected attendees, shown as a count only.
- Trigger: none on this screen.

### Deep dive
Trainer-only background, likely questions with short answers, evidence with sources.

### Sources and checks
Source tags from the page list, the misconception to watch for, and anything the sponsor must supply.

## Facilitation Cue

Timing, the question to ask, what to show or hide and when, and what to do if the group is quiet or ahead.

---
name: addie-develop
description: Execute the Develop phase of ADDIE — take the approved Design table (02_blueprint.xlsx) and build the actual learning content: for every screen the word-for-word attendee copy, layout, graphics, exact interactions with keys and feedback, and the speaker script, as Markdown; plus the 03_screen_plan.xlsx sequence. Handles multi-format comments, late feedback and version snapshots.
---

# addie-develop

Design ends at the approved table (`addie/02_blueprint.xlsx`, shown as `addie/02_session_walkthrough.md`). Develop takes that table and builds the real content from it:
- **Tier 3 (`addie/03_screen_plan.xlsx`):** the screen sequence, linked to `topic_id` and `screen_duration_min`.
- **Tier 4 (`modules/<session_id>/screens/<screen_id>.md`):** the finished content of each screen, word for word: what the attendee reads, how it is laid out, the graphics, the exact interaction, and the speaker script. Use `templates/screen.md`.

## Working Style (Hypothesis-Led, One Decision at a Time)
- **Lead with a recommendation:** read the table first, then show one finished screen or topic for reaction before building the rest.
- **One focused choice per turn:** build one session, topic or screen type at a time and ask for a reaction before continuing. Never dump all sessions at once.
- **Structure stays on the backend:** snapshots, cascades and `versions.jsonl` run through the scripts.
- **Log feedback in the flow:** append every pushback to `reviews/comments.jsonl` (`--add-comment` with the right `--level`, `--target-id`, `--target-rev`, `--format`, and `--late` when revising reviewed or approved work).
- **No pacing cages:** breaks and active ratio are hints only.

## Core Rules
- **Use only the table.** Every fact, source, definition, example, prompt, item and answer key comes from the blueprint. Do not research and do not add facts. If something is missing, record a comment for `addie-design` instead of filling the gap.
- **Word for word, no placeholders.** Write the final text. Not "show a diagram of the loop", but the diagram with its exact labels; not "explain hallucination", but the exact sentences.
- **Screen sequence.** Split each blueprint segment into screens that follow its numbered units. One primary primitive per screen (see `style/interactions-primitives.md`). The screen minutes of a segment sum to the segment minutes. Reading time per screen matches its minutes.
- **Each screen file has four sections** (names fixed, the publisher reads them):
  - `## Attendee View`: the exact text shown, in reading order (headline, body, labels, captions, button text).
  - `## Displayed Elements`: three subsections. `### Layout` (template, regions, reading order, emphasis, mobile behaviour). `### Graphics` (per graphic: type, exact labels and values, alt text, drawing source such as Mermaid, SVG or a markdown table; "none" if absent). `### Interaction` (interactive screens only: exact prompt, options or items, the key, feedback text per option, what it senses, what the trainer does with the result).
  - `## Trainer Notes`: `### Script` (word-for-word speaker text with timing marks), `### Trainer screen` (panels shown and when to reveal), `### Engagement KPIs` (metrics with trigger and trainer action), `### Deep dive` (trainer-only background, likely questions, evidence) and `### Sources and checks` (sources with strength tags from the blueprint, misconceptions, what the sponsor must supply). Fenced `graphic` and `interaction` blocks follow `references/md_conventions.md`; the navigation panel is generated at publish time and never written in a screen.
  - `## Facilitation Cue`: timing, the question to ask, what to show or hide and when, what to do if the group is quiet or ahead.
- **Content-led by default:** teaching screens are the bulk; interactions are consolidation moments exactly as the table places them.
- **Voice:** write in the journey's `style/voice_and_style.md` (no direct address and no hype words outside quoted text). Define a term on its first screen. Run the voice check before reporting.
- **Lightweight Persona Sanity Check:** on built screens ask: (1) Credibility: does the situation feel real for this person's work? (2) Clarity and load: clear on a first read, without unexplained jargon or clutter? (3) Action and feedback: is the required step obvious, and does feedback help? Log issues as open comments with `format: "persona_check"` (plus `timing: "late_feedback"` and `target_rev` for approved work).
- **Per-session budget:** compare the sum of `screen_duration_min` with `session_budget_min`; treat `suggested_break_min` as a suggestion. Report the interactive minute share as information only.
- **Comments, cascades and late feedback:** read open comments for `screen_plan`, `screen` and upstream cascades (`stale_upstream`, `rework_late`). Before changing an existing screen or the screen plan, snapshot to `history/screens/<screen_id>/v<N>.md` (or `history/screen_plan/`) and log in `versions.jsonl`. When a comment is addressed, record a `resolution_note` and mark it `resolved`; the owner sets `approved`.

## Execution Steps
1. Read `./style/learning_principles.md`, `journey.yaml`, `addie/02_blueprint.xlsx` (or the walkthrough table), `style/voice_and_style.md`, `reviews/comments.jsonl`, and existing screens. Confirm the table is approved (status `approved`); if not, stop and say so.
2. Tier 3: write the screen rows for the target session or topic: `screen_id`, `session_id`, `topic_id`, `screen_title`, `interaction_type`, `what_it_is_about`, `displayed_elements`, `screen_duration_min`, `content_rev`, `status`, `upstream_state`, `reviewer_notes`.
3. Tier 4: for each screen, snapshot any prior version, then write the file from `templates/screen.md` with all sections and subsections filled.
4. Run the voice check and the Persona Sanity Check on new or changed screens; log issues as comments.
5. Run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --sync` and `python3 scripts/validate_journey.py --journey ./journeys/<slug>`; the validator warns when a screen lacks Layout, Graphics, Script or (for an interactive screen) Interaction.
6. The tracker reflects the changes on reload.
7. Report per-session screen minutes against `session_budget_min`, the interactive share, version bumps, and the items ready for review.

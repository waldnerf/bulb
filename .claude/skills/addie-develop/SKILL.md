---
name: addie-develop
description: Execute Tier 3 (Screen Plan) and Tier 4 (Exact Screen Content) of ADDIE — map topics from Tier 2 into screens/interactions in 03_screen_plan.xlsx, author granular screen Markdown files (Attendee View, Displayed Elements, Trainer Notes, Facilitation Cue), handle multi-format comments & late feedback, and version snapshots.
---

# addie-develop

Use this skill to turn approved/designed topics (`addie/02_blueprint.xlsx`) into:
- **Tier 3 (`addie/03_screen_plan.xlsx`):** Screen list & interaction skeleton linked to `topic_id` + `screen_duration_min`.
- **Tier 4 (`modules/<session_id>/screens/<screen_id>.md`):** Exact screen content — the most granular level.

## Working Style (Hypothesis-Led, One Decision at a Time)
- **Lead with a recommendation:** Read the existing artifacts first, then bring a concrete hypothesis for the user to react to — never a blank-page questionnaire.
- **One focused choice per turn:** Ask for confirmation or a tweak on a single decision, then move on. Never dump multi-part question lists or full multi-tier drafts at once.
- **Structure stays on the backend:** Tier boundaries, `v1`/`v2` snapshots, `stale_upstream`/`rework_late` cascades, and `versions.jsonl` run quietly through the scripts; do not make the user track state in chat.
- **Log feedback in the flow:** When the user pushes back, tweaks a number, or raises late feedback, immediately append it to `reviews/comments.jsonl` (`--add-comment` with the right `--level`, `--target-id`, `--target-rev`, `--format`, and `--late` when revising reviewed/approved work).
- **No pacing cages:** Breaks and active ratio are optional/informational hints only.
- **Use only the blueprint:** build screens from the content in `02_blueprint.xlsx` and do not research or add new facts. If something needed is missing, record a comment for `addie-design` instead of filling the gap.
- **Content-led by default:** keep presentation screens as the bulk of a session; interaction screens are consolidation moments (see `style/learning_principles.md`, section 5).

## Core Rules
- **Hierarchy & Granularity:**
  - Every screen in `03_screen_plan.xlsx` and `modules/<S>/screens/<ID>.md` must reference a valid `session_id` and `topic_id` from `02_blueprint.xlsx`.
  - Tier 4 is the most granular artifact: write the exact copy, choices/prompts/interactions, displayed UI elements, trainer notes, and facilitation cue.
- **Lightweight Persona Sanity Check (During Review):** When reviewing built screens (`03_screen_plan.xlsx` and `modules/**/screens/*.md`) against the persona in `01_analysis.md`, check three questions:
  1. *Credibility:* Does the situation/story arc feel realistic for this person's actual work?
  2. *Clarity & load:* Is the prompt/screen clear on a first read without unexplained jargon or clutter?
  3. *Action & feedback:* Is the required step obvious, and does feedback help them succeed?
  Log any issues as open comments in `reviews/comments.jsonl` with `format: "persona_check"` (and `timing: "late_feedback"` + `target_rev` if revising already-approved work).
- **Per-session budget & optional break:** Compare sum of `screen_duration_min` against the session's `session_budget_min`. Treat `suggested_break_min` as a helpful suggestion, not a rigid rule.
- **Active ratio is reported only:** Compute and display the interactive vs. presentation/read share as an informational metric—never block or fail a session based on a fixed active ratio threshold.
- **KB is optional support:** Pull helpful facts/examples from `kb/` or craft original realistic scenarios freely.
- **Comments, Cascades & Late Feedback:**
  - Read all open comments in `reviews/comments.jsonl` for `screen_plan`, `screen`, or upstream cascades (`stale_upstream` / `rework_late`).
  - Before modifying an existing screen file or `03_screen_plan.xlsx`, save a versioned snapshot to `history/screens/<screen_id>/v<N>.md` (or `history/screen_plan/`) and log in `versions.jsonl`.
  - When addressing a comment, record `resolution_note` and mark the comment `resolved` (leaving final `approved` status to human review).

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, `addie/01_analysis.md`, `addie/02_blueprint.xlsx`, `style/voice_and_style.md`, optional `kb/`, existing `03_screen_plan.xlsx` and `modules/**/screens/*.md`, and `reviews/comments.jsonl`.
2. **Tier 3 — Screen Plan (`addie/03_screen_plan.xlsx`):**
   - Create or update screen rows for the target session/topics: `screen_id`, `session_id`, `topic_id`, `screen_title`, `interaction_type`, `what_it_is_about`, `displayed_elements`, `screen_duration_min`, `content_rev`, `status`, `upstream_state`, `reviewer_notes`.
3. **Tier 4 — Exact Screen Content (`modules/<session_id>/screens/<screen_id>.md`):**
   - For each screen (prioritizing new screens, `stale_upstream`, `rework_late`, or items with open comments), snapshot any prior version to `history/` and write the screen Markdown with YAML frontmatter (`screen_id`, `session_id`, `topic_id`, `content_rev`, `approved_rev`, `status`, `interaction_type`, `screen_duration_min`) and the 4 sections:
     - `## Attendee View`
     - `## Displayed Elements`
     - `## Trainer Notes`
     - `## Facilitation Cue`
4. Run the Lightweight Persona Sanity Check on new or changed screens against the persona in `01_analysis.md`; log issues as `persona_check` comments (use `--add-comment --format persona_check`).
5. Run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --sync` and `python3 scripts/validate_journey.py --journey ./journeys/<slug>`.
6. The review tracker (`journeys/<slug>/tracker/serve.py`) reflects these changes automatically on reload.
7. Report per-session screen minutes vs. `session_budget_min`, reported active ratio, version bumps, and items ready for review.
- **Voice check on screens:** after writing screen files, apply the voice rules in the journey's `style/voice_and_style.md` (no direct address, no hype words outside quoted text) and fix before reporting.

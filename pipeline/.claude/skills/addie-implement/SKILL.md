---
name: addie-implement
description: Execute the Implement phase of ADDIE — package developed session content for delivery, surface any unapproved/stale/late-feedback items transparently, and record implementation notes or late feedback across any level.
---

# addie-implement

Use this skill to prepare a session or journey for delivery and capture practical feedback during setup or live delivery.

## Core Rules
- **Transparency over silent shipping:** List any screens or topics still in `draft`, `in_review`, `changes_needed`, `rework_late`, or `stale_upstream` so the human knows what is settled vs. still evolving.
- **Late feedback support:** Any adjustment or observation captured during implementation/delivery can be logged to `reviews/comments.jsonl` with `timing: "late_feedback"` at whichever level fits (`session`, `topic`, `screen_plan`, `screen`, `analysis`, `implement`), cascading `stale_upstream` when a parent changes.
- **KB optional:** Reference `kb/` materials if helpful for facilitator/learner handouts, never treating `kb/` as a blocker.

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, `addie/02_blueprint.xlsx`, `addie/03_screen_plan.xlsx`, screen files under `modules/**/screens/*.md`, and `reviews/comments.jsonl`.
2. Compile a clean delivery bundle under `dist/<session_id>_bundle.json` (and/or readable facilitator run-sheet Markdown `dist/<session_id>_runsheet.md`) containing the latest screen content, versions, and per-session budget summary.
3. Refresh the journey UI content: run `python3 scripts/export_web.py --journey ./journeys/<slug>` (writes `dist/web/<slug>.json` for `journeys/<slug>/ui/`). If `ui/` is missing, run `python3 scripts/init_ui.py --journey ./journeys/<slug>` first.
4. Snapshot the bundle metadata in `versions.jsonl`.
5. If implementation feedback or adjustments are provided, append them to `reviews/comments.jsonl` (with `timing: "late_feedback"` when targeting previously reviewed/approved items) and run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --cascade-from implement` if upstream items are affected.
6. Present a clear delivery readiness summary and list any open comments or unapproved screens.

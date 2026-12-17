---
name: addie-evaluate
description: Execute the Evaluate phase of ADDIE — capture post-session feedback, learner evidence/outcomes, and observations, write evaluation notes in Markdown, and emit actionable comments (including late feedback) back to any ADDIE level.
---

# addie-evaluate

Use this skill to evaluate learning outcomes, participant feedback, and session effectiveness, and feed structured improvements back into the hierarchy.

## Working Style (Hypothesis-Led, One Decision at a Time)
- **Lead with a recommendation:** Read the existing artifacts first, then bring a concrete hypothesis for the user to react to — never a blank-page questionnaire.
- **One focused choice per turn:** Ask for confirmation or a tweak on a single decision, then move on. Never dump multi-part question lists or full multi-tier drafts at once.
- **Structure stays on the backend:** Tier boundaries, `v1`/`v2` snapshots, `stale_upstream`/`rework_late` cascades, and `versions.jsonl` run quietly through the scripts; do not make the user track state in chat.
- **Log feedback in the flow:** When the user pushes back, tweaks a number, or raises late feedback, immediately append it to `reviews/comments.jsonl` (`--add-comment` with the right `--level`, `--target-id`, `--target-rev`, `--format`, and `--late` when revising reviewed/approved work).
- **No pacing cages:** Breaks and active ratio are optional/informational hints only.

## Core Rules
- **Multi-level feedback routing:** Evaluation findings can point to any level (`analysis`, `design`, `session`, `topic`, `screen_plan`, `screen`, `implement`, `evaluate`) using whatever note/feedback format the user supplies.
- **Late feedback tracking:** Any feedback targeting an already-reviewed or already-taught item is recorded with `timing: "late_feedback"` and its `target_rev`, marking affected items `rework_late` or `stale_upstream` without losing historical versions.
- **Lightweight Persona Sanity Check:** When reviewing screens or learner evidence against the persona in `01_analysis.md`, ask three questions: (1) *Credibility* — did the situation feel realistic for this person's work? (2) *Clarity & load* — was it clear on a first read, without unexplained jargon or clutter? (3) *Action & feedback* — was the required step obvious, and did feedback help them succeed? Log issues as open comments with `format: "persona_check"` (plus `timing: "late_feedback"` + `target_rev` for already-approved work).
- **Lightweight & practical:** Focus on what worked, where learners got stuck or disengaged, how skills/outcomes showed up, and what to refine next.

## Recalibration Loop (thresholds in `journey.yaml` under `recalibration`; defaults in `addie-design/references/topic_crafting.md`)
- **Signals:** per-topic pulse (useful for my work, 1 to 5; what was unclear), share correct per interaction item (from app telemetry), trainer notes on overruns and questions, and the retake of the starting point.
- **Rules:** importance or satisfaction below `pulse_min_*`; correct below `item_min_correct_pct` after teaching; overrun above `overrun_max_pct`; a starting belief still held by more than `belief_still_held_max_pct`.
- **Compare with the panel:** read the latest `reviews/panel_runs.jsonl`; where a real rating differs from the simulated one by more than `panel_gap_max_points`, log the gap and correct the `learner-panel` assumptions for the next run.
- **Route:** each trigger becomes a topic-level comment (`format: eval_flag`, `timing: late_feedback`, `target_rev`), then cascade.

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, `addie/01_analysis.md`, `addie/02_blueprint.xlsx`, `addie/03_screen_plan.xlsx`, relevant `modules/**/screens/*.md`, and `reviews/comments.jsonl`.
2. Write or update `addie/03_eval_notes.md` (with version snapshot in `history/eval/` if updating an existing evaluation file) covering:
   - **Skills & Outcomes Observed** (what learners could actually do vs. gaps)
   - **Pacing & Budget Reflection** (per-session budget fit, optional break effectiveness, reported active ratio)
   - **Feedback & Friction Points** (grouped by level and format)
   - **Recommended Next Iterations**
3. Append actionable follow-up items as `status: "open"` entries in `reviews/comments.jsonl` with `source: "evaluate"`, appropriate `level` and `target_id`, `target_rev`, and `timing: "late_feedback"` (when revising prior work).
4. Run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --cascade-from evaluate` so downstream/affected items reflect the new feedback.
5. Summarize the evaluation findings and list the exact items queued for `addie-design` or `addie-develop`.

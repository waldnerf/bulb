---
name: addie-design
description: Execute Tier 2 (Design) of ADDIE using Backward Design — brainstorm creative experience directions, lock per-session budgets and optional break suggestions, define new skills, learning outcomes, and topics with topic_duration_min (no screens yet), handle multi-format comments & late feedback, and sync Excel + version history.
---

# addie-design

Use this skill to design high-level session blueprints (`addie/02_design_options.md` and `addie/02_blueprint.xlsx`) without defining screens.

## Working Style (Hypothesis-Led, One Decision at a Time)
- **Lead with a recommendation:** Read the existing artifacts first, then bring a concrete hypothesis for the user to react to — never a blank-page questionnaire.
- **One focused choice per turn:** Ask for confirmation or a tweak on a single decision, then move on. Never dump multi-part question lists or full multi-tier drafts at once.
- **Structure stays on the backend:** Tier boundaries, `v1`/`v2` snapshots, `stale_upstream`/`rework_late` cascades, and `versions.jsonl` run quietly through the scripts; do not make the user track state in chat.
- **Log feedback in the flow:** When the user pushes back, tweaks a number, or raises late feedback, immediately append it to `reviews/comments.jsonl` (`--add-comment` with the right `--level`, `--target-id`, `--target-rev`, `--format`, and `--late` when revising reviewed/approved work).
- **No pacing cages:** Breaks and active ratio are optional/informational hints only.

## Core Rules
- **Backward Design:** Start from **new skills** and **learning outcomes** (acceptable evidence), then define **topics** (`topic_id`, `topic_name`, `core_content`, `topic_duration_min`).
- **No screens at Design:** Never create screen lists, screen IDs, or screen durations in `addie-design`. Screens belong strictly to `addie-develop`.
- **Per-session budget:** Every session has its own `session_budget_min` (e.g., `S1: 120`, `S2: 90`). Report `sum(topic_duration_min)` vs. `session_budget_min` per session.
- **Break is a suggestion:** Record `suggested_break_min` as an optional recommendation (e.g., `10` or `none`), never a mandatory rule.
- **Active ratio is informational only:** If an estimated interactive share is computed for visibility, label it strictly as a reported metric—never a blocking constraint.
- **KB is optional support:** Combine ideas from `kb/` with original instructional design creativity.
- **Comments & Late Feedback:** Read open comments at `design`, `design_option`, `session`, or `topic` levels (supporting any `format` such as `quick_note`, `excel_cell`, `transcript_paste`, `eval_flag`). If feedback arrives after a topic/session was already approved or developed, mark it `timing: "late_feedback"` and cascade `stale_upstream` to linked Tier 3/4 items.

## Guided Intake (one step at a time, each ends with a quick check)
Propose a concrete hypothesis for each step from the existing artifacts, get a yes/tweak, log any pushback as a comment, then move on. Never ask for the next step's input in the same message.
1. **Session budgets & optional break hints:** `session_budget_min` + optional `suggested_break_min` per session.
2. **Core learning / story arc hypothesis:** the through-line and narrative arc of each session (see `./style/learning_principles.md`).
3. **Type of hands-on per session/topic (`hands_on_type`):** one of `live_prompt_chat`, `copy_prompt_sandbox`, `decision_scenario`, `spot_the_flaw`, `before_after_rewrite`, `compare_and_rank`, `tradeoff_slider_or_toggles`, or `none`.
4. **Backward Design skills, outcomes & topics:** new skills, learning outcomes, then topics with `topic_duration_min` only — no screens.
5. **Snapshot, write artifacts, log feedback & sync:** write `02_design_options.md` and `02_blueprint.xlsx` (including `hands_on_type`), then run cascade/sync.
Skip steps already settled in existing artifacts (confirm in one line instead of re-asking).

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, `addie/01_analysis.md`, `style/voice_and_style.md`, optional `kb/` files, existing `addie/02_blueprint.xlsx` (if present), and `reviews/comments.jsonl`.
2. Run the **Guided Intake** above. For the creative direction, do a **Creative Brainstorm (`addie/02_design_options.md`):**
   - If no design direction is chosen yet or user asks for options, propose 2–3 distinct creative learning experience options blending `kb/` material with fresh ideas, noting trade-offs and per-session pacing.
3. **Version Snapshot Before Changes:**
   - If `addie/02_blueprint.xlsx` already exists, snapshot it into `history/blueprint/` (`v1`, `v2`, ...) and record in `versions.jsonl`.
4. **Write / Update `addie/02_blueprint.xlsx`:**
   - Maintain structured rows/sheets capturing:
     - Session metadata: `session_id`, `session_title`, `session_budget_min`, `suggested_break_min`, `session_rev`, `status`
     - Backward Design per session/topic: `new_skills`, `learning_outcomes`, `topic_id`, `topic_name`, `core_content`, `hands_on_type`, `topic_duration_min`, `topic_rev`, `status`, `reviewer_notes`
   - Include a Summary/Check block showing `sum(topic_duration_min)` vs. `session_budget_min` per session and reported active ratio (informational).
5. **Cascade Upstream Changes:**
   - Run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --cascade-from design` so any modified `topic_id` or `session_id` flags downstream Tier 3/4 items as `stale_upstream` (with `late_feedback` tagged where applicable).
6. Summarize the session blueprint, topic durations vs. budgets, and any cascaded items for human review.

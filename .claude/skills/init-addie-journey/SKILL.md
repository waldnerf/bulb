---
name: init-addie-journey
description: Scaffold a lightweight local-first 4-tier ADDIE learning journey repository for Claude with per-session budgets, topic-level Design, screens only in Develop, reported-only active ratio, multi-format comments across all ADDIE levels, content versioning/snapshots, and Markdown/Excel review sync.
---

# init-addie-journey

Use this skill to initialize a new learning journey workspace on disk (`./journeys/<journey_slug>/`) along with shared scripts in `./scripts/`.

## Inputs to Resolve or Ask Briefly If Missing
- `journey_slug` (e.g., `ai-fluency-general`)
- `title` (e.g., `AI Fluency for General Employees`)
- `audience` (who the learners are and what non-goals apply)
- `sessions_spec` (optional list of sessions with per-session `session_budget_min` and optional `suggested_break_min`; if omitted, propose a sensible default and let the user refine)
- `industry_overlay` (default: `general`)

## Core Architectural Rules to Bake In
1. **4-Tier Hierarchy:**
   - **Tier 1 (`01_analysis.md`):** Problem, audience, barriers, optional KB ideas, session budget suggestions.
   - **Tier 2 (`02_blueprint.xlsx` + `02_design_options.md`):** Backward Design (new skills, learning outcomes, topics with `topic_duration_min`, per-session `session_budget_min`, optional `suggested_break_min`). **Do NOT define screens at Design.**
   - **Tier 3 (`03_screen_plan.xlsx`):** Screen skeleton & interaction plan linked to `topic_id` + `screen_duration_min` (created in `addie-develop`).
   - **Tier 4 (`modules/<session_id>/screens/<screen_id>.md`):** Exact screen content (`Attendee View`, `Displayed Elements`, `Trainer Notes`, `Facilitation Cue`) — the most granular level.
2. **Knowledge Base (`kb/`):** Optional supporting source of ideas and facts — never a strict restriction or blocker.
3. **Active Ratio:** Informational metric reported per session/plan — never enforced as a hard constraint.
4. **Universal Multi-Format Comments (`reviews/comments.jsonl`):** Attachable to any level (`journey`, `analysis`, `design_option`, `session`, `topic`, `screen_plan`, `screen`, `implement`, `evaluate`) in any format (`quick_note`, `excel_cell`, `transcript_paste`, `eval_flag`, `persona_check`, `freeform`).
5. **Versioning & Late Feedback (`history/` + `versions.jsonl`):** Every revision snapshots prior state with `rev` (`v1`, `v2`...) and `sha256` hash. Late feedback on already-approved or later-phase items is stamped `timing: "late_feedback"` and `target_rev`, marking affected items `rework_late` or `stale_upstream` without silently erasing history.

## Execution Steps
1. Ensure `./scripts/` exists at the repository root (`sync_addie.py`, `validate_journey.py`). If not present yet, tell the user where to run them from or copy them from the skill kit.
2. Create `./journeys/<journey_slug>/` with subdirectories:
   - `style/`
   - `kb/`
   - `addie/`
   - `modules/`
   - `reviews/`
   - `history/`
   - `dist/`
   - `tracker/` (created in step 7 from this skill's `templates/tracker/`)
3. Write `journey.yaml` with `slug`, `title`, `audience`, `industry_overlay`, `kb_optional: true`, `active_ratio_constraint: false`, and `sessions` (each having `session_id`, `title`, `session_budget_min`, `suggested_break_min`, `rev: "v1"`).
4. Confirm the shared `./style/learning_principles.md` exists in the workspace (do not copy it per journey; every ADDIE skill reads it from there). Then write the journey's `style/voice_and_style.md` with clear, non-restrictive guidance on tone, clarity, and optional banned terms.
5. Write `addie/01_analysis.md` (starter template, including an empty `## Target Learner Persona (Review Lens)` section with the bullets Who they are / What matters most to them / Likely friction & blind spots), `addie/02_design_options.md` (starter template), and initialize `reviews/comments.jsonl` and `versions.jsonl` (empty JSONL files).
6. Run `python3 scripts/sync_addie.py --journey ./journeys/<journey_slug> --init-sheets` if the script is available so `02_blueprint.xlsx` and `03_screen_plan.xlsx` exist cleanly.
7. **Scaffold the tracker:** copy `.claude/skills/init-addie-journey/templates/tracker/` (`index.html`, `serve.py`) into `journeys/<journey_slug>/tracker/`. Do not overwrite an existing `tracker/` unless the user asks. The tracker is a single HTML page served locally by a stdlib Python server (127.0.0.1 only) that reads and writes this journey folder through `scripts/sync_addie.py`. Tell the user to run `python3 journeys/<journey_slug>/tracker/serve.py`. The per-journey copy is generated and git-ignored; edit the template in this skill, not the copy.
8. Summarize what was created and prompt the user to run `addie-analyze`.

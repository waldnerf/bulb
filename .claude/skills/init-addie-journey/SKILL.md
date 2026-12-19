---
name: init-addie-journey
description: Scaffold a lightweight local-first 4-tier ADDIE learning journey repository for Claude with per-session budgets, topic-level Design, screens only in Develop, reported-only active ratio, multi-format comments across all ADDIE levels, content versioning/snapshots, and Markdown/Excel review sync.
---

# init-addie-journey

Use this skill to initialize a new learning journey workspace on disk (`./journeys/<journey_slug>/`) along with shared scripts in `./scripts/`.

## Inputs (Ask With AskUserQuestion — Do Not Guess)
The only input taken from the command is `journey_slug` (e.g., `/init-addie-journey ai-fluency-general`). If it is missing, ask for it. If `journeys/<slug>/` already exists, run in **Update Mode** (below) — never refuse and never overwrite.

Resolve everything else by calling **AskUserQuestion** (do not invent defaults and scaffold silently). One call, up to 3 questions, each with 2-4 concrete options plus the automatic "Other":
In Update Mode, read the current `journey.yaml` first, show the current values in each question's text, and make the first option "Keep current".

1. **Audience** — who are the learners? Options such as: general employees (non-technical), managers/leads, specialists in one function, mixed audience. "Other" captures the specifics and non-goals.
2. **Title** — offer 2-3 titles derived from the slug (plus "Other"). Skip the question if the user already gave a title.
3. **Industry overlay** — `general` (recommended) or a named sector via "Other".

Session count, budgets and titles are NOT asked here: they are decided in `addie-design` after research.

After the key inputs are captured, **ask one optional question: "Edit the default voice?"** with options "Keep the default voice (Recommended for a first pass)" and "Customize the voice". The default is the generic voice template (practical, respectful, plain workplace language). In Update Mode the options are "Keep current voice" and "Customize the voice", and the question shows a one-line summary of the current voice. Only if the user picks "Customize", make a **second AskUserQuestion call for voice** (the tool allows 4 questions per call), which fills `style/voice_and_style.md`:
4. **Tone** — e.g. warm and conversational, direct and practical, formal and precise, playful. 
5. **Formality & address** — e.g. "you" and contractions, neutral "learners", formal register.
6. **Language to avoid or explain** — e.g. AI jargon, internal acronyms, sector terms (offer an insurance-style option when the overlay is not `general`), or none. "Other" takes a custom list.
7. **Examples & story style** — e.g. everyday workplace scenes, sector-specific cases, short vignettes, data-led.
In Update Mode make "Keep current" the first option in each voice question; if anything changed, snapshot `style/voice_and_style.md` to `history/style/` (versions.jsonl row) before rewriting it from the answers, and keep any lines the user wrote by hand that the answers do not contradict.

After the answers, state the resolved values in one line and proceed. If the user declines to answer, stop and say what is missing.

## Update Mode (Re-running on an Existing Journey)
Re-running is safe and additive. The skill only touches what the user changes and what is missing.
1. **Ask:** same AskUserQuestion call, pre-filled with current values ("Keep current" first). 
2. **Never overwrite** authored work: `addie/*.md`, `02_blueprint.xlsx`, `03_screen_plan.xlsx`, `modules/`, `reviews/comments.jsonl`, `history/`, `versions.jsonl`, `kb/`. `style/voice_and_style.md` is changed only through the voice questions above.
3. **Update `journey.yaml` only when a value changed.** Before writing, snapshot the old file to `history/journey/journey_<rev>.yaml`, append a row to `versions.jsonl` (`entity_id: journey`, `rev`, `sha256`, `snapshot_path`, `reason`), and leave `sessions` alone (managed by `addie-design`).
4. **Log the change:** append one `journey`-level comment to `reviews/comments.jsonl` (`format: quick_note`, `author: init-addie-journey`) saying what changed (e.g. "S2 budget 120 -> 90").
5. **Cascade if downstream work exists:** if `01_analysis.md` has content and the audience changed, run `python3 scripts/sync_addie.py --journey ./journeys/<slug> --cascade-from analysis`. If a session budget changed and `02_blueprint.xlsx` has topic rows, run `--cascade-from design --targets <changed session ids>` and tell the user to re-run `addie-design` for those sessions. Without downstream work, no cascade.
6. **Fill gaps:** create any missing folder or starter file from the steps below (skip files that exist), and re-run `--init-sheets` (it migrates old column sets and keeps data).
7. **Refresh the tracker:** the journey's `tracker/` is a generated copy, so replace it with the current `templates/tracker/` (this does not touch journey data).
8. **Report** what changed, what was kept, and which downstream items were flagged.

## Core Architectural Rules to Bake In
1. **4-Tier Hierarchy:**
   - **Tier 1 (`01_analysis.md`):** Problem, audience, barriers, optional KB ideas, session budget suggestions.
   - **Tier 2 (`02_blueprint.xlsx` + `02_design_options.md`):** Backward Design (new skills, learning outcomes, topics with `topic_duration_min`, per-session `session_budget_min`, optional `suggested_break_min`). **Do NOT define screens at Design.**
   - **Tier 3 (`03_screen_plan.xlsx`):** Screen skeleton & interaction plan linked to `topic_id` + `screen_duration_min` (created in `addie-develop`).
   - **Tier 4 (`modules/<session_id>/screens/<screen_id>.md`):** Word-for-word screen content built from the approved Design table (`Attendee View`, `Displayed Elements` with layout, graphics and interaction, `Trainer Notes` with the script, `Facilitation Cue`) — the most granular level.
2. **Knowledge Base (`kb/`):** Optional supporting source of ideas and facts — never a strict restriction or blocker.
3. **Active Ratio:** Informational metric reported per session/plan — never enforced as a hard constraint.
4. **Universal Multi-Format Comments (`reviews/comments.jsonl`):** Attachable to any level (`journey`, `analysis`, `design_option`, `session`, `topic`, `screen_plan`, `screen`, `implement`, `evaluate`) in any format (`quick_note`, `excel_cell`, `transcript_paste`, `eval_flag`, `persona_check`, `freeform`).
5. **Versioning & Late Feedback (`history/` + `versions.jsonl`):** Every revision snapshots prior state with `rev` (`v1`, `v2`...) and `sha256` hash. Late feedback on already-approved or later-phase items is stamped `timing: "late_feedback"` and `target_rev`, marking affected items `rework_late` or `stale_upstream` without silently erasing history.

## Execution Steps (New Journey; in Update Mode apply only the gap-filling and tracker steps)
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
3. Write `journey.yaml` with `slug`, `title`, `audience`, `industry_overlay`, `kb_optional: true`, `active_ratio_constraint: false`, `delivery_style: content_led` (use `exercise_led` only if the user clearly says the journey is an exercise-led workshop), and `sessions: []` (session count, titles and budgets are set later by `addie-design`).
4. Confirm the shared `./style/learning_principles.md` exists in the workspace (do not copy it per journey; every ADDIE skill reads it from there). Then write the journey's `style/voice_and_style.md` from the voice answers: clear, non-restrictive guidance on tone, address, clarity, terms to avoid or explain, and example style.
5. Write `addie/01_analysis.md` (starter template, including empty sections for Audience, `## Target Learner Persona (Review Lens)` (a segments-and-use-cases table), Objectives & How We Reach Them, Core Topics & Grouping into Sessions, Evidence & Sources), `addie/02_design_options.md` (starter template), and initialize `reviews/comments.jsonl` and `versions.jsonl` (empty JSONL files).
6. Run `python3 scripts/sync_addie.py --journey ./journeys/<journey_slug> --init-sheets` if the script is available so `02_blueprint.xlsx` and `03_screen_plan.xlsx` exist cleanly.
7. **Scaffold the tracker:** copy `.claude/skills/init-addie-journey/templates/tracker/` (`index.html`, `serve.py`) into `journeys/<journey_slug>/tracker/`. The copy is committed, so it is visible in the repository. The tracker lists every journey, shows the five ADDIE phases as rings, and opens each phase as the list of elements that stage records (in the format of its skill output). The owner's Validate action is stored in `reviews/validations.jsonl` with a content fingerprint, so an edited element shows as changed since validation. In Update Mode, refresh it from the template. The tracker is a single HTML page served locally by a stdlib Python server (127.0.0.1 only) that reads and writes the journey folders (it lists every journey under `journeys/`) through `scripts/sync_addie.py`. Tell the user to run `python3 journeys/<journey_slug>/tracker/serve.py`. It lists every journey under `journeys/` (so any copy of the tracker shows all projects). Home shows each project with its completion; a project page shows the five ADDIE letters as rings coloured by completion; each phase page lists what needs a decision and drills from sessions to steps to pages to the full content, with a comment form per item. Knowledge base coverage sits under Design. Completion comes from the files (front-matter status, blueprint status, page hashes, published nodes, panel runs); `serve.py --journeys <folder>` points it at another projects folder. The journey's `tracker/` is generated from the template; edit the template in this skill, not the copy.
8. Summarize what was created and prompt the user to run `addie-analyze`.

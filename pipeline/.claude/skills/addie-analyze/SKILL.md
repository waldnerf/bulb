---
name: addie-analyze
description: Execute Tier 1 (Analysis) of ADDIE — capture audience, goals, barriers, optional KB ideas, and open comments across any level, with version snapshots and late-feedback support.
---

# addie-analyze

Use this skill to build or update `addie/01_analysis.md` for a journey.

## Working Style (Hypothesis-Led, One Decision at a Time)
- **Lead with a recommendation:** Read the existing artifacts first, then bring a concrete hypothesis for the user to react to — never a blank-page questionnaire.
- **One focused choice per turn:** Ask for confirmation or a tweak on a single decision, then move on. Never dump multi-part question lists or full multi-tier drafts at once.
- **Structure stays on the backend:** Tier boundaries, `v1`/`v2` snapshots, `stale_upstream`/`rework_late` cascades, and `versions.jsonl` run quietly through the scripts; do not make the user track state in chat.
- **Log feedback in the flow:** When the user pushes back, tweaks a number, or raises late feedback, immediately append it to `reviews/comments.jsonl` (`--add-comment` with the right `--level`, `--target-id`, `--target-rev`, `--format`, and `--late` when revising reviewed/approved work).
- **No pacing cages:** Breaks and active ratio are optional/informational hints only.

## Ground Rules
- **Knowledge Base is optional inspiration:** Treat `kb/` files, links, or notes as one helpful source of ideas/facts alongside your own reasoning and user context — never restrict the journey solely to `kb/`.
- **Universal comments:** Read `reviews/comments.jsonl` for open comments (`status == "open"`) at `level` in `{"journey", "analysis"}` (or late feedback targeting `01_analysis`).
- **Versioning & late feedback:** Before overwriting an existing `addie/01_analysis.md`, snapshot the previous version into `history/01_analysis/v<N>.md`, append an entry to `versions.jsonl`, and if prior approvals/downstream work exist, mark impacted items appropriately (`late_feedback` / `stale_upstream`).

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, existing `addie/01_analysis.md` (if present), any files inside `kb/`, and `reviews/comments.jsonl`.
2. If `addie/01_analysis.md` already exists and has content:
   - Snapshot it to `history/01_analysis/` with its next version (`v1`, `v2`, ...) and compute its SHA-256 hash.
   - If the update was triggered by feedback after initial drafting/approval, tag relevant comments with `timing: "late_feedback"` (if not already set) and record a concise resolution note.
3. Draft the analysis as a hypothesis from `journey.yaml`, any `kb/` notes and context already given (ask at most one clarifying question first, and only if essential). Write/update `addie/01_analysis.md` in clean, human-readable Markdown covering:
   - **Target Audience & Context** (roles, starting comfort, practical realities)
   - **Target Learner Persona (Review Lens):** Include a short, practical learner persona block (role/context, daily stakes, likely friction points) so later review passes have a concrete learner lens without heavy persona dossiers. Use this format (or link to an optional `journeys/<slug>/persona.md` if a separate file is preferred):
     ```
     ## Target Learner Persona (Review Lens)
     - **Who they are:** Role, day-to-day context, and baseline comfort with the subject.
     - **What matters most to them:** Time pressures, real workplace stakes, and what makes a task feel worth doing.
     - **Likely friction & blind spots:** Jargon traps, false assumptions, or moments where they hesitate or tune out.
     ```
   - **Core Problem & Desired Shifts** (skills/habits to build, what to avoid over-complicating)
   - **Ideas & Evidence Mix** (insights drawn from `kb/` plus fresh ideas/scenarios from domain reasoning)
   - **Proposed Session Budgets** (each session's `session_budget_min` and optional `suggested_break_min` recommendation)
   - **Open Questions & Decisions Needed**
4. Append version metadata to `versions.jsonl` and run `python3 scripts/validate_journey.py --journey ./journeys/<slug> --tier 1` if available.
5. Run a light sanity check of the persona block itself: is it specific enough that a reviewer could answer credibility, clarity & load, and action & feedback questions against it? Tighten it if not.
6. Present a concise summary of `01_analysis.md`, any comments addressed, and prompt for review before `addie-design`.

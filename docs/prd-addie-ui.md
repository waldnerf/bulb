# PRD: ADDIE Tracker UI

Status: Draft v1 · Owner: trainer/instructional designer · Scope: the localhost UI that sits on top of the ADDIE pipeline (`pipeline/`)

## 1. Problem & goal

Creating a learning journey with Claude skills produces many linked artifacts (analysis, blueprint, screen plan, screen files). Today a change high in the chain (a topic, a session length) silently invalidates polished work below it, and the author has no single view of what is settled, stale, or awaiting a decision.

**Goal:** a strict 4-tier tree where every parent locks the contract for its children, creative leaps happen before locking, and feedback at a higher tier automatically cascades stale flags to affected children. The UI makes that state visible and actionable with minimal clicks. **Success** means no screen copy is rewritten because of a structural change that was catchable at Tier 2 or 3.

**Non-goals:** authoring content in the UI (skills write; UI reviews, comments, applies cascades); learner delivery surfaces (covered by the trainer/learner/display views); hard enforcement of breaks or active ratio.

## 2. Users

- **Journey author/trainer (primary):** reviews proposals, approves gates, leaves feedback.
- **Reviewer (secondary):** leaves comments only (UI, Excel cells, pasted transcripts).

## 3. The 4-tier model

Nothing skips a tier; nothing is built twice. Each tier has one job and one human review format.

| Tier | Job | Artifact | Gate (human decision) |
|---|---|---|---|
| T1 Journey & Analysis | Problem, audience, why, optional KB ideas, learner persona | `addie/01_analysis.md` | G1: validate audience, goals, constraints |
| T2 Session Blueprint | Backward design: budget, skills, outcomes, topics + `topic_duration_min` | `addie/02_blueprint.xlsx` + `addie/02_design_options.md` | G2: pick/edit creative direction, lock topic durations |
| T3 Screen Architecture | Which screens/interactions fulfil each topic + `screen_duration_min` | `addie/03_screen_plan.xlsx` | G3: approve screen list, types, flow before copy |
| T4 Exact Content | Exact copy, prompts, choices, cues, notes | `modules/S*/screens/S*-*.md` | Per-screen approval |

**Divergent before convergent:** T2 proposes 2–3 creative angles (KB optional) before the blueprint locks; T3 proposes the screen sequence and mechanics (swap quiz for scenario, watch totals update) before prose is written; T4 is focused copy only.

## 4. Node IDs

`analysis` · `S2` (session) · `S2.T1` (topic) · `S2-03` (screen). Every comment and status attaches to one node ID.

## 5. Cascade rules (deterministic)

| Feedback at | Target ID | Effect on the node | Effect on descendants |
|---|---|---|---|
| T1 | `analysis` | `changes_needed` | Sessions in blueprint flagged `needs_review` (nothing overwritten) |
| T2 | `S2` / `S2.T1` | `changes_needed` | Every T3 row with that `topic_id`/`session_id` and every T4 file under it → `stale_upstream` |
| T3 | `S2-03` (plan row) | `changes_needed` | Only that screen's T4 file → `stale_upstream` |
| T4 | `S2-03` (content) | `changes_needed` | None (local) |

Rules: cascades never overwrite content; a prior version is snapshotted (`history/`, `versions.jsonl`) before any change; stale detection is also hash-based (`parent_hash` in each T4 file = hash of its parent topic) so drift is caught even if a comment was never logged; re-running the owning skill on a flagged node clears the flag, logs a `resolution_note`, and returns it to `in_review` for human sign-off. Late feedback on approved or taught items is stamped `timing: "late_feedback"` + `target_rev`.

**Iteration loop:** comment on `S2.T1` → *Apply Feedback* → `S2.T1` = `changes_needed`, `S2-02`/`S2-03` = `stale_upstream`, badges update → re-run `addie-design` → approve → re-run `addie-develop` (only flagged screens) → resolve comment → final sign-off.

## 6. Data contracts (strict where it matters)

**T2 `02_blueprint.xlsx`** (required): `session_id · title · session_budget_min · suggested_break_min (optional) · new_skills · learning_outcomes · topic_id · topic_name · core_content · topic_duration_min · status · feedback`. Check: `sum(topic_duration_min)` vs `session_budget_min` per session.

**T3 `03_screen_plan.xlsx`** (required): `screen_id · session_id · topic_id · title · interaction_type · what_it_is_about · displayed_elements · screen_duration_min · status · upstream_state (synced | stale_upstream) · feedback`. Check: total minutes vs budget; active/interactive ratio (informational only).

**T4 screen file:** frontmatter `screen_id, session_id, topic_id, interaction_type, screen_duration_min, status (draft | in_review | changes_needed | stale_upstream | approved), parent_hash`, then exactly four sections: `## Attendee View`, `## Displayed Elements`, `## Trainer Notes`, `## Facilitation Cue`.

**Comments `reviews/comments.jsonl`:** `id, level, target_id, target_rev, format (quick_note | excel_cell | transcript_paste | eval_flag | persona_check | freeform), timing, author, body, status, resolution_note`.

## 7. UI requirements

### 7.1 Top status strip (always visible)
1. **Gate progress** T1→T4 (locked / in review / open).
2. **Per-session budget**, e.g. `S1: 115/120 min`, amber when over.
3. **Stale / cascade queue** count.
4. **Open comments by tier.**
5. **Reported active ratio %** (labelled informational).

### 7.2 Tree navigator
- Left tree mirrors the hierarchy: analysis → sessions → topics → screens, each with a status chip.
- Selecting a node shows its artifact (rendered Markdown, or table for Excel tiers) plus parent contract and children summary.
- Filters: stale only, changes needed, has open comments, by tier.

### 7.3 Cascade banner
When a parent change invalidates children, the session row shows an amber pill (e.g. "2 screens stale from S2.T1"). One click filters to the impacted items.

### 7.4 Universal comments drawer
- Opens on any node; accepts a quick UI note, imported Excel review cells, or a pasted transcript.
- Each comment shows its tier badge (T1–T4), target, format, timing, and resolution status.
- *Apply Feedback* runs the cascade (equivalent to `sync_addie.py --cascade-from …`) and refreshes badges.

### 7.5 Gates
Approve/reopen a gate from the UI; approving records who/when. Reopening a gate raises a cascade banner on its children rather than deleting anything.

### 7.6 Tier 4 drawer
Side-by-side view of the four sections for a screen, with the three-question persona check (credibility, clarity & load, action & feedback) logged as `persona_check` comments.

### 7.7 Behaviour constraints
- Runs on localhost, reading the journey folder directly; no database.
- UI writes are limited to: comments, status changes, gate approvals, cascade application. Content edits happen through the skills.
- Every write goes through the same scripts as the CLI so UI and CLI never disagree.

## 8. Backend / pipeline requirements

1. Single cascade implementation (`scripts/sync_addie.py`, or a `sync_cascade.py` wrapper) used by both CLI and UI.
2. Write `parent_hash` on T4 files at develop time; validator reports mismatches as `stale_upstream`.
3. `validate_journey.py` enforces the required columns, status vocabularies, four-section structure, and topic/screen reference integrity; budget and active-ratio checks stay warnings.
4. Gate state stored in the journey (proposed: `gates.json`) and versioned like other artifacts.
5. Exporter (`export_web.py`) includes status, `upstream_state`, comment counts, and gate state so the UI needs no extra parsing.

## 9. Acceptance criteria

1. Commenting on `S2.T1` and applying feedback flags exactly the matching T3 rows and T4 files `stale_upstream` and leaves all other nodes unchanged.
2. A T4-only comment changes only that screen to `changes_needed`.
3. A T1 comment marks sessions `needs_review` without modifying any content.
4. Editing a topic outside the UI makes dependent screens show stale via `parent_hash`.
5. After re-running `addie-develop`, only flagged screens change, each gets a `resolution_note`, and flags clear pending sign-off.
6. The status strip's budget numbers equal the sums computed from the sheets; the active ratio is never a blocking error.
7. No UI action deletes history; every status change is snapshotted.

## 10. Gaps vs. the current implementation

| Spec | Today | Decision needed |
|---|---|---|
| Blueprint `title`, `feedback` | `session_title`, `reviewer_notes`; plus extra `hands_on_type`, `*_rev` columns | Rename, or keep extras as optional columns? |
| Topic IDs like `S2.T1` | Sample uses `T1` | Standardise on `S2.T1` |
| Status set `draft/in_review/changes_needed/stale_upstream/approved` | Scripts also use `rework_late`, `needs_review` absent | Map `rework_late` → `changes_needed` + late flag? |
| `parent_hash` in T4 frontmatter | Not written | Add to develop skill and validator |
| T3 `title` | `screen_title` | Rename |
| Tracker UI is read/write on localhost | Current app is read-only, static | Needs a small local server for write actions |
| `sync_cascade.py` | Cascade lives in `sync_addie.py --cascade-from` | Keep one script; alias if wanted |
| Gates | Not modelled | Add `gates.json` |
| Tier 1 cascade → `needs_review` | Not implemented | Add to cascade |

## 11. Open questions
1. Should reviewers without Claude be able to comment through the UI alone (needs the local server) or only via Excel/JSONL?
2. Per-journey UI copies (current design) vs one shared tracker: where should the write server live?
3. Is gate approval a hard block (skills refuse to proceed past an unapproved gate) or a visible convention?

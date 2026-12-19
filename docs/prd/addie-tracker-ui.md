# PRD: ADDIE Tracker UI

Status: Draft v3 (decisions: filesystem persistence, always-iterable versioning, review-gated progression, one tracker per journey, reviewer live edits, owner approves) · Owner: trainer/instructional designer · Scope: the localhost UI that sits on top of the ADDIE pipeline (`pipeline/`)

## 1. Problem & goal

Creating a learning journey with Claude skills produces many linked artifacts (analysis, blueprint, screen plan, screen files). Today a change high in the chain (a topic, a session length) silently invalidates polished work below it, and the author has no single view of what is settled, stale, or awaiting a decision.

**Goal:** a strict 4-tier tree where every parent locks the contract for its children, creative leaps happen before locking, and feedback at a higher tier automatically cascades stale flags to affected children. The UI makes that state visible and actionable with minimal clicks. **Success** means no screen copy is rewritten because of a structural change that was catchable at Tier 2 or 3.

**Non-goals:** authoring content in the UI (skills write; UI reviews, comments, applies cascades); learner delivery surfaces (covered by the trainer/learner/display views); hard enforcement of breaks or active ratio.

## 2. Users & roles

- **Process owner (the person who runs the process):** runs the skills, submits tiers for review, resolves reviewer edits, and is the **only role that can approve**. Named in `journey.yaml` (`owner`).
- **Reviewer:** can comment and edit in the UI (see 5c). Cannot approve or change gate state. Identifies by name on first use (no authentication; this is a local, trust-based tool).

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

## 5b. Versioning, iteration & phase progression (decided)

**Persistence:** the journey folder on the local file system is the only store. No database, no cloud. The UI runs on localhost and reads/writes that folder through a small local server (same scripts as the CLI).

**Versioning:** every artifact (analysis, design options, blueprint, screen plan, each screen file, persona, eval notes) carries a `rev` (`v1`, `v2`, …). Before any change the previous state is snapshotted to `history/` and logged in `versions.jsonl` with sha256, reason and author. History is append-only; nothing is deleted. The UI offers per-artifact history, side-by-side diff between revs, and **restore** (restore creates a new rev; it never rewinds).

**Iteration is never locked:** a validated gate does not freeze its tier. Any tier can be revised at any time. A revision creates a new rev, records the gate as "approved at v*N*, superseded", returns the artifact to `in_review`, and fires the cascade to descendants (`stale_upstream`, never overwritten). Late changes carry `timing: "late_feedback"` + `target_rev`.

**Progression rule:** a tier may start only when its parent tier is **under review** (`in_review`) or `approved` at a pinned rev. `draft` or `changes_needed` parents block the next phase. Approval is therefore a sign-off, not a prerequisite for starting work, so creative work stays fast. Each child records the parent rev it was built on (`parent_hash`); if the parent later changes, the child is flagged stale rather than blocked.

| Tier state | Meaning | Can next tier start? |
|---|---|---|
| `draft` | Being authored | No |
| `in_review` | Submitted for human review | **Yes** |
| `approved` | Signed off at a rev | Yes |
| `changes_needed` | Reviewer asked for changes | No, until back in review |
| `stale_upstream` | Parent changed after this was built | N/a (flagged for rework) |

## 5c. Reviewer live edits (decided)

Reviewers can edit in the UI. Edits are **committed live to a review document** and applied later, so reviewing never races with the skills.

- Each edit is saved immediately (no save button) to `reviews/edits.jsonl` as a proposed change: node ID, `target_rev`, field/section, before, after, author, timestamp, `status: open`.
- The same edits are mirrored to a human-readable `reviews/review_log.md`, grouped by tier and node, so the owner can read or annotate it outside the UI.
- The underlying artifact is **not** changed by a reviewer edit. It shows the proposal inline ("1 pending edit") with before/after.
- The owner later **applies** (accept as-is, accept modified, or reject with a note) through the UI or by asking the skill to apply open edits. Applying creates a new rev (snapshot first), triggers the cascade, and marks the edit `applied` or `rejected` with a `resolution_note`.
- Edits on an old rev are shown as "against v2, now v4" so they are never silently misapplied.
- Edits count as comments in the status strip (open comments by tier).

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

### 7.1b KB coverage view (tab)
Purpose: show whether the knowledge base supports each session's content, and where it does not.
- **Source:** `kb/coverage.yaml` (written by `addie-design`; schema in that skill). Missing file shows a prompt to build it.
- **Session selector** (S1..Sn plus "All"): each shows a KB readiness bar (computed from facts, evidence, currency and company fit; examples and assessment items are expected to come later), the number of topics rated, and a count of design-changing gaps.
- **Per-session drill-down:**
  1. Topic relevance matrix by role family (H/M/L), with priority (Core, Standard, Light, Unplanned) and why.
  2. Readiness grid per topic: facts, evidence, examples, currency, company fit, assessment (covered, partly, missing) plus the main gap.
  3. Gaps affecting the session: gap, impact, how to close, owner, with a one-click comment (level `design_option`, target `KB-<gap id>`).
  4. Source notes, openable read-only in place (only `kb/*.md`).
- **All view:** content-confidence table (what to teach, substantiated, fit for this audience, sponsor inputs, teaching material, stability) and the full gap list.
- Read-only on the KB; feedback goes through the universal comments drawer.

### 7.2 Tree navigator
- Topics show their primitive rows (primitive, minutes, hands-on or hands-off, purpose) from the blueprint's `row_type = primitive` rows.
- Left tree mirrors the hierarchy: analysis → sessions → topics → screens, each with a status chip.
- Selecting a node shows its artifact (rendered Markdown, or table for Excel tiers) plus parent contract and children summary.
- Filters: stale only, changes needed, has open comments, by tier.

### 7.3 Cascade banner
When a parent change invalidates children, the session row shows an amber pill (e.g. "2 screens stale from S2.T1"). One click filters to the impacted items.

### 7.4 Universal comments drawer
- Opens on any node; accepts a quick UI note, imported Excel review cells, or a pasted transcript.
- Each comment shows its tier badge (T1–T4), target, format, timing, and resolution status.
- *Apply Feedback* runs the cascade (equivalent to `sync_addie.py --cascade-from …`) and refreshes badges.

### 7.5 Gates & progression
- Each tier has a **Submit for review** action (`draft` → `in_review`), which is what unlocks the next phase, and a separate **Approve** sign-off (records who/when/rev). Submit and Approve are owner-only; reviewer sessions see them disabled with the reason.
- Next-phase actions are disabled with the reason shown ("S2 blueprint is still draft") when the parent is `draft` or `changes_needed`.
- Editing an approved or in-review tier is always allowed: it creates a new rev, shows "approved at v2, now v3", and raises the cascade banner on children.

### 7.8 Version history
Per-artifact timeline of revs (who, when, reason), diff between any two revs, and restore-as-new-rev. Cascade-created snapshots are labelled so you can see why a rev exists.

### 7.6 Tier 4 drawer
Side-by-side view of the four sections for a screen, with the three-question persona check (credibility, clarity & load, action & feedback) logged as `persona_check` comments.

### 7.7 Behaviour constraints
- **Implementation:** a single static `index.html` (vanilla JS, no build step) plus a stdlib Python server (`serve.py`, bound to 127.0.0.1, host-header checked). The template lives in `.claude/skills/init-addie-journey/templates/tracker/` and is pasted into `tools/tracker/` at init (one shared copy for all journeys, committed); edit the template, not the copy.
- **Multi-project (revised):** one local server lists every `journeys/*/journey.yaml`. Home shows all projects with completion; a project page shows the five ADDIE phases as rings. Each phase page lists the **elements to validate** for that stage, in the format of the stage's output: Analyze (topic, audience, maturity, constraints, goals, gaps, needs, objectives), Design (goal, skills, outcomes, assessment, topics and minutes, method trail), Develop (page list, attendee text, interactions, graphics, speaker notes, KPIs, deep dives), Implement (screens approved, pages published, run sheet) and Evaluate (notes, thresholds, panel read, live signals). Each element shows what is recorded, where it comes from, and a Validate action. The owner's go is saved in `reviews/validations.jsonl` with a content fingerprint; if the content changes later, the element shows as changed since validation. The elements follow the order of the skills and are gated: an element cannot be validated until the one above it is. Analyze runs audience, constraints and goals, then gaps, then needs, topics and bundling, then objectives and the design hand-off. Design runs the research brief, the chosen course structure and the session structure (titles, order, goals, budgets) first; only then does each session open its frame, method trail and blueprint rows. Develop, Implement and Evaluate wait on the stage before them. A waiting element shows what it waits on, with a link to it, and the server refuses to validate it. Completion is the average of the elements. Missing elements say what to record.
- UI writes are limited to: comments, reviewer edit proposals, owner-only status changes, submit/approve, apply/reject edits, restore, cascade application. Content is authored through the skills; every UI write snapshots first.
- Every write goes through the same scripts as the CLI so UI and CLI never disagree.

## 8. Backend / pipeline requirements

1. Single cascade implementation (`scripts/sync_addie.py`, or a `sync_cascade.py` wrapper) used by both CLI and UI.
2. Write `parent_hash` on T4 files at develop time; validator reports mismatches as `stale_upstream`.
3. `validate_journey.py` enforces the required columns, status vocabularies, four-section structure, and topic/screen reference integrity; budget and active-ratio checks stay warnings.
4. Gate state (`submitted`/`approved` per tier with rev, who, when) stored in the journey as `gates.json`, versioned like other artifacts.
4b. Skills check the progression rule on start: refuse (with a one-line reason) if the parent tier is `draft` or `changes_needed`; otherwise proceed and pin the parent rev.
5. Exporter (`export_web.py`) includes status, `upstream_state`, comment counts, and gate state so the UI needs no extra parsing.

## 9. Acceptance criteria

1. Commenting on `S2.T1` and applying feedback flags exactly the matching T3 rows and T4 files `stale_upstream` and leaves all other nodes unchanged.
2. A T4-only comment changes only that screen to `changes_needed`.
3. A T1 comment marks sessions `needs_review` without modifying any content.
4. Editing a topic outside the UI makes dependent screens show stale via `parent_hash`.
5. After re-running `addie-develop`, only flagged screens change, each gets a `resolution_note`, and flags clear pending sign-off.
6. The status strip's budget numbers equal the sums computed from the sheets; the active ratio is never a blocking error.
7. No UI action deletes history; every status change and restore is snapshotted as a new rev.
8. Revising a tier whose gate was approved succeeds, creates a new rev, and flags exactly the dependent descendants stale.
9. `addie-develop` refuses to start while the blueprint is `draft`, and starts normally once it is `in_review`.
10. A reviewer edit is persisted to `reviews/edits.jsonl` and `reviews/review_log.md` immediately, leaves the artifact unchanged, and appears inline as pending.
11. Applying an edit creates a new rev, fires the cascade, and records a `resolution_note`; rejecting it leaves the artifact unchanged.
12. A reviewer cannot submit or approve; the owner can.
13. Restoring v1 of a screen yields v(N+1) with v1's content; v2..vN remain in history.

## 10. Gaps vs. the current implementation

| Spec | Today | Decision needed |
|---|---|---|
| Blueprint `title`, `feedback` | `session_title`, `reviewer_notes`; plus extra `hands_on_type`, `*_rev` columns | Rename, or keep extras as optional columns? |
| Topic IDs like `S2.T1` | Sample uses `T1` | Standardise on `S2.T1` |
| Status set `draft/in_review/changes_needed/stale_upstream/approved` | Scripts also use `rework_late`, `needs_review` absent | Map `rework_late` → `changes_needed` + late flag? |
| `parent_hash` in T4 frontmatter | Not written | Add to develop skill and validator |
| T3 `title` | `screen_title` | Rename |
| Tracker UI is read/write on localhost, one per journey | Per-journey `ui/` is a read-only static app | Add a small local server inside each `ui/` for write actions |
| Owner/reviewer roles | None | Add `owner` to `journey.yaml`; name-based role switch |
| Reviewer live edits log | None | Add `reviews/edits.jsonl` + `review_log.md` |
| `sync_cascade.py` | Cascade lives in `sync_addie.py --cascade-from` | Keep one script; alias if wanted |
| Gates & progression rule | Not modelled | Add `gates.json` and skill preflight check |
| Revs on all artifacts | Snapshots exist for some; `rev` columns in sheets, none in analysis/options | Version every artifact uniformly |
| History/diff/restore UI | None | New |
| Tier 1 cascade → `needs_review` | Not implemented | Add to cascade |

## 11. Decisions & remaining questions

Resolved: local file system persistence; every artifact versioned and iterable after validation; next phase needs the parent under review; one tracker (and server) per journey; reviewers edit in the UI with edits committed live to a review doc for later application; the process owner alone approves.

Remaining:
1. Should the owner be able to hand approval to a named delegate for a single tier?
2. Should reviewer edits to Excel tiers (blueprint, screen plan) be cell-level, row-level, or free-text per row?

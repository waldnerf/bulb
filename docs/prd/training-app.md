# PRD: Training App (live delivery of learning pathways)

Status: Draft v3. Primitive and KPI lists received (sections 7 and 9). Conflicts C1 and C2 ruled (section 13).

## 1. Purpose

A web app for delivering live, trainer-led learning sessions. Learners sign in and see the pathways assigned to them; in a live session the trainer drives while attendees follow in sync on their own device. Content is produced independently by the ADDIE workflow and handed over as a content package; the app does not depend on ADDIE internals.

**Non-goals (MVP):** self-paced mode, learner self-enrolment, user groups/cohorts, scheduling (sessions are started ad hoc, no calendar), LLM-generated feedback (designed for, built after MVP), multi-language UI, EU-region or client-specific compliance, per-pathway custom code.

## 2. Decisions from discovery

| Topic | Decision |
|---|---|
| Access | Trainer/admin **assigns** pathways to individual users. No groups. Kept simple for MVP |
| Scheduling | None. Sessions are started ad hoc; no strict schedule |
| Content conversion | A dedicated skill converts ADDIE outputs to the content package and adds it to the app (section 11) |
| Roles | Admin, trainer, learner |
| Sign-in | Email magic link |
| Realtime and backend | Supabase (auth, Postgres, Realtime), on the free plan if limits allow (verify current limits before committing) |
| Session mode | Live, trainer-led only |
| Join | Sign in, see assigned pathways, press **Join** on an active session. Optional short room code as fallback |
| Scale | Design for up to ~100 attendees per session |
| Content delivery | **Files in the repo**; app is rebuilt/redeployed to pick up content |
| Content format | HTML for prose, **JSON for interactive primitives** |
| Exercise feedback | Authored in the content (answer keys, explanations, model answers) for MVP. LLM feedback is a planned later capability, **not prioritised for MVP** |
| Learner data kept | **All telemetry per person** (every captured field in section 7), plus progress, scratchpad and commitments. Trainer views show aggregates by default |
| Scratchpad export | Download Markdown/PDF; also kept in the learner's account |
| Trainer screens | Separate synced windows, plus a combined cockpit page |
| UI customization | **Theme tokens only**, per pathway |
| Language | English only; UI strings centralised for later translation |
| Privacy | Good practice: collect only the telemetry listed, no third-party tracking, per-learner delete on request, retention period to be set (C1 follow-up) |

## 3. Users and roles

- **Admin:** creates users, assigns pathways, manages sessions.
- **Trainer:** starts, runs and ends a live session; sees telemetry and notes.
- **Learner:** signs in, joins sessions, uses the scratchpad, exports takeaways.

## 4. Architecture

1. **Content package (input contract).** Owned by the app. ADDIE export adapts to it, never the reverse. One folder per pathway at `apps/training/content/pathways/<slug>/`:
   - `manifest.json`: id, title, language, theme file, ordered **nodes** (`node_id`, title, `duration_min`, optional `group`), each referencing its HTML and primitives.
   - `nodes/<node_id>.html`: learner-facing prose (sanitised on render; scripts stripped).
   - `nodes/<node_id>.trainer.html`: speaker notes and facilitation cues, trainer windows only.
   - `primitives/<primitive_id>.json`: typed config for each interactive primitive (see 7), referenced from the node.
   - `theme.json`: per-pathway design tokens (see 8).
   Validated by a schema at build time; invalid packages fail the build.
2. **Realtime state broker (Supabase Realtime).** One channel per live session broadcasts: `active_node_id`, timer state, unlocked/revealed interactions, and trainer messages. Presence tracks who is connected. Late joiners fetch the current state on connect and then follow events.
3. **Responses.** Every telemetry event listed in section 7 is stored per person (`responses`) and rolled up into aggregate tallies for the trainer view. Row-level security restricts each learner to their own rows and trainers to the sessions they run; admins can delete a learner's data on request.
4. **Learner screen (one).** Distraction-free full-viewport rendering of the active node plus the personal scratchpad drawer.
5. **Trainer windows (several), each its own URL, all synced to the same session:**
   - **Stage mirror:** exactly what attendees see.
   - **Notes & cues:** time-boxed speaker notes and facilitation cues for the active node.
   - **Navigator:** filmstrip/graph of nodes; jump non-linearly; mark the next node.
   - **Telemetry:** live KPIs (section 9).
   - **Cockpit:** all four panes in one page.
6. **No screen sharing.** Attendees render content natively from the same state.

## 5. Functional requirements

### 5.1 Sign-in and pathways
1. Magic-link sign-in; no passwords.
2. Home lists the user's assigned pathways with next/active session.
3. Admin screen: create/invite users, set role, assign pathways to users or groups, create and schedule sessions. Plain tables are enough for MVP.

### 5.2 Live session lifecycle
1. Trainer creates/starts a session for a pathway; state becomes `live`.
2. Attendees see **Join** on their pathway; joining subscribes them to the session channel and shows the active node.
3. Trainer controls: next/previous/jump, start/pause/reset timer, unlock/reveal an interaction, end session.
4. Reconnecting attendees resume at the current state without losing scratchpad content.
5. Ending a session locks interactions and offers scratchpad export.

### 5.3 Scratchpad
- Per-learner, per-session; autosaves; supports text and captured commitments.
- Export Markdown/PDF on demand and at session end; saved copy remains in the account.

### 5.4 Trainer telemetry
Live KPIs defined per primitive (section 9), plus connected count and overall participation for the active interaction.

## 6. Non-functional requirements
- Interaction latency from trainer action to attendee screen: under ~1 s on normal broadband.
- Works on current desktop and mobile browsers; learner screen is mobile-first.
- Stage mirror and display views legible on a projector (large type, high contrast).
- Accessible: keyboard operable, sufficient contrast, reduced-motion respected.
- Free-plan awareness: keep per-session messages and connections within limits; degrade gracefully (e.g., throttle telemetry updates) rather than fail.

## 7. Primitives
Every beat is a typed JSON primitive rendered by a templated React component. Authored feedback ships inside the JSON. LLM feedback is a later capability (C2). The names below are the canonical `interaction_type` values used by ADDIE (`style/interactions-primitives.md`).

### 7.1 Interactive primitives (9)
| Primitive | What it does | Telemetry captured | Metrics computed |
|---|---|---|---|
| `diagnostic_poll` | Pre-concept pulse or expectation check before explaining | started, selected_option, submitted | Option distribution %, participation/completion rate |
| `decision_scenario` | Workplace/story situation; learner picks a path and sees consequences | started, chosen_option, rationale_submitted, completed | Choice distribution %, completion rate, personal-feedback delivered rate |
| `spot_the_flaw` | Learner flags hidden risks or faulty assumptions in an example or draft | started, flagged_items, reason_note, completed | Flaw-flagging participation %, avg flaws identified, feedback given count |
| `compare_and_rank` | Learner ranks or picks best fit against a concrete constraint | started, ranking_or_pick, constraint_note, completed | Top-pick share %, completion rate, personal-feedback delivered rate |
| `before_after_rewrite` | Learner sharpens a rough or risky draft toward a clear goal | started, rewrite_text, submitted_for_feedback, completed | Submission rate, feedback turns per learner, completion rate |
| `tradeoff_slider_or_toggles` | Learner adjusts parameters/constraints and observes outcome shifts | started, final_settings, completed | Completion rate, final setting distribution %, personal-feedback rate |
| `copy_prompt_sandbox` | Learner copies a bracketed prompt for their own AI tool and reports back | copied_prompt, outcome_note_submitted, completed | Copy rate, external-run report-back rate, personal-feedback rate |
| `live_prompt_chat` | Embedded chat where the learner prompts directly and gets prompt feedback | prompt_sent_count, latest_prompt_or_outcome, feedback_received, completed | Active chatters %, avg prompts sent, learners receiving feedback % |
| `commitment_card` | Practical pledge naming a real-work habit/check and trigger | habit_text, trigger_text, completed | Commitment completion rate, trigger+action completeness % |

**MVP scope note:** `live_prompt_chat` is **deferred** until the LLM connection is built (it cannot work without it). `before_after_rewrite` ships in the MVP with authored feedback (a model rewrite plus a checklist the learner self-assesses against); its "feedback turns per learner" metric starts at 0 and becomes meaningful when LLM feedback arrives. Config schemas reserve a `feedback.mode` field (`authored` now, `llm` later) so content does not change when the LLM is added.

### 7.2 Deep-dive primitives (8, read-only)
All capture `viewed`, `completed`; metrics are completion rate and participation across topic screens (`debrief_and_synthesis`: session wrap-up participation).
`story_beat` (narrative episode grounding a concept) · `anatomy_breakdown` (step-by-step deconstruction of an artifact or workflow) · `mental_model_explainer` (visual + plain-language mechanics and boundaries) · `failure_mode_case` (post-mortem: how an approach fails, root cause, recovery) · `side_by_side_contrast` (closely confused concepts compared) · `guided_walkthrough` (judgment or workflow demonstrated with reasoning) · `faq_or_objection_drill` (answers to realistic pushbacks) · `debrief_and_synthesis` (rule of thumb, pitfalls, next step).

### 7.3 Per-primitive definition (required before build)
JSON config schema, attendee view, trainer view, emitted events, stored fields, authored feedback fields, computed KPIs. Schemas live in `packages/content-schema` and are shared with the conversion skill.

## 8. Per-pathway UI customization (theme tokens only)
`theme.json` in each pathway folder, validated against a fixed token schema. Tokens apply to all surfaces of that pathway, never to behaviour or layout.
- Colour: primary, accent, background, surface, text, success, warning, danger (contrast checked at build; failing themes rejected).
- Typography: font family (from an allowed list), base size scale.
- Shape and density: corner radius, spacing scale.
- Brand: logo, display name on the pathway's screens.
- Fallback to the default theme for any missing token.

## 9. Participation KPIs
Defined per primitive in 7.1 and 7.2. Common plumbing for all: connected count, started/completed counts, response timing. Trainer telemetry window shows, for the active node, the primitive's own metrics (distribution bars, completion rate, feedback-delivered rate, etc.) plus session-level continuity (participation across topic screens, wrap-up participation).

Because all telemetry is stored per person, every metric is computed directly from `responses` and `node_progress`; running aggregates are only a performance optimisation for the live trainer view.

## 10. Data model (Supabase, indicative)
`profiles(user_id, role, display_name)` · `pathways(slug, title, content_version)` · `assignments(user_id, pathway_slug)` · `sessions(id, pathway_slug, trainer_id, status, started_at, ended_at)` · `session_state(session_id, active_node_id, timer, unlocked)` · `node_progress(session_id, user_id, node_id, started, completed)` · `tallies(session_id, node_id, primitive_id, key, count, sum)` · `responses(session_id, user_id, node_id, primitive_id, event, payload, created_at)` *(all telemetry events from section 7)* · `scratchpads(session_id, user_id, body, commitments, updated_at)`.

## 11. ADDIE to app: the conversion skill
ADDIE stays independent of the app. A new repo-wide skill, **`addie-publish`** (`.claude/skills/addie-publish/SKILL.md`), converts a journey's outputs into the app's content package and adds it to the web app.

1. **Reads:** `journeys/<slug>/` (journey.yaml, blueprint, screen plan, screen files with their `interaction_type`), the shared primitive schemas, and the theme if present.
2. **Maps:** each screen becomes a node. Prose in Attendee View and the Layout and Graphics subsections of Displayed Elements becomes `nodes/<id>.html`; the Interaction subsection of Displayed Elements becomes the primitive JSON; Trainer Notes and Facilitation Cue become `nodes/<id>.trainer.html`; the screen's `interaction_type` selects a primitive and Claude fills its JSON config from the screen content (options, answer keys, authored feedback).
3. **Writes:** `apps/training/content/pathways/<slug>/` (manifest, nodes, primitives, theme) into the repo. Content is deployed by rebuilding the app (files-in-repo decision).
4. **Validates:** manifest and every primitive against the schemas; HTML sanitisation check; contrast check on the theme; every `interaction_type` must be a known primitive. Fails loudly with node and field.
5. **Gate:** refuses to publish screens that are `draft`, `changes_needed` or `stale_upstream` unless `--include-unapproved`, and reports what was skipped. Records the published rev in the manifest and `versions.jsonl`.
6. **Idempotent and diffable:** re-running updates only changed nodes; previous published state stays in git history.
7. **Hand-off to `addie-implement`:** implement calls publish as its delivery step, replacing the current `export_web.py` call.

The tracker UI (separate PRD) is unaffected; it reads journeys, not the published package.

## 12. Acceptance criteria (MVP)
1. A learner signs in by magic link and sees only their assigned pathways.
2. A trainer starts a session; an attendee joins and sees the active node within ~1 s; jumping nodes updates all attendees.
3. A poll/quiz shows live participation and an aggregated distribution to the trainer, and a reveal to attendees; each learner's telemetry is stored against them and is visible only to them, the session's trainer and admins.
3b. Deleting a learner removes their `responses`, `node_progress` and `scratchpads`.
4. Stage, notes, navigator and telemetry open as separate synced windows and as one cockpit page.
5. A reconnecting attendee returns to the current node with scratchpad intact.
6. Scratchpad exports as Markdown and PDF at session end.
7. Changing `theme.json` for a pathway restyles all its screens without code changes; an invalid or low-contrast theme fails the build.
8. A malformed content package fails validation with a clear error; scripts in HTML never execute.
9. A 100-attendee rehearsal stays within the Supabase plan limits.

## 13. Rulings and open questions

**C1 (ruled): store all telemetry per person.** Follow-ups: set a retention period (suggest 12 months after session end, configurable), show learners what is stored about them, and state in the sign-in flow that responses are visible to the trainer.

**C2 (ruled): LLM feedback comes via a server-side connection, not prioritised for MVP.** MVP uses authored feedback; `live_prompt_chat` is deferred; `before_after_rewrite` uses authored model answer plus self-assess checklist. When built: server-side function only (key never in the browser), rubric supplied by the content, usage budget and rate limit per learner, and a rule on what may be pasted.

Resolved:
- "Other backend calls" from ADDIE / results back to `addie-evaluate`: out of scope for this PRD, covered elsewhere.
- Supabase free plan is acceptable for now; revisit if limits are hit in live sessions.
- Hosting: **Vercel** (static/SSR app) plus Supabase. Content changes ship by redeploy.
- Retention: 12 months after session end, configurable. Per-learner data visible to that learner, the session's trainer, and admins.

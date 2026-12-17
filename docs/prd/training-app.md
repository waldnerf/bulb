# PRD: Training App (live delivery of learning pathways)

Status: Draft v1 (from grilling session). Two inputs are still owed by the owner and are marked **[TBD-OWNER]**: the primitive list and the per-primitive KPI list.

## 1. Purpose

A web app for delivering live, trainer-led learning sessions. Learners sign in and see the pathways assigned to them; in a live session the trainer drives while attendees follow in sync on their own device. Content is produced independently by the ADDIE workflow and handed over as a content package; the app does not depend on ADDIE internals.

**Non-goals (MVP):** self-paced mode, learner self-enrolment, per-person answer storage, AI-generated feedback, multi-language UI, EU-region or client-specific compliance, per-pathway custom code.

## 2. Decisions from discovery

| Topic | Decision |
|---|---|
| Access | Trainer/admin **assigns** pathways to users. Kept simple for MVP |
| Roles | Admin, trainer, learner |
| Sign-in | Email magic link |
| Realtime and backend | Supabase (auth, Postgres, Realtime), on the free plan if limits allow (verify current limits before committing) |
| Session mode | Live, trainer-led only |
| Join | Sign in, see assigned pathways, press **Join** on an active session. Optional short room code as fallback |
| Scale | Design for up to ~100 attendees per session |
| Content delivery | **Files in the repo**; app is rebuilt/redeployed to pick up content |
| Content format | HTML for prose, **JSON for interactive primitives** |
| Exercise feedback | Authored in the content (answer keys, explanations); no live AI |
| Learner data kept | Progress, scratchpad, commitments. Poll/quiz answers are shown aggregated and not stored per person |
| Scratchpad export | Download Markdown/PDF; also kept in the learner's account |
| Trainer screens | Separate synced windows, plus a combined cockpit page |
| UI customization | **Theme tokens only**, per pathway |
| Language | English only; UI strings centralised for later translation |
| Privacy | Minimal data, no tracking, delete on request |

## 3. Users and roles

- **Admin:** creates users, assigns pathways, manages sessions.
- **Trainer:** starts, runs and ends a live session; sees telemetry and notes.
- **Learner:** signs in, joins sessions, uses the scratchpad, exports takeaways.

## 4. Architecture

1. **Content package (input contract).** Owned by the app. ADDIE export adapts to it, never the reverse. One folder per pathway at `content/pathways/<slug>/`:
   - `manifest.json`: id, title, language, theme file, ordered **nodes** (`node_id`, title, `duration_min`, optional `group`), each referencing its HTML and primitives.
   - `nodes/<node_id>.html`: learner-facing prose (sanitised on render; scripts stripped).
   - `nodes/<node_id>.trainer.html`: speaker notes and facilitation cues, trainer windows only.
   - `primitives/<primitive_id>.json`: typed config for each interactive primitive (see 7), referenced from the node.
   - `theme.json`: per-pathway design tokens (see 8).
   Validated by a schema at build time; invalid packages fail the build.
2. **Realtime state broker (Supabase Realtime).** One channel per live session broadcasts: `active_node_id`, timer state, unlocked/revealed interactions, and trainer messages. Presence tracks who is connected. Late joiners fetch the current state on connect and then follow events.
3. **Responses.** Attendee interactions are written through a database function that updates **aggregate tallies** and sets a per-user `responded` flag for the node. Individual answer content is not retained. Row-level security restricts each user to their own rows and trainers to their own sessions.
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

## 7. Interactive primitives
Every interaction is a typed JSON primitive rendered by a templated React component; authored feedback ships inside the JSON.

| Primitive | Status |
|---|---|
| Poll / quiz (timed multiple choice or confidence check, anonymised distribution reveal) | Confirmed for MVP |
| Concept reveal, decision/spot-the-flaw, reflection/commitment, others | **[TBD-OWNER]**: list to be provided |

Each primitive definition must specify: JSON config schema, attendee view, trainer view, events emitted, tallies stored, authored feedback fields, KPIs.

## 8. Per-pathway UI customization (theme tokens only)
`theme.json` in each pathway folder, validated against a fixed token schema. Tokens apply to all surfaces of that pathway, never to behaviour or layout.
- Colour: primary, accent, background, surface, text, success, warning, danger (contrast checked at build; failing themes rejected).
- Typography: font family (from an allowed list), base size scale.
- Shape and density: corner radius, spacing scale.
- Brand: logo, display name on the pathway's screens.
- Fallback to the default theme for any missing token.

## 9. Participation KPIs
**[TBD-OWNER]**: KPIs are specific to each interactive module and will be supplied as a list. The platform provides, for every primitive, the plumbing: connected count, responded count (participation rate), aggregate tallies, timing of responses, and a confusion signal slot. Each KPI in the list must map to something computable from tallies and `responded` flags, since per-person answers are not stored. If a KPI needs per-person data, it requires revisiting the data decision.

## 10. Data model (Supabase, indicative)
`profiles(user_id, role, display_name)` · `pathways(slug, title, content_version)` · `assignments(user_id, pathway_slug)` · `sessions(id, pathway_slug, trainer_id, status, started_at, ended_at)` · `session_state(session_id, active_node_id, timer, unlocked)` · `node_progress(session_id, user_id, node_id, responded)` · `tallies(session_id, node_id, primitive_id, key, count)` · `scratchpads(session_id, user_id, body, commitments, updated_at)`.

## 11. Relationship to the ADDIE workflow
- ADDIE is independent. It produces the content package and may expose other backend-facing outputs; the app only reads the package contract in section 4.
- Today's `export_web.py` and `packages/content-schema` emit four-section screen JSON for the trainer/learner/display demo. They must be reworked to the package contract above (HTML nodes, trainer notes file, primitive JSON, theme).
- "Other backend calls" from ADDIE (mentioned in discovery) are not yet specified; see open questions.

## 12. Acceptance criteria (MVP)
1. A learner signs in by magic link and sees only their assigned pathways.
2. A trainer starts a session; an attendee joins and sees the active node within ~1 s; jumping nodes updates all attendees.
3. A poll/quiz shows live participation and an aggregated distribution to the trainer, and a reveal to attendees; no per-person answer is retained.
4. Stage, notes, navigator and telemetry open as separate synced windows and as one cockpit page.
5. A reconnecting attendee returns to the current node with scratchpad intact.
6. Scratchpad exports as Markdown and PDF at session end.
7. Changing `theme.json` for a pathway restyles all its screens without code changes; an invalid or low-contrast theme fails the build.
8. A malformed content package fails validation with a clear error; scripts in HTML never execute.
9. A 100-attendee rehearsal stays within the Supabase plan limits.

## 13. Open questions
1. Primitive list and per-primitive KPIs **[TBD-OWNER]**.
2. What are the "other backend calls" ADDIE will make, e.g. pushing metadata, reading results back into `addie-evaluate`? If results flow back, how, given answers are aggregate-only?
3. Does the Supabase free plan's pause-on-inactivity and connection limits suit real client sessions, or do we plan a paid plan from the first live run?
4. Where is the app hosted (static host plus Supabase), and who owns deployment?
5. Group/cohort assignment: needed in MVP, or user-by-user only?
6. Should sessions be scheduled in advance (calendar) or started ad hoc?

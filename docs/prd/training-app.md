# PRD: Training App (live delivery of learning pathways)

Status: Draft v4. Revised after the content package v2, the publisher and the first interactive preview were built. Rulings C1 and C2 stand (section 14). Decisions D1 to D4 are settled (section 15).

## 1. Purpose

A web app for delivering live, trainer-led learning sessions. Learners sign in and see the pathways assigned to them. In a live session the trainer drives and attendees follow in sync on their own device. Content is authored in the ADDIE pipeline and handed over as a content package. The app does not depend on ADDIE internals.

**Content-led, not exercise-led.** Most screens are explanation: text, graphics, worked examples. An interaction is a short consolidation moment, at most one per topic and about 20% of session time. The app must make hands-off screens good to read and present, not treat them as the gaps between exercises.

**Non-goals (MVP):** self-paced mode, learner self-enrolment, groups or cohorts, scheduling, LLM-generated feedback, multi-language UI, EU-region or client-specific compliance, per-pathway custom code.

## 2. Decisions

| Topic | Decision |
|---|---|
| Access | Admin or trainer assigns pathways to individual users. No groups |
| Scheduling | None. Sessions start ad hoc |
| Roles | Admin, trainer, learner |
| Sign-in | Email magic link |
| Backend | Supabase (auth, Postgres, Realtime), free plan if limits allow (verify before committing) |
| Hosting | Vercel for the app, Supabase for data. Content ships by redeploy |
| Session mode | Live, trainer-led only |
| Join | Sign in, see assigned pathways, press **Join** on a live session. Short room code as fallback |
| Scale | Up to about 100 attendees per session |
| Content format | HTML for prose, JSON for interactions and graphics |
| Graphics | **Interactive components, never SVG** (section 6) |
| Feedback | Authored in the content for MVP. LLM feedback later (C2) |
| Learner data | All telemetry per person, plus progress, scratchpad, commitments. Trainer views show aggregates by default (C1) |
| Trainer content | **Never served to learners** (section 5.3) |
| Customisation | Theme tokens only, per pathway |
| Language | English only; UI strings centralised |

## 3. Users and roles

- **Admin:** creates users, assigns pathways, manages sessions, deletes learner data on request.
- **Trainer:** starts, runs and ends a live session; sees notes, answer keys and telemetry for sessions they run.
- **Learner:** signs in, joins sessions, uses the scratchpad, exports takeaways.

## 4. Surfaces

| Surface | Audience | What it shows |
|---|---|---|
| **Learner screen** | Attendee, phone or laptop | Active screen only, full viewport, mobile first. Header (pathway, topic, screen n of N, time left), the screen, scratchpad drawer, connection status |
| **Stage display** | Projector | Same content as the learner screen at presentation size. Read-only, no scratchpad |
| **Trainer cockpit** | Trainer | Navigation panel, timer, stage preview with Previous / Next / Reveal, script, engagement KPIs, deep dive, facilitation cue |
| **Trainer windows** | Trainer | The cockpit panes as separate synced URLs: stage mirror, notes and cues, navigator, telemetry |
| **Preview** | Author, reviewer | Any screen of any package, attendee or trainer view, no session needed (built) |
| **Admin tables** | Admin | Users, assignments, sessions. Plain tables |

### 4.1 Learner screen anatomy
1. **Header (generated):** pathway, session, topic, screen n of N, time left in the topic.
2. **Attendee View (from the screen file):** headline, body, graphics, then the interaction widget if the screen has one.
3. **Footer (generated):** scratchpad toggle, connection status.

After a reveal, the interaction region shows the group result and the authored explanation. Hands-off screens have no interaction region.

### 4.2 Trainer cockpit anatomy
| Pane | Source | Behaviour |
|---|---|---|
| Navigation panel | **Generated** from node order, topic titles, minutes and `nav_label` | Sessions, topics with minutes, screens with duration; interactive screens tagged; current screen marked; click to jump; shows time spent against plan per topic |
| Timer | Generated | Screen planned vs elapsed; topic planned vs elapsed; start, pause, reset |
| Stage preview | Learner view | Mirrors the active screen. Buttons: Previous, Next, Reveal results |
| Script | Trainer Notes, Script | Timestamped cues (`[00:30] ...`); current cue highlighted from the elapsed time |
| Engagement KPIs | Computed from responses, plus the authored KPI text | Section 9 |
| Deep dive | Trainer Notes, Deep dive | Answer keys, likely questions, evidence. Trainer only |
| Facilitation cue | Facilitation Cue | One short block of what to do if the room is quiet or ahead of time |

The navigation panel is never written by hand in a screen file.

## 5. Architecture

### 5.1 Content package v2 (input contract, owned by the app)
One folder per pathway at `apps/training/content/pathways/<slug>/`. Built and validated by `scripts/publish_journey.py` and `npm run validate:content`.

| File | Content | Audience |
|---|---|---|
| `manifest.json` | schemaVersion 2, sessions, topics (id, title, minutes), ordered nodes (id, nav_label, duration, topic, `interactive`, `hasPrimitive`, interaction type) | Both |
| `nodes/<id>.html` | Attendee View, with `data-graphic` placeholders. No scripts, iframes, objects or SVG | Learner |
| `primitives/<id>.json` | Public part of an interaction: prompt, items, options, choices. No keys, feedback, `senses` or `trainer_use` | Learner |
| `graphics/<id>.json` | Graphic spec: `diagram`, `mock`, `figure_cards` | Learner |
| `theme.json` | Design tokens | Both |

Trainer notes and answer keys are not in this folder. The publisher writes them to `apps/training/content-private/<slug>/` (git-ignored): `<id>.trainer.html`, `<id>.key.json` (keys, per-item feedback, model answers) and `<id>.trainer.json` (what the interaction senses, what the trainer does). `--emit-sql` writes the same content as SQL for the `content_private` table. A deployed build has no `content-private` folder, so nothing private is bundled; the app reads it from the database instead.

Invalid packages fail the build with the screen id and field. The validator also fails if a trainer file or any answer field is found in the learner bundle.

### 5.2 Realtime broker (Supabase Realtime)
One channel per live session carries `active_node_id`, timer state, `revealed` interaction ids and trainer messages. Presence gives the connected count. A late joiner reads current state, then follows events. Latency target under 1 s.

### 5.3 Answer keys and trainer content stay off the learner's device
**Problem found in the preview (fixed, see below):** the build bundled every file, so keys (`key`, `verdict`, `why`, `model_rewrite`) and trainer HTML reach every browser. The DOM hides them, the network does not.

**Requirement:** a learner session never receives trainer HTML or answer keys before a reveal.

**Built:** the publisher splits each interaction into public, key and trainer parts. The app loads the key part only after the learner submits (or after a trainer reveal), and the trainer part only in the trainer cockpit. In local mode these come from `content-private`; with a backend, from `content_private` through `reveal_feedback`. Checked in a browser: a learner's page makes no request for trainer notes and holds no verdict text before answering.
- The publisher splits each primitive into a **public part** (prompt, items, options) and a **private part** (keys, feedback text, model answers).
- Trainer HTML and private parts are not in the learner bundle. They load into a Supabase table `content_private(pathway_slug, node_id, kind, body)` at deploy time.
- Row-level security: trainers and admins read all of it. Learners read a private part only when the session's `revealed` list contains that interaction, through a function that returns the feedback for that item only.
- For interactions scored per learner (spot the flaw, rank), the learner submits first; the function then returns feedback for that submission.

### 5.4 Responses
Every telemetry event in section 8 is stored per person in `responses` and rolled up into tallies for the live trainer view. Row-level security: a learner reads their own rows, a trainer reads rows of sessions they run, an admin deletes a learner's data on request.

### 5.5 Rendering
Learner and trainer surfaces read the same package. HTML is sanitised again on render. Graphics hydrate into `data-graphic` placeholders as React components. Interaction widgets render from the primitive JSON.

## 6. Graphics
Interactive, built from HTML and CSS, keyboard operable, with alt text from the spec. No SVG.

| Kind | Source in the screen file | Behaviour |
|---|---|---|
| `diagram` | mermaid flowchart | Click or focus a node: highlights linked nodes, shows detail or outgoing links; loops and return arrows shown |
| `mock` | screenshot-mock | Chat or document mock-up with tappable callouts that open a note |
| `figure_cards` | chart from a markdown table | Tap a card to reveal the measure and source |
| `bar_chart` | mermaid `xychart-beta` with one `bar` series | HTML bars, one button per bar; select to read the value. A chart titled “schematic” shows shape only, no numbers |
| table | markdown table | Plain HTML table |

Line series and other chart sources stop the publisher until a component exists. Reduced motion is respected. On the stage display, graphics render at presentation size without hover dependence.

## 7. Functional requirements

### 7.1 Sign-in and pathways
1. Magic-link sign-in; no passwords.
2. Home lists assigned pathways with the active session, if any.
3. Admin tables to invite users, set roles, assign pathways, start and close sessions.

### 7.2 Live session lifecycle
1. Trainer starts a session; status becomes `live`.
2. Attendees press **Join**; the learner screen shows the active node within about 1 s.
3. Trainer controls: next, previous, jump, timer start, pause, reset, reveal, end.
4. A reconnecting attendee resumes at the current node with the scratchpad intact.
5. Ending a session locks interactions and offers scratchpad export.

### 7.3 Scratchpad
Per learner and session, autosaves, holds text and commitments. Export as Markdown and PDF at any time and at session end; a copy stays in the account.

### 7.4 Preview
Any package screen opens at `/preview/<slug>/<node>` in attendee or trainer view with the generated navigation panel. Authoring and review use it; it needs no session. Access limited to trainers and admins once auth exists.

## 8. Primitives
The names are the canonical `interaction_type` values from ADDIE (`style/interactions-primitives.md`). The zod schemas in `packages/content-schema` are the contract.

### 8.1 Interactive primitives
| Primitive | Telemetry captured | Metrics for the trainer | Status |
|---|---|---|---|
| `diagnostic_poll` (true/false, rating, choice; scored or `key: none`) | started, answers, submitted | Distribution per item, submitted share | Rendered |
| `decision_scenario` (options, or several items) | started, chosen option, rationale, completed | Choice distribution, completion | Rendered |
| `spot_the_flaw` (supported/unsupported, optional confidence, omissions) | started, verdicts, confidence, omissions, completed | Share flagging each flaw, average found, confidence against accuracy | Rendered |
| `compare_and_rank` | started, pick or ranking, completed | Top-pick share, completion | Rendered |
| `before_after_rewrite` (model rewrite, self-check list) | started, rewrite text, ticked items, completed | Submission rate, checklist ticks per item | Rendered |
| `commitment_card` | habit, trigger, completed | Completion, completeness | Rendered |
| `tradeoff_slider_or_toggles` | started, final settings | Completion, setting distribution | Schema only |
| `copy_prompt_sandbox` | copied, outcome note | Copy rate, report-back rate | Schema only |
| `live_prompt_chat` | prompts sent, feedback received | Active chatters, prompts per learner | **Deferred** until the LLM connection (C2) |

Authored feedback ships with each primitive. `feedback.mode` is `authored` now and reserved for `llm` later.

### 8.2 Deep-dive screens (hands-off)
Eight types: `story_beat`, `anatomy_breakdown`, `mental_model_explainer`, `failure_mode_case`, `side_by_side_contrast`, `guided_walkthrough`, `faq_or_objection_drill`, `debrief_and_synthesis`. They have no JSON file. The type is a tag in the manifest and a template hint. Telemetry: `viewed`, and time on screen.

### 8.3 Interaction widgets replace control descriptions
The Attendee View of an interactive screen currently also describes the controls ("Button: Submit", the statements as a list). The publisher drops those lines so the widget shows once (D1, done).

## 9. Engagement KPIs
Each screen file has an Engagement KPIs block in Trainer Notes: what to watch, with a trigger and an action (for example "under 60% submitted at 2:30, say 'one more minute'").

**MVP:** the trainer pane shows the computed metrics from section 8.1 and the authored KPI text beside them. Triggers are text only.
**Later:** structured `kpis` in the interaction block (metric, threshold, time, message) so the pane highlights a trigger when it fires. Needs a convention change in `md_conventions.md`.

Common to all screens: connected count, started and completed counts, response timing, and topic-level participation. Every metric is computed from `responses` and `node_progress`; running tallies are only a speed-up for the live view.

## 10. Per-pathway theme
`theme.json` holds design tokens: colour (primary, accent, background, surface, text, success, warning, danger; contrast checked at build), typography (family from an allowed list, size scale), shape and density (radius, spacing), brand (logo, display name). Tokens never change behaviour or layout. Missing tokens fall back to the default theme. A journey may carry a `theme.json`; the publisher copies it into the package. Allowed tokens: `colors` (primary, accent, background, surface, text, success, warning, danger as 6-digit hex), `font` (geist, system or serif), `scale` (0.875 to 1.25), `radius` (0 to 16 px) and `brand` (`displayName`, `logo` as a png, jpg or webp file in the package). Unknown tokens and any text or colour pair below WCAG AA 4.5 fail `npm run validate:content`. Built and checked: applied while a pathway's screens are open, removed on leaving. The current package ships an empty theme.

## 11. Data model (Supabase, indicative)
`profiles(user_id, role, display_name)` · `pathways(slug, title, content_version)` · `assignments(user_id, pathway_slug)` · `sessions(id, pathway_slug, trainer_id, status, started_at, ended_at)` · `session_state(session_id, active_node_id, timer, revealed)` · `node_progress(session_id, user_id, node_id, viewed_at, seconds, completed)` · `responses(session_id, user_id, node_id, primitive_id, event, payload, created_at)` · `tallies(session_id, node_id, primitive_id, key, count, sum)` · `scratchpads(session_id, user_id, body, commitments, updated_at)` · `content_private(pathway_slug, node_id, kind, body)`.

## 12. ADDIE to app
Handled by `addie-publish` and `scripts/publish_journey.py` (built). It reads approved screens, writes the package in 5.1, fails loudly on unknown interaction types, unused graphics, unsafe markup and minute mismatches, and skips draft screens unless `--include-unapproved`. Changes needed by this PRD:
1. Split primitives into public and private parts (5.3).
2. Emit the private bundle for upload to `content_private`.
3. ~~Resolve D1~~ (done).
4. Add the chart component for Sessions 3 and 4.

Published today: Session 1 only (30 screens, 5 primitives, 9 graphics). Session 2 is held back by the owner.

## 13. Non-functional requirements
- Trainer action to attendee screen under about 1 s on normal broadband.
- Current desktop and mobile browsers; learner screen mobile first.
- Stage display legible on a projector: large type, high contrast.
- Keyboard operable, sufficient contrast, reduced motion respected.
- Stay within Supabase plan limits for 100 attendees; throttle telemetry updates before failing.
- Privacy: collect only the telemetry listed, no third-party tracking, per-learner delete, retention 12 months after session end (configurable), a learner can see what is stored about them.

## 14. Rulings
**C1: store all telemetry per person.** Retention 12 months after session end. Sign-in states that responses are visible to the trainer.
**C2: LLM feedback via a server-side connection, not in MVP.** When built: server function only, rubric from the content, per-learner usage cap, a rule on what may be pasted.
Also ruled: Vercel plus Supabase; Supabase free plan for now.

## 15. Decisions taken after v4
| # | Decision | Ruling |
|---|---|---|
| D1 | Attendee View of interactive screens repeated the widget as prose | **Done.** The publisher drops the control lines the widget replaces (statement lists, `Button:` lines, "After submitting" lines) and keeps the headline and framing text. It prints what it dropped on every run |
| D2 | Where private content lives | Supabase table with row-level security (5.3), not static files. Built in phase 3 |
| D3 | Structured KPI triggers | After MVP; triggers stay as text |
| D4 | Realtime sync order | Surfaces first against a local broadcast channel in one browser, then Supabase Realtime (phase 2) |

## 16. Build plan (rough, working days for one developer with Claude)
| Phase | Scope | Days |
|---|---|---|
| 0 Done | Package v2, publisher, schemas, interactive graphics, six interaction widgets, preview | n/a |
| 1 **Done** | Learner, stage and trainer cockpit on package v2 with local sync (one browser): generated navigation panel with time per topic, timer, timestamped script cues, KPI, deep dive and cue panes, connected count, start and end. The Reveal button waits for phase 3 (no responses yet). D1 done | n/a |
| 2 **Done; database tested live** | Schema, row-level security and reveal function pass 25 database tests (`npm run test:db`). The app has magic-link sign-in, role gating, session rows, a Realtime channel on `session_state`, Presence for the connected count, and reconnect by polling. Without project keys it runs in local mode. The live project is untested: it needs the migration run in the Supabase SQL editor and the anon key in the app's environment | 1 to 2 for live testing | Live check on the project (17 of 17): learner and trainer access rules, answer key only after submitting, Realtime update and presence count. Not yet tested live: the email sign-in link and the app against the project.
| 3 **Done in local mode, backend path written** | Responses captured per learner and shown live to the trainer (submitted share, option distribution); Reveal publishes the group result to learners and the stage display; private content and keys split from the learner bundle; trainer-only `senses` and `trainer_use` shown in the KPI pane. With a backend the same flow uses `responses`, `content_private` and `reveal_feedback` (untested live) | 1 for live testing |
| 4 **Part done** | Scratchpad with autosave, commitments, Markdown export and print to PDF is built (local storage, and the `scratchpads` table with a backend). Still to do: admin tables, assignments, theme tokens | 2 |
| 5 **Part done** | Accessibility pass done: axe-core reports no violations (WCAG 2.1 AA and best practice) on the home, learner, stage, trainer, preview and notes screens, including the poll, spot-the-flaw, rewrite, diagram and mock screens. Still to do: the two unused interaction types (`tradeoff_slider_or_toggles`, `copy_prompt_sandbox`; no screen uses them yet) and the 100-attendee rehearsal, which needs the backend | 1 |

## 17. Acceptance criteria (MVP)
1. A learner signs in by magic link and sees only assigned pathways.
2. A trainer starts a session; an attendee joins and sees the active screen within about 1 s; jumps update everyone.
3. A poll shows live participation and distribution to the trainer and a result to attendees after reveal. Each learner's data is visible only to them, the session's trainer and admins. Deleting a learner removes their `responses`, `node_progress` and `scratchpads`.
4. **No trainer HTML and no answer key is present in the learner bundle or network traffic before a reveal.**
5. The navigation panel is generated from the package; adding a screen to the package adds it to the panel with no other edit.
6. Stage, notes, navigator and telemetry open as synced windows and as one cockpit page.
7. A reconnecting attendee returns to the current screen with the scratchpad intact.
8. Every graphic is operable by keyboard and has alt text; none is SVG.
9. Scratchpad exports as Markdown and PDF.
10. A change to `theme.json` restyles all screens of the pathway; a low-contrast theme fails the build.
11. A malformed package fails validation with the screen id; scripts in HTML never run.
12. A 100-attendee rehearsal stays within plan limits.

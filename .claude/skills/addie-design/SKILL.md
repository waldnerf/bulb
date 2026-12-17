---
name: addie-design
description: Execute Tier 2 (Design) of ADDIE using Backward Design — research first (map needs to core topics, themes, skills and frameworks), then decide course structure one input at a time (session count and budgets, titles and order, formats, session goals, activities and media, assessment plan, topics with topic_duration_min; no screens yet), handle multi-format comments & late feedback, and sync Excel + version history.
---

# addie-design

Use this skill to design the course structure (`addie/02_design_options.md` and `addie/02_blueprint.xlsx`) without defining screens. **Objective of this step:** map clear learning objectives, lesson structure, activities and media choices; set the overall course structure (session count, titles, logical order, format as a hands-on / hands-off split from the primitives chosen), session-level learning goals and the assessment plan.

## Working Style (Research First, Then a Full Recommendation)
- **Research before any recommendation:** run the Design research phase below and write the brief first.
- **Recommend, then react:** present a complete, concrete structure grounded in the brief and the approved analysis so the user can judge the sessions as a whole. Never a questionnaire for details you can recommend.
- **Changes one at a time:** apply reactions individually and restate only what changed.
- **Skip what is settled:** confirm already-settled items in one line instead of re-asking.
- **Structure stays on the backend:** snapshots, cascades and `versions.jsonl` run quietly through the scripts.
- **Log feedback in the flow:** pushback, tweaks and late feedback go straight to `reviews/comments.jsonl` (`--add-comment` with `--level`, `--target-id`, `--target-rev`, `--format`, `--late` when revising reviewed/approved work).
- **No pacing cages:** breaks and active ratio are optional/informational hints.
- **Content-led by default (`delivery_style` in `journey.yaml`; see `style/learning_principles.md`, section 5):** most minutes are hands-off teaching of specific content. Interactions are dedicated consolidation moments after teaching, at most one per topic, and most topics have none. Never add an interaction to reach a ratio. Only a journey the owner clearly states is exercise-led may be mostly interactive.
- **Self-contained blueprint:** the blueprint must carry everything `addie-develop` needs: each fact with its source (from `kb/`), definitions, examples, worked examples with exact prompts, and for every interaction its items, answer key and what it senses. `addie-develop` uses only this table and does not look for other content.
- **Crafting standard:** write every topic with the six steps, teaching moves, consolidation rules and six gates in `references/topic_crafting.md`. Run the `learner-panel` agent on each rewritten session and log its output to `reviews/panel_runs.jsonl`; run `scripts/validate_journey.py` for the voice, density and interaction gates.
- **Fluff test:** every segment must teach something nameable; cut openers, generic wrap-ups and repeated exercises.

## Core Rules
- **Backward Design:** start from the approved analysis (objectives, hypotheses), define **new skills** and **learning outcomes** with the assessment evidence for each, then session goals, then topics (`topic_id`, `topic_name`, `core_content`, `topic_duration_min`).
- **Session count and budgets are decided here**, not at init. `journey.yaml` `sessions` may be empty or provisional until this step; this skill writes the confirmed sessions to `journey.yaml` (snapshotting the old file and bumping `rev`) and to the blueprint.
- **Design ends at the table.** The approved blueprint table (`02_blueprint.xlsx`, shown as `02_session_walkthrough.md`) is the whole Design output: per topic the objective, need served, the teaching segments with their numbered, tagged units (facts, sources, definitions, constructed examples, exact prompts) and the interactions with items, key and what each senses; plus the gates and the learner-panel review. Develop builds the screens and the word-for-word content from it and does no research, so the table must be sufficient on its own.
- **No screens at Design:** never create screen lists, IDs or durations. Screens belong to `addie-develop`.
- **Per-session budget:** every session has its own `session_budget_min`. Report `sum(topic_duration_min)` vs. budget per session.
- **Break is a suggestion;** active ratio is informational only.
- **KB is optional support;** blend with original instructional design.
- **Comments & late feedback:** read open comments at `design`, `design_option`, `session`, `topic`; if feedback arrives after approval or development, stamp `timing: "late_feedback"` and cascade `stale_upstream` to Tier 3/4.

## Phase A — Design Research (always first)
Use WebSearch (load via ToolSearch if deferred). Aim for 4-7 focused searches, then write a **Design Research Brief** at the top of `addie/02_design_options.md`:
1. **Needs to core topics:** map each approved need (HN) to the core topics, themes, skills and capabilities the field says are needed, including established frameworks and standards learners should be familiar with.
2. **Structure evidence:** what works for this kind of audience and subject: session length and count, spacing, mix of formats (hands-on versus hands-off, from primitives), hands-on and media choices, how comparable programmes are structured.
3. **Assessment evidence:** how this subject's skills and confidence are assessed (formative checks, performance tasks, self-rating and calibration, delayed transfer measures).
Brief format: a table `Need -> core topics / themes -> skills & capabilities -> frameworks to know -> so what for structure`, then 5-8 findings each with a so-what for structure, formats, activities or assessment, then caveats and sources (one line each). Synthesise; do not list sources.

## Phase B — Recommendation First, Then Reactions
Do not interrogate the user for structural inputs: they cannot judge a session in the abstract. After Phase A, present **one complete recommended course structure** and let the user react.
1. **Write `## Course Structure Variants` in `addie/02_design_options.md` and present the same content in chat: three distinct variants** (different bundling or ordering logic, same objectives and content), each with, per session: `session_id` and **title**, **learning goal** (observable), **topics taught** (the actual content: concepts, terms, techniques, not primitives), and **skills developed**; plus one line of strength and risk per variant and a recommended variant with the reasons and the evidence it rests on. At this stage do NOT give primitives, minutes, a hands-on / hands-off split or the assessment plan. Where `journey.yaml` has no sessions, vary or recommend session count from the research; where the owner already fixed count and budgets, use them. Base everything on the approved analysis and the brief.
2. **Then invite reactions in plain text** (what to keep, change, merge, split, add or drop). Use AskUserQuestion only for a genuine fork the user must choose between, never for details the recommendation can settle.
3. **Apply reactions one change at a time,** logging each as a comment (`--add-comment --level design_option` or `topic`/`session`), and restate only the changed parts.
4. Once a variant is chosen (or mixed), refine it in order, each time recommending first and reacting: (a) primitives per topic with the hands-on / hands-off split, `hands_on_type` and media; (b) the assessment plan (per objective: evidence, when, who sees it; self-ratings; delayed follow-up); (c) topics with `topic_duration_min`. Then write the blueprint (see Execution Steps) and ask for review.

## Phase C — Session Content Method (required for every session, in order)
Run these seven steps for each session. Stop after each step, show the result in chat and wait for the owner's go. Never draft or reorder a session's content before steps 1 to 3 exist as files.
1. **Objectives, terms, skills, then the concept map** (`addie/02_concept_map_<session>.md`). First read the knowledge base and its frameworks (for example `kb/frameworks_and_assessment.md`). Write the arc in one line. Then list the session objectives, and for each the terms to define and use, the terms to recognise only, the observable skills, and the framework element it serves. Then map the ideas and what each depends on, tagging each to an objective. An idea with no objective is cut or becomes a deep dive. The map sets dependencies only, never the teaching order.
2. **Benchmark** (`kb/`): how comparable courses teach the same ideas, with sources.
3. **Evidence** (`kb/`): trace each fact to a source; list what is missing and search for it.
4. **Sequencing and angle** (`addie/02_sequencing_<session>.md`, `addie/02_angle_<session>.md`): two or three orders with a recommendation, and the story that carries them. Run the `storyteller` agent to research hooks and propose three angles with a hook and a link for each topic. The owner picks the order and the angle.
5. **Draft** (`addie/02_narrative_<session>.md`) in the voice file's style, then the voice, fluff, coverage and density checks, then the simulated audience read (`learner-panel`).
6. **Owner's opinion** in chat, one question at a time, then revise.
7. **Visuals**, after the draft is agreed and before screens: mark each idea that is easier to see than to read, propose the visual (what it must make clear, what the learner does with it, why a visual beats text, interactive graph, never SVG), check it against the voice file, accessibility and what the app can show, list what must be built, and bring the set to the owner.
Every draft file starts with a status line naming the steps done, for example `Method: steps 1-3 done; 4-7 pending`. A draft without that line, or one that skips a step, is not reviewable.

## Execution Steps
1. Read `./style/learning_principles.md`, `journey.yaml`, `addie/01_analysis.md` (check its `Status:`; proceed when `in_review` or `approved`, otherwise stop and say so), `style/voice_and_style.md`, optional `kb/`, existing `addie/02_blueprint.xlsx`, and `reviews/comments.jsonl`.
2. Run **Phase A** and write the brief.
3. Run **Phase B**: present the recommended structure first; offer 2-3 distinct options in `02_design_options.md` only when the user asks for options.
4. **Version snapshot before changes:** snapshot an existing `02_blueprint.xlsx` into `history/blueprint/` and record it in `versions.jsonl`; likewise `journey.yaml` when sessions change.
5. **Write/update `addie/02_blueprint.xlsx`** with columns: `session_id`, `session_title`, `session_format`, `session_goal`, `session_budget_min`, `suggested_break_min`, `session_rev`, `new_skills`, `learning_outcomes`, `assessment_plan`, `topic_id`, `topic_name`, `core_content`, `hands_on_type`, `media`, `topic_duration_min`, `topic_rev`, `status`, `reviewer_notes`, and the primitive columns `row_type` (`topic` or `primitive`), `parent_topic_id`, `primitive`, `primitive_mode` (`hands_on` for interactive primitives, `hands_off` for deep-dive ones), `primitive_duration_min`, `primitive_purpose`. Write one topic row per topic and one child row per primitive (ids like `S1.T1` and `S1.T1.P1`), using only primitives that exist in `style/interactions-primitives.md`; `topic_duration_min` must equal the sum of its primitive minutes and each session must total its `session_budget_min` (the validator warns otherwise). Add a Summary/Check block with `sum(topic_duration_min)` vs. `session_budget_min` and the reported active ratio (informational). Write confirmed sessions to `journey.yaml`.
6. **Cascade upstream changes:** `python3 scripts/sync_addie.py --journey ./journeys/<slug> --cascade-from design`.
7. **KB coverage view (for the tracker):** when the knowledge base is built or refined, also write `kb/coverage.yaml` (the source of truth; run `python3 scripts/render_kb_coverage.py --journey ./journeys/<slug>` to regenerate sections 2 and 3 of `kb/relevance_and_gaps.md`, the readable twin). Add `status` (open / partly closed / closed) and `progress` to each gap, plus `summary` and `scan_log`. Schema: `roles` (code to name), `sessions.<Sn>` with `title`, `note` (the session's kb file), `topics` (`name`, `relevance` H/M/L per role code, `priority` Core/Standard/Light/Unplanned, `why`) and `readiness` rows (`topic`, `facts`, `evidence`, `examples`, `currency`, `company_fit`, `assessment` each `full|partial|missing|na`, `gap`); `cross_cutting_readiness` (same row shape); `gaps` (`id`, `sessions`, `gap`, `impact`, `close`, `owner`, `design_changing`); `confidence` (`question`, `level`, `basis`). The tracker's **KB coverage** tab reads it for a per-session drill-down; the readiness % uses facts, evidence, currency and company fit only. Refresh it whenever gaps close or relevance judgments change.
8. Summarize the structure, durations vs. budgets and any cascaded items. Set the Design `Status:` line (`draft` / `in_review`); only the process owner approves (Gate 2).

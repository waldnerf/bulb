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
- **Research the audience's needs first, then the content:** Use WebSearch (load it via ToolSearch if deferred) in two ordered phases before drafting.
  1. **Audience needs & challenges (always first), organised by ROLE, not industry:** define the audience as role families (what people do all day: e.g. customer-facing, administrative/operations, case or document processing, analyst/specialist, team lead) and research each role family across industries. Industry (`industry_overlay`) is only a context overlay for constraints such as regulation or data sensitivity; never the main lens. Look for what these roles actually struggle with and need: surveys, field experiments and studies on those roles, barriers to adoption, confidence and trust issues, risky behaviours, workload and job concerns, what good training did for people like them. Run several focused searches (aim for 4-6), one per audience segment or concern. Record each finding as a numbered need (N1, N2...) with source, strength of evidence and the segment it affects. State plainly where role-specific evidence is missing (do not stretch executive or vendor surveys to cover frontline staff) and propose how the journey itself will validate it (for example a pre-session needs poll).
  2. **Content, frameworks and constraints (second):** established frameworks and standards for the subject, relevant regulation or sector guidance, and typical use cases. Aim for 3-5 searches.
  Prefer official and primary sources, note source date and type (primary, consultancy, vendor, opinion), flag disagreement and anything unverified, and cite links in the analysis. Skip research only if the user explicitly says so or the network is unavailable (say so).
- **Hypotheses, not summaries:** the analysis is a register of falsifiable hypotheses for needs, topics/skills and bundling, each with a so-what and a test.
- **Synthesize; never regurgitate:** A list of findings, topics or sources is not analysis. Every finding must carry a **so what**: what it means for (a) design (session shape, practice type, sequencing, tone), (b) content (what to include, what to leave out, how deep, how terms are introduced), and (c) how success is measured. Cluster findings across roles into a handful of **insights** (patterns, tensions, surprises) and state the so-what for each. Where evidence conflicts or is weak, say what you will design for anyway and how the journey will test it. Summarise sources in one line each in an appendix; the body argues from insights, not from citations.
- **Objectives come from hypotheses:** Every objective must name the hypotheses it rests on, and every hypothesis must change something in the design or content (otherwise cut it).
- **Content-led, not story-led:** Analysis identifies the core topics, groups them into meaningful sessions, and states objectives. Narrative or story arcs are a Design decision and do not belong in `01_analysis.md`.
- **Knowledge Base is optional inspiration:** Treat `kb/` files, links, or notes as one helpful source of ideas/facts alongside your own reasoning and user context — never restrict the journey solely to `kb/`.
- **Universal comments:** Read `reviews/comments.jsonl` for open comments (`status == "open"`) at `level` in `{"journey", "analysis"}` (or late feedback targeting `01_analysis`).
- **Versioning & late feedback:** Before overwriting an existing `addie/01_analysis.md`, snapshot the previous version into `history/01_analysis/v<N>.md`, append an entry to `versions.jsonl`, and if prior approvals/downstream work exist, mark impacted items appropriately (`late_feedback` / `stale_upstream`).

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, existing `addie/01_analysis.md` (if present), any files inside `kb/`, and `reviews/comments.jsonl`.
2. If `addie/01_analysis.md` already exists and has content:
   - Snapshot it to `history/01_analysis/` with its next version (`v1`, `v2`, ...) and compute its SHA-256 hash.
   - If the update was triggered by feedback after initial drafting/approval, tag relevant comments with `timing: "late_feedback"` (if not already set) and record a concise resolution note.
3. **Frame, research, then write the analysis as a hypothesis register.** Act as a top boutique learning-content studio and run this brief, filling the placeholders from `journey.yaml` and the user's inputs:
   > "You are a top boutique of learning content creation. You need to create a learning plan on {topic} for {audience}. Scan the literature to create a series of hypotheses to drive content creation: in terms of needs, key topics and skills to learn, and how to bundle them."

   Run the research phases from Ground Rules, then synthesize into hypotheses (not summaries). Ask at most one clarifying question first, and only if essential. Write/update `addie/01_analysis.md` in clean Markdown covering:
   - **Target Audience & Context:** who, role families, starting comfort, constraints, non-goals; industry only as an overlay.
   - **Target Learner Persona (Review Lens):** the **whole audience** as role-family rows (core tasks and use cases, where the subject helps, where it is risky, main need or worry, evidence strength). Never one narrow archetype.
   - **Hypothesis Register** in three groups, each hypothesis in one row with: ID, the hypothesis (a falsifiable statement), evidence and confidence (strong / indicative / assumed, with a one-line cited source), **so what** (design implication; content implication: include / leave out / depth), and **how the journey will test it**:
     1. **Needs (HN1...):** each phrased as **"The audience needs to …"** followed by a verb the training can change (understand, decide, check, write, apply, feel able to). Keep only needs that **training can actually deliver** (knowledge, skills, judgment, confidence). Conditions outside training (company policy, tool access, manager culture, job security, incentives) are not needs: list them in one line as "Assumed enablers (outside training)" and do not design for them.
     2. **Key topics & skills (HT1...):** what to learn (knowledge, skills, judgment, confidence), why it matters for those needs, and what to leave out.
     3. **Bundling (HB1...):** how to group and sequence topics into sessions and why (dependencies, cognitive load, practice cycles, where confidence is built), with session budgets.
   - **Objectives & How We Reach Them:** 4-7 observable objectives, each naming the hypotheses it rests on, how we reach it, and the evidence it worked.
   - **Session Grouping (proposal for `addie-design`):** sessions with rationale (from the HB hypotheses), topics (typed foundation / applied / judgment), and rough minute shares against `session_budget_min`.
   - **Design Handoff (format required by `addie-design`):** for each session: `session_id`, `session_budget_min`, `suggested_break_min`, `new_skills`, `learning_outcomes` (observable), and its topics with `topic_name`, `core_content`, a suggested `hands_on_type` (one of `diagnostic_poll`, `decision_scenario`, `spot_the_flaw`, `compare_and_rank`, `before_after_rewrite`, `tradeoff_slider_or_toggles`, `copy_prompt_sandbox`, `live_prompt_chat`, `commitment_card`, `none`; `live_prompt_chat` is deferred in the app MVP) and a suggested `topic_duration_min` that sums to the session budget. These are suggestions for design to confirm; no screens and no story arc here.
   - **Evidence & Sources (appendix):** one line per source with date, type, caveat; evidence gaps.
4. Append version metadata to `versions.jsonl` and run `python3 scripts/validate_journey.py --journey ./journeys/<slug> --tier 1` if available.
5. Run a light sanity check: does the persona table cover every real use case and segment (nothing excluded), and is it concrete enough that a reviewer could answer credibility, clarity & load, and action & feedback questions against it? Is every hypothesis falsifiable, with a concrete design and content so-what and a way to test it? Does every objective trace to hypotheses, a topic and evidence, and every need hypothesis to an objective (or a stated reason for parking it)? Are sources linked and caveated? Tighten if not.
6. Present a concise summary of `01_analysis.md` (hypotheses, objectives, session grouping) and any comments addressed. Do **not** list open questions in the file or the summary. Instead, after presenting the first scan, ask the **follow-up question(s) the scan could not answer** with AskUserQuestion, starting with what success looks like to the sponsor (options such as confidence, adoption, time saved, fewer incidents; multi-select). Fold the answers into the hypotheses and objectives (as a revision, snapshotted) and log them as comments. Then prompt for review before `addie-design`.

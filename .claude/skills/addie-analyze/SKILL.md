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
- **Research first, then hypothesize:** Before drafting, run a proper web search pass (WebSearch; load it via ToolSearch if deferred): established frameworks and standards for the subject, relevant regulation or sector guidance, typical use cases for this audience's roles, and evidence on adoption barriers and what makes training work. Run several focused searches (aim for 5-8), prefer official and primary sources, note source date and type (primary, consultancy, vendor, opinion), flag disagreement between sources and anything unverified. Cite sources as links in the analysis. Skip only if the user explicitly says not to research or the network is unavailable (say so).
- **Content-led, not story-led:** Analysis identifies the core topics, groups them into meaningful sessions, and states objectives. Narrative or story arcs are a Design decision and do not belong in `01_analysis.md`.
- **Knowledge Base is optional inspiration:** Treat `kb/` files, links, or notes as one helpful source of ideas/facts alongside your own reasoning and user context — never restrict the journey solely to `kb/`.
- **Universal comments:** Read `reviews/comments.jsonl` for open comments (`status == "open"`) at `level` in `{"journey", "analysis"}` (or late feedback targeting `01_analysis`).
- **Versioning & late feedback:** Before overwriting an existing `addie/01_analysis.md`, snapshot the previous version into `history/01_analysis/v<N>.md`, append an entry to `versions.jsonl`, and if prior approvals/downstream work exist, mark impacted items appropriately (`late_feedback` / `stale_upstream`).

## Execution Steps
1. Read `./style/learning_principles.md` (shared workspace principles), `journey.yaml`, existing `addie/01_analysis.md` (if present), any files inside `kb/`, and `reviews/comments.jsonl`.
2. If `addie/01_analysis.md` already exists and has content:
   - Snapshot it to `history/01_analysis/` with its next version (`v1`, `v2`, ...) and compute its SHA-256 hash.
   - If the update was triggered by feedback after initial drafting/approval, tag relevant comments with `timing: "late_feedback"` (if not already set) and record a concise resolution note.
3. **Research** (see Ground Rules), then draft the analysis as a hypothesis from `journey.yaml`, the research, `kb/` notes and context already given (ask at most one clarifying question first, and only if essential). Write/update `addie/01_analysis.md` in clean, human-readable Markdown covering:
   - **Target Audience & Context** (roles, starting comfort, practical realities, non-goals)
   - **Target Learner Persona (Review Lens):** Describe the **whole audience**, not one archetype. A narrow persona must never exclude learners. Give a compact table of 3-5 audience segments (segment, typical day-to-day use cases for the subject, starting comfort, what they care about, likely friction & blind spots) plus 2-3 lines on what all segments share and where they differ most. Use cases must be concrete tasks learners actually do, so later review passes can test credibility against any of them. Format:
     ```
     ## Target Learner Persona (Review Lens)
     | Segment | Typical use cases | Starting comfort | What matters most | Likely friction & blind spots |
     ...
     **Shared across segments:** ...  **Biggest differences:** ...
     ```
   - **Objectives & How We Reach Them:** 4-7 observable overall objectives (what a learner can do, with the evidence that shows it), and for each the approach (which topics, what kind of practice/hands-on) and how we know it worked. Keep objectives about capability and confidence, not coverage.
   - **Core Topics & Grouping into Sessions:** list the core topics the subject requires (including foundational vocabulary and context, not only applied skills), mark each as foundation / applied / judgment, then group them into meaningful sessions with a one-line rationale per grouping and a rough minute share against `session_budget_min`. This is a proposal for `addie-design` to refine into topics with `topic_duration_min`; it is not a screen plan.
   - **Evidence & Sources:** linked sources with date and type, the key takeaways used, and caveats (disagreements, gaps, unverified items).
   - **Open Questions & Decisions Needed**
4. Append version metadata to `versions.jsonl` and run `python3 scripts/validate_journey.py --journey ./journeys/<slug> --tier 1` if available.
5. Run a light sanity check: does the persona table cover every real use case and segment (nothing excluded), and is it concrete enough that a reviewer could answer credibility, clarity & load, and action & feedback questions against it? Does every objective trace to a topic and every topic to an objective? Are sources linked and caveated? Tighten if not.
6. Present a concise summary of `01_analysis.md`, any comments addressed, and prompt for review before `addie-design`.

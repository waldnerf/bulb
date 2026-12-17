# Content method: document formats

One file per step and session. Each file is Markdown with a short front matter, fixed sections and fixed table columns, so a person can review it and a script can read it later. Files live in `journeys/<slug>/`. Replace `<s>` with the session key (for example `s1`).

## Front matter (every file)

```yaml
---
session: S1
step: 1                      # 1 to 8
step_name: objectives-and-concept-map
rev: v1
status: draft                # draft | in_review | approved | stale
method_done: "steps 1-2"     # what has been completed for this session
inputs:                      # files read to produce this one
  - kb/frameworks_and_assessment.md
lineage:                     # hashes of those inputs when this file was written; stamped by scripts/check_lineage.py --stamp
  kb/frameworks_and_assessment.md: 3fa9c1d20b77
updated: 2026-12-17
---
```

## Common rules

- **Sections are fixed.** A file with a missing section is not reviewable.
- **Decisions and open points:** every file ends with `## Decisions` (date, question, options, choice, consequence) and `## Open points for the owner`. A decision is written down when the owner makes it, not left in chat.
- **Sources:** every claim cites a link, a date and a type (primary, official, vendor, secondary, preprint, blog). The column "page opened" says yes or no. Only "yes" is quote-ready.
- **Versioning:** before a file is rewritten, snapshot it with `scripts/sync_addie.py` into `history/<step_name>/` and log it in `versions.jsonl`.
- **Review:** the owner's comments go to `reviews/comments.jsonl` with `--level session`, `--target-id <file stem>`, and `--late` if the step was approved. A stale upstream file marks every later file `stale`.
- **Lineage:** a file is stale when an upstream file in `inputs` changed after it was stamped. Regenerate it, then stamp. The chain is concept map idea, page-list line, screen file, blueprint row.
- **Language:** plain, short sentences, in the voice file's rules. Tables keep a cell to one idea.

## Step formats

### 1. Objectives, terms, skills and concept map
File: `addie/02_concept_map_<s>.md`
Sections: The arc (one line) · Decisions from the owner · Objectives table · Ideas table · What the map shows · Decisions · Open points
- **Objectives table:** Objective | Define and use | Recognise only | Skills (observable) | Framework anchor
- **Ideas table:** Idea | Plain definition | Depends on | Objective | Role (target, enabling, recognise, deep dive) | Layer | Found in
- Rule: every idea serves an objective, or it is cut or a deep dive.

### 2. Benchmark
File: `kb/benchmark_<s>.md`
Sections: Questions asked · Courses table · Patterns · So what for the design · Gaps · Sources · Decisions · Open points
- **Questions asked:** the specific questions the benchmark answers (how courses open, order the foundations, handle concerns).
- **Courses table:** Course | Provider | Where the topic sits | Order observed | What it does that is distinctive | Page opened (yes/no) | Link and date
- Rule: at least three syllabi opened, or the result is labelled "summaries only".

### 3. Evidence
File: `kb/evidence_<s>.md`
Sections: Evidence table · Missing · Decisions · Open points
- **Evidence table:** Idea | Claim in plain words | Source link | Date | Type | Page opened | Quote-ready | Confidence (strong, indicative, assumed) | Caveat
- **Opening pages:** fetch with `python3 -I scripts/fetch_pages.py <empty dir outside the repo> <urls.txt>`. A page counts as opened only if it returned text. Script-only pages and 403s are not opened. The fetch tool inside subagents can fail on DNS even when the shell works, so fetch from the shell.
- **Missing:** each idea with no source, and what search will close it. Ideas that are the course's own framing are labelled "course reading".

### 4. Sequencing and angle
Files: `addie/02_sequencing_<s>.md` and `addie/02_angle_<s>.md`
- **Sequencing sections:** Options (two or three orders) · Recommendation · Time table · Decisions · Open points
  - **Options table:** Option | Order of ideas | Why this order | Minutes by part | Risk
  - **Time table:** Part | Objective | Minutes | Hands-on or hands-off (informational)
- **Angle sections** (written by the `storyteller` agent): Through-line options · Three angles · Topic hooks and links · Gaps in the map · Sources · Decisions · Open points
  - **Angles table:** Angle | Hook (in the voice) | Fits | Misses | Evidence | Risk | How the session returns to it
  - **Topic hooks table:** Topic | How it opens | Question it raises | Link from the previous topic

### 5. Narrative with a page list, and checks
Files: `addie/02_narrative_<s>.md` and `addie/02_narrative_<s>_checks.md`
- **Narrative sections:** The arc (one line) · Minutes · Interactions table · one block per part (`## Part N. <part name> (<minutes> min, objective)`) · Decisions · Open points
- **Each part block:** a short story paragraph (what the part does, how it links in from the previous part and out to the next) and a **Page list** table. Then, per part, the fields the page list cannot hold: discovery moment, what the interaction senses, trainer note, deep dive, source tags.
- **Page list table, one line per future page, in order:** Page | Exact title | Nav label (40 characters at most) | The one idea | Form | Min | Sources
  - **Exact title:** the page's final title. The screen file uses it as its heading, word for word. A title states the message and follows the voice file. A change to a title starts here, and the screen follows.
  - **Form:** `text`, `table`, `cards`, `diagram`, `chart`, `chat example`, `token view`, `context window`, or the interaction type (`diagnostic_poll`, `spot_the_flaw`, `compare_and_rank` and so on).
  - **Sources:** the source tags the page rests on, or `course reading`, `constructed`, `design decision`.
  - The minutes of a part's pages sum to the part's minutes. The parts sum to the session budget.
- **Checks sections:** Voice · Fluff · Coverage (every idea in the map on a page, or marked left out) · One idea per page · Density (ideas per minute) · Interaction share · Simulated audience read (`learner-panel` table and JSON) · Shortfalls
- Rule: the draft opens with the front matter's `method_done` line. The page list is a gate: no screen is written until the owner approves it.

### 6. Owner's opinion
Files: `addie/02_decisions_<s>.md` and entries in `reviews/comments.jsonl`
- **Decision log table:** Date | Step | Question | Options | Decision | Consequence | Files changed
- Rule: every owner choice in chat is added here the same day. The comments file keeps free-form notes; the decision log keeps choices.

### 7. Visuals
File: `addie/02_visuals_<s>.md`
Sections: Visual list · What must be built · Decisions · Open points
- **Visual list:** Page (exact title) | Idea | Visual | What it must make clear | What the learner does with it | Interactive type (chart, diagram, step-through, explorer; never SVG alone) | Voice and accessibility check | App support (exists, to build) | Topic

### 8. Blueprint update
File: `addie/02_blueprint.xlsx` (Session rows), with the old version in `history/blueprint/`
- Rewrite the Session rows from the approved page list: one topic row per part and one primitive row per page, same order and minutes, plus outcomes. Run `scripts/sync_addie.py --cascade-from design`. The owner re-approves the session rows (Gate 2) before develop starts.

## What the tracker should show (not built yet)

A "Method" view per session: the eight steps as rows, each with its file, status, revision, last update, open points and decisions count. A file opens in a viewer. Stale files are flagged.

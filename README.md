# Bulb

Multi-surface learning system: trainers run upskilling sessions for different learner types, across multiple learning pathways (journeys) in one repo.

## Layout

| Path | Purpose |
|---|---|
| `.claude/skills/` | ADDIE skills, repo-wide (run Claude Code from the repo root) |
| `scripts/` | `sync_addie.py`, `validate_journey.py`, `export_web.py`, `init_ui.py` |
| `style/` | Shared learning principles and interaction primitives |
| `journeys/<slug>/` | One authoring workspace per pathway: analysis, blueprint, screens, reviews, history, and a generated local `tracker/` |
| `apps/training/` | Training web app (trainer, learner, display surfaces); published pathways live in `apps/training/content/pathways/<slug>/`, written only by `addie-publish` |
| `packages/content-schema/` | Zod `JourneySchema`: contract between the skills and the apps |
| `docs/prd/` | Product requirement docs, one per product |

## ADDIE flow

`init-addie-journey` → `addie-analyze` → `addie-design` → `addie-develop` → `addie-implement` → `addie-evaluate`.
Each journey is self-contained under `journeys/<slug>/`. `init-addie-journey` copies its tracker template (a single HTML page plus a tiny local server) into `journeys/<slug>/tracker/`; run `python3 journeys/<slug>/tracker/serve.py`.
Original kit notes: `docs/addie-kit-readme.md`.

## Training app surfaces

Each screen has four sections mapped to surfaces:

- `/trainer/:slug`: all four sections, plus budget vs. planned minutes
- `/learner/:slug`: *Attendee View* (mobile-first)
- `/display/:slug`: *Displayed Elements* (projector, arrow keys)

*Trainer Notes* and *Facilitation Cue* appear only on the trainer surface.

## Develop

    npm install
    npm run build -w @bulb/content-schema   # once, for types
    npm run export:content                  # legacy demo export -> apps/training/content/pathways/
    npm run dev
    npm run validate:content
    npm run typecheck

Python deps: `pyyaml`, `openpyxl`. API keys go in `.env` (see `.env.example`), never in the apps.

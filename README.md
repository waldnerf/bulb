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
Each journey is self-contained under `journeys/<slug>/`. `init-addie-journey` copies its tracker template (a single HTML page plus a tiny local server) into `journeys/<slug>/tracker/`; run `python3 journeys/<slug>/tracker/serve.py`. The tracker shows every journey under `journeys/`: an overview of all projects, the five ADDIE phases per project, and, per phase, the elements that stage records, each with a Validate action for the owner.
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

## Deploy the training app on Vercel

1. In Vercel choose Add New, Project, import `waldnerf/bulb`, and set the production branch.
2. Leave the root directory as the repository root. `vercel.json` sets the install, build and output.
3. Under Environment Variables add `VITE_SUPABASE_URL` (the project URL) and `VITE_SUPABASE_ANON_KEY` (the `sb_publishable_` key). Never add the secret key.
4. Open access is the default: visitors get an anonymous account and no sign-in page. In Supabase switch on Authentication, Sign In / Providers, Allow anonymous sign-ins, and run `supabase/open_access.sql` once. To require email sign-in instead, set `VITE_REQUIRE_SIGNIN=true` and re-run `supabase/setup.sql`.
5. Deploy. Then put the deployed address in Supabase, Authentication, URL configuration: the Site URL, plus the same address followed by `/**` in the redirect URLs.

The build runs without the private folder, so the deployed bundle holds no trainer notes or answer keys. Those live in the database table `content_private`.

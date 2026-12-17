# Bulb

Multi-surface learning system for trainers running upskilling sessions for different learner types.

## Layout

| Path | Purpose |
|---|---|
| `pipeline/` | ADDIE Claude skills + Python scripts (producer); run Claude Code from here |
| `packages/content-schema/` | Zod `JourneySchema` = contract between pipeline and UI |
| `content/journeys/` | Exported journey JSON (`npm run export:content`) |
| `apps/web/` | React + Vite web app with three surfaces |

## Surfaces

Each ADDIE screen file has four sections, mapped to surfaces:

- `/trainer/:slug` – all four, plus budget vs. planned minutes
- `/learner/:slug` – *Attendee View* (mobile-first)
- `/display/:slug` – *Displayed Elements* (projector, arrow keys)

*Trainer Notes* and *Facilitation Cue* appear only on the trainer surface.

## Develop

    npm install
    npm run build -w @bulb/content-schema   # once, for types
    npm run dev
    npm run export:content      # pipeline journeys -> content/journeys/
    npm run validate:content
    npm run typecheck

# Bulb

Multi-surface learning system for trainers running upskilling sessions for different learner types.

## Layout

| Path | Purpose |
|---|---|
| `pipeline/` | Claude content-generation pipeline (producer) |
| `packages/content-schema/` | Zod schema = contract between pipeline and UI |
| `content/sessions/` | Generated session JSON (pipeline output, UI input) |
| `apps/web/` | React + Vite web app with three surfaces |

## Surfaces

- `/trainer/:id` – controls, timings, private notes, audience-profile switch
- `/learner/:id` – mobile-first, self-paced, interactive quizzes/exercises
- `/display/:id` – projector view, large type, arrow-key navigation

## Develop

    npm install
    npm run build -w @bulb/content-schema   # once, for types
    npm run dev
    npm run validate:content
    npm run typecheck

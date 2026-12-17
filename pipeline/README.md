# Content pipeline (ADDIE skills + scripts)

Self-contained Claude workspace. **Open Claude Code in this folder** so the skills in
`.claude/skills/` load and their relative paths (`./scripts/`, `./journeys/<slug>/`) resolve.

Flow: `init-addie-journey` → `addie-analyze` → `addie-design` → `addie-develop` →
`addie-implement` → `addie-evaluate`. Original kit notes: `KIT_README.md`.

## Journey UI

`init-addie-journey` runs `scripts/init_ui.py`, which copies the web app into `journeys/<slug>/ui/`
(self-contained, reads `journeys/<slug>/dist/web/`). `addie-implement` refreshes that export:

    python3 scripts/export_web.py --journey ./journeys/<slug>
    cd journeys/<slug>/ui && npm install && npm run dev

## Hand-off to the shared web app

    python3 scripts/export_web.py      # or `npm run export:content` from repo root

Writes `../content/journeys/<slug>.json` (validated by `packages/content-schema`).
`journeys/sample-ai-fluency/` is a hand-made sample for UI development.

Python deps: `pyyaml`, `openpyxl`. API keys go in `.env` (see `.env.example`), never in the web app.

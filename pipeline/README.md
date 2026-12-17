# Content pipeline (Claude)

Drop the contents of the pipeline zip here.

Contract: the pipeline must write JSON files to `../content/sessions/*.json` that
validate against `packages/content-schema` (`SessionSchema`). Check with:

    npm run validate:content

Keep API keys in `.env` (see `.env.example`); never in the web app.

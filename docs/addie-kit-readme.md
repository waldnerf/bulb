# ADDIE Claude Test Kit

This bundle contains the 6 Claude skills (`init-addie-journey`, `addie-analyze`, `addie-design`, `addie-develop`, `addie-implement`, `addie-evaluate`) and supporting local-first Python scripts (`scripts/sync_addie.py`, `scripts/validate_journey.py`).

## How to Test in Claude

1. Copy `.claude/` and `scripts/` into your test workspace root.
2. Run a smoke test on the scripts first (optional):
   ```bash
   python3 scripts/sync_addie.py --journey ./journeys/test-ai-fluency --init-sheets
   python3 scripts/validate_journey.py --journey ./journeys/test-ai-fluency --tier 1
   ```
3. In Claude (with skills enabled), test the full flow:
   - **Init:** *"Initiate a new ADDIE learning journey called 'AI Fluency Essentials' with slug `ai-fluency-essentials`."*
   - **Analyze:** *"Run ADDIE analysis for `ai-fluency-essentials` for non-technical office staff; use my KB notes if present as inspiration."*
   - **Design:** *"Run ADDIE design for `ai-fluency-essentials` — propose options first, then define per-session budgets and topics with topic durations (no screens yet)."*
   - **Develop:** *"Run ADDIE develop for `ai-fluency-essentials` to map topics into screens and write exact screen content."*
   - **Late feedback & cascade test:** Add a comment on a topic or screen using `sync_addie.py --add-comment --late ...` or ask Claude to apply late feedback, then watch upstream/downstream flags update across versions (`v1`, `v2`...) in `history/` and `versions.jsonl`.
   - **Implement & Evaluate:** Run `addie-implement` and `addie-evaluate`.

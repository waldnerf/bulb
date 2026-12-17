# Bulb: working rules

## Writing
- Apply the `humanizer` skill (`.claude/skills/humanizer/SKILL.md`) to every reply in this repository and to all prose written here: chat answers, commit messages, docs and course content. Source: blader/humanizer v5.0.0, MIT licence, read in full before it was added.
- Write short sentences with everyday words. Lead with the point. Ask one question at a time.
- In chat, name sessions, topics, needs and gaps by their names, not by IDs such as S4 T6 or HN7. IDs may stay in files.
- Industry examples (insurance for the current journey) make up about one in three examples, at most. The rest are everyday work scenes: email, meeting minutes, documents.
- Frame needs, goals and course content positively: familiarity, comfort, literacy, confidence, skill. Never as fear or anxiety. Worry belongs in the evidence, not in the need.
- Read `style/examples/` (templates of what good looks like) before drafting screens. The output is a trainer-led HTML interface: audience screens that look like plain slides with interactions, no animation and full sentences, plus separate trainer screens (notes, engagement figures, navigation).
- Course screens and the session table follow `journeys/<slug>/style/voice_and_style.md` first. Where the two disagree, the voice file wins. Concretely: no direct address ("you", "we", "our", "let's") in learner-facing content, even though humanizer allows it in personal writing.

## Working method
- Before drafting or changing course content, read the journey's knowledge base and voice file, trace facts to sources, and benchmark how comparable courses teach the same idea. Agree the method with the owner, then draft, then ask for opinions in chat with numbered choices.
- The method has eight steps, in order, for every session: concept map, benchmark, evidence, sequencing and angle (the `storyteller` agent proposes the hook), the narrative with a page list and checks plus a simulated audience read, the owner's opinion on that page list, visuals, then the blueprint rows (full text in the `addie-design` skill, Phase C). Stop after each step and wait for the owner's go. Do not draft or reorder content until the concept map, benchmark and evidence files exist. Every draft starts with a status line naming the steps done.
- The narrative holds one line per future page. The title on that line is the exact title of the page. The owner approves the page list before any screen text exists. Develop builds exactly those pages, one markdown file per page, with the structure of its form (`.claude/skills/addie-develop/references/screen_templates.md`). Develop never decides the page split.
- Every output is tied to the one before: concept-map idea, page-list line, screen file, blueprint row, visual. Run `python3 scripts/check_lineage.py --journey ./journeys/<slug>` before and after each generation. When an upstream file changes, the later files are stale and are regenerated, never patched by hand.
- Do not create claude.ai artifacts or docs unless asked. Keep drafts in the repository.

## Secrets
- Never ask for, paste or store a secret key, token or password in chat, files, commits or notes. Secrets go in the environment settings. Only the public Supabase key (`sb_publishable_`) belongs in the app.

## Git
- Develop on branch `claude/fervent-curie-1k5cei`. Open no pull request unless the owner asks.

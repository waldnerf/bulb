# Screen structures: one per form

The page list (narrative step 5) names each page's **form**. The form picks the template. Each template has its own fixed structure so a screen of that form always reads and behaves the same way. The four section names the publisher reads never change: Attendee View, Displayed Elements, Trainer Notes, Facilitation Cue.

| Form on the page list | Template | Attendee View holds | Graphics | Interaction |
|---|---|---|---|---|
| `text` | `screen_text.md` | A headline stating the idea, up to three short blocks (numbered units, a definition, a closing line) | none | none |
| `table` | `screen_table.md` | A headline, one table (at most 3 columns and 5 rows, alt text), the terms the table introduces | one `table` | none |
| `cards`, `diagram`, `chart`, `chat example`, `token view`, `context window` | `screen_graphic.md` | A headline, the graphic, one or two lines on what to do with it | one interactive graphic of the matching kind | none |
| `diagnostic_poll`, `spot_the_flaw`, `compare_and_rank`, `decision_scenario`, `before_after_rewrite`, `commitment_card` and the other primitives | `screen_interaction.md` | A prompt, the materials the learner needs in full, the button | none, or one | one fenced block with items, keys, authored feedback, what it senses and what the trainer does |

## Front matter for every screen

`screen_id, session_id, topic_id, nav_label, content_rev, approved_rev, status, interaction_type, screen_duration_min, from_narrative, page_hash`

- `nav_label` and the `# heading` equal the page list's nav label and exact title.
- `screen_duration_min` equals the page list's minutes.
- `interaction_type` equals the page list's form when the form is a primitive; for the other forms it is the deep-dive primitive that fits (for example `side_by_side_contrast` for a table).
- `page_hash` is the hash of the page-list line (see `scripts/check_lineage.py`, `row_hash`). It is set by the build, never edited by hand.

## Rules common to all forms

- One idea per page. A page with two ideas goes back to the narrative to be split there.
- Trainer Notes always hold Script (with timing marks), Trainer screen, Engagement KPIs, Deep dive and Sources and checks. A hands-off screen lists viewed and completed only.
- Voice file first: no direct address, no hype, a term defined on its first screen.
- Controls the widget supplies (options, items, buttons) are not repeated in the prose. The publisher drops lines that match item text, so source material on the page must differ in wording from the statements the learner judges.

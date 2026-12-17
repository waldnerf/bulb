# What good looks like

Drop examples here. Before drafting or changing screens, read everything in this folder and match it.

## The output

The final product is an HTML interface for a trainer-led session. It has two kinds of screens:

- **Audience screens.** Pages that look like plain presentation slides, with no animation, plus the interactions (polls, sorts, spot-the-flaw). Pages favour full sentences over fragments.
- **Trainer screens.** The speaker notes, engagement figures and navigation panel that sit behind each audience page.

Examples for either kind are welcome. Say in the note which kind it is.

## What to leave

| Folder | What goes in it |
|---|---|
| `screens/` | One example per page type: a teaching page, a definition page, a worked example, a summary page, a trainer screen. |
| `interactions/` | Quizzes, polls, sorts, spot-the-flaw pages that show the right level of feedback. |
| `visuals/` | Charts, diagrams and tool views that explain an idea well. |
| `full_pathways/` | A whole course or session that shows the pacing, order and tone wanted. |
| `not_this/` | Pages that look wrong, with a note on why. Counter-examples help as much as good ones. |

## Accepted formats

Screenshots (PNG, JPG), PDF, PowerPoint, HTML files, URLs in a text file, or Markdown. Any size.

## Name and note

1. Name each file for what it shows, for example `definition_page_with_example.png`.
2. Add a note beside it with the same name and `.md`, for example `definition_page_with_example.md`. Two or three lines: what is good, what to copy, what not to copy.
3. A file with no note is read as "copy the look, nothing else".

## How it is used

- The `storyteller` and the draft steps read this folder after the voice file and before drafting.
- Develop uses `screens/` and `interactions/` to set layout, length and sentence style, for audience and trainer screens.
- Where an example and `journeys/<slug>/style/voice_and_style.md` disagree, the voice file wins on wording and this folder wins on layout.

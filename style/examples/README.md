# What good looks like

Drop examples here. Before drafting or changing screens, read everything in this folder and match it.

## The output

The final product is an HTML interface for self-paced learning (asynchronous). Most pages look like plain presentation slides, with no animation. Pages favour full sentences over fragments. A trainer may still run a session from the same pages, but a learner working alone must be able to follow every page without help.

## What to leave

| Folder | What goes in it |
|---|---|
| `screens/` | One example per page type: a teaching page, a definition page, a worked example, a summary page. |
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
- Develop uses `screens/` and `interactions/` to set layout, length and sentence style.
- Where an example and `journeys/<slug>/style/voice_and_style.md` disagree, the voice file wins on wording and this folder wins on layout.

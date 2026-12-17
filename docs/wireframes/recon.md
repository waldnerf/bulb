# Recon: what the app shows today

Method: `draft-recon`, run against `apps/training/src` on 2026-12-17. Read from the code, not from screenshots. The home page and sign-in were not reviewed.

## Screens and routes

| Route | Screen | Who sees it | What it does |
|---|---|---|---|
| `/` | Home | Everyone signed in | Not reviewed |
| `/display/:slug` | Stage display | The room (projector) | Shows the active page, read-only. Before the session starts it shows the pathway title only. |
| `/learner/:slug` | Learner screen | Each attendee (phone or laptop) | Follows the trainer's active page. Shows interactions. Footer has "Connected to the trainer" and "My notes". |
| `/trainer/:slug` | Trainer cockpit | Trainer | Three columns: navigation panel, stage preview with two button bars, notes and engagement tabs. |
| `/preview/:slug/:node` | Page preview | Staff | One page, for checking content. |

## Navigation

- The learner has no navigation. The trainer moves everyone. That fits a trainer-led session.
- The trainer's navigation panel is generated from the manifest: sessions, topics with minutes, pages with minutes and an "interactive" tag.
- Entry points: the trainer starts the session from the top bar. Learners and the display wait until it starts.
- Dead ends: a missing package shows one bare line. The learner waiting state is one line with no sign of what happens next.

## UX gaps

| Gap | Severity | Evidence |
|---|---|---|
| Eleven buttons in two bars, all the same weight. "New session" sits next to "End session" with no confirmation. | High | `Trainer.tsx`, the two `bar` divs |
| The room display shows only the title before the start. The room cannot tell "waiting" from "broken". | Medium | `Display.tsx` |
| The trainer cannot see what each audience sees (display and learner differ when an interaction is open). | Medium | One `mirror` preview, `interactive={false}` |
| The timer shows time spent on the page against the page budget, but not time left in the topic or the session. | Medium | `Screen {mmss(el)} / {cur.durationMin}:00` |
| No "up next" line. The trainer must open the navigation panel to know the next page. | Low | Not present |
| Learner footer says "Connected to the trainer" but no failure state (connection lost) was found. | Medium | `Learner.tsx` footer |
| The engagement tab is one of several tabs. During an interaction it is the thing the trainer needs most. | Medium | `TABS` in `Trainer.tsx` |

## Heuristics at a glance

| Heuristic | Status | Note |
|---|---|---|
| Consistent navigation | ✓ | Generated from one source |
| Empty states handled | ~ | Waiting and ended states exist, thin copy |
| Error states handled | ✗ | Missing package and lost connection are bare lines |
| Onboarding flow exists | ✗ | No first-run guidance for the trainer |
| Mobile-responsive | ~ | Learner screen is built for it. Trainer cockpit is a desktop layout. |
| Loading states present | ~ | Token view and tab content have none beyond a line of text |

## Recommended starting point

The trainer cockpit. It carries the most controls, the highest cost of a wrong click, and the live engagement data. Then the audience page templates, so that the written content has a layout to fit.

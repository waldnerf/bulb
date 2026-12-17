# Course benchmark — what existing AI-literacy courses teach

Built 2026-12-17 from web search excerpts of Coursera and Udemy listings (third-party pages, counts differ across platforms, details may be outdated). Syllabi were not opened in full. Use for pattern-spotting, not quoting.

## What was found

| Course (platform) | Structure and length | Topics covered | Practice / assessment seen |
|---|---|---|---|
| Generative AI for Everyone (Coursera) | 3 modules, ~6 h | How generative AI works; LLM as thought partner; what it can and cannot do; prompting tips; project planning, cost, RAG, fine-tuning, model selection; business and society | One optional hands-on code lesson; no workplace-task practice listed |
| Google AI Essentials (Coursera) | 5 short courses | Intro to AI; productivity with AI tools; prompting (~2 h, few-shot); responsible use (~1 h: harms, privacy, bias); staying current | Not stated in excerpts |
| Google Prompting Essentials (Coursera) | 4 courses | Five-step prompting framework; responsible prompting, evaluating outputs for bias and errors | Not stated |
| AI Fluency: Framework and Foundations (Anthropic; Coursera, Anthropic page, Claude Academy) | 10 to 14 lessons, 3 to 4 h | Framework; generative AI primer and limits; Delegation; Description (six prompting techniques); Discernment; Description-Discernment loop; Diligence; next steps | Certificate of completion; role variants (students, educators, nonprofits, creative, small business) |
| GenAI Foundations for Professionals (Coursera) | 4 modules | Foundations and LLMs; everyday prompting; workplace opportunities and risks; responsible adoption | Not stated |
| Generative AI Essentials (IBM, Coursera) | 3 modules + final project | What generative AI is vs discriminative AI; use cases; tools for text, code, image, audio, video | Final project |
| AI Literacy for Business Leaders (IBM) | 4 modules | AI vs ML vs generative vs agentic AI; use-case mapping; readiness; responsible lens | Not stated |
| AI Fluency (Coursera) | 3 modules | Fundamentals; responsible collaboration; final assessment | Final assessment |
| Ultimate AI: ChatGPT for Work (Udemy) | 6 sections | Prompting foundations; getting started; writing and content; research and productivity; images; vision | Task demos |
| ChatGPT Productivity Mastery (Udemy) | ~2h40 | Email, meetings, reports, decision-making, workflow | Task demos |
| ChatGPT Work (Udemy) | not listed | Summaries, reports, presentation outlines; reviewing output for errors and unsupported claims; handling sensitive information | Not stated |
| ChatGPT AI Essentials for Work / Smart Start / Non-Tech (Udemy) | 1 to 1h20 each, 4 sections to 6 days | LLM basics, writing, research, planning, office work; one hands-on exercise | Light |

## Patterns

1. **Four topic families dominate:** how it works and its limits; prompting; use cases or tasks; responsible use. Nearly every course has all four.
2. **Two organising styles:** concept-first (Coursera: fundamentals, prompting, risks, business) and task-first (Udemy: writing, research, email, reports). Variant B follows the task-first style but keeps S1 as a concept anchor.
3. **Short and video-led:** 1 to 6 hours, mostly self-paced. Few list practice on the learner's own work, live discussion or calibration of confidence.
4. **Verification is thin:** most cover bias and privacy; only the Anthropic course (Discernment) and ChatGPT Work explicitly teach checking output for errors and unsupported claims.
5. **Terms are taught up front** in a primer (model, prompt, hallucination, tokens appear in LLM sections), not at the point of use.
6. **Delegation judgment** (what to give to AI and what to keep) appears only in the 4D framework.
7. **Assessment is rare:** a final project or assessment in a minority; certificates, not evidence of behaviour change.

## What it means for Variant B

| Observation | So what for the design |
|---|---|
| The four families are the market norm | Keep all four, mapped: how it works (S1), prompting and tasks (S2, S3), judgment and responsible use (S4), own work (S5). No gap in coverage. |
| Courses are short and passive | A 5 x 90 min live, practice-led programme is differentiated; keep practice time high and say so to the sponsor. |
| Verification and delegation are thin elsewhere | These are Variant B's distinctive strength (S4). Protect their time; do not trade them for extra tool tours. |
| Task-first Udemy courses skip the mental model | Retain the S1 anchor and introduce terms at the point of use in S2 and S3, so confidence rests on understanding, not recipes. |
| Image/vision appears as its own section in one course | Keep "from image to text" inside S3 (scans, documents) rather than a standalone tour. |
| Model and tool selection appears in Coursera courses for managers | Keep model differences light (S3): what differs for the learner (length, accuracy, speed, data handling), not architecture or cost. |
| Almost none measure confidence or behaviour | Keep the assessment plan: calibrated confidence ratings, planted-error checks, and a committed own-work task in S5. |
| 4D (Delegation, Description, Discernment, Diligence) is the only named framework | Consider using it as a hidden backbone or an optional light label (see `frameworks_and_assessment.md`); still the user's call. |

## Candidate tweaks (Refinement 3, for the owner's reaction)

1. **Add an explicit "how to ask" routine in S2**, a simple repeatable prompt structure (context, task, format, constraints, example) matching the common five-step frameworks, so learners leave with a recipe, not only a concept.
2. **Add a short "what the tools are" orientation in S1**: assistants, chat vs search, common tools by name, no tool-specific tutorials.
3. **Make vision/image-to-text and long-document reading one S3 block** with a scan or photo exercise.
4. **Protect S4**: planted-error spotting plus a delegation sort (give to AI, keep, check) are the differentiators.
5. **Evidence caveat:** none of the benchmarked courses report outcomes; the benchmark shows what is taught, not what works.

## Gaps and caveats

- Excerpts only; module-level detail for Google and Anthropic courses differs by listing.
- No Microsoft Learn or LinkedIn Learning content surfaced; check manually if the sponsor uses them.
- Udemy lecture counts and Coursera durations change often.

## Sources (search results, 2026-12-17)

- Coursera: Generative AI for Everyone; Google AI Essentials; Google Prompting Essentials; AI Fluency: Framework and Foundations; GenAI Foundations for Professionals; IBM Generative AI Essentials; AI Literacy for Business Leaders; AI Fluency.
- Anthropic: AI Fluency page (anthropic.com/ai-fluency); Claude Academy listing.
- Udemy: Ultimate AI for Work; ChatGPT Productivity Mastery; ChatGPT Work; ChatGPT AI Essentials for Work; ChatGPT Smart Start; ChatGPT & AI Automation for Non-Tech Professionals.

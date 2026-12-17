# 02 Design Options — My AI journey

Status: draft. Design is decided one input at a time; the research brief below comes first.

## Design Research Brief
Sources are search excerpts (full documents not opened); caveats are stated per finding.

### Needs to core topics, skills and frameworks
| Approved need | Core topics and themes | Skills and capabilities | Frameworks to be familiar with | So what for structure |
|---|---|---|---|---|
| HN7, HN9 understand AI, capabilities, models | What AI is; capabilities (text, documents, images, speech); models, tokens, context window | Recognise AI and its limits; match capability to task | Long and Magerko AI literacy competencies (2020, pre-generative AI, no assessment guidance); DOL AI literacy framework | Early, short framing; most time on trying capabilities |
| HN1 judge task fit; HN8 prompting | Delegation test; prompt structure and iteration | Delegate, describe, refine | Anthropic AI Fluency (delegation, description, discernment, diligence) | Workshop/lab format with real tasks and before/after |
| HN2 check output | Verification routines; jagged frontier | Discernment, calibrated trust | Anthropic AI Fluency (discernment) | Lab with planted errors; own-answer-first comparison |
| HN5 data decisions | Data categories, accountability | Diligence | Anthropic AI Fluency (diligence); EU AI Act Article 4 (context, no mandated level) | Scenario-based decisions; rules kept short |
| HN6 leads review and coach | Review lens, coaching questions | Review of AI-assisted work | AI fluency tiers by use (Deloitte: use versus build) | One lead task within shared sessions |
| HN4 fear and comfort | How it works in plain terms; failure modes; what stays human | Agency and calibrated confidence | None specific; MAILS includes self-efficacy items | Demystify early; repeated low-stakes exposure |

### Findings and what they mean for structure
| # | Finding | Caveat | So what |
|---|---|---|---|
| F1 | Active learning beats lecturing: about 0.47 SD higher exam performance and failure 21.8% versus 33.8% ([Freeman et al., 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4060654/)) | STEM undergraduates, not workplace | Most time hands-on (workshop and lab); lecture only as short framing |
| F2 | Spaced practice outperforms massed (effect 0.46 in 63 studies, [Donovan and Radosevich](https://www.gwern.net/docs/spaced-repetition/1999-donovan.pdf); 0.54 in [Mawson and Kang, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12189222/)); a field study of 64 bank employees found better transfer quality ([sales training](https://www.emerald.com/insight/content/doi/10.1108/03090591011010299/full/html)) | No head-to-head of spaced versus one-off workplace workshops; no optimal interval found | Several sessions spread over time with application between them, not one long event; interval is a judgment call |
| F3 | Common corporate pattern: foundation for all, function-specific practice, a leadership tier; cohorts, role-specific use cases and dedicated practice windows ([DataCamp](https://www.datacamp.com/resources/webinars/design-an-ai-learning-program-that-sticks), [Udemy](https://business.udemy.com/?p=163055), [Talview](https://www.talview.com/en/enterprise-upskilling-strategy-for-the-generative-ai-era)) | Vendor and anecdotal; no session-length evidence | Shared sessions with role-specific tasks; no separate tracks |
| F4 | Training should have people check AI output for errors and risks, not only generate it ([D2L](https://www.d2l.com/blog/generative-ai-training/)) | Practitioner view | Lab format for verification; planted errors |
| F5 | Self-report scales exist (MAILS, 34 items; 10-item short form validated for factor structure) and an objective test (AICOS) ([MAILS](https://arxiv.org/abs/2302.09319), [short form](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11544068/), [AICOS](https://arxiv.org/pdf/2503.12921)) | Validity mostly factor structure; no validated generative-AI test found | Combine own performance tasks (planted errors, sorting) with short self-ratings; borrow item wording, do not claim validated scores |
| F6 | Evaluate at four levels, with follow-up 30 and 60 days after (Kirkpatrick, [BCG](https://bcg.com/publications/2024/five-must-haves-for-ai-upskilling); behaviour check from [Disco](https://www.disco.co/blog/ai-training-for-employees)) | Vendor and consultancy | Assessment plan includes a delayed pulse after the last session |
| F7 | Structured generative-AI training was linked to higher AI literacy and lower anxiety in a 12-week microlearning study with 119 teacher trainees ([summary](https://www.devdiscourse.com/article/technology/4016996-learning-to-work-with-ai-could-ease-future-teachers-fear-of-being-replaced)) | Students, small sample, news summary; no employee workshop trial found | Treat fear reduction as a hypothesis; measure fear and comfort at the start and end of each session |
| F8 | Frameworks pre-date generative AI or target schools (Long and Magerko 2020; [EC/OECD AILit](https://education.ec.europa.eu/es/whats-new/news/new-ai-literacy-framework-helps-schools-prepare-learners-for-the-age-of-artificial-intelligence)) | Competency lists not fully retrieved | Use as a coverage check, not to set the structure |

## Course Structure Variants
Status: draft, Variant B chosen by the owner. Five sessions of 90 minutes (decided), optional 10-minute break. Same objectives and content in every variant; they differ in how the topics are bundled and ordered. Primitives, hands-on / hands-off split, minutes and the assessment plan come after one variant is chosen.

### Variant A: Skill ladder — not chosen: clearest dependencies, but practice on real role tasks arrives late and S2 and S3 feel like content before value
Order by dependency: mental model, capabilities, working loop, trust, own work.
| Session | Title | Learning goal | Topics taught | Skills developed |
|---|---|---|---|---|
| S1 | AI in context | Explain in plain words what AI is and is not, tell it from other tools, complete a first task | What AI is and is not; how generative AI works in plain terms; AI versus search, automation and office tools; where it fails (invented facts) and what stays human; first terms: model, prompt, hallucination; a first prompt | Recognise AI versus other tools; describe how it works and fails; run a first prompt |
| S2 | What assistants can do | Describe what an assistant can do with text, documents, images and speech; predict whether a task will work | Text (draft, summarise, translate); long documents; images and scans (image to text); speech and audio; model families and how they differ; tokens and context windows; capability limits | Use assistants across formats; read limits; predict failure |
| S3 | Working with AI | Decide delegate, share or keep; write and refine a prompt that meets a brief; estimate net time | Which tasks suit AI; anatomy of a prompt (task, context, format, constraints); refining across turns; reusing good prompts; net time saved | Delegation judgment; prompting; net-value estimate |
| S4 | Trusting and using responsibly | Find errors in output and name the check; make correct data calls; leads state review questions | How AI errors look (invented facts, dropped conditions, wrong numbers, bias); verification routines; calibrated trust; what data to share, redact or withhold; accountability; reviewing and coaching AI-assisted work (leads) | Verification; data decisions; review and coaching |
| S5 | AI in my work | Use an AI assistant with confidence on own day-to-day tasks; commit to a task and trigger | Mapping own tasks; applying the full loop; a personal prompt kit; habits and triggers; recap of key terms; continuing to learn | Apply to own work; commit; consolidate |
Strength: clearest dependencies and terms. Risk: practice on role tasks arrives late; S2 and S3 feel like content before value.

### Variant B: By work task — CHOSEN by the owner: matches the role-based needs (writing for customer-facing and operations roles, documents for case processing), delivers a useful task by S2, and introduces terms when a task needs them
Concepts appear when a work task needs them. Each task session runs on role-realistic material.
| Session | Title | Learning goal | Topics taught | Skills developed |
|---|---|---|---|---|
| S1 | AI in context | Explain in plain words what AI is and is not, and complete a first task | What AI is and is not; how it works and fails in plain terms; AI versus other tools; what stays human; first terms: model, prompt, hallucination | Recognise AI; describe how it works and fails; run a first prompt |
| S2 | Writing and communicating | Use an assistant to draft, rewrite, summarise and translate, and check the result before it is sent | Drafting and rewriting for tone; summarising and translating; prompt anatomy (task, context, format, constraints); refining across turns; checking facts and names in text; personal data in emails | Prompting; refinement; first verification |
| S3 | Reading and making sense of documents | Use an assistant on long documents, images, scans and data, and say where it will miss things | Long files, extraction and comparison; images and scans (image to text); tidying tables and data; tokens and context windows; why models differ; verifying against the source | Document work; read limits; compare models |
| S4 | Judging and deciding responsibly | Decide delegate, share or keep; find errors and make correct data calls; leads state review questions | Where AI helps and where it harms (jagged frontier); delegation test; how AI errors look; calibrated trust; data to share, redact or withhold; accountability; reviewing and coaching AI-assisted work (leads); net time saved | Delegation judgment; verification; data decisions; review |
| S5 | AI in my work | Use an AI assistant with confidence on own day-to-day tasks; commit to a task and trigger | Mapping own tasks; applying the full loop; a personal prompt kit; habits and triggers; recap of key terms; continuing to learn | Apply to own work; commit; consolidate |
Strength: value from S2, terms met at the point of use, fits role tasks (writing, document work). Risk: delegation and trust arrive in S4, so S2 and S3 need short verification habits built in.

### Variant C: Confidence and safety first — not chosen: tackles fear and risk first, but learners practise caution before they feel the value and S2 is light on skills
Demystify and safe use before wider use, so fear falls before skills are stretched.
| Session | Title | Learning goal | Topics taught | Skills developed |
|---|---|---|---|---|
| S1 | Demystify and first win | Explain what AI is and is not, name own worries, and complete a first successful task | What AI is and is not; how it works and fails; AI versus other tools; what stays human; common worries about jobs and mistakes; first terms; a first prompt | Recognise AI; run a first prompt; voice concerns |
| S2 | Using it safely | Find errors in output, make correct data calls and stay accountable | How AI errors look; verification routines; calibrated trust; data to share, redact or withhold; accountability; what to ask before using output | Verification; data decisions |
| S3 | Everyday use | Use an assistant across text, documents, images and speech with clear prompts | Text, documents, images and scans, speech; prompt anatomy and refinement; reusing prompts | Prompting; use across formats |
| S4 | Going further | Choose models and tasks well and estimate net value; leads review AI-assisted work | Model families and how they differ; tokens and context windows; jagged frontier; delegation test; net time saved; reviewing and coaching (leads) | Model choice; delegation; review |
| S5 | AI in my work | Use an AI assistant with confidence on own day-to-day tasks; commit to a task and trigger | Mapping own tasks; applying the full loop; a personal prompt kit; habits and triggers; recap of key terms | Apply to own work; commit |
Strength: addresses fear and risk first. Risk: learners practise caution before they have felt the value, and S2 is light on skills.

### Why Variant B is recommended
It matches the role-based needs from the analysis (writing for customer-facing and operations roles, documents for case processing), puts terms where they change a decision, and delivers a useful task by S2. Evidence cannot separate the variants (no head-to-head studies); the choice rests on the analysis hypotheses (HB3 terms at point of use, HN1, HN2) and the active-practice evidence (F1, F3, F4).

## Chosen Variant B: Refinement 1 — Primitives and Hands-On / Hands-Off Split
Status: superseded by the session skeletons below (kept for history). Hands-on = interactive primitives, hands-off = deep-dive primitives (`style/interactions-primitives.md`). Minutes of 90 per session. Overall 137 min hands-off (30%) and 313 hands-on (70%). Topic minutes become `topic_duration_min` later.

| Session | Hands-off / on | Topic (min) | Primitives (min) |
|---|---|---|---|
| S1 AI in context | 35 / 55 | What AI is, how it works and fails, versus other tools (30) | mental_model_explainer 12, side_by_side_contrast 8, diagnostic_poll 10 |
| | | First hands-on: a first prompt on own work (35) | copy_prompt_sandbox 35 |
| | | First terms: model, prompt, hallucination (15) | guided_walkthrough 5, compare_and_rank 10 |
| | | Wrap-up and self-ratings (10) | debrief_and_synthesis 10 |
| S2 Writing and communicating | 28 / 62 | Drafting, rewriting for tone, summarising, translating (30) | guided_walkthrough 8, copy_prompt_sandbox 22 |
| | | Prompt anatomy and refining (30) | anatomy_breakdown 8, before_after_rewrite 22 |
| | | Checking facts and names; personal data in emails (25) | failure_mode_case 7, spot_the_flaw 18 |
| | | Wrap-up (5) | debrief_and_synthesis 5 |
| S3 Reading and making sense of documents | 23 / 67 | Long files, extraction, comparison; images and scans; tidying data (35) | anatomy_breakdown 8, copy_prompt_sandbox 27 |
| | | Tokens, context windows, why models differ (25) | mental_model_explainer 10, compare_and_rank 15 |
| | | Verifying against the source (25) | spot_the_flaw 25 |
| | | Wrap-up (5) | debrief_and_synthesis 5 |
| S4 Judging and deciding responsibly | 31 / 59 | Jagged frontier and the delegation test (25) | side_by_side_contrast 7, decision_scenario 18 |
| | | How AI errors look; calibrated trust (20) | failure_mode_case 8, spot_the_flaw 12 |
| | | Data decisions and accountability (20) | faq_or_objection_drill 6, decision_scenario 14 |
| | | Net time saved (8) | tradeoff_slider_or_toggles 8 |
| | | Lead review task (7) | compare_and_rank 7 |
| | | Wrap-up (10) | debrief_and_synthesis 10 |
| S5 AI in my work | 20 / 70 | Personal use cases, full loop on own tasks (45) | guided_walkthrough 5, copy_prompt_sandbox 40 |
| | | Commitment: task, trigger, first step (20) | commitment_card 20 |
| | | Consolidation: terms, habits, retake of the S1 poll (20) | diagnostic_poll 10, debrief_and_synthesis 10 |
| | | Close and final self-ratings (5) | debrief_and_synthesis 5 |

Rationale: S1 carries the most explanation to demystify AI; S2 to S4 keep explanation short and in front of practice; S4 is the most hands-off after S1 because errors, trust and data decisions need worked examples before learners judge; S5 is almost all practice.

## Refinement 2 — Knowledge-base-driven changes to Variant B
Status: draft, for reaction. Source: `kb/` (index in `kb/00_index.md`). The primitives and split in Refinement 1 stay as proposed unless you change them; the changes below are to the topics taught.

| Session | Change | Why (KB) |
|---|---|---|
| S1 | Teach a one-minute "predict the next word" model and link it directly to hallucination; add "AI versus search, including cited answers" with a check of one citation; introduce only three terms: model, prompt, hallucination | Same mechanism gives fluent answers and confident mistakes; about half of generative-search statements were not fully supported by their citations (kb/s1) |
| S2 | Start practice from the learner's own text (edit, rewrite, summarise, translate) rather than a blank page; add a timed test on one summarising and one email task; first verification habit: check names, numbers, dates | Writing is the top work use and mostly editing own text; gains vary by task (kb/s2) |
| S3 | Add long-document habits (key instruction at start or end, split long files, ask for quotes with locations, check the middle); verify scan and image transcription on risky fields; teach the model choice as a rule (fast option for rewrites and lookups, thinking option for multi-step or complex documents) without model names; tokens and context windows introduced here, with a document | Lost in the middle; AI summaries missed nuance in a regulator trial; OCR and vision models differ by document type (kb/s3) |
| S4 | Verification practice must include errors of omission (what is missing), not only wrong statements; do not use the AI's own explanation as a check; plant a fabricated reference, a changed number, a dropped condition and a bland summary; keep data rules short and tied to the company policy, practised with fictional or redacted data | Automation bias; explanations did not reduce overreliance; real cases of fabricated citations (kb/s4) |
| S5 | Add the 30 and 60 day follow-up pulse to the plan; keep S5 almost entirely practice on own tasks | Spacing and transfer evidence; fear reduction is a hypothesis (kb/s5) |

Evidence gaps carried forward: no insurance-document accuracy data, no employee-workshop trial on fear reduction, no source that states in terms what staff may type into a chatbot (the data rule is an inference from GDPR principles).

## Refinement 3 — Course benchmark (Coursera, Udemy)

Source: [kb/course_benchmark.md](../kb/course_benchmark.md). Search excerpts only.

**What the market teaches:** four families in nearly every course (how it works and limits; prompting; use cases; responsible use). Courses are short (1 to 6 hours), mostly self-paced, with little practice on learners' own work and rare assessment. Verification of output and delegation judgment are thin outside the 4D course.

**Effect on Variant B:** no coverage gap; the structure is confirmed. Proposed tweaks, for the owner's reaction:
1. S2: add a simple, repeatable "how to ask" routine (context, task, format, constraints, example).
2. S1: a short orientation on what assistants are and how they differ from search and other tools, with no tool-specific tutorials.
3. S3: treat image-to-text and long documents as one block with a scan or photo exercise; keep model differences to what changes for the learner.
4. S4: protect time for planted-error spotting and the delegation sort; these are the differentiators.
5. Whether to use the 4Ds as visible labels remains open.

Status: proposed, not yet reacted to by the owner.

## Session skeletons v2 (Variant B refined) — draft for review

Status: draft (Gate 2 not approved). Supersedes skeletons v1, which were too hands-on and carried little hands-off content. Text follows `style/voice_and_style.md`: formal, third person, no direct address, no hype words. Each session is 90 minutes plus an optional 10 minute break. Blueprint: `02_blueprint.xlsx` (rev v5), one row per topic with child rows per primitive; hands-off rows carry the key points the trainer delivers, so the content is visible at Design.

| Session | Hands-on | Hands-off | Longest stretch without a learner action | Objectives |
|---|---|---|---|---|
| S1 AI in context | 41 min (46%) | 49 min (54%) | 14 min | O1, O2 (start), O7 (baseline) |
| S2 Writing and communicating | 51 min (57%) | 39 min (43%) | 10 min | O4, O5 (start), O6 (start) |
| S3 Reading and making sense of documents | 46 min (51%) | 44 min (49%) | 13 min | O2, O5 |
| S4 Judging and deciding responsibly | 44 min (49%) | 46 min (51%) | 10 min | O3, O4 (net time), O5, O6 |
| S5 AI in my work | 65 min (72%) | 25 min (28%) | 10 min | O7, plus consolidation of O1 to O6 |
| **Total** | 247 min (55%) | 203 min (45%) | | |

**What changed from v1:** the split moves from 66% to 55% hands-on. Concept and overview topics (S1, S2 T1, S3 T1, S4 T1) are now taught through an authored explanation with key points, a contrast or a demonstration, followed by one short learner action; practice-heavy topics keep long hands-on blocks. A learner is never more than 14 minutes without acting. In S1 the capability ranking now comes before the demo, so the demo tests the learners' guesses.

Principles used (`style/learning_principles.md`): predict before explaining; one primary primitive per screen; worked example before judgment; transfer over coverage; working-memory ceiling (three terms in S1, two in S3, one routine in S2); varied workplace scenes, not one character, since the audience spans five role families. Authoring note: feedback and answer keys ship inside each primitive's screen content (Develop). Sample documents are fictional or synthetic.

### S1 AI in context — 41 min hands-on / 49 min hands-off

**Goal:** Explain in plain words what AI is and is not, see what assistants can do, complete a first task, and set a baseline of confidence and comfort. **Objectives:** O1, O2 (start), O7 (baseline).

**Skills:** Tell AI from other tools; name what assistants can do; run a first prompt; use three terms (model, prompt, hallucination). **Observable outcomes:** Classifies example tools and tasks correctly; completes a first prompt on harmless own text; explains model, prompt and hallucination in own words; rates confidence, comfort and worry (baseline).

**Assessment:** Baseline misconception poll; predicted capability ranking (retested in S4); confidence, comfort and worry ratings with one checkable item; first-prompt report.

| Topic | Type | Min | Primitive | Mode | Min | What happens, or key points the trainer delivers |
|---|---|---|---|---|---|---|
| S1.T1 Introduction to AI | concept | 22 | `story_beat` | hands-off | 3 | Presents: a colleague asks an assistant for a deadline and receives a confident wrong date |
|  |  |  | `diagnostic_poll` | hands-on | 5 | Learners judge 4 statements true or false: it browses the web; it looks things up; it knows the company's information; it gives the same answer twice. Senses: share of learners holding each belief; kept as the baseline for the retake in the last session |
|  |  |  | `mental_model_explainer` | hands-off | 8 | Presents: the assistant predicts the next likely word, one word at a time; trained on large amounts of text, so it learns patterns, not facts; the same mechanism gives fluent answers and confident mistakes; it does not look things up unless connected to a source |
|  |  |  | `side_by_side_contrast` | hands-off | 6 | Presents: web search, office tools, rule-based automation and an assistant on the same task, comparing what each returns, whether sources are given, and whether the answer can vary from run to run |
| S1.T2 What assistants can do: a tour | overview | 18 | `compare_and_rank` | hands-on | 5 | Learners rank 6 tasks drawn from the capabilities shown by how reliably an assistant does them. Senses: prior beliefs about reliability; answers kept and re-tested in the Judging and deciding responsibly session |
|  |  |  | `guided_walkthrough` | hands-off | 8 | Presents: five live takes (rewrite a paragraph; summarise a long document; read a photo of a form; voice note to text; tidy a table), one ending in a deliberate miss |
|  |  |  | `anatomy_breakdown` | hands-off | 5 | Presents: one conversation labelled part by part (the user's message, attached files, earlier turns, the reply) and what happens when a new chat starts |
| S1.T3 A first prompt on own work | skill | 22 | `copy_prompt_sandbox` | hands-on | 18 | Learners run a given prompt on their own harmless text, run it again, note what changed and check one statement. Senses: whether a usable result was obtained; what changed between the two runs |
|  |  |  | `compare_and_rank` | hands-on | 4 | Learners rank the two outputs and state why. Senses: which output is judged better and the reason given |
| S1.T4 First terms in use: model, prompt, hallucination | concept | 10 | `failure_mode_case` | hands-off | 6 | Presents: a fabricated reference inside an otherwise good answer, how it looked and how it was found; names hallucination from the case, then model and prompt from what learners just used |
|  |  |  | `spot_the_flaw` | hands-on | 4 | Learners find the unsupported statement in a short cited answer. Senses: share of learners who find it |
| S1.T5 What stays human, and honest worries | discussion | 9 | `faq_or_objection_drill` | hands-off | 9 | Presents answers: replacement (uncertain; tasks change; the people who check and decide matter); wrong answers (the person checks; taught in sessions 2 to 4); safety (depends on what is typed and which account is used; taught in session 4). Questions raised show which worries are alive in the group |
| S1.T6 Wrap-up and baseline | reflection | 9 | `debrief_and_synthesis` | hands-off | 4 | Presents: fluent is not the same as true; check what matters; what the next session covers |
|  |  |  | `diagnostic_poll` | hands-on | 5 | Learners rate confidence, comfort and worry and answer one checkable item. Senses: the baseline for the retake in the last session; confidence against accuracy |

**Why this session works**

- **Demystify first, with a prediction.** The poll comes before the explanation, so the explainer answers a question learners already hold. Friction is diagnostic: the distribution of wrong beliefs tells the trainer what to dwell on (principles: friction as signal, active sense-making). Users often assume assistants browse the web or behave like databases, and a short classroom intervention cut those beliefs (kb/s1).
- **Half the session is content, on purpose.** About 58% is hands-off: a mental model, a contrast with other tools, a demonstrated capability tour and a worries drill. These are concept topics, so one short learner action every 10 to 15 minutes is enough; the only long practice block is the first prompt.
- **Low working-memory load.** Three terms only, one diagram, and a capability map that is shown, not memorised. Tokens and context windows wait until S3 where a document makes them matter (principle: working memory ceiling; unexplained jargon is an anti-pattern).
- **A first success, then honest limits.** A harmless own-text prompt gives an early win, which the analysis ties to lower worry (HN4). Repeating the prompt and checking a claim follow at once, so confidence rests on something observed.
- **Fear is named, not managed.** A dedicated drill answers worries plainly. Employee evidence on fear is mixed and training can raise anxiety early, so the session promises nothing about jobs and takes a baseline for S5 (kb/s5).

**Cut on purpose:** Tokens, context windows, model names, prompt frameworks and any tool tour.

### S2 Writing and communicating — 51 min hands-on / 39 min hands-off

**Goal:** Use an assistant to draft, rewrite, summarise and translate, and check the result before it is sent. **Objectives:** O4, O5 (start), O6 (start).

**Skills:** Know where AI helps most in writing; prompt with task, context, format, constraints and an example; refine across turns; check names, numbers and dates; judge tone for a customer. **Observable outcomes:** A refined prompt produces output that meets a brief; finds the planted errors in a customer reply; makes a first share-or-withhold call on email content.

**Assessment:** Task-gain prediction retested; output meets a brief; planted errors found in a customer reply; with-and-without time on one task; first data calls.

| Topic | Type | Min | Primitive | Mode | Min | What happens, or key points the trainer delivers |
|---|---|---|---|---|---|---|
| S2.T1 Where AI helps most in writing | concept | 15 | `story_beat` | hands-off | 3 | Presents: a customer reply and meeting minutes are both due before the next meeting; which is worth doing with AI? |
|  |  |  | `side_by_side_contrast` | hands-off | 7 | Presents: study evidence by task (largest gains for summarising, tone and translation; small for short emails; outputs get wordier; staff report clean-up work) |
|  |  |  | `compare_and_rank` | hands-on | 5 | Learners predict which of 6 writing tasks saves most time. Senses: belief against the study results revealed afterwards (the gap) |
| S2.T2 Draft, rewrite, summarise and translate own text | skill | 18 | `guided_walkthrough` | hands-off | 6 | Presents: two worked examples with the prompt shown (tone rewrite; thread summary) and the time each took with and without the assistant |
|  |  |  | `copy_prompt_sandbox` | hands-on | 12 | Learners run the four tasks on their own text and record time taken against doing it unaided. Senses: first net-time evidence |
| S2.T3 Prompt anatomy: a short routine | skill | 17 | `anatomy_breakdown` | hands-off | 7 | Presents: one prompt annotated part by part, with the output changing as each part is added |
|  |  |  | `before_after_rewrite` | hands-on | 10 | Learners rewrite a vague prompt toward a stated brief and compare the two outputs. Senses: which of the five parts are present; whether the new output meets the brief |
| S2.T4 Refine across turns | skill | 10 | `guided_walkthrough` | hands-off | 4 | Presents: the three moves on one example; when a fresh chat is better |
|  |  |  | `compare_and_rank` | hands-on | 6 | Learners rank 3 follow-up instructions by how well each fixes a shown problem. Senses: whether the best-fitting move is chosen |
| S2.T5 Check before sending | judgment | 16 | `failure_mode_case` | hands-off | 6 | Presents: a reply with a wrong name and amount, its cost, and the check that would have caught it |
|  |  |  | `spot_the_flaw` | hands-on | 10 | Learners find planted errors (name, amount, date, tone) in a customer reply. Senses: share of planted errors found, per error type |
| S2.T6 Personal data in emails | judgment | 8 | `faq_or_objection_drill` | hands-off | 3 | Presents: what may be pasted; which account is in use; who to ask |
|  |  |  | `decision_scenario` | hands-on | 5 | Learners decide paste or do not paste on 3 cases and see the consequence. Senses: first-pass judgment; wrong answers show what the data decisions topic in session 4 must correct |
| S2.T7 Wrap-up | wrapup | 6 | `debrief_and_synthesis` | hands-off | 3 | Presents: the routine in one line; where AI helped and where it did not |
|  |  |  | `diagnostic_poll` | hands-on | 3 | Learners rate confidence in writing with AI. Senses: confidence against what they just found |

**Why this session works**

- **Content before practice.** The session opens with where AI helps most in writing, with evidence, then practises it. Learners predict which tasks gain most before seeing the results, so the lesson is remembered because it surprised them.
- **Value in the first working block.** Writing is the most common real use and mostly editing own text, so learners start there and see a useful result early (kb/s2). Starting from own text keeps data under the learner's control.
- **One short routine, not a framework.** Task, context, format, constraints, example. Training that only raises felt skill did not clearly raise output quality, so practice is judged on output against a brief (kb/s2).
- **Verification built in from the start.** The check-before-sending block addresses the main worry for customer-facing and operations roles and the cost of low-substance work reaching colleagues. The error list is planted, so friction becomes feedback.
- **Bridge, not a lecture, on data.** Three short cases open the data question and set up S4 instead of front-loading rules (principle: transfer over coverage).

**Cut on purpose:** Prompt tricks, long frameworks, role-play prompts, and image or voice work (S3).

### S3 Reading and making sense of documents — 46 min hands-on / 44 min hands-off

**Goal:** Use an assistant on long documents and scans, verify against the source, and know where it will miss things. **Objectives:** O2, O5.

**Skills:** Use an assistant on long documents and scans; verify against the source; choose between a fast and a thinking option. **Observable outcomes:** Extracts exclusions, conditions and deadlines with locations; finds dropped or changed items in a summary; checks a transcription on risky fields; states a rule for choosing the option.

**Assessment:** Planted-error score on summary against source; transcription check on risky fields; own extraction table reported; self-rating compared with result.

| Topic | Type | Min | Primitive | Mode | Min | What happens, or key points the trainer delivers |
|---|---|---|---|---|---|---|
| S3.T1 How a long document is read | concept | 14 | `story_beat` | hands-off | 3 | Presents: a case file in which one condition in the middle changes the outcome |
|  |  |  | `diagnostic_poll` | hands-on | 4 | Learners predict where an assistant will miss content (start, middle or end); a live test then shows where. Senses: expectation against result |
|  |  |  | `anatomy_breakdown` | hands-off | 7 | Presents: tokens; the context window; what is dropped beyond it; the middle missed most inside it; key instructions at the start or end |
| S3.T2 Working with long documents | skill | 17 | `guided_walkthrough` | hands-off | 6 | Presents: the routine on one worked extraction |
|  |  |  | `copy_prompt_sandbox` | hands-on | 11 | Learners extract a table of exclusions, conditions and deadlines, with quotes and locations, from a synthetic document. Senses: whether locations were requested and are correct |
| S3.T3 Verify against the source | judgment | 22 | `failure_mode_case` | hands-off | 5 | Presents: a missed omission and what the check would have caught; omissions are harder to see than wrong statements |
|  |  |  | `guided_walkthrough` | hands-off | 5 | Presents: one summary checked against its source, asking the assistant for locations and checking each |
|  |  |  | `spot_the_flaw` | hands-on | 12 | Learners find planted errors of the four types in AI summaries and rate confidence per item. Senses: share found per error type; confidence against correctness (calibration) |
| S3.T4 How scans and images are read | skill | 15 | `side_by_side_contrast` | hands-off | 5 | Presents: the same form as printed text, handwriting and a checkbox grid with the transcription; most fields come out right and the wrong one is often the one that matters |
|  |  |  | `copy_prompt_sandbox` | hands-on | 10 | Learners transcribe a synthetic scan or photo and compare the risky fields with the original. Senses: whether the wrong field is caught |
| S3.T5 Which model, which option | concept | 10 | `mental_model_explainer` | hands-off | 6 | Presents: the three option families, their costs and when thinking helps; no model names |
|  |  |  | `compare_and_rank` | hands-on | 4 | Learners run one task on both options and rank them by time, quality and effort. Senses: judgment of when thinking is worth it |
| S3.T6 Tidy a table (can be cut) | skill | 8 | `guided_walkthrough` | hands-off | 3 | Presents: one worked table clean-up; empty and text-filled cells are where it errs |
|  |  |  | `before_after_rewrite` | hands-on | 5 | Learners turn a messy table into a clean one and verify two cells against the original. Senses: whether changed cells are verified |
| S3.T7 Wrap-up | wrapup | 4 | `debrief_and_synthesis` | hands-off | 4 | Presents: verify against the source as a habit; what the next session covers |

**Why this session works**

- **Document work is the core task for file-processing roles.** Practice material is long and messy because that is where the real risk sits. A summary that drops a condition is the realistic failure (kb/s3).
- **Concepts arrive when the task needs them.** Tokens and the context window come through a document where the middle goes missing, not as a glossary (principles: backward alignment, unexplained jargon). The routine that follows is what learners use afterwards.
- **Worked example, then judgment.** Verification is shown once, step by step, before learners judge. The largest practice block is finding planted errors with a confidence rating per item, which trains discernment and gives a calibration measure (kb/s5).
- **Honest about scans.** Transcription is mostly right and sometimes wrong in the one field that matters, so the exercise checks risky fields against the original (kb/s3).
- **Model choice kept to a rule.** One rule of thumb and a comparison on the learner's own tool, because model names and menus change and company tools are not yet known.

**Cut on purpose:** Model names and benchmarks, OCR engine details, speech and audio (scope decision pending).

### S4 Judging and deciding responsibly — 44 min hands-on / 46 min hands-off

**Goal:** Decide delegate, share or keep; find errors and make correct data calls; know who is accountable; agree team practices for working with AI. **Objectives:** O3, O4 (net time), O5, O6.

**Skills:** Delegation judgment; verification including omissions; share, redact or withhold decisions; accountability; working as a team with AI. **Observable outcomes:** Sorts tasks into delegate, share or keep with reasons; finds planted errors and compares confidence with score; makes correct data calls on fictional cases; names who is accountable; names team practices for labelling, reviewing and sharing AI-assisted work.

**Assessment:** Predicted capability ranking from S1 retested; planted-error drill with confidence per item (calibration gap); delegation sort against a key; data-call accuracy; team practices ranking; with-and-without time estimate.

| Topic | Type | Min | Primitive | Mode | Min | What happens, or key points the trainer delivers |
|---|---|---|---|---|---|---|
| S4.T1 Where AI helps and where it harms | concept | 14 | `story_beat` | hands-off | 3 | Presents: an analyst relies on a fluent answer to a hard judgment task |
|  |  |  | `side_by_side_contrast` | hands-off | 7 | Presents: results for tasks inside and outside the frontier (about 19% less likely correct outside it, one study) and why fluency hides the boundary |
|  |  |  | `compare_and_rank` | hands-on | 4 | Learners re-rank the six tasks from the first-session ranking. Senses: movement from their earlier prediction |
| S4.T2 The delegation test | skill | 14 | `guided_walkthrough` | hands-off | 4 | Presents: the four questions; one worked sort; keep means a person decides |
|  |  |  | `decision_scenario` | hands-on | 10 | Learners sort 6 tasks into delegate, share or keep and see the consequence of each. Senses: calls against an answer key, and the reasons given |
| S4.T3 How AI errors look; calibrated trust | judgment | 20 | `failure_mode_case` | hands-off | 6 | Presents: invented references; a missed omission; a tool agreeing with a wrong premise; why people trusted each; the tool's own explanation is not a check |
|  |  |  | `mental_model_explainer` | hands-off | 3 | Presents: confidence in AI goes with less checking and self-confidence with more; own answer first |
|  |  |  | `spot_the_flaw` | hands-on | 11 | Learners find planted errors (fabricated reference, changed number, dropped condition, bland summary) and rate confidence per item. Senses: errors found; confidence against score (the calibration gap) |
| S4.T4 Data decisions: share, redact, withhold | judgment | 17 | `faq_or_objection_drill` | hands-off | 4 | Presents: what may be typed; whether the tool is approved; whether the account trains on the input; who to ask |
|  |  |  | `anatomy_breakdown` | hands-off | 3 | Presents: the four categories; the common rule; anonymise before use; report accidents |
|  |  |  | `decision_scenario` | hands-on | 10 | Learners decide share, redact or withhold on fictional customer and file cases. Senses: accuracy against an answer key; compared with the first-pass calls in the writing session |
| S4.T5 Accountability and fairness | concept | 8 | `mental_model_explainer` | hands-off | 3 | Presents: the human keeps the decision; staff using AI are expected to be literate in it; insurers are expected to keep fairness and oversight |
|  |  |  | `failure_mode_case` | hands-off | 5 | Presents: an AI-influenced decision goes wrong; who answers for it; where a fairness problem could have been caught |
| S4.T6 Net time saved | skill | 7 | `guided_walkthrough` | hands-off | 2 | Presents: the net-time formula and the trial result |
|  |  |  | `tradeoff_slider_or_toggles` | hands-on | 5 | Learners change drafting time, checking time and error rate and watch net time move. Senses: whether checking time and error rate are found to drive the result (no score) |
| S4.T7 Working as a team with AI: best practices | judgment | 7 | `guided_walkthrough` | hands-off | 3 | Presents: the six practices and the three peer-check questions |
|  |  |  | `compare_and_rank` | hands-on | 4 | Learners rank the six practices by which would prevent most problems in their own team. Senses: priorities; starts the team conversation |
| S4.T8 Wrap-up | wrapup | 3 | `debrief_and_synthesis` | hands-off | 3 | Presents: confidence against score from the error drill; delegate, share, keep in one line |

**Why this session works**

- **The session that differs from other courses.** Most courses cover bias and privacy but few teach checking output for omissions or deciding what to delegate (kb/course_benchmark.md). These carry the most risk and the least coverage.
- **Worked examples before judgment.** Every judgment topic starts with a worked case, a gallery or a walkthrough. That is why S4 stays about half hands-off: a hard skill needs examples before learners judge.
- **Confidence is calibrated, not induced.** Each planted-error item carries a confidence rating, and the debrief compares confidence with score. AI use raised performance a little and self-assessment more, and higher AI literacy went with worse calibration, so the comparison is the point (kb/s5).
- **Data decisions as decisions.** Fictional cases make share, redact or withhold a practised judgment. The company policy and approved tools are not yet known, so the session teaches the common regulator rule and an account check (gaps G1, G2).
- **Net time is estimated, not assumed.** Perceived savings were unreliable in a randomised trial, so learners adjust drafting, checking and error rates and see the net effect.

**Cut on purpose:** Regulation detail beyond one fairness case (depth pending), long ethics discussion, tool-specific privacy settings.

### S5 AI in my work — 65 min hands-on / 25 min hands-off

**Goal:** Use an AI assistant with confidence on own day-to-day tasks, and commit to a task and a trigger. **Objectives:** O7, plus consolidation of O1 to O6.

**Skills:** Apply the full loop to own tasks; build a personal prompt kit; set a habit with a trigger. **Observable outcomes:** Completes one own-task cycle with time with and without; retake of the S1 poll shows what changed; writes a commitment with a trigger; final self-ratings compared with a short test.

**Assessment:** S1 poll retake; own-task with-and-without time; committed task and trigger; final self-ratings against a short test; 30 and 60 day pulse.

| Topic | Type | Min | Primitive | Mode | Min | What happens, or key points the trainer delivers |
|---|---|---|---|---|---|---|
| S5.T1 The loop in one worked example | concept | 7 | `guided_walkthrough` | hands-off | 7 | Presents: one task from start to finish through the loop, with the data rule and the check; hands out the one-page glossary |
| S5.T2 Mapping own tasks | skill | 15 | `guided_walkthrough` | hands-off | 3 | Presents: how to list five recurring tasks and sort them; one worked example |
|  |  |  | `compare_and_rank` | hands-on | 12 | Learners rank their own tasks by value and risk and choose the first. Produces: a ranked task list and the chosen task |
| S5.T3 Run the loop on one own task | application | 31 | `guided_walkthrough` | hands-off | 4 | Presents: the four steps; how to time with and without; what to note |
|  |  |  | `copy_prompt_sandbox` | hands-on | 27 | Learners do one own task with and without the assistant, time both, check the output and note what to change. Senses: net time saved; what was checked |
| S5.T4 Personal prompt kit | skill | 12 | `guided_walkthrough` | hands-off | 2 | Presents: what to keep fixed and what to fill in each time |
|  |  |  | `before_after_rewrite` | hands-on | 10 | Learners rewrite the prompt used today as a reusable template, test it once and mark one to share. Produces: a tested template |
| S5.T5 Commitment: task, trigger, first step | reflection | 12 | `guided_walkthrough` | hands-off | 2 | Presents: a good commitment names the task, the trigger and the first step |
|  |  |  | `commitment_card` | hands-on | 10 | Learners write a task, a trigger, a first step and a check. Produces: the commitment used in the 30 and 60 day follow-up |
| S5.T6 Consolidation, retake and follow-up | reflection | 13 | `diagnostic_poll` | hands-on | 6 | Learners retake the first-session poll and ratings, plus a short test. Senses: change from the baseline; confidence against score |
|  |  |  | `debrief_and_synthesis` | hands-off | 7 | Presents: what changed against the baseline; terms and habits; follow-up at 30 and 60 days; where to ask and how to keep learning |

**Why this session works**

- **Transfer is the point.** Most of the session is practice on the learner's own tasks, because learning sticks when practised in a work context (practitioner evidence; principle: transfer over coverage; kb/s5). It is the most hands-on session because the topics are application, not concepts.
- **Confidence is earned and measured.** The S1 baseline is retaken and ratings are set against a short test. A rise in confidence alone is not evidence of skill (kb/s5).
- **The loop is the memory hook.** The session opens with one worked example of brief, run, check, decide, a phrase learners can recall at work, consolidating O3 to O6 into a habit (principles: chunking, backward alignment).
- **A commitment with a trigger.** A named task, trigger and first step make the commitment checkable, and the 30 and 60 day pulse checks behaviour, not satisfaction (four-level evaluation, kb/frameworks_and_assessment.md).
- **Spacing built in.** The follow-up pulse spreads practice beyond the five sessions, since spaced practice outperforms massed practice (kb/s5).

**Cut on purpose:** New content. S5 adds no new concepts.

## Design review and scores (skeleton v2)

**How to read the scores.** The scores check the plan's structure against the principles of this journey and bands. They are a reviewer's heuristic, computed by a script from what each topic declares (type, ideas, needs, minutes); they are not a test with learners, and the bands are judgment calls, not published norms. A pilot session is the real test. 5 = fits, 3 = acceptable with a note, 1 = redesign.

### Scores per session

| Session | Need coverage | Content density | Hands-on ratio | Hands-on / hands-off | New ideas |
|---|---|---|---|---|---|
| S1 | 4.5 | 5.0 | 4.4 | 46% / 54% | 15 |
| S2 | 4.9 | 5.0 | 5.0 | 57% / 43% | 12 |
| S3 | 5.0 | 4.8 | 4.9 | 51% / 49% | 14 |
| S4 | 4.7 | 4.5 | 4.9 | 49% / 51% | 18 |
| S5 | 5.0 | 4.8 | 4.9 | 72% / 28% | 5 |

- **Hands-on ratio** is scored per topic against a band for its type, then weighted by minutes: concept or overview 10–35%, skill 55–85%, judgment 40–70%, discussion 0–25%, application 70–95%, reflection 30–90%, wrap-ups exempt. A low ratio is correct for a concept topic and a flaw for a skill topic. A session is capped at 4.0 if learners go more than 15 minutes without acting (the longest stretch is in the table above). One exercise in 10–15 minutes passes for concept and overview topics.
- **Content density** is new ideas per 10 minutes against a band for the topic type (concept 1.5–3.0, skill 0.8–2.0, judgment 1.0–2.5, application 0.2–1.2). Ideas are declared per topic in the plan, so the score is only as good as that count.
- **Need coverage** compares minutes against targets for each need (core needs 35 min, standard needs 15 min), where a topic's minutes go 80% to its primary needs and 20% to secondary ones, and requires a hands-off teaching element, a hands-on practice element and a stated check.

### Need coverage by need

| Need | Statement | Planned min | Target | Taught | Practised | Checked | Score |
|---|---|---|---|---|---|---|---|
| HN1 | Judge which tasks AI suits | 45 | 35 (core) | 5 topics | 5 topics | S4 delegation sort against a key; S1 prediction retested in S4 | 5 |
| HN2 | Check output with calibrated trust | 76 | 35 (core) | 12 topics | 10 topics | S3 and S4 planted-error scores with confidence per item; S1/S5 ratings against a short test | 5 |
| HN3 | Estimate net time saved | 50 | 15 (standard) | 5 topics | 5 topics | S2 and S5 with-and-without time; S4 net-time slider | 5 |
| HN4 | Feel less fear: how it works, where it fails, what stays human | 65 | 35 (core) | 5 topics | 5 topics | S1 baseline and S5 retake: confidence, comfort, worry | 5 |
| HN5 | Decide what data may be shared, redacted or withheld | 31 | 35 (core) | 3 topics | 2 topics | S4 data-call accuracy | 4 |
| HN6 | Teams work with AI using shared best practices (labelling, peer review, shared prompts); pending owner confirmation of the change from the approved lead-review need | 16 | 15 (standard) | 4 topics | 3 topics | S4 team practices ranking | 5 |
| HN7 | Understand what AI is, how it differs, key terms | 25 | 35 (core) | 5 topics | 5 topics | S1 baseline poll and S5 retake | 3 |
| HN8 | Write clear prompts and refine | 71 | 35 (core) | 10 topics | 10 topics | S2 output meets a brief; S5 reusable prompt tested | 5 |
| HN9 | Know what assistants can do and why models differ | 71 | 35 (core) | 6 topics | 6 topics | S3 extraction table and transcription check; S1 prediction retested | 5 |

### Topic-level detail

| Topic | Type | Min | Hands-on | Band | Ratio score | Ideas per 10 min | Density score |
|---|---|---|---|---|---|---|---|
| S1.T1 Introduction to AI | concept | 22 | 23% | 10–35% | 5 | 1.8 | 5 |
| S1.T2 What assistants can do: a tour | overview | 18 | 28% | 10–35% | 5 | 1.7 | 5 |
| S1.T3 A first prompt on own work | skill | 22 | 100% | 55–85% | 3 | 0.9 | 5 |
| S1.T4 First terms in use: model, prompt, hallucination | concept | 10 | 40% | 10–35% | 4 | 3.0 | 5 |
| S1.T5 What stays human, and honest worries | discussion | 9 | 0% | 0–25% | 5 | 2.2 | 5 |
| S1.T6 Wrap-up and baseline | reflection | 9 | 56% | 30–90% | 5 | 1.1 | 5 |
| S2.T1 Where AI helps most in writing | concept | 15 | 33% | 10–35% | 5 | 2.0 | 5 |
| S2.T2 Draft, rewrite, summarise and translate own text | skill | 18 | 67% | 55–85% | 5 | 1.1 | 5 |
| S2.T3 Prompt anatomy: a short routine | skill | 17 | 59% | 55–85% | 5 | 1.2 | 5 |
| S2.T4 Refine across turns | skill | 10 | 60% | 55–85% | 5 | 1.0 | 5 |
| S2.T5 Check before sending | judgment | 16 | 62% | 40–70% | 5 | 1.9 | 5 |
| S2.T6 Personal data in emails | judgment | 8 | 62% | 40–70% | 5 | 1.2 | 5 |
| S2.T7 Wrap-up | wrapup | 6 | 50% | 0–100% | 5 | 0.0 | 5 |
| S3.T1 How a long document is read | concept | 14 | 29% | 10–35% | 5 | 2.1 | 5 |
| S3.T2 Working with long documents | skill | 17 | 65% | 55–85% | 5 | 1.8 | 5 |
| S3.T3 Verify against the source | judgment | 22 | 55% | 40–70% | 5 | 0.9 | 4 |
| S3.T4 How scans and images are read | skill | 15 | 67% | 55–85% | 5 | 2.0 | 5 |
| S3.T5 Which model, which option | concept | 10 | 40% | 10–35% | 4 | 2.0 | 5 |
| S3.T6 Tidy a table (can be cut) | skill | 8 | 62% | 55–85% | 5 | 1.2 | 5 |
| S3.T7 Wrap-up | wrapup | 4 | 0% | 0–100% | 5 | 0.0 | 5 |
| S4.T1 Where AI helps and where it harms | concept | 14 | 29% | 10–35% | 5 | 2.1 | 5 |
| S4.T2 The delegation test | skill | 14 | 71% | 55–85% | 5 | 1.4 | 5 |
| S4.T3 How AI errors look; calibrated trust | judgment | 20 | 55% | 40–70% | 5 | 1.5 | 5 |
| S4.T4 Data decisions: share, redact, withhold | judgment | 17 | 59% | 40–70% | 5 | 1.8 | 5 |
| S4.T5 Accountability and fairness | concept | 8 | 0% | 10–35% | 4 | 2.5 | 5 |
| S4.T6 Net time saved | skill | 7 | 71% | 55–85% | 5 | 2.9 | 2 |
| S4.T7 Working as a team with AI: best practices | judgment | 7 | 57% | 40–70% | 5 | 4.3 | 1 |
| S4.T8 Wrap-up | wrapup | 3 | 0% | 0–100% | 5 | 0.0 | 5 |
| S5.T1 The loop in one worked example | concept | 7 | 0% | 10–35% | 4 | 1.4 | 4 |
| S5.T2 Mapping own tasks | skill | 15 | 80% | 55–85% | 5 | 0.7 | 4 |
| S5.T3 Run the loop on one own task | application | 31 | 87% | 70–95% | 5 | 0.3 | 5 |
| S5.T4 Personal prompt kit | skill | 12 | 83% | 55–85% | 5 | 0.8 | 5 |
| S5.T5 Commitment: task, trigger, first step | reflection | 12 | 83% | 30–90% | 5 | 0.8 | 5 |
| S5.T6 Consolidation, retake and follow-up | reflection | 13 | 46% | 30–90% | 5 | 0.0 | 5 |

### Persona review: minutes by relevance for each role family

H, M, L = high, medium, low relevance of the topic to that role family, from the same ratings as the KB coverage view (`kb/coverage.yaml`).

| Role family | High | Medium | Low | Share high |
|---|---|---|---|---|
| Customer-facing | 310 | 122 | 18 | 69% |
| Case and document processing | 381 | 69 | 0 | 85% |
| Operations and administration | 289 | 151 | 10 | 64% |
| Analyst and specialist | 301 | 149 | 0 | 67% |
| Team leads | 242 | 185 | 23 | 54% |

- **Case and document processing** gets the most high-relevance time (S3 is built for them); no low time.
- **Team leads** are not given a separate lens by decision. The team-practice topic (labelling, peer review, shared prompts) serves every role family, leads included, and lifts their share of high-relevance time to 54%.
- **Customer-facing and operations** get their strongest content in S2 and S4 (customer replies, data calls); S3 is mostly medium for them, which is acceptable because documents are their secondary task.

### Checks against the principles and best practices

| Check | Result | Note |
|---|---|---|
| Backward alignment (every topic serves an objective) | Pass | Each topic declares the needs it serves; every need has a topic, a practice and a check. |
| Predict before explaining | Pass | S1 T1 poll and S1 T2 ranking come before the explainer and the demo; S3 T1 poll before the context-window explanation; S4 retests the S1 ranking. |
| Worked example before judgment | Pass | Verification (S3 T3), delegation (S4 T2), data decisions (S4 T4) each open with a walkthrough, case or anatomy before the learner judges. |
| Active learning, with content when a concept needs it | Pass | Concept and overview topics are taught by explanation, contrast or demonstration with one learner action; practice topics are 55–95% hands-on. |
| Working-memory ceiling | Watch | S4 is the densest session (17 new ideas over eight topics). Net time and team practices run at the top of the density band. They are the first cut if time runs short; net time is also timed in S2 and S5. |
| Spacing and retrieval | Pass | S1 baseline is retaken in S5; the S1 ranking is retested in S4; the 30 and 60 day pulse is planned. The gap between sessions is a delivery decision. |
| Own-work transfer | Pass | S1 T3, S2 T2, S3 T2, S5 T3 use the learner's own harmless material; S5 is mostly own work. |
| Confidence earned and calibrated | Pass | Confidence ratings accompany every planted-error drill and the S5 test; comparison, not a mood lift. |
| Authored feedback and role-realistic material | Pass in plan | Answer keys ship with each primitive in Develop; scenarios rotate across the five role families. Sample documents still have to be built. |
| Fear named, not managed | Pass | S1 T5 answers worries plainly and S1 T6 / S5 T6 measure them; the session promises nothing about jobs. |
| Anti-patterns (vendor tour, jargon dump, unchecked claims) | Pass | No tool tour; three terms in S1, two in S3; claims carry a source in the KB, and two are flagged unverified. |

### Weaknesses to decide on

1. **HN7 (what AI is, how it differs, key terms) is the weakest need** at 25 of 35 planned minutes (score 3). It is taught in S1 T1 and T4 and reinforced in S3 T1 and S5 T1. Options: lengthen S1 T1 by 5 minutes at the expense of S1 T3, or accept it because terms recur in every session.
2. **S4 is the densest session.** Keep it, but treat net time and team practices as cut candidates (see above).
3. **Team-practice topic is short** (7 minutes). It carries the whole best-practice lens, so it may need a few more minutes if the owner wants shared prompt libraries or review norms taught in more depth.
4. **S1 has the lowest hands-on share (46%),** which is right for a demystifying session with three concept topics, but it is the session where fear is highest. The first-prompt block (18 min) is the only long practice; the predict steps give short learner actions throughout.
5. **Company inputs still open:** policy, approved assistant and disclosure rules (gaps G1, G2, G13), and the speech and bias-depth decisions.


## KB readiness check (updated after scan 2)
Source: [kb/relevance_and_gaps.md](../kb/relevance_and_gaps.md) and `kb/coverage.yaml` (shown in the tracker's KB coverage tab).

- **Readiness by session:** S1 88%, S2 75%, S3 65%, S4 81%, S5 84% (facts, evidence, currency, company fit; judgment-based; was 75, 75, 22, 58, 69).
- **Confidence:** high on what to teach and on the core claims; medium on evidence for this audience; low on sponsor inputs; teaching material not started.
- **S3 stays under 70%** because the tool, sample documents and speech scope are company decisions; dropping speech lifts it to about 72%.
- **Decide first:** G1 company AI policy, G2 which assistant, G3 baseline via the S1 needs poll, G13 disclosure rules for customer replies.
- **Open scope questions:** G5 speech and audio, G6 how deep bias and fairness goes in S4.
- **Design implications from scan 2:** expect comfort to dip before it rises (measure at S1, S3, S5, 30 and 60 days); pair every confidence rating with a short test (self-rating overestimates); teach a with-and-without time estimate that includes checking; add a customer-reply exercise with a human tone check; use a table-of-exclusions routine for long documents; teach the machine framing in S1.
- **Cut order if time is short:** S2 timed test, S3 model differences, S4 net time saved, S5 term recap.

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

## Session skeletons v1 (Variant B refined) — draft for review

Status: draft (Gate 2 not approved). Supersedes the minute table in Refinement 1; Refinements 2 and 3 and the scan 2 implications are applied. Each session is 90 minutes of content plus an optional 10 minute break. Blueprint: `02_blueprint.xlsx`, one row per topic and one child row per primitive (primitives from `style/interactions-primitives.md`; hands-on = interactive, hands-off = deep-dive).

| Session | Hands-on | Hands-off | Objectives |
|---|---|---|---|
| S1 AI in context | 44 min (49%) | 46 min (51%) | O1, O7 (baseline) |
| S2 Writing and communicating | 66 min (73%) | 24 min (27%) | O4, O5 (start), O6 (start) |
| S3 Reading and making sense of documents | 61 min (68%) | 29 min (32%) | O2, O5 |
| S4 Judging and deciding responsibly | 55 min (61%) | 35 min (39%) | O3, O4 (net time), O5, O6 |
| S5 AI in my work | 70 min (78%) | 20 min (22%) | O7, plus consolidation of O1 to O6 |
| **Total** | 296 min (66%) | 154 min (34%) | |

Principles used (`style/learning_principles.md`): transfer over coverage; working-memory ceiling (three terms in S1, one routine in S2); short workplace scenes to anchor concepts (a different role in each, not one character, since the audience spans five role families); backward alignment (every row names its objective); friction as signal (predict, then test); honest trade-offs (a failure case in each of S1 to S4); active sense-making with feedback authored in the content.

Authoring note: feedback and answer keys ship inside each primitive's screen content (Develop step). Sample documents are fictional or synthetic (open generators found; licences to check).

### S1 AI in context — 44 min hands-on / 46 min hands-off

**Goal:** Explain in plain words what AI is and is not, and complete a first task with a baseline of confidence and comfort. **Objectives:** O1, O7 (baseline).

**Skills:** Tell AI from other tools; run a first prompt; use three terms (model, prompt, hallucination). **Observable outcomes:** Classifies example tools and tasks correctly; completes a first prompt on harmless own text; explains model, prompt and hallucination in own words; rates confidence, comfort and worry (baseline).

**Assessment:** Baseline misconception poll; confidence, comfort and worry self-ratings with one checkable item (calibration baseline); first-prompt report.

| Topic | Min | Primitive | Mode | Min | What happens |
|---|---|---|---|---|---|
| S1.T1 What AI is and is not, how it works and fails | 28 | `story_beat` | hands-off | 4 | A colleague gets a confident wrong answer from an assistant: a realistic scene that sets the question |
|  |  | `diagnostic_poll` | hands-on | 6 | Which of these statements about AI are true? (browses the web, looks things up, knows my company, gives the same answer twice); anonymous distribution revealed |
|  |  | `mental_model_explainer` | hands-off | 10 | Predict-the-next-word model linked to hallucination; no transformers or training detail |
|  |  | `side_by_side_contrast` | hands-off | 8 | AI, search, office tool and rule-based automation compared on one task |
| S1.T2 A first prompt on own work | 32 | `guided_walkthrough` | hands-off | 5 | How to open the tool, what not to paste, how to copy a prompt and report back |
|  |  | `copy_prompt_sandbox` | hands-on | 22 | Run a given prompt on own harmless text (rewrite or summarise), repeat it, note what changed, check one statement |
|  |  | `compare_and_rank` | hands-on | 5 | Rank three outputs (the same question asked twice plus a better prompt) and say why |
| S1.T3 First terms in use: model, prompt, hallucination | 12 | `failure_mode_case` | hands-off | 5 | A fabricated reference in an otherwise good answer; how it looked and how it was found |
|  |  | `spot_the_flaw` | hands-on | 7 | Find the unsupported statement in a short cited answer |
| S1.T4 What stays human, and honest worries | 10 | `faq_or_objection_drill` | hands-off | 10 | Will it replace me? What if it is wrong? Is it safe to use? Answers with the limits of what is known |
| S1.T5 Wrap-up and baseline | 8 | `debrief_and_synthesis` | hands-off | 4 | Core rule of thumb and the next session's bridge |
|  |  | `diagnostic_poll` | hands-on | 4 | Confidence, comfort and worry ratings plus one checkable item (baseline for later comparison) |

**Why this session works**

- **Demystify first, with a prediction.** The poll comes before the explanation, so the explainer answers a question learners already hold. Friction is diagnostic: the distribution of wrong beliefs tells the trainer what to dwell on (principles: friction as signal, active sense-making). Evidence: users often assume assistants browse the web or behave like databases, and a short classroom intervention cut those beliefs (kb/s1).
- **Low working-memory load.** Three terms only and one diagram. Tokens and context windows wait until S3 where a document makes them matter (principle: working memory ceiling; unexplained jargon is an anti-pattern).
- **A first success before caution.** A harmless own-text prompt gives an early win, which the analysis ties to lower worry (HN4). Honest limits follow immediately (repeat the prompt, check a claim), so confidence rests on something observed (principle: honest trade-offs).
- **Fear is named, not managed.** A dedicated drill answers worries plainly. Employee evidence on fear is mixed and training can raise anxiety early, so the session promises nothing about jobs and takes a baseline to compare against at S5 (kb/s5).
- **Backward alignment.** Every block traces to O1 or the O7 baseline, and the baseline items make S5's retake meaningful.

**Cut on purpose:** Tokens, context windows, model names, prompt frameworks and any tool tour. They return later at the point of use.

### S2 Writing and communicating — 66 min hands-on / 24 min hands-off

**Goal:** Use an assistant to draft, rewrite, summarise and translate, and check the result before it is sent. **Objectives:** O4, O5 (start), O6 (start).

**Skills:** Prompt with task, context, format, constraints and an example; refine across turns; check names, numbers and dates; judge tone for a customer. **Observable outcomes:** A refined prompt produces output that meets a brief; finds the planted errors in a customer reply; makes a first share-or-withhold call on email content.

**Assessment:** Output meets a brief; planted errors found in a customer reply; self-rating compared with result; first data calls.

| Topic | Min | Primitive | Mode | Min | What happens |
|---|---|---|---|---|---|
| S2.T1 Draft, rewrite, summarise and translate own text | 26 | `story_beat` | hands-off | 4 | A customer reply or a set of minutes that needs doing before the next meeting |
|  |  | `guided_walkthrough` | hands-off | 5 | One worked rewrite and one worked summary, with the prompt shown |
|  |  | `copy_prompt_sandbox` | hands-on | 17 | Rewrite for tone, shorten, translate and summarise own non-sensitive text; note time taken against doing it unaided |
| S2.T2 Prompt anatomy: a short routine | 22 | `anatomy_breakdown` | hands-off | 7 | An annotated prompt: what each part changes in the output |
|  |  | `before_after_rewrite` | hands-on | 15 | Sharpen a vague prompt toward a stated brief and compare the two outputs |
| S2.T3 Refine across turns | 10 | `compare_and_rank` | hands-on | 10 | Rank three follow-up instructions by how well each fixes a specific problem |
| S2.T4 Check before sending | 18 | `failure_mode_case` | hands-off | 5 | A reply with a wrong name and amount, and the cost of sending it to a customer or colleague |
|  |  | `spot_the_flaw` | hands-on | 13 | Find the planted errors in a customer reply, including one tone problem that needs a human |
| S2.T5 Personal data in emails | 8 | `decision_scenario` | hands-on | 8 | Three short cases: may this email thread be pasted? Choose, then see the consequence |
| S2.T6 Wrap-up | 6 | `debrief_and_synthesis` | hands-off | 3 | The routine in one line |
|  |  | `diagnostic_poll` | hands-on | 3 | Confidence in writing with AI, compared with what they just found |

**Why this session works**

- **Value in the first working block.** Writing is the most common real use and mostly editing own text, so learners start there and see a useful result early (kb/s2). Starting from own text also keeps data under the learner's control.
- **One short routine, not a framework.** Task, context, format, constraints, example. Training that only raises felt skill did not clearly raise output quality, so practice is judged on the output against a brief, not on how skilled people feel (kb/s2).
- **Verification built in from the start.** The check-before-sending block addresses the main worry for customer-facing and operations roles and the cost of low-substance work reaching colleagues. The error list is planted, so friction becomes feedback (principles: honest trade-offs, active sense-making).
- **Task-dependent gains stay visible.** Timing own work against doing it unaided shows where AI helps a lot (summaries) and where it barely does (short emails), which keeps the journey honest.
- **Bridge, not a lecture, on data.** Three short decision cases open the data question and set up S4 instead of front-loading rules (principle: transfer over coverage).

**Cut on purpose:** Prompt tricks, long frameworks, role-play prompts, and image or voice work (S3).

### S3 Reading and making sense of documents — 61 min hands-on / 29 min hands-off

**Goal:** Use an assistant on long documents and scans, verify against the source, and know where it will miss things. **Objectives:** O2, O5.

**Skills:** Use an assistant on long documents and scans; verify against the source; choose between a fast and a thinking option. **Observable outcomes:** Extracts exclusions, conditions and deadlines with locations; finds dropped or changed items in a summary; checks a transcription on risky fields; states a rule for choosing the option.

**Assessment:** Planted-error score on summary against source; transcription check on risky fields; own extraction table reported; self-rating compared with result.

| Topic | Min | Primitive | Mode | Min | What happens |
|---|---|---|---|---|---|
| S3.T1 Long documents: extract, compare, quote | 26 | `story_beat` | hands-off | 4 | A case file where one condition in the middle changes the outcome |
|  |  | `anatomy_breakdown` | hands-off | 6 | How a long document is read: tokens, context window, why the middle is missed |
|  |  | `copy_prompt_sandbox` | hands-on | 16 | Extract a table of exclusions, conditions and deadlines with quotes and locations from a synthetic document |
| S3.T2 Verify against the source | 24 | `failure_mode_case` | hands-off | 5 | A real-style case of a missed omission and what the check would have caught |
|  |  | `spot_the_flaw` | hands-on | 19 | Find planted errors in AI summaries against the source, rating confidence per item |
| S3.T3 Images and scans (image to text) | 18 | `side_by_side_contrast` | hands-off | 5 | Printed text, handwriting and a checkbox grid: what each does to accuracy |
|  |  | `copy_prompt_sandbox` | hands-on | 13 | Transcribe a synthetic scan or photo and compare the risky fields (numbers, names, dates, amounts) with the original |
| S3.T4 Why models differ and which option to pick | 12 | `mental_model_explainer` | hands-off | 5 | Fast versus thinking: cost, wait time, when more thinking does not help |
|  |  | `compare_and_rank` | hands-on | 7 | Same task on both options; rank on time, quality and effort |
| S3.T5 Tidy a table (light; can be cut) | 6 | `before_after_rewrite` | hands-on | 6 | Turn a messy table into a clean one and verify two cells against the original |
| S3.T6 Wrap-up | 4 | `debrief_and_synthesis` | hands-off | 4 | Verify against the source as a habit; what comes in S4 |

**Why this session works**

- **Document work is the core task for file-processing roles.** Practice material is long and messy because that is where the real risk sits. A summary that drops a condition is the realistic failure (kb/s3: summaries missed nuance in a regulator trial; context length alone hurts performance).
- **Concepts arrive when the task needs them.** Tokens and the context window are introduced through a document where the middle goes missing, not as a glossary (principles: backward alignment, unexplained jargon). The routine that follows (table first, quotes with locations) is what learners use afterwards.
- **Judgment practised, not trivia.** The largest block is finding planted errors with a confidence rating per item. That trains the discernment skill and gives a calibration measure (principle: trivia versus judgment; kb/s5 on overconfidence).
- **Honest about scans.** Transcription is mostly right and sometimes wrong in the one field that matters, so the exercise checks risky fields against the original rather than praising or fearing the tool (kb/s3).
- **Model choice kept to a rule.** One rule of thumb and a comparison on the learner's own tool, because model names and menus change and company tools are not yet known.

**Cut on purpose:** Model names and benchmarks, OCR engine details, speech and audio (scope decision pending; would replace the optional table block and part of the model block).

### S4 Judging and deciding responsibly — 55 min hands-on / 35 min hands-off

**Goal:** Decide delegate, share or keep; find errors and make correct data calls; leads state review questions. **Objectives:** O3, O4 (net time), O5, O6.

**Skills:** Delegation judgment; verification including omissions; share, redact or withhold decisions; accountability; reviewing AI-assisted work. **Observable outcomes:** Sorts tasks into delegate, share or keep with reasons; finds planted errors and compares confidence with score; makes correct data calls on fictional cases; names who is accountable; asks review questions of AI-assisted work.

**Assessment:** Planted-error drill with confidence per item (calibration gap); delegation sort against a key; data-call accuracy; review questions (leads); with-and-without time estimate.

| Topic | Min | Primitive | Mode | Min | What happens |
|---|---|---|---|---|---|
| S4.T1 Where AI helps and where it harms; the delegation test | 22 | `story_beat` | hands-off | 4 | An analyst relies on a fluent answer to a hard judgment task |
|  |  | `side_by_side_contrast` | hands-off | 6 | Tasks inside and outside the frontier; predict which, then see results |
|  |  | `decision_scenario` | hands-on | 12 | Sort six tasks into delegate, share or keep and see the consequence of each |
| S4.T2 How AI errors look; calibrated trust | 22 | `failure_mode_case` | hands-off | 6 | Real cases: invented references and a missed omission; why people trusted them |
|  |  | `spot_the_flaw` | hands-on | 16 | Drill: planted fabricated reference, changed number, dropped condition and bland summary, with a confidence rating per item |
| S4.T3 Data decisions: share, redact, withhold | 18 | `faq_or_objection_drill` | hands-off | 5 | What may I type? Is this tool approved? Does my account train on my input? |
|  |  | `decision_scenario` | hands-on | 13 | Share, redact or withhold on fictional customer and file cases |
| S4.T4 Accountability and fairness | 8 | `failure_mode_case` | hands-off | 8 | An AI-influenced decision goes wrong: who answers for it, and where a fairness problem could have been caught |
| S4.T5 Net time saved | 8 | `tradeoff_slider_or_toggles` | hands-on | 8 | Adjust drafting time, checking time and error rate and watch net time saved move |
| S4.T6 Reviewing AI-assisted work (lead lens for all) | 6 | `compare_and_rank` | hands-on | 6 | Rank review questions for an AI-assisted draft by which would catch most |
| S4.T7 Wrap-up | 6 | `debrief_and_synthesis` | hands-off | 6 | Confidence versus score from the drill; delegate-share-keep in one line |

**Why this session works**

- **The session that differs from other courses.** Most courses cover bias and privacy but few teach checking output for omissions or deciding what to delegate. These are the skills that carry the most risk and the least coverage in the market (kb/course_benchmark.md).
- **Worked examples before judgment.** Learners see how errors look (a real case, a worked sort) before they judge. This is why S4 is the most hands-off session after S1, which keeps working memory manageable for a hard skill.
- **Confidence is calibrated, not induced.** Each planted-error item carries a confidence rating, and the debrief compares confidence with score. AI use raised performance a little and self-assessment more, and higher AI literacy went with worse calibration, so the comparison is the point (kb/s5).
- **Data decisions as decisions.** Fictional cases make share, redact or withhold a practised judgment. The company policy and approved tools are not yet known, so the session teaches the common regulator rule and an account check, and takes the policy when the sponsor supplies it (gaps G1 and G2).
- **Net time is estimated, not assumed.** Perceived savings were unreliable in a randomised trial, so learners adjust drafting, checking and error rates and see the net effect.

**Cut on purpose:** Regulation detail beyond one fairness case (depth pending your decision), long ethics discussion, tool-specific privacy settings.

### S5 AI in my work — 70 min hands-on / 20 min hands-off

**Goal:** Use an AI assistant with confidence on own day-to-day tasks, and commit to a task and a trigger. **Objectives:** O7, plus consolidation of O1 to O6.

**Skills:** Apply the full loop to own tasks; build a personal prompt kit; set a habit with a trigger. **Observable outcomes:** Completes one own-task cycle with time with and without; retake of the S1 poll shows what changed; writes a commitment with a trigger; final self-ratings compared with a short test.

**Assessment:** S1 poll retake; own-task with-and-without time; committed task and trigger; final self-ratings against a short test; 30 and 60 day pulse.

| Topic | Min | Primitive | Mode | Min | What happens |
|---|---|---|---|---|---|
| S5.T1 Map my tasks: delegate, share, keep | 18 | `guided_walkthrough` | hands-off | 5 | How to list and sort five recurring tasks, with one worked example |
|  |  | `compare_and_rank` | hands-on | 13 | Rank own tasks by value and risk and choose the first |
| S5.T2 Run the full loop on one own task | 34 | `guided_walkthrough` | hands-off | 5 | The loop in four steps: brief, run, check, decide |
|  |  | `copy_prompt_sandbox` | hands-on | 29 | Do one own task with the assistant and without, time both, check the output, note what to change |
| S5.T3 Personal prompt kit | 10 | `before_after_rewrite` | hands-on | 10 | Rewrite today's prompt as a reusable template and test it once |
| S5.T4 Commitment: task, trigger, first step | 12 | `commitment_card` | hands-on | 12 | Pledge a task, a trigger and a first step, and a check to run on the output |
| S5.T5 Consolidation and retake | 10 | `diagnostic_poll` | hands-on | 6 | Retake the S1 misconception poll and ratings with a short test; compare with the baseline |
|  |  | `debrief_and_synthesis` | hands-off | 4 | Terms, habits and what changed |
| S5.T6 Close and follow-up | 6 | `debrief_and_synthesis` | hands-off | 6 | The follow-up pulse, where to ask questions, next steps |

**Why this session works**

- **Transfer is the point.** Almost the whole session is practice on the learner's own tasks, because learning sticks when practised in a work context (practitioner evidence; principle: transfer over coverage; kb/s5).
- **Confidence is earned and measured.** The S1 baseline is retaken, and ratings are set against a short test. A rise in confidence alone is not evidence of skill (kb/s5).
- **The loop is the memory hook.** Brief, run, check, decide is one phrase learners can recall at work, consolidating O3 to O6 into a habit (principle: chunking; backward alignment).
- **A commitment with a trigger.** A named task, trigger and first step make the commitment checkable, and the 30 and 60 day pulse checks behaviour, not satisfaction (four-level evaluation, kb/frameworks_and_assessment.md).
- **Spacing built in.** The follow-up pulse spreads practice beyond the five sessions, since spaced practice outperforms massed practice (kb/s5).

**Cut on purpose:** New content. S5 adds no new concepts.

### Across the five sessions

- **Arc:** orient and succeed once (S1), do useful work (S2, S3), judge it (S4), own it (S5). Each session ends on an applied task and a short self-rating, and S5 retakes the S1 baseline.
- **Spacing:** five sessions over weeks plus a 30 and 60 day pulse; the session gap is a delivery decision for the trainer.
- **Speech and audio:** not in the skeleton (scope decision pending). If kept, it replaces S3 T5 (6 min) and takes 2 minutes from T4.
- **Bias and fairness:** one case in S4 T4 (8 min); depth awaits your decision.
- **Dependencies:** the company AI policy (S4 T3), the approved assistant (all hands-on blocks), and disclosure rules for customer replies (S2) are still open.

## KB readiness check (updated after scan 2)
Source: [kb/relevance_and_gaps.md](../kb/relevance_and_gaps.md) and `kb/coverage.yaml` (shown in the tracker's KB coverage tab).

- **Readiness by session:** S1 88%, S2 75%, S3 65%, S4 81%, S5 84% (facts, evidence, currency, company fit; judgment-based; was 75, 75, 22, 58, 69).
- **Confidence:** high on what to teach and on the core claims; medium on evidence for this audience; low on sponsor inputs; teaching material not started.
- **S3 stays under 70%** because the tool, sample documents and speech scope are company decisions; dropping speech lifts it to about 72%.
- **Decide first:** G1 company AI policy, G2 which assistant, G3 baseline via the S1 needs poll, G13 disclosure rules for customer replies.
- **Open scope questions:** G5 speech and audio, G6 how deep bias and fairness goes in S4.
- **Design implications from scan 2:** expect comfort to dip before it rises (measure at S1, S3, S5, 30 and 60 days); pair every confidence rating with a short test (self-rating overestimates); teach a with-and-without time estimate that includes checking; add a customer-reply exercise with a human tone check; use a table-of-exclusions routine for long documents; teach the machine framing in S1.
- **Cut order if time is short:** S2 timed test, S3 model differences, S4 net time saved, S5 term recap.

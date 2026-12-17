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

## Session plan v4 (foundation first) — draft for review

Status: draft (Gate 2 not approved). Supersedes plan v3 (same content-led rules; new order). The full plan is the table in `02_session_walkthrough.md`, generated from `02_blueprint.xlsx` (revision v10).

**Why v4.** The owner approved a foundation-first order: right after the introduction the first session now teaches the working loop (with its four step names, Delegation, Description, Discernment, Diligence) and the first clear request, matching how other AI-literacy courses sequence (foundation and prompting before tasks). Later sessions deepen one part of the loop each. First panel fixes applied: the long-document topic opens with the problem; Team work gets 12 minutes; role blocks are taken by own role. Second panel run (five agents) fixes: the fast-or-thinking topic is folded into the long-document habits; a transcription practice is added to scans; a clause-comparison pass is added to the worked example; a team-lead block is added; Staying safe is cut to 6 minutes with evidence on the handout; Before pasting gets a short share-redact-withhold practice; the data categories now come before the regulator rules. The content-led rules still hold: the owner decided that this journey is content-led: most time is teaching, interactions are dedicated consolidation moments (not learning by doing), and the table must be self-contained for the Develop step. Segments that only opened or recapped a topic were removed, and every teaching segment now carries its facts, sources, definitions, examples and exact prompts. The principle is recorded in `style/learning_principles.md` (section 5) and enforced by a validator warning; `delivery_style: content_led` is set in `journey.yaml`.

| Session | Teaching | Interaction | Interactions | Topics |
|---|---|---|---|---|
| AI in context | 74 min | 16 min (18%) | 3 | 6 |
| Writing and communicating | 76 min | 14 min (16%) | 2 | 5 |
| Reading and making sense of documents | 72 min | 18 min (20%) | 2 | 4 |
| Judging and deciding responsibly | 72 min | 18 min (20%) | 2 | 6 |
| AI in my work | 72 min | 18 min (20%) | 2 | 4 |
| **Total** | 366 min | 84 min (19%) | 11 | 25 |

**Interactions and what each consolidates:** starting poll (baseline, before teaching); spot the flaw on a cited answer (hallucination); before-and-after prompt rewrite (the five prompt parts, first session); share, redact or withhold on a constructed thread (before pasting); spot the flaw on a transcribed scan (checkbox, date, amount); spot the flaw on a customer reply (checking before sending); spot the flaw on a policy summary (four error types); spot the flaw drill with confidence (calibration); share, redact or withhold cases (data decisions); commitment card; retake of the baseline with three test items.

### Review against the principles

- **Content-led ceiling:** interactions use 19% of the journey and at most 20% of any session; no topic has more than one interaction. The validator reports no warning.
- **Fluff test:** no scene, opener or generic wrap-up remains; the wrap-up rules were folded into the last teaching segment of each session or into the working-loop page in the last session.
- **Self-contained for Develop:** constructed samples (policy excerpt, customer reply, claims memo, citation excerpt), exact prompts, interaction items, answer keys and sources are in the table. Where a real output from the company tool is needed, the table says so and labels the fallback as constructed.
- **Evidence strength is stated inline** for every figure; indicative and weak sources are flagged, and two items are marked to confirm before quoting (the insurance claims-question paper and the amendment status of the EU AI Act).

### Minutes per learning need (primary 80%, secondary 20%)

| Need | Planned min | Target | Status |
|---|---|---|---|
| Understand AI | 28 | 35 | under target |
| Know what assistants can do | 66 | 35 | meets target |
| Feel less fear | 39 | 35 | meets target |
| Judge which tasks suit AI | 91 | 35 | meets target |
| Write and refine prompts | 58 | 35 | meets target |
| Check with calibrated trust | 85 | 35 | meets target |
| Estimate net time | 16 | 15 | meets target |
| Decide what data to share | 40 | 35 | meets target |
| Work as a team with AI | 13 | 15 | under target |

Needs under target are decisions for the owner, not defects to hide.

### Decisions still open

1. Speech and audio: the knowledge base holds the content; it is not in the table because the owner has not decided. If kept, it replaces part of a third-session segment.
2. Depth of bias and fairness in the fourth session (the table carries the regulator principles only).
3. Company inputs the table names as to be supplied: the approved assistant and sign-in steps, the AI policy, the customer-disclosure rule, and the contact for AI questions.
4. The approved analysis still describes a need for team leads to review and coach; the plan now serves a team best-practices need. A late-feedback comment records this.
5. Decided: the four AI Fluency labels are shown in the working-loop page (`show_4d: true`). Also decided: the order, and the recalibration thresholds in `journey.yaml`.
6. Still to do: every teaching unit needs its own bracket tag (source, definition or constructed); the units rewritten in this revision carry them, the others still carry segment-level sources. The validator lists the remaining segments.

## KB readiness check (updated after scan 2)
Source: [kb/relevance_and_gaps.md](../kb/relevance_and_gaps.md) and `kb/coverage.yaml` (shown in the tracker's KB coverage tab).

- **Readiness by session:** S1 88%, S2 75%, S3 65%, S4 81%, S5 84% (facts, evidence, currency, company fit; judgment-based; was 75, 75, 22, 58, 69).
- **Confidence:** high on what to teach and on the core claims; medium on evidence for this audience; low on sponsor inputs; teaching material not started.
- **S3 stays under 70%** because the tool, sample documents and speech scope are company decisions; dropping speech lifts it to about 72%.
- **Decide first:** G1 company AI policy, G2 which assistant, G3 baseline via the S1 needs poll, G13 disclosure rules for customer replies.
- **Open scope questions:** G5 speech and audio, G6 how deep bias and fairness goes in S4.
- **Design implications from scan 2:** expect comfort to dip before it rises (measure at S1, S3, S5, 30 and 60 days); pair every confidence rating with a short test (self-rating overestimates); teach a with-and-without time estimate that includes checking; add a customer-reply exercise with a human tone check; use a table-of-exclusions routine for long documents; teach the machine framing in S1.
- **Cut order if time is short:** S2 timed test, S3 model differences, S4 net time saved, S5 term recap.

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

## Recommended Course Structure
Status: draft, for reaction. Five sessions of 90 minutes (decided), optional 10-minute break each. Hands-on = interactive primitives; hands-off = deep-dive primitives. Overall about 131 minutes hands-off (29%) and 319 hands-on (71%).

| Session | Title | Learning goal (observable) | Hands-off / on |
|---|---|---|---|
| S1 | AI in context | Explain in plain words what AI is and is not, tell it apart from other tools, use the first key terms, and complete a first successful task on own work | 35 / 55 |
| S2 | What assistants can do | Describe what an assistant can do with text, documents, images and speech, say where models and limits differ, and predict whether a task will work before testing it | 25 / 65 |
| S3 | Working with AI | Decide whether to delegate, share or keep a task, write and refine a prompt that meets a brief, and estimate net time saved | 23 / 67 |
| S4 | Trusting and using responsibly | Find errors and gaps in AI output and name the check, make correct share, redact or withhold calls; leads state what they would ask when reviewing | 28 / 62 |
| S5 | AI in my work | Use an AI assistant with confidence on own day-to-day tasks, commit to a task and trigger, and explain the key terms in own words | 20 / 70 |

### Topics, primitives and skills
| Session | Topic (core content) | Primitives (min) | Skills developed |
|---|---|---|---|
| S1 | What AI is and how it differs (demystify: plain-terms how it works, where it fails, versus search, automation, office tools) 30 | mental_model_explainer 12, side_by_side_contrast 8, diagnostic_poll 10 | Recognise AI versus other tools; describe how it works and fails |
| S1 | First hands-on (an easy, in-strength task on own work) 35 | copy_prompt_sandbox 35 | Run a first prompt; judge the result |
| S1 | First terms in use (model, prompt, hallucination) 15 | guided_walkthrough 5, compare_and_rank 10 | Use terms correctly |
| S1 | Wrap-up and self-ratings 10 | debrief_and_synthesis 10 | Reflect; rate confidence, comfort, fear |
| S2 | Capabilities (text, documents, images and scans, speech) 35 | anatomy_breakdown 10, copy_prompt_sandbox 25 | Use an assistant on documents, images and speech |
| S2 | Models and limits (models, tokens, context window) 30 | mental_model_explainer 10, compare_and_rank 20 | Read limits; compare models |
| S2 | Inside versus outside the frontier (predict, then test) 20 | decision_scenario 20 | Predict where a task will fail |
| S2 | Wrap-up 5 | debrief_and_synthesis 5 | Reflect |
| S3 | Delegation (value, risk, data, cost of checking) 30 | side_by_side_contrast 8, compare_and_rank 22 | Delegate, share or keep with reasons |
| S3 | Prompting and refinement (task, context, format, constraints) 40 | guided_walkthrough 10, before_after_rewrite 30 | Write and refine prompts |
| S3 | Net value (time with and without AI) 15 | tradeoff_slider_or_toggles 15 | Estimate net time saved |
| S3 | Wrap-up 5 | debrief_and_synthesis 5 | Reflect |
| S4 | Verification routines (facts, numbers, conditions, reasoning, sources, by role) 40 | failure_mode_case 10, spot_the_flaw 30 | Check output; calibrate trust |
| S4 | Data decisions and accountability 30 | faq_or_objection_drill 8, decision_scenario 22 | Share, redact or withhold; stay accountable |
| S4 | Lead review task (review lens and coaching questions) 10 | compare_and_rank 10 | Review and coach AI-assisted work |
| S4 | Wrap-up 10 | debrief_and_synthesis 10 | Reflect |
| S5 | Personal use cases (own tasks, full loop) 45 | guided_walkthrough 5, copy_prompt_sandbox 40 | Apply the loop to own work |
| S5 | Commitment (task, trigger, first step) 20 | commitment_card 20 | Commit to a real-work habit |
| S5 | Consolidation (terms and habits; retake of the S1 poll) 20 | diagnostic_poll 10, debrief_and_synthesis 10 | Explain terms; see own progress |
| S5 | Close 5 | debrief_and_synthesis 5 | Final self-ratings |

### Order, rationale and evidence
Order follows dependency: mental model, then capabilities and limits, then the working loop, then trust and data, then own work. Research drivers: active learning beats lecture (F1); spaced sessions beat one long event (F2); role-specific practice and a lead task inside shared sessions (F3); checking output through planted errors (F4); self-ratings every session and a delayed pulse (F5, F6, F7). Demystifying is front-loaded in S1; hands-on grows from S2.

### Assessment plan
| Objective | Evidence | When | Who sees it |
|---|---|---|---|
| O1 literacy | diagnostic_poll items in S1, retaken in S5; terms explained in own words | S1, S5 | Learner own result; trainer aggregate |
| O2 capabilities and limits | Predict-then-test accuracy on mixed tasks | S2 | Learner; trainer aggregate |
| O3 delegation, O4 prompting | Task sort with reasons; refined prompt meets a brief (rubric); net-time estimate | S3 | Learner; trainer aggregate |
| O5 checking, leads review | Planted-error detection rate; leads' review questions | S4 | Learner; trainer aggregate |
| O6 data decisions | Share, redact or withhold call accuracy | S4 | Learner; trainer aggregate |
| O7 confident use | Committed task and trigger; confidence versus accuracy | S5 | Learner; trainer aggregate |
| Comfort and fear | Self-ratings of confidence, comfort and fear at start and end of every session | Every session | Learner; trainer aggregate |
| Transfer | Short pulse on use 30 and 60 days after S5 | Follow-up | Sponsor aggregate |
Self-rating wording is adapted from published AI-literacy scales but is not a validated score. Fear reduction is a hypothesis to test, not a promise.

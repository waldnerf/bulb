# 01 Analysis — My AI journey

Status: draft (hypothesis for review). Revision: v7.
Change from v6: added Learning Problem, Is Training the Right Fix?, Constraints and Goals; existing skills stated. Change in v6: needs phrased as "The audience needs to ..." and limited to what training can deliver; a Design Handoff section added in the format `addie-design` reads; open questions removed.

## Learning Problem
**Statement:** colleagues across role families either avoid AI assistants or use them without method: they cannot tell which tasks AI suits, trust output without checking it, and share data they should not. Value is lost and risk (unchecked output, data exposure) is unmanaged.

| Gap | Now (observed or reported) | Needed on the job | Evidence |
|---|---|---|---|
| G1 Task judgment | Avoid AI, or use it on any task; cannot see where it helps or harms | Choose tasks deliberately, test them | Jagged-frontier field experiment; task-dependent gains (strong) |
| G2 Checking output | Fluent output accepted; accuracy worry in service staff | Verify before use, calibrated trust | Microsoft/CMU survey; Capterra (strong to indicative) |
| G3 Data decisions | Sensitive data pasted into unapproved tools; many do not know how to use AI safely | Correct share, redact or withhold calls | Shadow-AI and Salesforce surveys (indicative) |
| G4 Prompting and refining | Short vague requests; clean-up work afterwards | Clear prompts, iteration, net-time awareness | Call-centre and writing studies (indicative) |
| G5 Mental model and vocabulary | Little understanding of what AI is or how models differ | Working mental model and key terms | Sponsor requirement; frameworks (assumed) |
| G6 Review of AI-assisted work | Leads lack a method and confidence | Review lens and coaching questions | Gallup, CMI (strong to indicative) |
| G7 Role anxiety | Job worry, highest in admin and frontline roles | Understand what stays human and own accountability | BCG survey (indicative) |
| G8 Adoption friction | Unclear use cases, no time, no approved tool or training | Time, tools and clear policy | Gallup, BCG (strong to indicative) |

## Is Training the Right Fix?
| Gap | Main cause | Verdict | Reasoning |
|---|---|---|---|
| G1 | Knowledge and skill | Training | A learnable method with practice; no tool change needed |
| G2 | Skill and habit | Training | Verification routines are practised; calibration needs feedback |
| G3 | Knowledge, habit, and environment (no approved tool or clear policy) | Training plus enabler | Training builds the decision skill; without an approved tool and a policy people will still use shortcuts |
| G4 | Skill | Training | Short, learnable structure; practice on real tasks |
| G5 | Knowledge | Training | Direct instruction with applied use |
| G6 | Skill and role expectations | Training plus enabler | Training gives a review method; manager time and expectations sit outside it |
| G7 | Confidence and organisational facts | Partly training | Training can inform and build agency; it cannot change job risk, so it will not promise it |
| G8 | Environment, tools, policy, time | Not training | These are enablers owned by the organisation; training will not fix them |

**Verdict:** training is the right fix for G1, G2, G4 and G5, and a necessary part for G3, G6 and G7. It will not fix G8. Enablers assumed (outside training, not designed for): an approved AI assistant, a company AI and data policy, and time to practise. Needs below cover only what training can deliver.

## Constraints
| Constraint | Detail | Effect on design |
|---|---|---|
| Time and format | Five sessions of 90 minutes (450 minutes), optional 10-minute break | Fewer topics practised well; no encyclopedic coverage |
| Delivery | Live, trainer-led; up to about 100 attendees | Interactions must scale and be observable in aggregate |
| Audience | Non-technical, mixed comfort, five role families | Role-based task bank; no assumed jargon |
| Tools and data | Approved assistant and data rules not yet known | Practice on non-sensitive, learner-supplied tasks; keep tool-neutral |
| Regulation | Regulated insurer with customer data | Data decisions and accountability weigh more |
| Language | English only | Single language content |
| Evidence | No role-specific studies for several roles | Needs poll before S1 to confirm role families and assumed needs |

## Goals
Business and performance goals (proposed, to confirm with the sponsor):
1. Learners use an approved AI assistant on real tasks in their role after the training. Measure: share who report a committed task in use within weeks.
2. Learners check AI output before use. Measure: planted-error detection rate; reported checking habit.
3. Fewer risky data decisions. Measure: correct share, redact or withhold rate in scenarios; reported incidents if available.
4. Calibrated confidence. Measure: confidence rating matched to accuracy at the end of each session.
5. Net time saved on routine tasks. Measure: learners' estimates with and without AI.

Learning objectives O1 to O7 below turn these into observable capabilities.

## Target Audience & Context
- **Who:** general, non-technical employees of an insurance organisation, in five role families (below). Exact roles to be confirmed.
- **Industry overlay (context only):** regulated, customer data everywhere, so data handling and accountability weigh more than in an average workplace. Everything else is driven by what people do in their role.
- **Existing skills and baseline (hypothesis, to confirm in the needs poll):** comfortable with office tools, email and documents. Experience with AI assistants ranges from none to occasional, unstructured use of a public chatbot. Most have had little or no formal training (reports suggest roughly 30% of managers and 28% of frontline staff were trained). Likely strengths to build on: domain knowledge, judgment on their own work, care with customers. Likely weak spots: knowing what to ask, checking output, knowing what data to keep out.
- **Format:** five sessions of 90 minutes (450 minutes).
- **Non-goal:** building, training or fine-tuning models ("use" fluency, not "build" fluency).

## Target Learner Persona (Review Lens)
The whole audience, by role. Role families are hypotheses to confirm; no role is excluded by the content. Evidence strength: strong (controlled or large independent study), indicative (vendor survey, small study, practitioner view), assumed (no role evidence found).

| Role family | Core tasks (use cases) | Where AI likely helps | Where AI is risky | Main need or worry | Evidence | So what |
|---|---|---|---|---|---|---|
| **Customer-facing** (service, intake) | Replying to customers, summarising a history, finding answers, translating | Drafting, tidying tone, translating, summarising | Wrong facts given to a customer; personal data pasted into a tool; fragmented output that needs fixing | Accuracy and customer trust (72% of service staff worry about accuracy); extra clean-up work reported | Indicative | Practise on real-style customer replies; make "check before it reaches the customer" the central habit; teach prompts that cut clean-up (format, length, structure) |
| **Case & document processing** (claims, underwriting support, similar file work) | Reading long files, extracting key facts, comparing documents, writing case notes, reading scans and images | Summarising and extracting from long documents; reading images and scans | A summary that drops a condition; unchallenged recommendation; blurred ownership of the decision | Not missing a detail; staying accountable | Indicative | Use long, messy documents as the main practice material; teach context-window limits through what the assistant misses; train verification against the source |
| **Operations & administration** | Emails, minutes, reports, scheduling, reformatting, data tidying | Summarising, note-taking, drafting, reformatting | Tasks where gain is small (one study: summarising +69% but writing emails +3%); sensitive information | Job security (admin work has been shrinking), little time or support to learn | Indicative | Show where AI really saves time and where it does not; address job worry directly and honestly; quick wins on summarising and note-taking |
| **Analyst & specialist** | Research, synthesising material, first drafts of analyses, checking reasoning | Drafting, structuring, exploring options | Outside the "jagged frontier": complex judgment tasks where AI users were 19% less likely to be correct | Over-trust of fluent output; weaker critical thinking when confidence in AI is high | Strong (field experiment, survey of 319 knowledge workers) | Teach prediction and testing of AI on hard tasks; keep the learner's own judgment first; verification routines for reasoning and sources |
| **Team leads & managers** | Reviewing others' work, coaching, setting expectations, deciding where AI fits | Drafting, preparing, summarising | Harder to judge work once AI is involved; unclear permissions | Low confidence (12% feel very confident leading AI-enabled teams); only 28% of staff strongly agree their manager supports AI use | Strong (Gallup) to indicative | Give leads a review lens (what to ask of AI-assisted work) and a coaching role; do not run a separate track, add a lead-oriented task in S4 and S5 |

**Shared across roles:** written and document-based daily work; wish to avoid errors reaching customers or files; uncertainty about when AI is worth using; worry about data and about roles.
**Largest differences:** how consequential an error is, how much customer data is handled, whether the person reviews others' work.

## Hypothesis Register
Framing: a learning plan on **AI fluency and confidence** for **general, non-technical employees in five role families**. Hypotheses come from a literature scan (sources in the appendix); each is falsifiable, has a so-what, and has a test inside the journey. Confidence: strong, indicative, assumed.

### Needs (HN)
Assumed enablers (outside training, not designed for): an approved AI assistant and a company AI and data policy exist; managers allow time to practise.

| ID | Need | Evidence & confidence | So what: design | So what: content | How we test it |
|---|---|---|---|---|---|
| HN1 | The audience needs to judge which of their tasks AI suits and which it does not. | Jagged frontier: gains inside, worse results outside; gains vary by task even in admin work. Strong | Practise on role tasks inside and outside AI's strengths, with predict-then-test | A method to test a task; leave out fixed "good at X" lists and feature tours | Needs poll sorts sample tasks; compare after S2 |
| HN2 | The audience needs to check AI output with calibrated trust, relying first on their own judgment. | MS/CMU survey of 319 knowledge workers (correlational): trust in AI linked to less checking, self-confidence to more; service staff worry about accuracy. Strong to indicative | Own answer first, then AI, then compare | Role-specific verification routines; no generic hallucination warnings | Planted-error detection rate; confidence versus accuracy ratings |
| HN3 | The audience needs to estimate the net time AI saves once prompting, checking and fixing are counted. | Writing gains shrink once fact-checking and prompting are counted; call-centre staff report clean-up. Indicative | Timed with-and-without exercise | Net-value habit; leave out prompt tricks | Learners' net-time estimates |
| HN4 | The audience needs to understand what stays human in their role and that they direct AI and remain accountable for its use. | Regular users worry more about their jobs than non-users; admin work is shrinking. Indicative | Address openly in S1 without false reassurance | What stays human: judgment, discretion, relationships, sensitive information; no job predictions | Concern self-rating at start and end |
| HN5 | The audience needs to decide in the moment what data may be shared, redacted or withheld. | About half of workers use unapproved tools and many share sensitive data; many do not know how to use AI safely. Indicative | Decision practice with role-realistic data; no policy reading in plenary | Three or four data categories and what to do instead; legal detail left out | Correct-call rate |
| HN6 | Team leads need to review and coach AI-assisted work. | Gallup (strong): few staff say their manager supports AI use; CMI and a Monday.com survey (indicative). Strong to indicative | A review lens inside the same sessions, not a separate track | Review checklist and coaching questions | Leads name what they would ask of AI-assisted work |
| HN7 | The audience needs to understand what AI is, how it differs from other tools, and the key terms. | Sponsor requirement; frameworks agree fluency needs understanding; no role-specific study. Assumed | Needs poll to set depth; terms when a task makes them matter | See HT1 | Poll before S1; terms used in learners' own explanations |
| HN8 | The audience needs to write clear prompts and refine results. | Anthropic framework (description); clean-up evidence (HN3). Indicative | Practise in the learner's work context with before/after comparison | Short structure (task, context, format, constraints) | Refined output meets a brief |
| HN9 | The audience needs to know what assistants can do with text, documents, images and speech, and why models and limits differ. | Sponsor requirement; case-processing roles depend on documents and scans. Indicative | Try capabilities on role documents; show limits through what the assistant misses | Capabilities, models, tokens and context window as practical limits | Learners predict then test a limit |

### Key topics & skills (HT)
| ID | Hypothesis | Evidence & confidence | So what: design | So what: content | How we test it |
|---|---|---|---|---|---|
| HT1 | A short, decision-relevant mental model beats a glossary: what AI is, how it differs from search, automation and office tools; model, prompt, token, context window, hallucination, multimodal. | Fluency frameworks (Anthropic, McKinsey, DOL) include understanding; "earns its place by changing a decision" is a design stance. Assumed | Introduce each term inside a task where it explains a result, then revisit in S5 | Include: what AI is, differences, terms above. Leave out: internals, history, model architecture, benchmarks | Terms used correctly in own explanations |
| HT2 | Capability literacy (text, documents, images and scans, speech) and limits is a core skill. | Sponsor requirement; case-processing roles depend on documents and scans; context limits explain missed details. Indicative | Try capabilities on role documents; show limits through what the assistant misses | Include: capabilities, models and tokens as practical limits. Leave out: tool-specific tours | Learners predict then test a limit |
| HT3 | Delegation judgment (what to hand over, share or keep) is the central working skill. | Anthropic framework (delegation), McKinsey definition, HN1 evidence. Strong to indicative | Task-sorting practice on real tasks, with reasons | Simple delegation test (value, risk, data, cost of checking) | Sorting with reasons; later commitments |
| HT4 | Description (clear prompts with task, context, format, constraints) plus iteration is a learnable, short skill. | Anthropic framework; clean-up evidence (HN3); little evidence on teaching prompting in isolation. Indicative | Practise in the learner's work context, with before/after comparison | Short structure; no long frameworks or tricks | Refined output meets a brief |
| HT5 | Discernment (checking facts, numbers, reasoning, completeness, bias) is the main judgment skill. | HN2, HN6; Anthropic framework (discernment). Strong to indicative | Spot-the-flaw practice on role-realistic outputs; own answer first | Verification routines by role; review lens for leads | Planted-error detection rate |
| HT6 | Diligence (data handling, accountability, transparency) is practised as decisions. | HN5; Anthropic framework (diligence); EU literacy rule expects staff literacy without a set level. Indicative | Decision scenarios; accountability stated explicitly | Data categories, "who to ask", accountability; regulation only as the company policy requires | Correct calls; explanation of accountability |
| HT7 | Confidence is a skill outcome built by repeated low-stakes success plus calibration, not a mood to induce. | HN2; training that is hands-on in work context performs better (practitioner evidence, weak). Indicative | Quick wins early, calibration through the journey, a personal application in S5 | Personal use cases and commitment | Calibrated self-ratings; committed task and trigger |

### Bundling (HB)
| ID | Hypothesis | Evidence & confidence | So what: design | So what: content | How we test it |
|---|---|---|---|---|---|
| HB1 | Start with orientation and a first win, then capabilities and limits, then the working loop, then trust, then own work. | Dependencies among HT1-HT7; quick wins before caution lower worry (HN4); learning principles (working memory, chunking). Assumed | Five sessions in this order; each ends with a short applied task | See session grouping | Post-session ratings; where learners stall |
| HB2 | Every session should follow predict, try, compare, judge on role tasks. | HN1, HN2, HN3; learning principles (prompt active sense-making). Indicative | One repeatable session rhythm; short input, long practice | Task bank per role prepared in advance | Share of time spent practising (informational) |
| HB3 | Terms are distributed across sessions, not front-loaded. | HT1 stance; working memory ceiling. Assumed | Introduce at point of use; consolidate in S5 | One-page glossary as take-away | Term use in S5 explanations |
| HB4 | Leads and other roles share sessions; leads get a review task in S4 and S5. | HN6; avoids five tracks inside 450 minutes. Assumed | One lead-oriented task, not a separate track | Review checklist | Leads' exit check |
| HB5 | Checking (discernment) and data decisions belong together as the "trust" session, after learners have felt AI's value. | HN2, HN5; confidence in own skill first. Assumed | S4 follows S3 | Verification plus data decisions in one session | Detection and call rates |

## Objectives & How We Reach Them
Overall aim: **AI fluency and calibrated confidence**: colleagues who understand what AI is, choose and use it deliberately, check what it produces, and use it responsibly in their own work.

| # | Objective (observable) | Rests on | How we reach it | Evidence it worked |
|---|---|---|---|---|
| O1 | Explain what generative AI is and how it differs from search, automation and ordinary tools; use key terms correctly | HN4, HN7, HT1 | S1: context, honest framing, first hands-on win, terms in use | Classifies tools and tasks; explains terms in own words |
| O2 | Describe what assistants can and cannot do (text, documents, images, voice) and why models and limits matter | HN1, HN9, HT2 | S2: capability tour on role tasks inside and outside the frontier | Predicts then tests tasks; explains a limit with an example |
| O3 | Decide which tasks to delegate, share or keep | HN1, HT3 | S3: delegation sorting on real tasks | Sorts a task list with reasons |
| O4 | Write clear prompts, refine results, judge net time saved | HN3, HN8, HT4 | S3: guided prompting; timed with-and-without | Refined output meets a brief; net time estimate |
| O5 | Check AI output for errors, gaps and weak reasoning; leads review and coach | HN2, HN6, HT5 | S4: spot-the-flaw; lead review task | Planted flaws found; verification steps named |
| O6 | Make correct share, redact or do-not-share calls and stay accountable | HN5, HT6 | S4: decision scenarios | Correct calls; explains accountability |
| O7 | Use AI with calibrated confidence on a real task and keep learning | HN2, HN4, HT7 | S5: personal use cases and commitment; self-ratings throughout | Calibrated ratings; committed task and trigger |

## Session Grouping (proposal for `addie-design`)
From HB1-HB5. Types: F foundation, A applied, J judgment. Minutes are rough shares of 90.

| Session | Rationale | Topics | Objective | Minutes |
|---|---|---|---|---|
| S1 AI in context | Shared mental model, honest framing of worry, a first win | What AI is and differs (F); first hands-on on an easy task (A); first terms in use (F) | O1 | Context and framing 30, first hands-on 35, terms 15, wrap 10 |
| S2 What assistants can do | Capabilities and limits become concrete when tried on role tasks, including the edge | Capabilities incl. documents, images, speech (F); models, tokens, context window (F); inside versus outside the frontier (J) | O2 | Capabilities 35, limits and models 30, frontier test 20, wrap 5 |
| S3 Working with AI | Delegation and prompting form one loop; net time keeps expectations honest | Delegation test (A); prompt structure and refinement (A); net-value estimate (A) | O3, O4 | Delegation 30, prompting 40, net time 15, wrap 5 |
| S4 Trusting and using responsibly | Checking output and protecting data; leads add the review lens | Verification routines (J); data decisions and accountability (J); lead review task (J) | O5, O6 | Verification 40, data 30, lead review 10, wrap 10 |
| S5 AI in my work | Consolidate and build calibrated confidence on own tasks | Personal use cases (A); commitment (A); consolidation of terms and habits (F) | O7 | Own use cases 45, commitment 20, consolidation 20, close 5 |

## Design Handoff (input for `addie-design`)
Suggestions for design to confirm. No screens and no story arc here. `live_prompt_chat` is not used (deferred in the app MVP). Each session: `session_budget_min` 90, `suggested_break_min` 10; topic minutes sum to 90.

**S1 AI in context.** New skills: tell AI from other tools; run a first prompt; use the first key terms. Outcomes: classifies example tools and tasks correctly; completes a first hands-on task; explains model, prompt and hallucination in own words.
| Topic | Core content | hands_on_type | Min |
|---|---|---|---|
| What AI is and how it differs | Generative AI versus search, automation and office tools; what stays human | diagnostic_poll | 30 |
| First hands-on | An easy, in-strength task on the learner's own work | copy_prompt_sandbox | 35 |
| First terms in use | Model, prompt, hallucination, anchored to the task just done | compare_and_rank | 15 |
| Wrap-up | Confidence and accuracy self-rating | none | 10 |

**S2 What assistants can do.** New skills: use assistants on documents, images and speech; predict where a task will fail. Outcomes: predicts then tests tasks inside and outside AI's strengths; explains token and context-window limits with an example.
| Topic | Core content | hands_on_type | Min |
|---|---|---|---|
| Capabilities | Text, documents, images and scans, speech on role tasks | copy_prompt_sandbox | 35 |
| Models and limits | Different models, tokens, context window as practical limits | compare_and_rank | 30 |
| Inside versus outside the frontier | Predict-then-test on mixed tasks | decision_scenario | 20 |
| Wrap-up | Self-rating | none | 5 |

**S3 Working with AI.** New skills: delegate, share or keep a task; write and refine prompts; estimate net time saved. Outcomes: sorts a task list with reasons; refined output meets a brief; gives a net-time estimate.
| Topic | Core content | hands_on_type | Min |
|---|---|---|---|
| Delegation | Test of value, risk, data and cost of checking | compare_and_rank | 30 |
| Prompting and refinement | Task, context, format, constraints; iteration | before_after_rewrite | 40 |
| Net value | Time with and without AI, including prompting and checking | tradeoff_slider_or_toggles | 15 |
| Wrap-up | Self-rating | none | 5 |

**S4 Trusting and using responsibly.** New skills: verify AI output; decide what data to share; review and coach AI-assisted work (leads). Outcomes: finds planted flaws and names the check; makes correct share, redact or withhold calls; leads state what they would ask when reviewing.
| Topic | Core content | hands_on_type | Min |
|---|---|---|---|
| Verification routines | Facts, numbers, conditions, reasoning, sources, by role | spot_the_flaw | 40 |
| Data decisions and accountability | Data categories, what to do instead, who stays accountable | decision_scenario | 30 |
| Lead review task | Review lens and coaching questions | compare_and_rank | 10 |
| Wrap-up | Self-rating | none | 10 |

**S5 AI in my work.** New skills: apply AI to a personal task; plan continued learning. Outcomes: a committed task and trigger; calibrated self-ratings; consolidated term use.
| Topic | Core content | hands_on_type | Min |
|---|---|---|---|
| Personal use cases | Own tasks, tested with the full loop | copy_prompt_sandbox | 45 |
| Commitment | Task, trigger and first step | commitment_card | 20 |
| Consolidation | Terms and habits revisited; compare with the S1 poll | diagnostic_poll | 20 |
| Close | Final self-rating | none | 5 |

## Evidence & Sources (appendix)
Found through web search; full documents not opened, so details come from search excerpts and need checking before being quoted to learners.

**Role and needs evidence**
- [Harvard Business School and BCG field experiment, jagged frontier](https://papers.ssrn.com/abstract=4573321): inside the frontier faster and more complete, outside it less correct (I1).
- [Noy and Zhang, productivity effects of generative AI, Science 2023](https://scale.stanford.edu/publications/experimental-evidence-productivity-effects-generative-artificial-intelligence): about 40% less time and higher quality on professional writing, tasks not requiring precise facts; real-world gains smaller after fact-checking (I3).
- [Microsoft and Carnegie Mellon, impact of generative AI on critical thinking](https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/1135061): confidence in AI linked to less critical thinking, self-confidence to more; correlational (I2).
- [Trane Technologies study of an AI assistant on administrative tasks](https://arxiv.org/pdf/2409.14511): gains vary by task (I1, I3); small sample.
- [Customer-service call-centre study](https://arxiv.org/html/2507.00513v1) and [Capterra survey](https://www.capterra.com/resources/how-ai-benefits-customer-service-operations/): clean-up work and accuracy worry (I2, I3).
- [Gallup, manager support](https://www.gallup.com/workplace/694682/manager-support-drives-employee-adoption.aspx), [CMI](https://www.managers.org.uk/wp-content/uploads/2026/06/cmi_aireport_executivesummary.pdf), [TechCrunch on a Monday.com survey](https://techcrunch.com/2026/10/21/ai-promises-productivity-but-for-managers-its-mostly-a-headache-for-now-says-new-survey): manager support and oversight (I7).
- [BCG, AI at work](https://www.bcg.com/publications/2024/ai-at-work-friend-foe) and [LSE/Protiviti](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf): training reach, training quality and job worry (I4, I6).
- [CIO on unapproved AI use](https://www.cio.com/article/4124760/roughly-half-of-employees-are-using-unsanctioned-ai-tools-and-enterprise-leaders-are-major-culprits.html) and [Salesforce survey](https://www.salesforce.com/uk/news/generative-ai-ethics-survey/): data behaviour (I5).
- [Harvard Business Publishing on hands-on learning](https://www.harvardbusiness.org/?p=7210): practitioner view of learning in work context (I6); weakest evidence in this set.
- [PwC, AI and the insurance workforce](https://www.pwc.com/us/en/industries/financial-services/library/pwc-ai-and-the-insurance-workforce.pdf): industry overlay on accountability and unchallenged outputs.

**Frameworks and constraints**
- [Anthropic AI Fluency framework](https://www.anthropic.com/ai-fluency/overview) (delegation, description, discernment, diligence), [McKinsey](https://www.mckinsey.com/capabilities/people-and-organization/our-insights/ai-fluency-the-next-foundation-of-us-economic-competitiveness), [Deloitte](https://www.deloitte.com/us/en/insights/industry/government-public-sector-services/tailored-ai-training-for-government.html), [US DOL](https://www.dol.gov/sites/dolgov/files/ETA/advisories/TEN/2025/TEN%2007-25/Attachment%20I%20(Accessible%20PDF).pdf), [CompTIA](https://www.comptia.org/en/blog/AI-Fluency-Not-Familiarity/): used to check coverage, not to set the design.
- [EC AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers) and [EIOPA opinion](https://www.eiopa.europa.eu/eiopa-publishes-opinion-ai-governance-and-risk-management-2025-08-06_en): regulatory context; no level of literacy mandated, EIOPA addresses supervisors.

**Evidence gaps:** no role-specific studies for case and document processing or operations roles beyond the items above; the vocabulary stance (I8) and role families are assumptions; learning-effectiveness evidence is mostly practitioner opinion; sources differ on enforcement of the EU literacy rule.

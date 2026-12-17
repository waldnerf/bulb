# 01 Analysis — My AI journey

Status: draft (hypothesis for review). Revision: v4.
Change from v3: needs are now organised by role, not industry; findings are synthesized into insights with explicit design and content consequences.

## Target Audience & Context
- **Who:** general, non-technical employees of an insurance organisation, in five role families (below). Exact roles to be confirmed.
- **Industry overlay (context only):** regulated, customer data everywhere, so data handling and accountability weigh more than in an average workplace. Everything else is driven by what people do in their role.
- **Starting comfort:** mixed, from never used to occasional and unstructured.
- **Format:** five sessions of 90 minutes (450 minutes).
- **Non-goal:** building, training or fine-tuning models ("use" fluency, not "build" fluency).

## Target Audience by Role & Needs
Role families are hypotheses to confirm. Evidence strength: strong (controlled or large independent study), indicative (vendor survey, small study, practitioner view), assumed (no role evidence found).

| Role family | Core tasks (use cases) | Where AI likely helps | Where AI is risky | Main need or worry | Evidence | So what |
|---|---|---|---|---|---|---|
| **Customer-facing** (service, intake) | Replying to customers, summarising a history, finding answers, translating | Drafting, tidying tone, translating, summarising | Wrong facts given to a customer; personal data pasted into a tool; fragmented output that needs fixing | Accuracy and customer trust (72% of service staff worry about accuracy); extra clean-up work reported | Indicative | Practise on real-style customer replies; make "check before it reaches the customer" the central habit; teach prompts that cut clean-up (format, length, structure) |
| **Case & document processing** (claims, underwriting support, similar file work) | Reading long files, extracting key facts, comparing documents, writing case notes, reading scans and images | Summarising and extracting from long documents; reading images and scans | A summary that drops a condition; unchallenged recommendation; blurred ownership of the decision | Not missing a detail; staying accountable | Indicative | Use long, messy documents as the main practice material; teach context-window limits through what the assistant misses; train verification against the source |
| **Operations & administration** | Emails, minutes, reports, scheduling, reformatting, data tidying | Summarising, note-taking, drafting, reformatting | Tasks where gain is small (one study: summarising +69% but writing emails +3%); sensitive information | Job security (admin work has been shrinking), little time or support to learn | Indicative | Show where AI really saves time and where it does not; address job worry directly and honestly; quick wins on summarising and note-taking |
| **Analyst & specialist** | Research, synthesising material, first drafts of analyses, checking reasoning | Drafting, structuring, exploring options | Outside the "jagged frontier": complex judgment tasks where AI users were 19% less likely to be correct | Over-trust of fluent output; weaker critical thinking when confidence in AI is high | Strong (field experiment, survey of 319 knowledge workers) | Teach prediction and testing of AI on hard tasks; keep the learner's own judgment first; verification routines for reasoning and sources |
| **Team leads & managers** | Reviewing others' work, coaching, setting expectations, deciding where AI fits | Drafting, preparing, summarising | Harder to judge work once AI is involved; unclear permissions | Low confidence (12% feel very confident leading AI-enabled teams); only 28% of staff strongly agree their manager supports AI use | Strong (Gallup) to indicative | Give leads a review lens (what to ask of AI-assisted work) and a coaching role; do not run a separate track, add a lead-oriented task in S4 and S5 |

**Shared across roles:** written and document-based daily work; wish to avoid errors reaching customers or files; uncertainty about when AI is worth using; worry about data and about roles.
**Largest differences:** how consequential an error is, how much customer data is handled, whether the person reviews others' work.

## Synthesis: Insights & So-Whats
| # | Insight (pattern across roles) | So what for design | So what for content | How we will know |
|---|---|---|---|---|
| I1 | **AI's usefulness is jagged and the boundary is invisible.** Strong gains on some tasks (about 12% more tasks, 25% faster in a field experiment), worse results on others (19% less likely to be correct), and gains vary by task even within admin work. | Practice must include tasks inside and outside the frontier, with learners predicting the result before testing it. Never teach "AI is good at X" as a fixed list. | Teach a way to test a task (try, compare with own result, note the cost of checking), plus a role-based task bank. Leave out tool feature tours and generic "top 10 uses". | Learners classify unseen tasks and say how they would test them |
| I2 | **Trust in AI lowers checking; self-confidence raises it.** Confidence in AI correlated with less critical thinking; confidence in one's own skill with more. Service staff already worry about accuracy. | "Build confidence" means calibrated confidence: confident in own judgment, sceptical of output. Alternate "my answer first, then AI's" with comparison. Quick wins early, error-finding next. | Role-specific verification routines (facts, numbers, conditions, sources). Leave out generic warnings about hallucination without practice. | Share of planted errors found; confidence rated alongside accuracy |
| I3 | **The visible gain hides the cost of prompting and checking.** Lab gains were reduced in practice by fact-checking and prompt-writing time; staff report clean-up work. | Measure net time (prompt + check + fix) in a timed with-and-without exercise. | A simple net-value habit and prompt structure (task, context, format, constraints) that reduces clean-up. Leave out prompt tricks and long frameworks. | Learners estimate net time saved and report it honestly |
| I4 | **Job worry is real and role-specific.** Highest for admin and frontline staff; regular users worry more than non-users. | Address it openly in S1 without false reassurance. Position the learner as the person who directs, judges and is accountable. | Show what stays human (judgment, discretion, relationships, sensitive information). Leave out predictions about jobs. | Self-reported concern at start and end; participation in S1 discussion |
| I5 | **Data risk is a behaviour, not a knowledge gap.** Roughly half of workers use unapproved tools and many share sensitive data; many do not know how to use AI safely. | Decision practice in the moment ("share, redact or do not share") with role-realistic data. No policy reading in plenary. | Three or four plain data categories, what to do instead (approved tool, redact), who to ask. Depends on the company policy (open question). Leave out legal detail. | Correct share / redact / do-not-share calls |
| I6 | **Learning sticks when it happens on the learner's own tasks.** Practitioner evidence (weak) favours hands-on practice in real work context, with peer exposure and low stakes. | Every session uses non-sensitive real tasks from the learner's role; peer comparison; short input, long practice. | Role-based task bank prepared in advance; vocabulary only at the moment it changes a decision (see I8). | Learners bring and use their own tasks; transfer commitment in S5 |
| I7 | **Managers are the bottleneck, and their job is different.** They need to review and coach, not just use. | Give leads a review lens within the same sessions rather than a separate track. | A short checklist for reviewing AI-assisted work and a coaching question set. Leave out management theory. | Leads can name what they would ask for when reviewing AI-assisted work |
| I8 | **Vocabulary earns its place by changing a decision.** (Sponsor requirement: key terms, what AI is, how it differs from other tools, models, tokens.) No role-specific research was found; this is a design stance to test. | Introduce each term when a task makes it matter, then revisit in S5. | Model (why results differ), prompt, token and context window (why long documents are cut off or forgotten), hallucination (why check), multimodal (reading images and scans). A one-page glossary as take-away. Leave out technical internals. | Learners use terms correctly in their own explanations |

**Design principles that follow**
1. Every session runs predict, try, compare, judge on role-relevant tasks.
2. Calibrated confidence: learners confident in their own judgment, sceptical of output.
3. Practice material is role-specific and prepared in advance; no generic examples.
4. Terms appear when they change a decision, then are consolidated.
5. Address job worry and data behaviour directly, in practice, not in slides.

**Content in / out**
| In | Out |
|---|---|
| What AI is and how it differs from search, automation and other tools, kept to what changes decisions | Technical internals, history of AI, model architecture |
| What assistants can do, including documents, images and scans, speech | Tool-specific feature tours |
| Models, tokens and context windows as practical limits | Model rankings and benchmarks |
| Delegation test, prompt structure, net-value habit | Prompt tricks and long frameworks |
| Verification routines by role; share / redact / do-not-share decisions | Legal analysis and regulatory detail beyond the company policy |
| Review lens for leads; personal use cases and commitment | Separate tracks per role |

## Objectives & How We Reach Them
Overall aim: **AI fluency and calibrated confidence**: colleagues who understand what AI is, choose and use it deliberately, check what it produces, and use it responsibly in their own work.

| # | Objective (observable) | Insights | How we reach it | Evidence it worked |
|---|---|---|---|---|
| O1 | Explain what generative AI is and how it differs from search, automation and ordinary office tools; use the key terms correctly | I4, I8 | S1: context, honest framing, first hands-on win, terms at the point of use | Classifies example tools and tasks; explains terms in own words |
| O2 | Describe what assistants can and cannot do (text, documents, images, voice) and why models and limits matter | I1, I8 | S2: capability tour on role tasks inside and outside the frontier; models, tokens and context window through limits | Predicts then tests tasks; explains a limit with an example |
| O3 | Decide which tasks to delegate, share or keep, using a simple test | I1, I3 | S3: delegation sorting on real tasks | Sorts a task list with reasons naming risk, value and data |
| O4 | Write clear prompts and refine results; judge net time saved | I3, I6 | S3: guided prompt practice, before/after, timed with-and-without | Prompt and refined result meet a brief; net time estimate |
| O5 | Check AI output for errors, gaps and weak reasoning; leads review and coach AI-assisted work | I2, I7 | S4: spot-the-flaw on role-realistic outputs; review exercise for leads | Planted flaws found; verification steps named |
| O6 | Make correct share / redact / do-not-share calls and stay accountable for AI-assisted work | I5 | S4: decision scenarios with role-realistic data | Correct calls; explains accountability |
| O7 | Feel confident enough, in a calibrated way, to use AI on a real task and keep learning | I2, I4, I6 | S5: personal use cases and commitment; confidence and accuracy self-ratings across the journey | Calibrated confidence; a committed task and trigger |

Needs poll before or at the start of S1 validates the role families and the "assumed" needs.

## Core Topics & Grouping into Sessions
Types: F foundation, A applied, J judgment. A proposal for `addie-design` to refine into topics with `topic_duration_min`.

| Session | Why this grouping | Topics | Objective | Approx. minutes (of 90) |
|---|---|---|---|---|
| S1 AI in context | A shared mental model, honest framing of worry, and a first win before any caution | What AI is and how it differs (F); first hands-on on an easy, in-frontier task (A); core terms introduced in use: model, prompt, hallucination (F) | O1 | Context and framing 30, first hands-on 35, terms 15, wrap 10 |
| S2 What assistants can do | Capabilities and limits become concrete when tried on role tasks, including the edge | Capabilities incl. documents, images, scans, speech (F); models, tokens and context window as limits (F); inside versus outside the frontier (J) | O2 | Capabilities 35, limits and models 30, frontier test 20, wrap 5 |
| S3 Working with AI | Delegation and prompting form one working loop; net time keeps expectations honest | Delegation test (A); prompt structure and refinement (A); net-value estimate (A) | O3, O4 | Delegation 30, prompting 40, net time 15, wrap 5 |
| S4 Trusting and using responsibly | The two risk habits: checking output and protecting data; leads add the review lens | Verification routines by role (J); data decisions and accountability (J); review lens for leads (J) | O5, O6 | Verification 40, data 30, lead review 10, wrap 10 |
| S5 AI in my work | Consolidates and turns learning into calibrated confidence on the learner's own tasks | Personal use cases (A); commitment and next steps (A); consolidation of terms and habits (F) | O7 | Own use cases 45, commitment 20, consolidation 20, close 5 |

Confidence is built across all sessions: self-rating of confidence and of predicted accuracy at the start and end of each session.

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

## Open Questions & Decisions Needed
1. Do these five role families match who will attend? Which are largest?
2. Can a short needs poll run before or at the start of S1 to validate the assumed needs?
3. Which AI assistant and models will learners have at work, and what data may they use in practice?
4. Is there a company AI and data policy that S4 must follow?
5. Delivery: live with a trainer for all five sessions, group sizes, and can learners bring their own non-sensitive tasks?
6. Is regulatory content in scope beyond the company policy?
7. What does the sponsor count as success?

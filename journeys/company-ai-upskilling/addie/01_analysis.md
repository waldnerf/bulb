# 01 Analysis — My AI journey

Status: draft (hypothesis for review). Revision: v3.
Change from v2: research now starts from the audience's needs and challenges; objectives trace to those needs; a pre-session needs poll is proposed to validate frontline needs.

## Target Audience & Context
- **Who:** general employees of an insurance organisation, non-technical, across functions. Exact functions to be confirmed (see Open Questions).
- **Starting comfort:** mixed, from never having used an AI assistant to occasional unstructured use.
- **Realities:** regulated, document-heavy and customer-facing work; five sessions of 90 minutes (450 minutes in total).
- **Non-goal:** building, training or fine-tuning models. In the terms of the Deloitte framework (see Sources), this journey targets "use" fluency, not "build" fluency.

## Audience Needs & Challenges
Found first, through web search, before looking at frameworks. Strength: **strong** (large or independent survey), **indicative** (vendor, advocacy or small study), **assumed** (no role-specific evidence; to validate with learners).

| # | Need or challenge | Segments | Evidence and source | Strength | Implication |
|---|---|---|---|---|---|
| N1 | Do not know how to use AI without exposing sensitive data; unapproved tool use is common | All, especially customer-facing and claims | About 60% of planned users unsure how to use AI with trusted data or keep data secure ([Salesforce, 2023](https://www.salesforce.com/uk/news/generative-ai-ethics-survey/)); roughly half of workers use unapproved tools and many share sensitive data ([BlackFog and Cybernews via CIO](https://www.cio.com/article/4124760/roughly-half-of-employees-are-using-unsanctioned-ai-tools-and-enterprise-leaders-are-major-culprits.html)); insurers name data privacy and security as top concerns ([SAS](https://www.sas.com/en_us/news/press-releases/2024/october/generative-ai-in-insurance-research-study.html)) | Indicative to strong (vendor surveys, consistent direction) | Make data-sharing judgment a first-class skill, tied to company policy |
| N2 | Worry about accuracy and about trusting output; risk of unchallenged outputs | Customer-facing, claims and underwriting, specialists | 72% of customer-service staff worried about accuracy of AI-provided information ([Capterra](https://www.capterra.com/resources/how-ai-benefits-customer-service-operations/)); PwC warns of unchallenged recommendations and missed nuance in complex claims ([PwC](https://www.pwc.com/us/en/industries/financial-services/library/pwc-ai-and-the-insurance-workforce.pdf)) | Indicative | Practise checking output on realistic cases, not only warning about errors |
| N3 | AI can add clean-up work instead of removing it | Customer-facing, operations | Small qualitative study of 13 call-centre staff reporting fragmented outputs and corrections ([arXiv 2507.00513](https://arxiv.org/html/2507.00513v1)) | Indicative (small study) | Teach prompting and delegation so effort is saved, and set honest expectations |
| N4 | Unclear where and when AI is useful for their own work | All | Unclear use case was the top barrier to adoption in Gallup's data ([Gallup](https://www.gallup.com/workplace/694682/manager-support-drives-employee-adoption.aspx)); BCG leaders cite uncertainty about when to use GenAI ([BCG](https://www.bcg.com/publications/2024/ai-at-work-friend-foe)) | Strong (Gallup) | Anchor practice in the learner's own tasks; build a delegation habit |
| N5 | Training that is too thin or too generic does not build confidence | All | Only about 30% of managers and 28% of frontline staff trained on how AI changes their jobs ([BCG](https://www.bcg.com/publications/2024/ai-at-work-friend-foe)); confidence rose with beneficial training but barely with poor training ([LSE/Protiviti](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf)) | Indicative to strong | Hands-on, role-relevant practice with quick wins; measure confidence |
| N6 | Job worry and pressure to produce more | All, frontline in particular | 49% of regular AI users believe their job may disappear within ten years versus 24% of non-users ([BCG](https://www.bcg.com/publications/2024/ai-at-work-friend-foe)); over 40% of entry-level employees expect major job impact within three years ([PwC](https://www.pwc.com/us/en/industries/financial-services/library/pwc-ai-and-the-insurance-workforce.pdf)) | Indicative | Address the concern openly; position AI as a tool that people direct and are accountable for |
| N7 | Managers lack confidence and support for teams; oversight of AI-assisted work is harder | Team leads | Only 28% of employees strongly agree their manager supports AI use ([Gallup](https://www.gallup.com/workplace/694682/manager-support-drives-employee-adoption.aspx)); 12% of managers feel very confident leading AI-enabled teams ([CMI](https://www.managers.org.uk/wp-content/uploads/2026/06/cmi_aireport_executivesummary.pdf)); evaluating work is harder after AI adoption ([Monday.com survey via TechCrunch](https://techcrunch.com/2026/10/21/ai-promises-productivity-but-for-managers-its-mostly-a-headache-for-now-says-new-survey)) | Strong (Gallup), indicative (others) | Include review and coaching practice for leads |
| N8 | Blurred accountability for AI-assisted decisions | Claims, underwriting, managers | PwC: AI can blur ownership of underwriting, claims and pricing decisions ([PwC](https://www.pwc.com/us/en/industries/financial-services/library/pwc-ai-and-the-insurance-workforce.pdf)) | Indicative | Make "the person stays accountable" explicit and practised |
| N9 | Basic understanding of what AI is, its vocabulary and the range of models | All | Requested by the sponsor; consistent with fluency frameworks (see Sources); no role-specific survey found | Assumed | Validate with a pre-session poll and adjust depth |

**Evidence gaps:** most surveys cover executives, customer-service staff in general or all workers. No role-specific data was found for insurance claims handlers, underwriters or administrative staff. Needs N3, N8 and N9 and the segment use cases below should be validated with the actual learners, for example through a short needs poll before or at the start of S1.

## Target Learner Persona (Review Lens)
The persona covers the whole audience and draws on the needs above. Segments are hypotheses to confirm with learners; no segment is excluded by the content.

| Segment | Typical use cases | Starting comfort | What matters most | Likely friction & blind spots |
|---|---|---|---|---|
| Customer-facing (service, intake, front office) | Drafting and tidying replies, summarising a customer history, translating, finding answers in internal knowledge | Low to medium | Accuracy and tone toward customers; speed in the moment | Trusting a fluent answer; exposing personal data in a prompt |
| Claims and underwriting support | Summarising long files and documents, extracting key facts, comparing documents, drafting notes, reading images or scans | Low to medium | Not missing a detail in a case; defensible decisions | Summaries that drop a condition; unclear limits of image and document reading |
| Operations and administration | Drafting emails, minutes and reports; reformatting; spreadsheets and data tidying; scheduling and routine requests | Medium | Time saved this week on routine work | Vague one-line prompts, then disappointment; not knowing which tool or model to pick |
| Specialist and analyst roles (non-technical) | Research, synthesising material, first drafts of analyses, checking reasoning, exploring data | Medium | Quality of reasoning and sources | Over-reliance; confusing fluent output with verified fact; difficulty seeing how model choice changes results |
| Team leads and managers | Reviewing AI-assisted work, coaching the team, setting expectations, deciding where AI fits | Low to medium | Team trust, risk and accountability | Not knowing what to check or what to permit; worry about the team's roles |

**Shared across segments:** written, document-based daily work; need for confidence before use; concern about data, errors and what AI means for their role (see Sources: BCG).
**Biggest differences:** how much customer data is touched, how consequential an error is, and whether the person reviews others' work.

## Objectives & How We Reach Them
Overall aim: **AI fluency and confidence**: colleagues who understand what AI is, choose and use it deliberately, check what it produces, and use it responsibly in their own work.

| # | Objective (observable) | Needs | How we reach it | Evidence it worked |
|---|---|---|---|---|
| O1 | Explain what generative AI is and how it differs from search, automation, rules-based software and ordinary office tools; use the key terms correctly | N9, N6 | Context and vocabulary first, with contrast examples and classify-the-tool exercises (S1) | Classifies example tools and tasks correctly; explains each key term in own words |
| O2 | Describe what assistants can and cannot do (text, documents, images, voice) and why different models behave differently | N9, N3, N4 | Capability tour with live hands-on and a model and token primer (S2) | Matches tasks to capabilities and limits; explains context window and token limits with an example |
| O3 | Decide which tasks to delegate to AI, which to share and which to keep | N4, N3, N8 | Delegation sorting practice on real work tasks (S3) | Sorts a task list with reasons that name risk, value and data |
| O4 | Write clear prompts (task, context, format) and refine a result over several turns | N3, N5 | Guided prompt practice and before/after rewrites (S3) | Produces a prompt and a refined result that meet a stated brief |
| O5 | Check AI output: spot invented facts, gaps, weak reasoning and bias before use; for leads, review and coach AI-assisted work | N2, N7 | Spot-the-flaw practice on realistic outputs, with a review exercise for leads (S4) | Finds the planted flaws; states what would be verified and how |
| O6 | Share data responsibly and stay accountable for AI-assisted work | N1, N8 | Data-sharing judgment scenarios and short rules of thumb, tied to company policy and regulation (S4) | Makes correct share / do-not-share calls; explains accountability |
| O7 | Feel confident enough to use AI on a real task and keep learning | N5, N6, N4 | Applied personal use cases and a commitment (S5), with confidence self-ratings across the journey | Confidence self-rating rises; a concrete task and trigger are committed to |

Every need N1-N9 is covered by at least one objective. Pre-session needs poll (validates N3, N8, N9 and the segments): opens S1.

## Core Topics & Grouping into Sessions
Topics marked F (foundation: vocabulary and context), A (applied skill) or J (judgment). This is a proposal for `addie-design` to refine into topics with `topic_duration_min`.

| Topic | Type | Objective |
|---|---|---|
| What AI is: a short context, and generative AI versus search, automation and other tools | F | O1 |
| Key terms: model, prompt, token, context window, training data, hallucination, multimodal | F | O1, O2 |
| What assistants can do: write, summarise, translate, analyse documents, read images and scans (image to text), speech; where each breaks | F | O2 |
| Models and tools: families and sizes, general versus specialised, choosing; tokens, context limits and cost | F | O2 |
| Delegation: which work to hand over, share or keep | A | O3 |
| Description: prompts with task, context and format; iteration | A | O4 |
| Discernment: checking facts, reasoning, completeness and bias | J | O5 |
| Diligence: data handling, policy and regulation, transparency, accountability | J | O6 |
| Confidence and own practice: personal use cases, habits, commitment, continued learning | A | O7 |

| Session | Grouping rationale | Topics | Approx. minutes (of 90) |
|---|---|---|---|
| S1 AI in context | Everything later depends on a shared mental model and vocabulary | What AI is; key terms | Context 35, terms 40, check 15 |
| S2 What assistants can do | Capabilities and the model landscape make the later skills concrete | Capabilities; models and tokens | Capabilities 45, models and tokens 35, wrap 10 |
| S3 Working with AI | Delegation and prompting are one working loop | Delegation; description | Delegation 35, prompting 45, wrap 10 |
| S4 Trusting and using responsibly | Checking output and protecting data are the two risk habits | Discernment; diligence | Discernment 45, diligence 35, wrap 10 |
| S5 AI fluency in my work | Consolidates and builds confidence on the learner's own tasks | Confidence and own practice; review of O1-O7 | Own use cases 50, commitment 20, review 20 |

Confidence is built across all five sessions (low-stakes practice, quick wins, a self-rating at start and end), not only in S5.

## Evidence & Sources
Audience-needs sources are linked inside the needs table above. The sources below cover frameworks, regulation and use cases. All were found through web search; the full documents were not opened, so details come from search excerpts and should be checked before being quoted in learner-facing content. Several 2026 items appear in the results as reported by the search tool.

| Source | Type | Used for |
|---|---|---|
| [McKinsey, AI fluency: the next foundation of US economic competitiveness](https://www.mckinsey.com/capabilities/people-and-organization/our-insights/ai-fluency-the-next-foundation-of-us-economic-competitiveness) | Consultancy | Fluency as knowing when to delegate to AI and how to check and improve output; continuous, peer-based learning and manager coaching |
| [Deloitte, tailored AI training for government](https://www.deloitte.com/us/en/insights/industry/government-public-sector-services/tailored-ai-training-for-government.html) | Consultancy | "Use" versus "build" fluency; tailor training to type and intensity |
| [US Department of Labor, AI Literacy Framework (TEN 07-25)](https://www.dol.gov/sites/dolgov/files/ETA/advisories/TEN/2025/TEN%2007-25/Attachment%20I%20(Accessible%20PDF).pdf) | Government | AI literacy as a foundation; a starting point meant to evolve |
| [Interface, AI literacy in the workplace framework](https://www.interface-eu.org/index.php/publications/ai-literacy-workplace-framework) | Policy brief | Tiers by use intensity rather than job title; link to EU AI Act Article 4 |
| [CompTIA, AI fluency not familiarity](https://www.comptia.org/en/blog/AI-Fluency-Not-Familiarity/) | Industry body | Familiarity with tools differs from fluency |
| [Anthropic, AI Fluency framework](https://www.anthropic.com/ai-fluency/overview) | Vendor framework (CC BY-NC-SA 4.0) | Four competencies (delegation, description, discernment, diligence), used here to shape O3-O6 |
| [European Commission, AI literacy Q&A](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers) | Official | Article 4: literacy expected of staff using AI; no specific level mandated and no obligation to measure knowledge |
| [European Commission, AI literacy framework for education](https://education.ec.europa.eu/es/whats-new/news/new-ai-literacy-framework-helps-schools-prepare-learners-for-the-age-of-artificial-intelligence) | Official (schools) | Shared language: engage with, create with, manage (and possibly shape) AI; designed for schools, so only a loose reference |
| [EIOPA, Opinion on AI governance and risk management](https://www.eiopa.europa.eu/eiopa-publishes-opinion-ai-governance-and-risk-management-2025-08-06_en) | Regulator | Data governance, human oversight and explainability expectations for insurers; addressed to supervisors, not an employee-training standard |
| [Bain, generative AI in insurance](https://www.bain.com/insights/generative-ai-in-insurance/) | Consultancy | Start with simple internal use cases with human oversight: knowledge assistant, claims file summaries, first-notice-of-loss assistant |
| [BCG, AI at work](https://www.bcg.com/publications/2024/ai-at-work-friend-foe) | Consultancy survey (13,102 employees) | Only about 30% of managers and 28% of frontline staff trained; job worry highest among regular users |
| [LSE/Protiviti generational survey](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf) | Industry-sponsored survey | Training quality matters: confidence rose with beneficial training, barely with poor training |

**What the evidence supports for this design**
- Fluency is judged by delegating well and checking output, not by tool familiarity (McKinsey, CompTIA, Anthropic).
- Training quality drives confidence and adoption, so sessions should be practical and tied to the learner's own tasks (BCG, LSE/Protiviti).
- Tailor to use intensity and role (Deloitte, Interface), which is why the persona is segmented and S5 uses personal use cases.
- Regulation expects staff literacy without prescribing a level (EC Q&A); insurance supervisors focus on governance, oversight and data (EIOPA).

**Caveats:** the results disagree on how strictly Article 4 is enforced and on the framework's current status; vendor and consultancy surveys use different samples; insurance-specific data is mostly from 2023-2024 reports.

## Open Questions & Decisions Needed
1. Which functions are in the audience? Confirm or correct the five segments and their use cases; can a short needs poll run before S1 to validate N3, N8 and N9?
2. Which AI assistant (and which models) will learners actually have at work? This sets the hands-on practice and the S2 content.
3. Is there a company AI and data policy that S4 must follow?
4. Delivery: live with a trainer for all five sessions, weekly or per team, and what group sizes?
5. Is regulatory content (EU AI Act literacy, EIOPA) in scope, or only practical data-handling rules?
6. What does success look like to the sponsor: confidence, adoption, time saved, fewer incidents?

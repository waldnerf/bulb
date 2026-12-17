# 01 Analysis — My AI journey

Status: draft (hypothesis for review). Revision: v2.
Change from v1: persona widened to the whole audience; core AI-fluency topics added; story spine removed; objectives and approach added; grounded in a web research pass.

## Target Audience & Context
- **Who:** general employees of an insurance organisation, non-technical, across functions. Exact functions to be confirmed (see Open Questions).
- **Starting comfort:** mixed, from never having used an AI assistant to occasional unstructured use.
- **Realities:** regulated, document-heavy and customer-facing work; five sessions of 90 minutes (450 minutes in total).
- **Non-goal:** building, training or fine-tuning models. In the terms of the Deloitte framework (see Sources), this journey targets "use" fluency, not "build" fluency.

## Target Learner Persona (Review Lens)
The persona covers the whole audience. Segments below are hypotheses to confirm; no segment is excluded by the content.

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

| # | Objective (observable) | How we reach it | Evidence it worked |
|---|---|---|---|
| O1 | Explain what generative AI is and how it differs from search, automation, rules-based software and ordinary office tools; use the key terms correctly | Context and vocabulary first, with contrast examples and classify-the-tool exercises (S1) | Classifies example tools and tasks correctly; explains each key term in own words |
| O2 | Describe what assistants can and cannot do (text, documents, images, voice) and why different models behave differently | Capability tour with live hands-on and a model and token primer (S2) | Matches tasks to capabilities and limits; explains context window and token limits with an example |
| O3 | Decide which tasks to delegate to AI, which to share and which to keep | Delegation sorting practice on real work tasks (S3) | Sorts a task list with reasons that name risk, value and data |
| O4 | Write clear prompts (task, context, format) and refine a result over several turns | Guided prompt practice and before/after rewrites (S3) | Produces a prompt and a refined result that meet a stated brief |
| O5 | Check AI output: spot invented facts, gaps, weak reasoning and bias before use | Spot-the-flaw practice on realistic outputs (S4) | Finds the planted flaws; states what would be verified and how |
| O6 | Share data responsibly and stay accountable for AI-assisted work | Data-sharing judgment scenarios and a short rules-of-thumb, tied to company policy and regulation (S4) | Makes correct share / do-not-share calls; explains accountability |
| O7 | Feel confident enough to use AI on a real task and keep learning | Applied personal use cases and a commitment (S5), with confidence self-ratings across the journey | Confidence self-rating rises; a concrete task and trigger are committed to |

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
Found through web search; the full documents were not opened, so details come from search excerpts and should be checked before being quoted in learner-facing content. Several 2026 items appear in the results as reported by the search tool.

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
1. Which functions are in the audience? Confirm or correct the five segments and their use cases.
2. Which AI assistant (and which models) will learners actually have at work? This sets the hands-on practice and the S2 content.
3. Is there a company AI and data policy that S4 must follow?
4. Delivery: live with a trainer for all five sessions, weekly or per team, and what group sizes?
5. Is regulatory content (EU AI Act literacy, EIOPA) in scope, or only practical data-handling rules?
6. What does success look like to the sponsor: confidence, adoption, time saved, fewer incidents?

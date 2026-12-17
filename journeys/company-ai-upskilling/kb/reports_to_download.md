# Reports to download manually

I could not open these pages, so access labels are guesses from the link type: **Open** = direct page or PDF seen in search results; **Registration** = vendor report that usually asks for a form; **Paywall** = journal or membership. Please confirm when you click.

How to hand them back: save each PDF into `journeys/company-ai-upskilling/kb/reports/` (git-ignored, to respect copyright) and tell me. I will extract the figures into the right `kb/` note and flag what changes in the design.

## Priority 1: fills the biggest evidence gaps
Gap A = no role-specific or insurance-specific data (claims, underwriting, service). Gap B = no employee-workshop evidence on fear and confidence. Gap C = what staff actually do with data.

| # | Report | Publisher, year | Access | What to extract | Feeds |
|---|---|---|---|---|---|
| 1 | [AI and the insurance workforce](https://www.pwc.com/us/en/industries/financial-services/library/pwc-ai-and-the-insurance-workforce.pdf) | PwC | Open (direct PDF) | Skills and role shifts for claims, underwriting and service; the entry-level survey figure; accountability for AI-assisted decisions | Gap A; kb/s4, analysis HN4, HN6 |
| 2 | [Embracing the human challenges](https://kpmg.com/us/en/articles/2025/embracing-the-human-challenges.html) | KPMG, 2025 | Open | Workload shift for underwriters, training recommendations | Gap A |
| 3 | [Are insurers truly ready to scale gen AI?](https://www.deloitte.com/us/en/insights/industry/financial-services/scaling-gen-ai-insurance.html) | Deloitte, 2024 | Open | Workforce skills readiness by function, survey of 200 insurance executives | Gap A |
| 4 | [Generative AI in the insurance industry](https://www.ibm.com/thought-leadership/institute-business-value/report/insurance-generative-ai) | IBM Institute for Business Value | Registration | Employee-facing use cases, insurer concerns, skills gaps | Gap A |
| 5 | [Generative AI in insurance](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-gl/insights/insurance/documents/ey-gl-generative-ai-in-insurance-05-2024.pdf) | EY, May 2024 | Open (direct PDF) | Survey of 200 insurers: current use cases and workforce implications | Gap A |
| 6 | [AI at Work: Friend and Foe](https://www.bcg.com/publications/2024/ai-at-work-friend-foe) | BCG, 2024 | Open | Full survey tables by role and seniority: training reach, job worry, confidence; check for a newer edition | HN4, HN5; kb/s5 |
| 7 | [Manager support drives employee AI adoption](https://www.gallup.com/workplace/694682/manager-support-drives-employee-adoption.aspx) | Gallup | Open page, full data may need registration | Exact percentages, barrier ranking, role breakdowns | HN6, HB4; kb/s4 |
| 8 | [AI report, executive summary](https://www.managers.org.uk/wp-content/uploads/2026/06/cmi_aireport_executivesummary.pdf) | Chartered Management Institute, 2026 | Open summary; full report likely registration or membership | Manager confidence and what managers want from training | HN6 |
| 9 | [LSE and Protiviti generational survey](https://www.protiviti.com/sites/default/files/2026-11/lse-generational-surveyreport-bklt-1026-na-en-protiviti.pdf) | LSE and Protiviti, 2026 | Open (direct PDF) | Training quality versus confidence by age and role; adoption rates | Gap B; kb/s5 |
| 10 | [The Shadow AI Surge](https://www.manageengine.com/survey/shadow-ai-surge-enterprises/) | ManageEngine | Registration (PDF is on a download host) | Unapproved tool use, what data is shared, trust in tools | Gap C; HN5 |
| 11 | [Shadow AI workplace survey 2026](https://www.pagerduty.com/blog/ai/shadow-ai-workplace-survey-2026/) | PagerDuty and Wakefield | Open | Use against policy, reasons | Gap C |
| 12 | State of Service report (search the title on salesforce.com) | Salesforce | Registration (form page) | Service-agent views on AI accuracy, trust and workload | Gap A for customer-facing; HN2 |
| 13 | [Research drop: empowering managers for an AI-first future](https://techcommunity.microsoft.com/blog/microsoftvivablog/research-drop-empowering-managers-for-an-ai-first-future/4468191) | Microsoft Viva | Open | Manager coaching figures (prompt libraries, 1:1 coaching) | HN6 |
| 14 | Digital Work Trends Report (search the title) | Slingshot | Registration | Middle-manager reinforcement of AI expectations | HN6 |
| 15 | Monday.com and Nielsen survey of directors and senior managers (see the [TechCrunch article](https://techcrunch.com/2026/10/21/ai-promises-productivity-but-for-managers-its-mostly-a-headache-for-now-says-new-survey) for the title) | Monday.com | Registration | Oversight difficulty, control worries | HN6 |

## Priority 2: original papers behind figures I quoted from excerpts
Download these to confirm the numbers before they reach learner-facing content.

| # | Paper | Access | Check |
|---|---|---|---|
| 16 | [Navigating the jagged technological frontier](https://papers.ssrn.com/abstract=4573321) (SSRN) and the [Organization Science version](https://pubsonline.informs.org/doi/full/10.1287/orsc.2025.21838) | SSRN open; journal paywall | 12%, 25% and 19% figures; the two versions differ slightly |
| 17 | [Noy and Zhang, Science 2023](https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1_0.pdf) | Open working paper | 40% time, 18% quality, follow-up usage |
| 18 | [Microsoft and CMU, critical thinking and generative AI, CHI 2025](https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/1135061) | Open | 319 workers; confidence effects; correlational |
| 19 | [Lost in the Middle, TACL 2024](https://aclanthology.org/2024.tacl-1.9.pdf) | Open | Which models were tested; position effect size |
| 20 | [Trane Technologies study of an AI assistant](https://arxiv.org/pdf/2409.14511) | Open | 69% and 3% task gains; sample of 63 |
| 21 | [Generative search engines audit (Stanford HAI summary)](https://hai.stanford.edu/news/generative-search-engines-beware-facade-trustworthiness) and the original audit paper | Open | The 51.5% supported-statements figure |
| 22 | [How People Use ChatGPT, NBER](https://www.nber.org/papers/w34255) | NBER; download may need registration | 40% writing share; editing versus creating |
| 23 | [Sales training: effects of spaced practice](https://www.emerald.com/insight/content/doi/10.1108/03090591011010299/full/html) | Paywall | Transfer quality result for 64 bank employees |
| 24 | ASIC trial report (AWS, 2024; search "ASIC AWS generative AI summarisation proof of concept") | Open, possibly by request | Scoring rubric and the model used |

## Priority 3: regulation and frameworks (open, for accuracy)
| # | Document | Why |
|---|---|---|
| 25 | [EIOPA Opinion on AI governance and risk management](https://www.eiopa.europa.eu/publications/opinion-artificial-intelligence-governance-and-risk-management_en) | Whether it covers generative AI use by staff |
| 26 | [EDPB ChatGPT taskforce report](https://edpb.europa.eu:443/system/files/2024-05/edpb_20240523_report_chatgpt_taskforce_en.pdf) and the EDPB opinion on AI models | Confirm what is and is not said about personal data in prompts |
| 27 | [Long and Magerko competency model](https://arxiv.org/pdf/2108.05809) | The full list of 17 competencies |
| 28a | [Anthropic AI Fluency Framework: overview](https://www.anthropic.com/ai-fluency/overview), the course on [Coursera](https://www.coursera.org/learn/ai-fluency-framework-foundations) (free, may ask you to sign in) and the framework and cheat-sheet PDFs linked from the overview (search results showed files on www-cdn.anthropic.com, not opened) | Exact definitions of the sub-parts of each D, and the cheat sheet |
| 28 | [McKinsey, AI fluency](https://www.mckinsey.com/capabilities/people-and-organization/our-insights/ai-fluency-the-next-foundation-of-us-economic-competitiveness) and [US DOL AI Literacy Framework](https://www.dol.gov/sites/dolgov/files/ETA/advisories/TEN/2025/TEN%2007-25/Attachment%20I%20(Accessible%20PDF).pdf) | Definitions and skill lists for the coverage check |

## Still missing and not findable by search
- A role-specific study of claims handlers or underwriters using generative AI day to day.
- A controlled workshop trial on employees' fear and confidence.
- A source stating in terms what staff may type into a chatbot.
If your company, sponsor or an industry body (for example an insurance association or training provider) holds internal data or reports on these, those would be worth more than any of the above.

## Added after scan 2 (2026-12-17)
Save PDFs in `kb/reports/` and ask for an ingest.

| # | Item | Why | Access guess |
|---|---|---|---|
| 29 | Nature Human Behaviour 2025, experiments on AI-written replies labelled human or AI (empathy penalty) | Customer-facing disclosure evidence is from secondary coverage only | Journal paywall; check institutional access or the author preprint |
| 30 | CJR Tow Center, "AI Search Has a Citation Problem" (full report) | Confirm the headline error figures before quoting | Free on cjr.org |
| 31 | RealDocBench (arXiv 2606.07401) per-capability tables and VAREX (arXiv 2603.15118) full model tables | Field-level error rates for handwriting, checkboxes, blank fields | Free on arXiv |
| 32 | Verisk Mozart case study and the Chubb claim-question paper | Insurance-document accuracy; locate the Chubb paper (link not captured) | Free |
| 33 | Gap Inc. partnership-training experiment (arXiv 2604.08678) results section | Only randomised training-versus-training result found | Free on arXiv |
| 34 | Anxiety-paradox field experiment (Chinese carmaker, conference paper) full text | Employee fear evidence is from an abstract | Conference proceedings; may need registration |
| 35 | EIOPA Opinion on AI governance and risk management (Aug 2025) full text | Staff-level duties for insurers | Free on eiopa.europa.eu |
| 36 | Korn Ferry or the underlying working paper on managers reviewing AI agents | Leads' review evidence is from a summary | Check the original working paper |
| 37 | Insurer or regulator disclosure rules for AI in customer communications (your market) | Gap G13 | Compliance team |

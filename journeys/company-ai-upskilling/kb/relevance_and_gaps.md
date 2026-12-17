# Topic relevance per session and KB gaps analysis

Built 2026-12-17 from `addie/01_analysis.md` (roles, objectives), Variant B with Refinements 1 to 3, and the `kb/` notes. Relevance ratings are judgments from the role analysis, not measured; the needs poll in S1 should confirm them.

## 1. Relevance of topics by session and role family

Scale: **H** = central to this role family's daily work or main worry; **M** = useful, partly relevant; **L** = rarely applies. Role families: **CF** customer-facing, **CD** case and document processing, **OA** operations and administration, **AS** analyst and specialist, **TL** team leads. Priority: **Core** (protect the time), **Standard**, **Light** (cut first if time is short).

### S1 AI in context
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| Introduction to AI (next-word idea, why it errs) | H | H | H | H | H | Core | Demystify goal; the mechanism explains every later caution |
| AI versus search and other tools, cited answers | M | H | M | H | M | Core | Analysts and file workers research and check sources; misconception "it looks things up" |
| First hands-on task on own text | H | H | H | M | M | Core | A first success lowers worry (HN4) |
| First terms: model, prompt, hallucination | M | M | M | M | M | Standard | Needed for later sessions; three terms only |
| What stays human; job worry addressed openly | M | M | H | M | H | Standard | Job security worry is strongest in administration |
| Confidence and fear self-rating (baseline) | H | H | H | H | H | Core | Baseline for the primary goal |

### S2 Writing and communicating
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| Rewrite, shorten, change tone, translate | H | M | H | M | M | Core | Top real use; mostly editing own text |
| Summarise (threads, meetings, histories) | H | H | H | H | H | Core | Biggest measured gain (about 69% in one small study) |
| Prompt anatomy and "how to ask" routine | H | H | H | H | H | Core | Learnable, short, shared across roles |
| Refining across turns | M | M | M | H | M | Standard | Gains come from iteration |
| Checking names, numbers, dates before sending | H | H | H | M | H | Core | Wrong fact reaching a customer or file is the main fear |
| Personal data in emails | H | H | M | M | M | Standard | Bridges to the S4 data rules |
| Timed with and without AI | M | M | H | M | M | Light | Makes net value visible; admin gains vary most by task |

### S3 Reading and making sense of documents
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| Long documents: extract, compare, quote with locations | M | H | M | H | M | Core | Case processing depends on it; summaries drop conditions |
| Tokens and context window as a practical limit | L | H | L | M | L | Standard | Explains missed details; needed by the heaviest document users only |
| Images and scans (image to text) and checking risky fields | M | H | M | M | L | Core | Sponsor requirement; transcription errors on numbers and names |
| Tidying tables and data | L | M | H | H | L | Standard | Operations and analysts |
| Why models differ; fast versus thinking option | L | M | L | H | M | Light | A rule of thumb is enough; tool names change |
| Verify against the source | H | H | H | H | H | Core | The main exercise |
| Speech and audio (transcribe, dictate) | M | M | M | L | M | **Unplanned** | In the analysis objective O2 but not in Variant B topics; see gaps |

### S4 Judging and deciding responsibly
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| Jagged frontier: where AI helps and harms | M | H | M | H | M | Core | Analysts were 19% less correct outside the frontier |
| Delegation test: delegate, share, keep | H | H | H | H | H | Core | Central skill; thin in other courses |
| How AI errors look; planted-error spotting incl. omissions | H | H | M | H | H | Core | Main differentiator |
| Calibrated trust, automation bias | M | H | M | H | H | Core | Fluent output invites over-trust |
| Data: share, redact, withhold | H | H | M | M | M | Core | Customer and file data; depends on company policy |
| Accountability for AI-assisted work | M | H | M | H | H | Standard | Blurred decision ownership in file work |
| Working as a team with AI (best practices) | H | H | H | H | H | Standard | Team practices for every role; no separate lead lens |
| Net time saved | M | M | H | M | H | Light | Judging worth |

### S5 AI in my work
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| Map own tasks (delegate, share, keep) | H | H | H | H | H | Core | Transfer to own work |
| Apply the full loop on an own task | H | H | H | H | H | Core | Objective O7 |
| Personal prompt kit | H | H | H | M | M | Standard | A reusable take-away |
| Habits, triggers, commitment | H | H | H | H | H | Core | Follow-through |
| Recap of key terms | M | M | M | M | M | Light | Consolidation |
| 30 and 60 day follow-up pulse | M | M | M | M | M | Standard | Behaviour check |

**Reading the view:** Five items are rated H for every role and form the common spine: introduction to AI, summarise, prompt anatomy, delegation test, verify against the source. Role-specific depth sits in S3 (documents for CD), S2 (writing for CF and OA), S4 (frontier and trust for AS, review for TL). Cut order if time is short: S2 timed test, S3 model differences, S4 net time saved, S5 term recap.

## 2. Gaps analysis of the knowledge base

Generated from `coverage.yaml`. Readiness per topic on six dimensions: **Facts** (we know what to teach), **Evidence** (the claims we teach are substantiated), **Examples** (role-realistic material exists), **Currency** (stable over about a year), **Company fit** (matches the sponsor's policy and tools), **Assessment** (items to measure it). ● covered, ◐ partly, ○ missing. The readiness % per session uses facts, evidence, currency and company fit only; examples and assessment items are authored later.

| Session | KB readiness | Topics rated |
|---|---|---|
| S1 AI in context | 88% | 3 |
| S2 Writing and communicating | 75% | 4 |
| S3 Reading and making sense of documents | 65% | 5 |
| S4 Judging and deciding responsibly | 81% | 6 |
| S5 AI in my work | 84% | 4 |

| Topic | Facts | Evidence | Examples | Currency | Company fit | Assessment | Main gap |
|---|---|---|---|---|---|---|---|
| S1 How it works, hallucination | ● | ● | ◐ | ● | ● | ○ | Which explanation works best for non-technical staff is untested (next-word analogy versus others) |
| S1 AI versus search and other tools, cited answers | ● | ● | ◐ | ◐ | ◐ | ○ | Tool behaviour changes quickly; two audits (2023, 2025) on search and citation tasks only |
| S1 Misconceptions (browses the web, rule-based, a colleague) | ● | ◐ | ◐ | ● | ● | ○ | Evidence from programming chats and students; not office staff |
| S2 Writing and summarising | ● | ● | ◐ | ● | ◐ | ○ | Strong customer-support field study, but suggestions in a software firm; no insurance writing data |
| S2 Prompt anatomy and a short routine | ● | ◐ | ◐ | ◐ | ● | ○ | Vendor guidance converges; one small study shows training raises felt skill, output quality unclear |
| S2 Customer-facing replies and AI disclosure | ◐ | ◐ | ◐ | ● | ○ | ○ | Labelled-as-human effect is from secondary coverage; disclosure rules are company and regulator specific |
| S2 Check before sending (names, numbers, dates, colleague impact) | ● | ◐ | ◐ | ● | ● | ○ | Workslop figures are self-reported survey data |
| S3 Long documents, context window | ● | ● | ◐ | ● | ◐ | ○ | Strong on length effects; no published recall figure for exclusions in insurance summaries |
| S3 Images and scans (image to text) | ● | ◐ | ◐ | ◐ | ◐ | ○ | Preprint benchmarks on forms; no insurance scans; per-capability tables not read |
| S3 Models differ (fast versus thinking) | ● | ◐ | ◐ | ◐ | ○ | ○ | Help-centre guidance and preprints; which models the company provides is unknown |
| S3 Verify against the source (quotes, tables of exclusions) | ● | ◐ | ◐ | ● | ● | ○ | Practitioner advice and vendor case study; not tested in a trial |
| S3 Speech and audio | ◐ | ◐ | ◐ | ◐ | ○ | ○ | Vendor and press figures; scope decision pending; meeting tool and consent rules unknown |
| S4 Frontier, trust, errors | ● | ● | ◐ | ● | ◐ | ○ | No insurance evidence; insurer practice from company pages and consultancy |
| S4 Data: share, redact, withhold | ● | ● | ◐ | ◐ | ◐ | ○ | Regulators outside the EU plus EU principles; company policy and approved tools unknown; vendor terms change |
| S4 Accountability, fairness, regulation | ◐ | ● | ◐ | ◐ | ◐ | ○ | EIOPA, NAIC and Article 4 found; staff-level duties not found; Digital Omnibus status unconfirmed |
| S4 Leads reviewing and coaching AI-assisted work | ● | ◐ | ◐ | ● | ◐ | ○ | One working paper and practitioner frameworks |
| S4 Net time saved | ● | ● | ◐ | ● | ● | ○ | Trials are in software and email work; not this audience |
| S4 Verification practice (omissions, sycophancy, planted errors) | ● | ◐ | ◐ | ● | ● | ○ | Error-spotting training has no durable field evidence; measure with a drill |
| S5 Transfer, commitment, spacing | ● | ● | ◐ | ● | ● | ◐ | Evidence is from education, not workplace AI training |
| S5 Fear, job worry, comfort | ● | ◐ | ○ | ● | ○ | ◐ | Employee field evidence is mixed (anxiety can rise early); no company stance on roles |
| S5 Training and sustained adoption | ◐ | ◐ | ○ | ● | ● | ○ | Training effect was not measured in the large trial; one randomised result not retrieved |
| S5 Calibrated confidence (self-rating versus test) | ● | ● | ◐ | ● | ● | ◐ | Studied on logic tasks with one assistant |
| Frameworks and assessment | ● | ◐ | n/a | ● | ● | ◐ | No validated workplace scale; MAILS and AICOS validated for structure only; 4D is a vendor framework |
| Course benchmark | ● | ◐ | n/a | ◐ | n/a | n/a | Excerpts only; no outcome data |

### Gaps (status after the latest scan)

| # | Gap | Status | Progress | How to close | Who |
|---|---|---|---|---|---|
| G1 | Company AI policy, approved tools and data rules unknown | open | Regulator common core and an account-type check gathered (kb/s4); the sponsor's own policy is still needed | Ask the sponsor for the policy and the approved assistant; until then teach principles and fictional data | Sponsor |
| G2 | Which assistant and model learners will use | open | Guidance on telling consumer from business accounts gathered; the sponsor's tool is still unknown | Confirm the tool; write exercises tool-neutral with a tool-specific job aid | Sponsor |
| G3 | Learners' actual baseline and worries unmeasured | open | Role-level fear and training-gap surveys found (BCG, ADP); no baseline for this population | Run the S1 needs poll; apply first-session results; consider a short pre-survey | Trainer |
| G4 | No role-realistic insurance sample material | partly closed | Open generators found (RISC synthetic EN/FR auto contracts, SynthETIC claim simulator, synthetic UK insurance datasets); licences to check and exercises still to author | Author fictional emails, claim notes, a long policy with a buried condition, a scanned form; or get anonymised samples from the sponsor | `addie-develop` / sponsor |
| G5 | Speech and audio absent from the KB | partly closed | Evidence found: accuracy drops with noise and accents, accent bias, speaker and vocabulary errors (vendor and press); scope decision remains | Decide: drop from scope or research and add a short S3 block | Owner |
| G6 | Bias and fairness not covered | partly closed | EIOPA 2021 and 2025, NAIC, IAIS and EU AI Act Article 4 added to s4; still need a decision on depth, and staff-level duties were not found | Add a short KB note and decide whether S4 includes it | Owner / `addie-design` |
| G7 | Evidence for fear reduction is from students and trainee teachers | partly closed | Employee evidence found and it is mixed (short-term anxiety rise in a field experiment); design response: staged, control-restoring; no trial of that design | Treat as hypothesis; measure with the pulse at S1, S5 and 30 and 60 days | Trainer |
| G8 | Accuracy of AI on insurance documents unknown | partly closed | Chubb claim-question study, Verisk vendor case, InsLogicBench found; no recall benchmark for summaries; still test the chosen tool on sample material | Test the chosen tool on the sample material and record what it misses | Author |
| G9 | Tool-specific facts (model names, features) go stale | open | Unchanged; hold tool-specific facts in one dated job aid | Keep content as principles; hold tool facts in one dated job aid | Author |
| G10 | Reports behind registration not yet downloaded | open | Download list extended below; nothing downloaded yet | Owner downloads items from `reports_to_download.md` and asks for an ingest | Owner |
| G11 | Assessment items not written | open | Calibration and drill designs found (Aalto studies, reliance drills); items still to write | Write confidence, comfort, fear and planted-error items at assessment stage; borrow wording from published scales, do not claim validated scores | `addie-design` |
| G12 | Tidying tables and data (a Standard S3 topic) was not researched | open | Tables with empty cells score far lower in one benchmark; nothing else gathered | One targeted scan on AI and spreadsheets or table accuracy | Author |
| G13 | Rules on disclosing AI use in customer communications are unknown | open | Disclosure evidence is mixed; empathy penalty when AI is suspected | Ask the sponsor and compliance for the disclosure and approval rules | Sponsor |

## 3. How confident are we that we have everything needed content-wise?

| Question | Confidence | Basis |
|---|---|---|
| Do we know what to teach (topics and skills)? | **High** | Frameworks, the course benchmark and eight scans agree on the core; no important topic is missing |
| Is the core claim set substantiated? | **High** | S1, S2, S4 and the long-document claims have several independent studies; models, speech and fear are thinner |
| Is it substantiated for this audience (insurance employees)? | **Medium** | Customer-support field evidence and insurer practice found; still no insurance accuracy figures and employee fear evidence is mixed |
| Do we have the inputs from the sponsor (policy, tools, samples)? | **Low** | Not yet requested; G1, G2, G13; synthetic sample sources found but exercises not authored |
| Do we have teaching material ready (exercises, samples, answer keys, assessment items)? | **Not started** | Belongs to addie-develop; calibration and drill designs identified |
| Is the content stable over the next year? | **Medium** | Principles are stable; model names, features, account terms and benchmark numbers are not |

**Summary:** after scan 2, topic and structure coverage is about 85%, and fit to this specific audience about 65% (judgment, not measurement). The remaining risk is sponsor inputs (policy, tool, disclosure rules, sample documents), unwritten material and two open scope decisions (speech, bias depth), not missing topics. S3 stays below 70% mainly because the tool and samples are company-specific and cannot be found on the web. All facts come from search excerpts, not full documents.

## Scan log

- 2026-12-17 scan 1: frameworks, per-session facts, course benchmark.
- 2026-12-17 scan 2: 24 searches on insurance-document accuracy, data rules, bias and regulation, fear and training, speech, model choice, sycophancy, review by leads, customer-facing evidence, scans and forms, long-context degradation, calibration, net time saved.

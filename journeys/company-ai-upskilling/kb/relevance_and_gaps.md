# Topic relevance per session and KB gaps analysis

Built 2026-12-17 from `addie/01_analysis.md` (roles, objectives), Variant B with Refinements 1 to 3, and the `kb/` notes. Relevance ratings are judgments from the role analysis, not measured; the needs poll in S1 should confirm them.

## 1. Relevance of topics by session and role family

Scale: **H** = central to this role family's daily work or main worry; **M** = useful, partly relevant; **L** = rarely applies. Role families: **CF** customer-facing, **CD** case and document processing, **OA** operations and administration, **AS** analyst and specialist, **TL** team leads. Priority: **Core** (protect the time), **Standard**, **Light** (cut first if time is short).

### S1 AI in context
| Topic | CF | CD | OA | AS | TL | Priority | Why |
|---|---|---|---|---|---|---|---|
| What AI is and is not (next-word idea, why it errs) | H | H | H | H | H | Core | Demystify goal; the mechanism explains every later caution |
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
| Reviewing and coaching AI-assisted work | L | L | L | L | H | Standard | Team-lead lens, one task not a track |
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

**Reading the view:** Five items are rated H for every role and form the common spine: what AI is and is not, summarise, prompt anatomy, delegation test, verify against the source. Role-specific depth sits in S3 (documents for CD), S2 (writing for CF and OA), S4 (frontier and trust for AS, review for TL). Cut order if time is short: S2 timed test, S3 model differences, S4 net time saved, S5 term recap.

## 2. Gaps analysis of the knowledge base

Readiness is rated per topic on six dimensions: **Facts** (we know what to teach), **Evidence** (substantiated), **Examples** (role-realistic material exists), **Currency** (stable over about a year), **Company fit** (matches the sponsor's policy and tools), **Assessment** (items to measure it). Scale: ● ready, ◐ partly, ○ missing. Examples and assessment items are not authored at this stage, so those two columns are expected to be low until `addie-develop`.

| Topic | Facts | Evidence | Examples | Currency | Company fit | Assessment | Main gap |
|---|---|---|---|---|---|---|---|
| S1 How it works, hallucination | ● | ◐ | ◐ | ● | ● | ○ | No evidence on which mental model works for non-technical staff; vendor-neutral plain explainer not retrieved |
| S1 AI versus search and other tools | ● | ◐ | ◐ | ◐ | ◐ | ○ | One 2023 audit; generative search changes fast |
| S5 Fear, job worry, comfort | ◐ | ○ | ○ | ● | ○ | ◐ | Only student and trainee-teacher studies; no employee trial; no company stance on roles |
| S2 Writing and summarising | ● | ◐ | ◐ | ● | ◐ | ○ | Small studies; none on customer-facing insurance writing |
| S2 Prompt anatomy | ● | ◐ | ◐ | ◐ | ● | ○ | Vendor guidance converges but evidence on teaching it alone is thin |
| S3 Long documents, context window | ● | ◐ | ○ | ◐ | ○ | ○ | Evidence from specific models; no insurance documents; no sample claims or policies |
| S3 Images and scans | ◐ | ◐ | ○ | ○ | ○ | ○ | 2026 benchmark mostly non-English; no sample scans; tool support varies by company |
| S3 Models differ | ◐ | ○ | ○ | ○ | ○ | ○ | No evidence on small versus large for non-technical use; model names go stale fast; depends on which models the company provides |
| S3 Speech and audio | ○ | ○ | ○ | ○ | ○ | ○ | **Not in the KB at all** although the analysis names voice |
| S4 Frontier, trust, errors | ● | ● | ◐ | ● | ◐ | ○ | No insurance evidence; sycophancy and dropped-condition errors untested in the domain |
| S4 Data share, redact, withhold | ◐ | ◐ | ○ | ◐ | ○ | ○ | Rule is inferred from GDPR principles; no company policy; no list of approved tools |
| S4 Accountability, bias | ◐ | ○ | ○ | ● | ○ | ○ | Bias not covered in the KB at all; accountability is thin and not tied to the insurer's rules |
| S4 Leads review and coaching | ◐ | ◐ | ○ | ● | ○ | ○ | Evidence is about adoption and oversight, not how to review AI-assisted work |
| S4 Net time saved | ◐ | ◐ | ○ | ● | ● | ○ | Gains are task-dependent; no measure of checking time |
| S5 Transfer, commitment, spacing | ● | ● | ◐ | ● | ● | ◐ | Evidence is from education, not workplace AI training |
| Frameworks and assessment | ● | ◐ | n/a | ● | ● | ◐ | No validated workplace scale; MAILS and AICOS validated for structure only; 4D is a vendor framework |
| Course benchmark | ● | ◐ | n/a | ◐ | n/a | n/a | Excerpts only; no outcome data |

### Gaps that could change the design (priority order)

| # | Gap | Impact | How to close | Who |
|---|---|---|---|---|
| G1 | Company AI policy, approved tools and data rules unknown | S4 data rules, S2 data caution and every exercise depend on it | Ask the sponsor for the policy and the approved assistant; until then teach principles and fictional data | Sponsor |
| G2 | Which assistant and model learners will use | Exercises, interface steps, model-difference rule, image and voice features | Confirm the tool; write exercises tool-neutral with a tool-specific job aid | Sponsor |
| G3 | Learners' actual baseline and worries unmeasured | Depth of S1, relevance ratings above, fear and job-worry framing | Run the S1 needs poll; apply first-session results; consider a short pre-survey | Trainer |
| G4 | No role-realistic insurance sample material | S2 to S4 exercises and planted errors | Author fictional emails, claim notes, a long policy with a buried condition, a scanned form; or get anonymised samples from the sponsor | `addie-develop` / sponsor |
| G5 | Speech and audio absent from the KB | Objective O2 names voice | Decide: drop from scope or research and add a short S3 block | Owner |
| G6 | Bias and fairness not covered | Responsible use is a common course topic and a likely sponsor question | Add a short KB note and decide whether S4 includes it | Owner / `addie-design` |
| G7 | Evidence for fear reduction is from students and trainee teachers | Primary goal (comfort, reduced fear) rests on a hypothesis | Treat as hypothesis; measure with the pulse at S1, S5 and 30 and 60 days | Trainer |
| G8 | Accuracy of AI on insurance documents unknown | Risk of teaching generalised caution that does not match local reality | Test the chosen tool on the sample material and record what it misses | Author |
| G9 | Tool-specific facts (model names, features) go stale | S3 particularly | Keep content as principles; hold tool facts in one dated job aid | Author |
| G10 | Reports behind registration not yet downloaded | Stronger role-specific evidence and benchmarks | Owner downloads items from `reports_to_download.md` and asks for an ingest | Owner |
| G11 | Assessment items not written | Cannot measure O1 to O7 | Write confidence, comfort, fear and planted-error items at assessment stage; borrow wording from published scales, do not claim validated scores | `addie-design` |

## 3. How confident are we that we have everything needed content-wise?

| Question | Confidence | Basis |
|---|---|---|
| Do we know **what to teach** (topics and skills)? | **High** | Five sources agree on the core: how it works and fails, prompting, verification, delegation, responsible use. The benchmark confirms nothing important is missing |
| Is the **core claim set substantiated**? | **Medium to high** | S1, S2 and S4 have independent studies; S3 and S5 are thinner and based on specific models or education settings |
| Is it **substantiated for this audience** (insurance employees)? | **Low to medium** | No insurance-specific accuracy or writing data; role evidence is indicative; fear reduction is from students |
| Do we have the **inputs from the sponsor** (policy, tools, samples)? | **Low** | Not yet requested; G1, G2, G4 |
| Do we have **teaching material ready** (exercises, samples, answer keys, assessment items)? | **Not started** | Belongs to `addie-develop`; ideas exist, material does not |
| Is the content **stable over the next year**? | **Medium** | Principles are stable; model names, features and benchmarks are not |

**Summary:** about 80% confident on topic coverage and structure; about 50% confident that the evidence matches this specific audience; the remaining risk sits in sponsor inputs (policy, tool, sample material) and material that has not been written, not in missing topics. Close G1 to G3 first, because they can change the design; G4 to G11 refine it.

Caveat: all KB facts come from search excerpts, not full documents; the 80% and 50% figures are judgment, not measurement.

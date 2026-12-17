# Course benchmark — what existing AI-literacy courses teach

Built 2026-12-17 from web search excerpts of Coursera and Udemy listings (third-party pages, counts differ across platforms, details may be outdated). Syllabi were not opened in full. Use for pattern-spotting, not quoting.

## What was found

| Course (platform) | Structure and length | Topics covered | Practice / assessment seen |
|---|---|---|---|
| Generative AI for Everyone (Coursera) | 3 modules, ~6 h | How generative AI works; LLM as thought partner; what it can and cannot do; prompting tips; project planning, cost, RAG, fine-tuning, model selection; business and society | One optional hands-on code lesson; no workplace-task practice listed |
| Google AI Essentials (Coursera) | 5 short courses | Intro to AI; productivity with AI tools; prompting (~2 h, few-shot); responsible use (~1 h: harms, privacy, bias); staying current | Not stated in excerpts |
| Google Prompting Essentials (Coursera) | 4 courses | Five-step prompting framework; responsible prompting, evaluating outputs for bias and errors | Not stated |
| AI Fluency: Framework and Foundations (Anthropic; Coursera, Anthropic page, Claude Academy) | 10 to 14 lessons, 3 to 4 h | Framework; generative AI primer and limits; Delegation; Description (six prompting techniques); Discernment; Description-Discernment loop; Diligence; next steps | Certificate of completion; role variants (students, educators, nonprofits, creative, small business) |
| GenAI Foundations for Professionals (Coursera) | 4 modules | Foundations and LLMs; everyday prompting; workplace opportunities and risks; responsible adoption | Not stated |
| Generative AI Essentials (IBM, Coursera) | 3 modules + final project | What generative AI is vs discriminative AI; use cases; tools for text, code, image, audio, video | Final project |
| AI Literacy for Business Leaders (IBM) | 4 modules | AI vs ML vs generative vs agentic AI; use-case mapping; readiness; responsible lens | Not stated |
| AI Fluency (Coursera) | 3 modules | Fundamentals; responsible collaboration; final assessment | Final assessment |
| Ultimate AI: ChatGPT for Work (Udemy) | 6 sections | Prompting foundations; getting started; writing and content; research and productivity; images; vision | Task demos |
| ChatGPT Productivity Mastery (Udemy) | ~2h40 | Email, meetings, reports, decision-making, workflow | Task demos |
| ChatGPT Work (Udemy) | not listed | Summaries, reports, presentation outlines; reviewing output for errors and unsupported claims; handling sensitive information | Not stated |
| ChatGPT AI Essentials for Work / Smart Start / Non-Tech (Udemy) | 1 to 1h20 each, 4 sections to 6 days | LLM basics, writing, research, planning, office work; one hands-on exercise | Light |

## Patterns

1. **Four topic families dominate:** how it works and its limits; prompting; use cases or tasks; responsible use. Nearly every course has all four.
2. **Two organising styles:** concept-first (Coursera: fundamentals, prompting, risks, business) and task-first (Udemy: writing, research, email, reports). Variant B follows the task-first style but keeps S1 as a concept anchor.
3. **Short and video-led:** 1 to 6 hours, mostly self-paced. Few list practice on the learner's own work, live discussion or calibration of confidence.
4. **Verification is thin:** most cover bias and privacy; only the Anthropic course (Discernment) and ChatGPT Work explicitly teach checking output for errors and unsupported claims.
5. **Terms are taught up front** in a primer (model, prompt, hallucination, tokens appear in LLM sections), not at the point of use.
6. **Delegation judgment** (what to give to AI and what to keep) appears only in the 4D framework.
7. **Assessment is rare:** a final project or assessment in a minority; certificates, not evidence of behaviour change.

## What it means for Variant B

| Observation | So what for the design |
|---|---|
| The four families are the market norm | Keep all four, mapped: how it works (S1), prompting and tasks (S2, S3), judgment and responsible use (S4), own work (S5). No gap in coverage. |
| Courses are short and passive | A 5 x 90 min live, practice-led programme is differentiated; keep practice time high and say so to the sponsor. |
| Verification and delegation are thin elsewhere | These are Variant B's distinctive strength (S4). Protect their time; do not trade them for extra tool tours. |
| Task-first Udemy courses skip the mental model | Retain the S1 anchor and introduce terms at the point of use in S2 and S3, so confidence rests on understanding, not recipes. |
| Image/vision appears as its own section in one course | Keep "from image to text" inside S3 (scans, documents) rather than a standalone tour. |
| Model and tool selection appears in Coursera courses for managers | Keep model differences light (S3): what differs for the learner (length, accuracy, speed, data handling), not architecture or cost. |
| Almost none measure confidence or behaviour | Keep the assessment plan: calibrated confidence ratings, planted-error checks, and a committed own-work task in S5. |
| 4D (Delegation, Description, Discernment, Diligence) is the only named framework | Consider using it as a hidden backbone or an optional light label (see `frameworks_and_assessment.md`); still the user's call. |

## Candidate tweaks (Refinement 3, for the owner's reaction)

1. **Add an explicit "how to ask" routine in S2**, a simple repeatable prompt structure (context, task, format, constraints, example) matching the common five-step frameworks, so learners leave with a recipe, not only a concept.
2. **Add a short "what the tools are" orientation in S1**: assistants, chat vs search, common tools by name, no tool-specific tutorials.
3. **Make vision/image-to-text and long-document reading one S3 block** with a scan or photo exercise.
4. **Protect S4**: planted-error spotting plus a delegation sort (give to AI, keep, check) are the differentiators.
5. **Evidence caveat:** none of the benchmarked courses report outcomes; the benchmark shows what is taught, not what works.

## Gaps and caveats

- Excerpts only; module-level detail for Google and Anthropic courses differs by listing.
- No Microsoft Learn or LinkedIn Learning content surfaced; check manually if the sponsor uses them.
- Udemy lecture counts and Coursera durations change often.

## Sources (search results, 2026-12-17)

- Coursera: Generative AI for Everyone; Google AI Essentials; Google Prompting Essentials; AI Fluency: Framework and Foundations; GenAI Foundations for Professionals; IBM Generative AI Essentials; AI Literacy for Business Leaders; AI Fluency.
- Anthropic: AI Fluency page (anthropic.com/ai-fluency); Claude Academy listing.
- Udemy: Ultimate AI for Work; ChatGPT Productivity Mastery; ChatGPT Work; ChatGPT AI Essentials for Work; ChatGPT Smart Start; ChatGPT & AI Automation for Non-Tech Professionals.

## Second pass: Session 1 scope on generative AI, agentic AI and the working loop (2026-12-17)

Method: step 2 for the revised Session 1 scope. Search summaries only; pages not opened, so wording must be confirmed on the page before it is used on a screen.

Scope from the owner: what AI is and how it works; generative AI, large and small language models, tokens; the working loop; generative AI against a chatbot, predictive analytics, cognition and autonomy; what generative and agentic AI changed and why it matters. "What assistants can do" is dropped from Session 1.

| Question | What the sources say | Source type and caveat |
|---|---|---|
| Generative AI against predictive analytics | Predictive AI forecasts outcomes from past data (demand, sales, fraud flags). Generative AI creates new content (text, images, code) from a prompt. Courses use this pair as the main contrast. | [IBM](https://www.ibm.com/think/topics/generative-ai-vs-predictive-ai-whats-the-difference), [AWS](https://aws.amazon.com/what-is/difference-between-generative-ai-and-predictive-ai/), [Microsoft AI 101](https://www.microsoft.com/en-gb/ai/ai-101/generative-ai-vs-other-types-of-ai), [edX](https://www.edx.org/resources/predictive-ai-vs-generative-ai). Vendors and a course provider. |
| Generative AI against a chatbot | A chatbot is an interface, not a kind of AI. It can be scripted or built on generative AI. A good enterprise chatbot can use both generative and predictive parts. | Same sources; the summary of this point is mine, drawn from several pages. Confirm wording on the pages. |
| Generative against agentic AI | Generative AI is reactive: it waits for a prompt and returns one output. Agentic AI plans and carries out several steps toward a goal with some autonomy, and can hand back to a person. An agent often uses a language model as one tool. | [IBM](https://www.ibm.com/think/topics/agentic-ai-vs-generative-ai) (vendor); [Salesforce](https://www.salesforce.com/agentforce/agentic-ai-vs-generative-ai/) (vendor with a product to sell, so promotional); [arXiv survey 2504.18875](https://arxiv.org/pdf/2504.18875) (researchers' five-level autonomy scale, not a standard; places generative AI at the lowest level of autonomy). |
| Large against small language models | A small language model is a smaller, more specialised language model: cheaper and faster to run, weaker on general knowledge. There is no agreed size threshold; "small" is relative. | [IBM](https://www.ibm.com/topics/small-language-models), [Red Hat](https://redhat.com/en/topics/ai/llm-vs-slm), [Oracle](https://www.oracle.com/artificial-intelligence/small-language-models/), [Splunk](https://www.splunk.com/en_us/blog/learn/language-models-slm-vs-llm); [arXiv survey 2409.06857](https://arxiv.org/pdf/2409.06857) for the missing threshold. Mostly vendor blogs; not independently benchmarked. |
| Token | The unit of text a model reads and writes: a character, part of a word, or a word. In English about three quarters of a word. The model adds one predicted token at a time. Limits and cost are counted in tokens. | [OpenAI Help Center](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them), [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/ai/conceptual/understanding-tokens), [Harvard Chan glossary](https://hsph.harvard.edu/advanced-learning-academy/news/token/). Vendor documentation and a university glossary. |
| Cognition (does AI think?) | Owner's meaning: thinking. A common plain-language line is that language models do not think or understand in the human sense: they predict likely text from patterns. Experts still disagree, so "whether this counts as thinking is debated" is the honest wording. Reasoning models spend extra computation on intermediate steps before answering. The written steps may not match what produced the answer. Gains are strongest on multi-step problems, and they cost more. | [TDS explainer](https://towardsdatascience.com/water-cooler-small-talk-ep-9-what-thinking-and-reasoning-really-mean-in-ai-and-llms/) (blog); [Mitchell, AI: A Guide for Thinking Humans](https://aiguide.substack.com/cp/136915829) (newsletter, says the question is open); [arXiv, Talking About Large Language Models](https://arxiv.org/pdf/2212.03551) (preprint on how to describe them); [IBM, reasoning model](https://www.ibm.com/think/topics/reasoning-model) (vendor); [IEEE Spectrum, chain of thought](https://spectrum.ieee.org/chain-of-thought-prompting). Mixed blogs and preprints. The Apple finding on complexity collapse reached me second-hand, so check the original before use. |

### How employee-level courses handle this scope

- Several Udemy "AI literacy for all employees" courses name agentic AI in a plain-English module. One teaches how models work through tokens, probabilities and associations, then the move from assistants to autonomous agents. One covers context windows. One covers parameters, training, fine-tuning and hallucinations. ([example 1](https://www.udemy.com/course/ai-literacy-for-all-employees-a-complete-gen-ai-course/), [example 2](https://www.udemy.com/course/ai-for-every-employee-understanding-and-using-ai/), [example 3](https://www.udemy.com/course/ai-literacy-genai-modern-workplace)). Marketing pages; module lists must be opened before relying on them.
- The structure the sources support is fundamentals first (what AI is, tokens, language models, hallucination), then tools, then agentic AI and oversight, then ethics. No single course combines all four.
- IBM's business-leader course teaches AI against machine learning against generative against agentic AI as one ladder (from the earlier pass).
- Google's first course places human oversight inside the introduction, not at the end (from the earlier pass).

### What this means for Session 1

| Observation | So what for the design |
|---|---|
| Predictive against generative is the standard contrast, and one chatbot is both | Use one chatbot as the thread: it can contain a predictive part and a generative part. That separates the interface from the method. |
| Agentic AI appears in employee courses as the last rung, after generative AI | Place it last, as "what changes next", not before generative AI is understood. It answers "why this matters for them" without taking time from the basics. |
| Small language models are explained by vendors as a size and cost trade-off | One short contrast is enough. The learner point is that "AI" tools differ in size, speed, data handling and breadth. |
| Tokens are defined the same way across vendors and one university | Safe to teach as "a piece of text", with the three-quarters-of-a-word rule. It supports the next-text explanation and the idea of limits. |
| The working loop (decide, describe, check, own) comes from the AI Fluency framework only | No other course in the benchmark teaches it. It stays a distinctive element, and its source is a vendor framework. |
| No course in the pass shows a discovery step before the definition | Still a lead, not a finding. Syllabi were not opened. |

### Gaps after this pass

1. Cognition: searched once (two queries). No neutral source settles whether models think; the honest line is "debated". Open the primary papers before quoting any specific finding.
2. Sources are vendor-heavy. No neutral standards body source on agentic AI was found. The OECD definition (earlier pass) covers AI in general.
3. Module-level syllabi of the Udemy and Coursera courses were not opened.
4. The "chatbot is an interface" point rests on several pages, not one citable sentence.

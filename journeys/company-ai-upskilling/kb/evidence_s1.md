---
session: S1
step: 3
step_name: evidence
rev: v1
status: draft
method_done: "steps 1-3 (evidence partly complete)"
inputs:
  - addie/02_concept_map_s1.md
  - kb/course_benchmark.md
  - kb/s1_ai_in_context.md
  - kb/s1_concepts_evidence.md
updated: 2026-12-17
---

# Session 1 evidence

Each claim below was read on the page on 2026-12-17 unless the column says otherwise. "Quote-ready" means the page was opened and the wording is short enough to quote. The network allowed 18 more sites for this step. Pages that did not open are listed under Missing.

## Evidence table

| Idea | Claim in plain words | Source | Type | Opened | Quote-ready | Confidence | Caveat |
|---|---|---|---|---|---|---|---|
| Artificial intelligence | An AI system infers from its input how to generate outputs such as predictions, content, recommendations or decisions. AI systems vary in autonomy and adaptiveness. | [OECD.AI, definition of an AI system (revised 2023)](https://oecd.ai/en/wonk/definition) | Official | Yes | Yes | Strong | The page is an explainer on the definition; "no single agreed definition" is **not** on it. |
| Artificial intelligence | AI has no officially agreed definition. | Elements of AI, Chapter 1 | Course owner | **No** (page needs scripts) | No | Assumed | Carried over from a secondary note. Unverified. |
| Rule-based software against machine learning | For an email spam filter, a rules-based approach needs criteria written by hand. Machine learning needs an algorithm and a dataset of sample emails. | [IBM, What is machine learning?](https://www.ibm.com/think/topics/machine-learning) | Vendor | Yes | Yes | Indicative | Vendor explainer. Good contrast example. |
| Machine learning | The logic of a machine learning model is not explicitly programmed; it is learned through experience. | Same page | Vendor | Yes | Yes | Indicative | Same. |
| Deep learning | AI is the overarching system, machine learning a subset of AI, deep learning a subfield of machine learning. | [IBM, AI vs ML vs deep learning](https://www.ibm.com/think/topics/ai-vs-machine-learning-vs-deep-learning-vs-neural-networks) | Vendor | Yes | Yes | Indicative | Do not quote a layer count; sources differ. |
| Predictive analytics | Predictive AI analyses historical data patterns and makes predictions, for example forecasting sales or demand and spotting suspicious transactions. | [AWS](https://aws.amazon.com/what-is/difference-between-generative-ai-and-predictive-ai/), [IBM](https://www.ibm.com/think/topics/generative-ai-vs-predictive-ai-whats-the-difference) | Vendor | Yes | Yes | Indicative | Two vendors agree. |
| Generative AI | Generative AI creates new text, image and video content that matches user requests. It is trained on large datasets; predictive AI can use smaller, targeted datasets. | Same pages | Vendor | Yes | Yes | Indicative | Same. |
| Chatbot | A sophisticated enterprise chatbot can generate email templates with generative AI and predict next quarter's sales with predictive AI. So a chatbot can contain both kinds. | [AWS](https://aws.amazon.com/what-is/difference-between-generative-ai-and-predictive-ai/) | Vendor | Yes | Yes | Indicative | "A chatbot is an interface, not a kind of AI" is **the course's own reading**, drawn from this example. |
| Token | A token can be a character, part of a word, a whole word or punctuation. About three quarters of a word, or four characters, in English. These are estimates. | [OpenAI Help Center, Understanding and counting tokens](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) | Vendor documentation | Yes | Yes | Strong for the rule of thumb | Page says "updated 16 days ago". Other models split text differently. |
| Why tokens matter | Token counts affect usage limits, cost and model limits. | Same page | Vendor documentation | Yes | Yes | Strong | Cost detail is for the paid interface. |
| Context window | The limit is often a combined maximum context window covering input and output tokens together. | [Microsoft Learn, Understanding tokens](https://learn.microsoft.com/en-us/dotnet/ai/conceptual/understanding-tokens) | Vendor documentation | Yes | Yes | Strong | Developer-facing page. Simplify for learners. |
| Context window | Performance is highest when relevant information is at the beginning or end of the input, and degrades significantly when it is in the middle, even for long-context models. | [Liu et al., Lost in the Middle, TACL 2024](https://aclanthology.org/2024.tacl-1.9/) | Peer-reviewed | Yes | Yes | Strong | Tested on specific models in 2023 to 2024; direction likely holds, size may not. |
| Next-text prediction | Even reasoning models are applying algorithms to make predictions, like what word should come next, that reflect patterns learned from training data. | [IBM, What is a reasoning model?](https://www.ibm.com/think/topics/reasoning-model) | Vendor | Yes | Yes | Indicative | Simplified. Older sources (CSET, Raschka) not reopened. |
| Hallucination | Hallucinations are plausible but false statements generated by language models. | [OpenAI, Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/) | Vendor research | Yes | Yes | Indicative | Vendor view. |
| Hallucination | Standard training and evaluation reward guessing over acknowledging uncertainty. Arbitrary low-frequency facts, like a pet's birthday, cannot be predicted from patterns alone. | Same page | Vendor research | Yes | Yes | Indicative | Same. |
| Small language model | SLM parameters range from a few million to a few billion, against hundreds of billions or trillions for large models. SLMs need less memory and computing power. | [IBM, What are small language models?](https://www.ibm.com/think/topics/small-language-models) | Vendor | Yes | Yes | Indicative | The 2024 survey abstract page opened but gives no threshold; "small" stays relative. |
| Does it think? | Describing these systems with words like "knows", "believes" and "thinks" makes people see them as more human-like than they are. The paper advises repeatedly stepping back to remind ourselves how they work. | [Shanahan, Talking About Large Language Models, arXiv](https://arxiv.org/abs/2212.03551) | Preprint (abstract opened) | Yes (abstract) | Yes | Indicative | Abstract only. Author's argument, not a measured result. |
| Reasoning models | Reasoning models did not always faithfully explain their reasoning in tests; they do not always say what they actually think. They have not demonstrated consciousness. | [IBM, What is a reasoning model?](https://www.ibm.com/think/topics/reasoning-model) | Vendor | Yes | Paraphrase only | Indicative | Reports other researchers' tests. Open the original before quoting a figure. |
| Agentic against generative | Generative AI generally responds to an input and waits for further direction; it is primarily reactive. Agentic AI can proactively work toward a goal and plan and run multiple steps with a human involved for approvals and judgment. | [IBM, Agentic AI vs generative AI](https://www.ibm.com/think/topics/agentic-ai-vs-generative-ai) | Vendor | Yes | Yes | Indicative | Vendor framing. |
| AI agent | An AI agent perceives information, makes decisions and acts toward a goal. Agents are one component of the broader idea of agentic AI. A system may use one agent or several. | Same page | Vendor | Yes | Yes | Indicative | Same. |
| Autonomy levels | A five-level autonomy scale with generative AI at the lowest level. | arXiv 2504.18875 (abstract page opened; the scale is in the full paper) | Preprint | **Partly** | No | Assumed | Only a search summary supports the five levels. Open the full paper before use. |
| Platform awareness | The AI Fluency course lists: apply the 4D framework (Delegation, Description, Discernment, Diligence); distinguish Automation, Augmentation and Agency as three ways of engaging with AI; describe how generative AI and large language models work, including capabilities and limits; make Delegation decisions using Problem, Platform and Task awareness. | [Claude Academy, AI Fluency: Framework and Foundations](https://www.anthropic.com/ai-fluency/overview) and [Coursera listing](https://www.coursera.org/learn/ai-fluency-framework-foundations) | Vendor course | Yes | Yes | Indicative | Vendor framework; no outcome evidence. **New lead:** "Automation, Augmentation and Agency" may suit the autonomy ideas. |
| System prompt | Setting a role in the system prompt focuses the model's behaviour and tone. | [Anthropic, Prompting best practices](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/system-prompts) | Vendor documentation | Yes | Yes | Indicative | Developer page. It gives no plain definition for learners. |
| Provider and model family | The provider lists four current models by purpose: for demanding reasoning and long-horizon agentic work; for long-running agentic coding and knowledge work; the best combination of speed and intelligence; for high-volume, latency-sensitive tasks. Each shows latency, price per million tokens, a thinking mode and a 1M-token context window. | [Anthropic, Models overview](https://docs.anthropic.com/en/docs/about-claude/models/overview) | Vendor documentation | Yes | Yes (as a dated example) | Strong for this provider only | Read 2026-12-17. Dates quickly. One provider only. |

## Benchmark pages opened (supports step 2)

| Course | What the page shows | Opened |
|---|---|---|
| [Google AI Essentials](https://grow.google/ai-essentials/) | Five modules: Introduction to AI; Maximize productivity with AI tools; Discover the art of prompting; Use AI responsibly; Stay ahead of the AI curve. Under 5 hours, self-paced. | Yes |
| [Generative AI for Everyone](https://www.deeplearning.ai/courses/generative-ai-for-everyone/) | Week 1: Introduction to generative AI, applications. Week 2: projects, advanced technologies beyond prompting. Week 3: business and society. 5h1m, 3 weeks of 1 to 2 hours. Updated Oct 27, 2026. | Yes |
| [AI Fluency: Framework and Foundations](https://www.coursera.org/learn/ai-fluency-framework-foundations) | 10 modules, about 3 hours, built on the 4D framework. | Yes |
| [Claude Academy AI Fluency page](https://www.anthropic.com/ai-fluency/overview) | Same course; learning goals listed above. | Yes |
| Elements of AI, Udemy employee course | Did not open (page needs scripts; 403). | **No** |

## Missing

| Idea | What is missing | How to close it |
|---|---|---|
| What generative AI changed | No source states it as one claim. | Label as the course's own reading, built from the rows above. |
| What agentic AI adds | Same. | Same. |
| Why it matters in a working day | Needs role evidence. | Use the analysis role table; add a source on task exposure if wanted. |
| What stays with the person | Not found in Session 1 notes. | Search the oversight and accountability guidance; open Elements or the insurer statements in the other notes. |
| Common questions about the role | Analysis only (indicative). | Open the BCG and survey sources cited in the analysis. |
| System prompt (plain meaning) | No learner-level definition. | Search for a plain explainer, or define it as the course's wording and cite the developer page. |
| Provider and model family (other providers) | OpenAI and Google pages redirect to hosts the network does not allow (`developers.openai.com`, `aistudio.google.com`). | Allow those two hosts, or use one provider as the dated example. |
| Autonomy levels | Full paper not opened. | Open the PDF on arxiv.org. |
| Elements of AI "no agreed definition" | Page needs scripts. | Try a text mirror, or drop the claim. |
| Large language model (plain definition) | The IBM page on large language models was not opened. | Open it. |

## Decisions

None yet.

## Open points for the owner

1. Allow `developers.openai.com` and `aistudio.google.com`, so the providers example covers more than one company? Or use one provider as the dated example?
2. Is "Automation, Augmentation and Agency" a useful way to teach autonomy, or too tied to one vendor's course?
3. Do the course's own readings ("what generative AI changed", "what agentic AI adds", "a chatbot is an interface") stay, labelled as such?

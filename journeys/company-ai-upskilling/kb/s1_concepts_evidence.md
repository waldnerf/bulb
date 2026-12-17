# Session 1 concepts: benchmark and evidence

Steps 2 and 3 of the content method. Built from web search excerpts on 2026-12-17. The pages themselves were not opened in full, so each wording below must be confirmed on the page before it is quoted on a screen. Source type: primary (standards body, course owner), vendor explainer, secondary (blog, notes).

## Step 2. How comparable courses teach the same concepts

| Course | Where the foundation sits | Order observed | What it adds |
|---|---|---|---|
| [Elements of AI, Chapter 1](https://course.elementsofai.com/1) (University of Helsinki) | First chapter, "What is AI?", before anything else | How to define AI, related fields, philosophy of AI. Machine learning follows in a later chapter. | States openly that AI has no officially agreed definition; treats AI as a field, not a countable thing. Nesting: deep learning inside machine learning inside AI (secondary notes; confirm on the course page). |
| [Google AI Essentials, Introduction to AI](https://grow.google/ai-essentials) | First of five courses | Define AI, how AI learns from data (machine learning), the rise of generative AI, capabilities and limits, why human oversight matters. | Generative AI defined as creating new content from training examples. Places oversight inside the first course, not at the end. |
| [IBM, AI vs machine learning vs deep learning vs neural networks](https://ibm.com/think/topics/ai-vs-machine-learning-vs-deep-learning-vs-neural-networks) | Explainer used in IBM courses | Nested categories from largest to smallest. | One picture for four terms. Sources differ on the layer count that makes learning "deep". |
| [IBM, generative AI vs predictive AI](https://www.ibm.com/think/topics/generative-ai-vs-predictive-ai-whats-the-difference) | Explainer | Predictive versus generative as the key contrast. | Generative AI creates novel content; predictive AI forecasts outcomes. Generative systems often use many predictive steps to produce the next piece of content. |
| [Generative AI for Everyone](https://www.deeplearning.ai/courses/generative-ai-for-everyone) (DeepLearning.AI) | Week 1 | What is generative AI, writing, chatting, what LLMs can and cannot do, prompting tips. | Starts with use, then the limits. Student notes mention supervised learning and the effect of scale; not confirmed from the official page. |

Patterns for design:
1. **Order:** the courses that start with concepts go from the umbrella (AI) to the method (machine learning) to the new kind (generative), and reach limits and oversight after that.
2. **Honesty about definitions:** Elements of AI says plainly that AI has no agreed definition. The same honesty suits a nervous audience.
3. **One picture for the nesting** is the common device for AI, machine learning and deep learning.
4. **Predictive versus generative** is the contrast IBM and Google use to introduce the new kind.
5. **Oversight appears early** in Google's course. It is not left to a late risk module.
6. **Possible gap:** none of the excerpts mention a discovery moment where learners work out the idea first. Syllabi were not read in full, so this is a lead, not a finding.

## Step 3. Evidence by concept

| Concept | Claim to use | Source | Type, caveat |
|---|---|---|---|
| Artificial intelligence | A machine-based system that, for human-defined objectives, works out from its input how to produce outputs such as predictions, content, recommendations or decisions. The word *content* was added in 2023 so the definition covers generative AI. | [OECD, updated definition, November 2023](https://oecd.ai/en/wonk/definition), [explanatory memorandum](https://www.oecd.org/publications/explanatory-memorandum-on-the-updated-oecd-definition-of-an-ai-system-623da898-en.htm) | Primary. Confirm exact wording on the memorandum. |
| AI has no single agreed definition | A teaching point, not a fact to quote at length. | [Elements of AI, Chapter 1](https://course.elementsofai.com/1) | Course owner; the section text was not retrieved. The note comes from a secondary summary. |
| Machine learning | Machine learning models make decisions or predictions without explicit, hard-coded instructions. A rules-based spam filter needs criteria written by hand. A machine learning one needs a suitable algorithm and a set of sample emails. | [IBM, What is machine learning?](https://www.ibm.com/think/topics/machine-learning) | Vendor explainer. Spam example usable as a contrast. |
| Deep learning | A subfield of machine learning built on neural networks with many layers. AI contains machine learning, which contains deep learning. | [IBM nesting explainer](https://ibm.com/think/topics/ai-vs-machine-learning-vs-deep-learning-vs-neural-networks) | Vendor. The layer threshold differs between IBM pages; leave the number out. |
| Predictive versus generative | Generative AI creates novel content. Predictive AI forecasts outcomes. Predictive AI is used in finance, for example flagging possible fraud in transactions. | [IBM](https://www.ibm.com/think/topics/generative-ai-vs-predictive-ai-whats-the-difference), [edX](https://www.edx.org/resources/predictive-ai-vs-generative-ai) | Vendor and course provider. Indicative. |
| Large language model | A category of deep learning model trained on very large amounts of text. It works as a statistical system that repeatedly predicts the next word. Parameters are the internal settings; large models have billions or more of them. | [IBM, What are large language models?](https://www.ibm.com/think/topics/large-language-models), [TechTarget](https://www.techtarget.com/whatis/definition/large-language-model-LLM) | Vendor and trade press. IBM pages differ by version. The "at least a billion parameters" rule of thumb is TechTarget's. |
| Next-text prediction | The model picks a likely next piece of text, adds it and repeats. | [CSET Georgetown](https://cset.georgetown.edu/article/the-surprising-power-of-next-word-prediction-large-language-models-explained-part-1/), [Raschka](https://sebastianraschka.com/faq/docs/next-token-prediction.html) | Already in the knowledge base. Simplified. |
| Model versus assistant | The model is the trained component. The assistant is the application around it. ChatGPT is a product, GPT is the model family. An assistant that seems to remember a preference has not been retrained on the conversation. | [TechTarget, ChatGPT vs GPT](https://www.techtarget.com/ai/feature/ChatGPT-vs-GPT-How-are-they-different) | Trade press, secondary. Model names date quickly; use generic wording on screens. |
| Behaviour: plausible text, hallucination, no lookup, supplied documents, AI search | Already sourced. | See `s1_ai_in_context.md` | OpenAI research view, Vectara, Stanford HAI, Tow Center. |

## Still missing after this pass

1. **Insurance tools already in use (machine learning in claims or pricing).** Only adoption figures are in the knowledge base. One primary source on named uses (triage, fraud scoring, document reading) is needed before the example is claimed as a fact. Until then the claims-triage example is labelled constructed.
2. **Whether the "predict the next word" explanation works for non-technical staff.** Untested; listed as a hypothesis for the pilot.
3. **A vendor-neutral plain explainer of "assistant = model plus application".** Only trade press found.
4. **Why a learned pattern can repeat the mistakes in its examples.** Not retrieved. It stays a trainer deep dive until sourced.

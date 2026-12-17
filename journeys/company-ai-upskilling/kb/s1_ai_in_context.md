# S1 AI in context

## Facts to teach (plain words)
- A generative AI assistant learns patterns from very large amounts of text. In use it takes the prompt and repeatedly picks a likely next piece of text (a token), adds it, and continues. (Source: [CSET Georgetown](https://cset.georgetown.edu/article/the-surprising-power-of-next-word-prediction-large-language-models-explained-part-1/), [Raschka](https://sebastianraschka.com/faq/docs/next-token-prediction.html). Strong as explainers; simplified.)
- The same mechanism gives fluent answers and confident mistakes: the system produces plausible text, it does not look facts up unless it is connected to a source. (Explained in practitioner pieces; indicative.)
- Hallucination = a plausible-sounding statement that is not supported. OpenAI's 2025 research argues models hallucinate partly because training and scoring reward guessing over saying "I don't know", and because rare, arbitrary facts cannot be predicted from patterns alone ([OpenAI](https://openai.com/index/why-language-models-hallucinate/); strong as a vendor research view; blog summary seen, not the full paper).
- An AI chat tool differs from a search engine: search returns links to evaluate; generative search returns a written answer with sources attached. In a 2023 audit of four generative search engines only about half of generated statements were fully supported by their citations ([Stanford HAI](https://hai.stanford.edu/news/generative-search-engines-beware-facade-trustworthiness)); grounding in search can also reduce hedging, so answers sound surer ([arXiv 2026](https://arxiv.org/html/2601.16858v1); indicative).
- AI versus other tools (for the contrast exercise): search = find existing pages; rules-based automation = same input gives same output; office tools = do exactly what you instruct; generative AI = produces new text from patterns, can vary run to run.

## Misconceptions to address
- "It looks things up" (only if connected to a source, and even then check).
- "If it sounds sure, it is right."
- "It understands my company" (it only knows what is in the prompt or connected to it).
- "It will replace my role" (address openly; see s5).

## Examples to use
- Ask the same question twice and compare answers (shows variation).
- Ask for the source of a statement and check whether the source says it.
- A confident wrong answer on a rare fact (use a harmless, checkable example).

## So what: refinement
- Teach a one-minute "predict the next word" model, then link it to hallucination. Leave out transformers, attention and training detail.
- Include "answer with cited sources" in the AI-versus-search contrast and have learners check one citation.
- Introduce only three terms in S1: model, prompt, hallucination. Tokens and context windows wait until S3 where a document makes them matter.


## Scan 2 additions (2026-12-17; search excerpts, check sources before quoting)
- AI search and citations: a Columbia Tow Center test of eight AI search tools on news-citation queries found them collectively wrong on more than 60%; they rarely signalled doubt (ChatGPT flagged low confidence 15 times in 200 responses), premium tiers answered more correctly but also erred more confidently, and some fabricated links ([CJR, March 2025](https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php); indicative; one task type, check the report for exact figures).
- Misconceptions to expect: users believe the assistant browses the web or runs code ([O'Brien et al., 500 conversations, programming context](https://arxiv.org/abs/2510.25662v2)); non-programmers expect rigid, rule-based or database-like behaviour rather than probabilistic generation (same paper). A classroom intervention cut "it searches the web" explanations from 37 to 10 mentions ([arXiv 2601.21631](https://arxiv.org/pdf/2601.21631); students, no expert mental models reached).
- Framing: presenting LLMs as machines rather than companions reduced reliance on logically flawed responses in a randomised study ([Chen and Kim](https://arxiv.org/pdf/2510.18039v2); indicative). So: describe the assistant as a text-generating machine, not a colleague.
- Hallucination when summarising a supplied document is measurable: Vectara's leaderboard scores how often models add unsupported content, with rates from low single digits to about 20% across models; one reasoning versus non-reasoning pair differed little (20.2% vs 19.7%). Detection of such errors is itself only about 50% accurate on FaithBench ([Vectara](https://github.com/vectara/hallucination-leaderboard/), [FaithBench](https://arxiv.org/html/2410.13210v1)). This measures faithfulness to a document, not general factual accuracy.
- So what: open S1 with a "which of these statements about AI are true" poll built from the misconceptions above, and keep the machine framing throughout.
- Still untested: whether the "predict the next word" analogy beats other explanations for non-technical staff.

## Gaps
- No official vendor plain-language explainer was retrieved; use explainers, state that they simplify.
- No role-specific evidence on what mental model works best for non-technical staff (assumed).

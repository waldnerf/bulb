# S3 Reading and making sense of documents

## Facts to teach
- Models read text in pieces called tokens and can only take in a limited amount at once (the context window). Beyond that, material is cut or ignored; inside it, long input still hurts. In the "Lost in the Middle" study, accuracy was highest when the relevant text sat at the start or end of a long input and dropped for the middle ([Liu et al., TACL 2024](https://aclanthology.org/2024.tacl-1.9/); strong, tested on specific models in 2023; the effect appeared in some multimodal models too).
- Summaries can miss emphasis, nuance and context and include wrong information. In an Australian regulator (ASIC) trial, AI summaries of five inquiry submissions scored 47% versus 81% for human summaries; the model was Llama2-70B in 2024, and the authors cautioned results do not necessarily apply to other models ([ACS Information Age](https://ia.acs.org.au/article/2024/humans-outperform-ai-in-australian-govt-trial.html); indicative, one model, one point in time).
- Reading scans and images: results depend on document type. A 2026 benchmark found classic OCR more reliable for handwriting and long multi-page documents, vision-language models better on multilingual text and visually rich layouts; chart reading fell from about 90% on narrow benchmarks to about 56% on varied charts; vision models can silently "normalise" text so errors are hidden ([arXiv 2603.23511](https://arxiv.org/html/2603.23511v1), [arXiv 2605.27750](https://arxiv.org/pdf/2605.27750); indicative: preprints, several non-English datasets, may not transfer).
- Models differ. Standard models answer in one pass and suit rewriting, lookups and everyday work; reasoning models work through steps first, are slower and costlier, and suit multi-step or complex documents ([OpenAI reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices); indicative, vendor). Model names change fast, so teach the choice rule.

## Misconceptions to address
- "It read the whole document carefully."
- "A summary is as good as reading it."
- "Image to text is the same as a perfect scan."
- "The newest or biggest model is always best."

## Examples to use
- A long document with a key condition in the middle; ask for a summary, then check whether the condition survived.
- A photographed form or scan with numbers and names; compare the transcription with the original on the risky fields.
- The same task on a fast option and a deeper-thinking option (if the tool offers both): compare time and quality.

## So what: refinement
- Teach long-document habits: put the key instruction at the start or end, split long files, ask for quotes with locations, and check the middle.
- For scans and images, verify transcription on the risky fields (numbers, names, dates, amounts) against the original.
- Teach "fast option for rewrites and lookups, thinking option for multi-step or complex documents" as a rule, without model names, and tell learners to check what their tool offers.
- Use summary-versus-source checks as the main verifying exercise ("verify against the source").


## Scan 2 additions (2026-12-17; search excerpts, check sources before quoting)
**Long documents**
- Context rot: Chroma's July 2025 report on 18 models found performance grows less reliable as input grows, even on simple tasks ([Chroma](https://trychroma.com/research/context-rot); vendor report). A peer-reviewed study found length alone hurt performance by 13.9% to 85% across five models even with perfect retrieval ([Du et al., Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1264)); a 2026 preprint found larger drops on multi-hop than single-span tasks ([arXiv 2603.15723](https://arxiv.org/html/2603.15723v1)). So: split long files, ask narrower questions, ask for quotes with locations.
- Insurance-type documents: on claim questions about a policy, a vanilla LLM was not accurate and consistent across repeated trials even with reasoning models (an arXiv paper on Chubb policy claim questions; the search result did not give a verified link, so locate it before quoting); a vendor case study reports over 90% accuracy on policy-form change summaries using retrieval, chunking and prompt design, noting early results fell short ([Verisk on AWS](https://aws.amazon.com/blogs/machine-learning/accelerating-insurance-policy-reviews-with-generative-ai-verisks-mozart-companion); vendor). A benchmark of claim decisions against policy text with exclusions exists ([InsLogicBench, ACL 2026](https://aclanthology.org/2026.acl-long.1035.pdf)). No published recall figure for exclusions in summaries was found.
- Practice: ask first for a table of exclusions, conditions and deadlines, then summarise (practitioner advice, [Bhattacharya](https://sagnikbhattacharya.com/blog/summarise-long-documents-ai); anecdotal).
- Insurer practice: Allianz describes a copilot that flags factors adjusters might miss with a human in the loop, Zurich uses generative AI to ingest and classify claims documents, Swiss Re states decision authority stays with people; Bain reports 78% of P&C insurers have adopted generative AI but only 4% have scaled it across claims ([Allianz](https://www.allianz.com/en/mediacenter/news/articles/250205-smarter-claims-management-smoother-settlements.html), [Bain](https://www.bain.com/insights/100-billion-dollar-opportunity-for-generative-ai-in-p-and-c-claims-handling/); company pages and consultancy; indicative).
**Images and scans**
- Forms: on a benchmark of 1,777 US government forms across 20 models, scores ranged from 9.7% to 98.0%, layout-preserving text helped more than adding the image (+3 to +8 points, up to +18 for small models), and the best model got 82.8% of documents fully right ([VAREX](https://arxiv.org/abs/2603.15118)). On real regulated documents, the top system scored 96.0% per field and 90.9% per question, requiring all fields correct cut most systems by 5 to 17 points, and handwritten medical forms with checkbox grids pulled the weakest system to 47% ([RealDocBench](https://arxiv.org/abs/2606.07401)). Preprints, specific systems.
- Limits: models misjudge counts, overlaps and fine detail (best 77.8% on basic tasks humans do at 100%) ([arXiv 2402.03328](https://arxiv.org/abs/2402.03328)); tables with empty or text-filled cells score far lower than standard document benchmarks ([arXiv 2601.12585](https://arxiv.org/pdf/2601.12585)).
- So: most fields come out right and the occasional wrong one is the one that matters; check numbers, names, dates, checkboxes, blanks and handwriting against the original.
**Models**
- Help-centre guidance converges: start with the fast option and move to a thinking option when the task is multi-step or the answer is poor; thinking costs more and takes longer, and some tools choose automatically ([University of Colorado](https://cu.edu/service-desk/tech-tips/posts/when-use-fast-model-vs-advanced-model-chatgpt), [Columbia](https://etc.cuit.columbia.edu/news/when-use-ai-thinking-models); institutional guidance). Preprints report reasoning models using about 18 times the tokens on simple math without accuracy gain ([arXiv 2507.04023](https://arxiv.org/html/2507.04023v2)) and similar overthinking on easy queries ([OptimalThinkingBench](https://arxiv.org/html/2508.13141v1)). Keep the rule without model names.
- Account type matters for data: consumer plans may train on input by default while business and enterprise plans exclude it by default (see s4).
**Speech and audio (scope decision pending)**
- Vendor and news figures put clean-audio accuracy near 95 to 99% and noisy or accented speech at roughly 70 to 90% ([Rev](https://www.rev.com/blog/best-speech-to-text-software-for-accents), [Webex](https://blog.webex.com/hybrid-work/when-tchaikovsky-becomes-chai-cough-ski-evaluating-accuracy-of-machine-learning-transcription-engines/); vendor, indicative). Clinical dictation research found higher error rates for non-native speakers (npj Digital Medicine, via press; about 11 points gap for one system). Meetings add wrong-speaker attribution and trouble with names and acronyms. Zoom's 2025 comparison is vendor-commissioned.
- So: if speech stays in scope, teach checking names, numbers and who said what; recording consent is a company and legal matter.
**Not researched in this scan:** tidying tables and data (Standard topic).

## Gaps
- Benchmarks are on specific models and mostly non-English scans; no insurance-document accuracy data found.
- No retrieved evidence on small versus large model trade-offs for non-technical use.

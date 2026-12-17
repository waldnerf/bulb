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

## Gaps
- Benchmarks are on specific models and mostly non-English scans; no insurance-document accuracy data found.
- No retrieved evidence on small versus large model trade-offs for non-technical use.

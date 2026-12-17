# Session 1 narrative, first draft for the owner's opinion

Status: draft v1. Nothing here is built into screens yet. Every statement of fact marked *(to source)* must be backed in the knowledge base before it reaches a screen.

## The point of the session

After 90 minutes a non-technical colleague can explain, in their own words, what an AI assistant is, why it is fluent and sometimes wrong, and what they do about it. They can also place it among the tools they already know. They start able to say "AI" and not much more. They finish able to say what kind of AI this is.

**The story in one line:** AI is not new in insurance. What is new is software that writes. That one fact explains both why it is useful and why it must be checked.

## The concept ladder (what must be explained, in this order)

Each rung needs the one before it. Skipping a rung is what makes the topic feel disconnected.

| Rung | The idea in one plain sentence | Why the audience needs it |
|---|---|---|
| 1. Software with rules | A person writes the steps and the software follows them exactly. | The baseline everyone already knows: the claims system, a spreadsheet formula. |
| 2. AI | Software that does tasks that normally need human judgment, such as recognising, predicting or writing. | The umbrella word. People use it for everything, so it needs a boundary. |
| 3. Machine learning | Instead of writing the rules, people show the software many examples and it finds the patterns itself. | This is the break from rung 1. Fraud scores and spam filters work this way. |
| 4. Deep learning | Machine learning with many layers of pattern-finding, which made images, speech and translation work well. | Names the technology behind the recent step change. Kept short. |
| 5. Generative AI | A model that produces new content, such as text, images or audio, and not only a score or a label. | The difference between "is this claim risky?" and "write the reply". |
| 6. Large language model | A generative model trained on a very large amount of text to predict what text comes next. | The engine inside ChatGPT, Copilot and similar tools. |
| 7. AI assistant | A chat tool built around a language model, sometimes with search or document access added. | The thing people actually use. Model and assistant are not the same. |
| 8. Why it behaves as it does | It picks likely text. So it is fluent, it can state falsehoods smoothly, it does not look things up, and it can answer differently each time. | Everything the working loop does later follows from this. |

## How it is told, beat by beat

Four layers on every beat: **core** (everyone, on stage), **example** (one concrete case from claims or customer mail), **discovery** (a short moment where the group works something out before being told), **deep dive** (held by the trainer, opened only when a question asks for it).

### Beat 1. "Which of these is AI?" (about 4 min)
- **Learner takeaway:** the word "AI" is used loosely, and the boundary is not obvious.
- **Discovery:** a short vote on six items: a spreadsheet formula, a spam filter, a claims-triage score, a speech-to-text tool, a customer-service chat assistant, a calculator. The group splits. That split is the hook for everything after.
- **Example:** the claims-triage score. Many in the room already work next to one.
- **Draft wording for the reveal:** "Two of these follow rules a person wrote. Three learned their behaviour from examples. One does something different again: it writes. The next half hour explains the difference."
- **Deep dive:** there is no single agreed definition of AI. The course uses a working one.

### Beat 2. Rules, then learning (about 8 min)
- **Learner takeaway:** rules-based software does exactly what it was told. Machine learning is built from examples and gives a best guess.
- **Example, side by side:** the same task done both ways. Rule: "refer any claim over a set amount to a senior handler". Learned: a model shown thousands of past claims that outputs "likelihood this claim needs review: high". The first is predictable and can be read. The second is a pattern and can be wrong.
- **Discovery:** the group is shown five past claims with the outcome and is asked what pattern they would use. They find that they are doing what a machine learning model does.
- **Draft wording:** "Machine learning is not told the rule. It is shown many examples and works out a pattern that fits them. The result is a model: a pattern that can score a new case."
- **Deep dive:** the words training data and model, and that a learned pattern also learns the mistakes in its examples *(to source)*.

### Beat 3. From a score to a sentence: generative AI and language models (about 9 min)
- **Learner takeaway:** most machine learning gives a label or a number. A generative model gives new content. A large language model does this for text.
- **Example:** one claim, two tools. A scoring model says "review: 0.83". A language model writes a polite two-line reply to the customer.
- **Discovery, "predict the next word":** the group completes "The roof was damaged in the ___" and sees that many endings are sensible. Then the point lands: a language model does exactly this, one small piece of text at a time, at very large scale and with far more context.
- **Draft wording:** "A large language model is trained on a very large amount of text. Its one skill is to predict what text is likely to come next. Chained together, those predictions read like writing."
- **Deep dive:** tokens as the small pieces of text; "billions of adjustable values" as the meaning of large *(to source)*; why more text and more computing power changed the quality *(to source)*.

### Beat 4. Model versus assistant (about 3 min)
- **Learner takeaway:** the model is the engine. The assistant is the product around it: a chat window, instructions, sometimes search or the company's documents.
- **Example:** the same model can sit behind different tools, which is why two assistants can behave differently.
- **Draft wording:** "People say ChatGPT or Copilot. Each is an assistant built around a model. What the assistant can see and do depends on how it was built and what it is connected to."
- **Deep dive:** tuning with human feedback so the model follows instructions and answers politely *(to source)*.

### Beat 5. Why it is fluent and still wrong (about 8 min)
- **Learner takeaway:** it picks likely text, not true text. Four consequences follow, and they are the four answers to the starting statements.
- **The four consequences, each shown with a constructed example:**
  1. It sounds sure even when wrong. A plausible answer with an invented deadline and an invented section number.
  2. It does not look facts up unless connected to a source. A question about a policy it was never shown.
  3. It does not know the company's information unless supplied.
  4. It can answer differently on a second try.
- **Discovery:** the group is given two answers to the same question, one supported and one invented, and has to say which is which without being told. Most cannot. That is the lesson.
- **Draft wording:** "Fluent is not the same as supported. The skill is not distrust of everything. It is knowing which statements to check."
- **Deep dive:** "hallucination" as the term; one published explanation of why models guess *(to source)*; rates have fallen on some measures and are not zero *(to source)*.

### Beat 6. Where it sits among the tools (about 4 min)
- **Learner takeaway:** four familiar tools and one new one, placed on one page.
- **Example:** one question, "what is the excess on this policy?", put to a rules-based system, a web search, an AI search tool and an assistant. Four different kinds of answer, four different checks.
- **Draft wording:** "Each tool gives a different kind of answer, so each one is checked in a different way."

## What this does to the rest of the session

The working loop (decide, describe, check, own) becomes the response to Beat 5 and no longer arrives as a separate idea. The five parts of a request become the answer to the loop's second step. This is the chain the learner can retell: **it writes likely text, so it needs checking, so there is a routine, so the request matters.**

## Time: the honest problem

The ladder needs about 36 minutes. The current "Introduction to AI" part has 28 and the session has 90. Three ways to find the room:

| Option | What moves | Cost |
|---|---|---|
| A. Trim the request-writing part from 20 to 14 min | Five parts taught with one worked example and one rewrite, the two objections move to a take-away | Less practice on writing a request in Session 1; Session 2 picks it up |
| B. Move "what an assistant can do" (14 min) to the start of Session 2 | Session 1 ends after the working loop and the worries | The session ends on the human questions, not on capabilities |
| C. Make Session 1 longer (105 min) | Nothing moves | Changes the approved session length |

## Decisions for the owner

1. **Depth of the ladder.** Is the full ladder right for this audience, or should machine learning and deep learning be one beat, with the weight on generative AI and language models?
2. **Insurance hook.** Is the claims-triage score a fair example of "AI already in your work", or would a customer-contact example land better?
3. **The "predict the next word" discovery.** Keep as a live group moment, or as a short on-screen demo that the trainer drives?
4. **Time.** Option A, B or C?
5. **Anything missing.** Is there a term or question from the room that this draft does not cover, for example bias, privacy or what "training" costs?
6. **Tone of the first beat.** Is a vote on "which of these is AI?" the right opening, or too quiz-like for a group that is nervous?

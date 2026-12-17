# Session 1 narrative, draft 2: Introduction to AI

Step 5 of the content method. Follows sequencing option C. Written to `style/voice_and_style.md`: formal and precise, third person, no direct address, no hype. Facts trace to `kb/s1_concepts_evidence.md`. Items marked *constructed* are invented illustrations. Items marked *to confirm* need a page check before they reach a screen.

## What the group can do after this part

State in plain words what AI, machine learning, generative AI, a large language model and an assistant are, and how each relates to the one before. Explain why an assistant writes fluent text and sometimes states something unsupported. Place an assistant among the tools already in use.

## The story in one chain

Each beat answers the question the previous beat raises.

1. The word AI covers very different things. *Which kinds are in the room?*
2. Some software follows rules and some learns from examples. *What happens when the software writes?*
3. Writing is a different kind of output from scoring. *How does software write?*
4. A language model picks the next piece of text. *What is the thing people actually use?*
5. An assistant is a model inside a product. *What does picking likely text mean for answers?*
6. The answers are fluent, and fluent is not supported. *How does that differ from tools already known?*
7. Each tool gives a different kind of answer, so each is checked differently. *So what routine keeps the person in charge?* This leads to the working loop.

## Beat 1. Which of these is AI? (4 min)

**Concepts:** artificial intelligence, and the loose use of the word.
**Told:** a vote on six items: a spreadsheet formula, a calculator, a spam filter, a claims triage score, a speech-to-text tool, a chat assistant. The group splits.
**Senses:** where the group places the boundary, and whether the vote splits by role.
**Screen wording:** "Six tools. Mark each as AI or not AI. Some answers will differ. That is expected."
**Reveal wording:** "No single agreed definition of AI exists. A widely used working one, from the OECD, describes a system that works out from its input how to produce outputs such as predictions, content, recommendations or decisions. By that description, four of the six are AI. The formula and the calculator follow fixed rules. The next beat explains the difference."
**Trainer explanation:** two of the six do exactly what a person wrote, step by step. Three produce a result by applying a pattern learned from examples. One produces new text. The vote is not a test. It shows that the word is used loosely, which is why the course defines each term before using it.
**Deep dive:** the OECD revised the definition in November 2023 and added the word content so that generative AI is covered. AI has no single agreed definition, and courses such as Elements of AI say so openly *(to confirm on the course page)*.

## Beat 2. Rules versus examples (6 min)

**Concepts:** rules-based software, machine learning, training data, model.
**Told:** the same task done two ways. *Constructed:* rule, "move email from this sender to the invoices folder". Learned: a spam filter shown many emails marked spam or not spam, which decides on new mail without anyone writing the rule.
**Discovery:** five emails, each marked spam or not spam, are shown. The group is asked what pattern separates them. People find a pattern from examples without being given a rule, which is what machine learning does.
**Senses:** whether the group grasps that the pattern came from the examples, and not from a stated rule.
**Screen wording:** "A rule is written by a person and gives the same result every time. Machine learning is shown many examples and works out a pattern. The examples are the training data. The pattern is the model."
**Trainer explanation:** a rules-based system is predictable and can be read line by line. A learned model can handle cases no one wrote a rule for, and it can be wrong in ways no one can read off a line of code. Spam filtering shows both: rules written by hand, or a model shown sample emails *(IBM, vendor explainer)*.
**Deep dive:** machine learning sits inside AI, and deep learning, which uses many-layered neural networks, sits inside machine learning *(IBM; leave the layer count out)*. A learned pattern can repeat the mistakes in its examples *(source still missing, trainer-held)*.

## Beat 3. From a score to a sentence (4 min)

**Concepts:** predictive versus generative AI.
**Told:** one customer email, two tools. *Constructed:* a filter returns "priority: high". A language tool returns a two-line draft reply.
**Discovery:** four outputs are shown: a spam flag, a drafted email, a risk number, a summary of a meeting. The group marks each as a score or label, or as new content.
**Senses:** whether the group separates "a result" from "something written".
**Screen wording:** "Predictive AI returns a label or a number. Generative AI produces new content, such as text, images or audio."
**Trainer explanation:** many tools already in use around claims return a score. A generative tool returns something that did not exist before, and a person has to read it. That is why the risks differ.
**Deep dive:** generative systems often use many small predictions to build a result one piece at a time *(IBM)*. This is the link to the next beat.

## Beat 4. Language models and the next piece of text (7 min)

**Concepts:** large language model, next-text prediction, prompt.
**Told:** a short explanation, then the "predict the next word" moment.
**Discovery:** the sentence "The meeting was moved to Friday because the room was ___" is shown. The group votes on the likely endings, then sees an *illustrative* spread of likelihoods across several sensible endings. The point lands: many endings fit, and a language model picks by likelihood, one piece at a time.
**Senses:** whether the group sees that several endings are plausible, and that likely is not the same as correct.
**Screen wording:** "A large language model is trained on a very large amount of text. It predicts what text is likely to come next, adds it, and repeats. The message sent to it is the prompt."
**Trainer explanation:** chained together, those predictions read like writing. Nothing in the process checks a statement against a source. That is the whole basis for the next beats. The analogy is simplified: real systems use smaller pieces than words and far more context.
**Deep dive:** the small pieces are called tokens, and the word waits until the third session. Large refers to the number of internal settings, called parameters: billions or more *(IBM, TechTarget)*. Training uses a very large body of unlabelled text *(IBM)*.
**Open hypothesis:** whether "predict the next word" works better than other explanations for non-technical staff is untested.

## Beat 5. Model and assistant (2 min)

**Concepts:** assistant, model versus product.
**Told:** two lines and one picture: the model is the engine, the assistant is the product built around it.
**Screen wording:** "An assistant such as ChatGPT or Copilot is a chat tool built around a model. What it can see and do depends on how it was built and what it is connected to."
**Trainer explanation:** the same model can sit behind different tools, which is why two assistants can behave differently. An assistant that seems to remember a preference has not necessarily been retrained on the conversation *(TechTarget; trade press)*.

## Beat 6. Fluent is not supported (15 min)

**Concepts:** plausible text, hallucination, no lookup, connected sources, variation, no knowledge of the company.
**Told:** existing screens, kept and reordered to carry the chain: plausible text, hallucination, an invented answer, the same problem with a document supplied, then the spot-the-flaw check. Two example types run through the block. *Constructed:* meeting minutes summarised with an invented action and date, and the policy excerpt with an invented time limit.
**How the five starting statements are answered here:**
1. "It browses the web." Only when connected to search, and then the answer is checked.
2. "It looks facts up like a database." No. It produces likely text.
3. "It knows the company's information." Only what is supplied.
4. "If it sounds sure, it is right." No. Fluent is not supported.
5. "It gives the same answer every time." No. The same question can give different answers.
**Discovery:** two answers to one question, one supported by the excerpt and one with an invented deadline. The group marks which statements the excerpt supports. Many cannot tell by fluency alone. That is the lesson.
**Senses:** the share who catch the unsupported statement before and after the explanation.

## Beat 7. The tools compared (4 min)

**Concepts:** rules-based software, web search, AI search, assistant.
**Told:** one question, "what is the deadline for submitting expenses?", put to each tool. Four different kinds of answer, four different checks.
**Screen wording:** "Each tool gives a different kind of answer, so each is checked in a different way."

## Time inside the 42 minutes

Beats 1 to 5 take 23. Beat 6 takes 15. Beat 7 takes 4 including the hand-off to the working loop. The session total stays 90 only if "what assistants can do" moves to Session 2. See `02_sequencing_s1.md`.

## Open decisions

1. **Time.** Move "what assistants can do" to Session 2, or trim two other parts.
2. **Insurance examples.** About one example in three is from insurance (the triage score in the opening vote, the policy excerpt in the long block, one deep dive). The rest are everyday work: email, minutes, documents. Triage and fraud scoring stay constructed until a primary source names real uses.
3. **The word token.** Kept out of this session.
4. **Opening vote.** Keep it, or open with the failure instead (option B).

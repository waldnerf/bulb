# My AI journey: session plan by topic

Status: draft for the owner's review (Gate 2 not approved). Same plan as `02_design_options.md` (skeletons v2) and `02_blueprint.xlsx` (revision 4), laid out as tables. Each session has two tables. The first lists each topic, what it covers, the learning need it serves and why it is designed that way. The second lists every interaction in the topic, whether learners act (hands-on) or watch (hands-off), and what each one senses or produces.

**Overall objective:** the audience uses an AI assistant with confidence for day-to-day tasks.

## The learning needs (each reads "The audience needs to …")

| Short name | Need |
|---|---|
| Understand AI | understand what AI is, how it differs from other tools, and the key terms |
| Know what assistants can do | know what assistants can do with text, documents, images and speech, and why models and limits differ |
| Feel less fear | feel less fear of AI by understanding how it works in plain terms, where it fails, and what stays human |
| Judge which tasks suit AI | judge which of their tasks AI suits and which it does not |
| Write and refine prompts | write clear prompts and refine the results |
| Check with calibrated trust | check AI output with calibrated trust, relying first on their own judgment |
| Estimate net time | estimate the net time AI saves once prompting, checking and fixing are counted |
| Decide what data to share | decide in the moment what data may be shared, redacted or withheld |
| Work as a team with AI | work as a team with AI using shared best practices (labelling, peer review, shared prompts). Replaces the earlier lead-review need; pending the owner's confirmation in the analysis |

## How to read the interaction tables

- **Hands-on** (learners act): poll, ranking, practice in the assistant, spot the flaw, decision case, before and after rewrite, slider, commitment card.
- **Hands-off** (the trainer presents): short scene, explanation, comparison, demonstration, breakdown, case of something going wrong, questions and answers, wrap-up.
- **Senses or produces:** for hands-on interactions, what the interaction measures about the learners (shown to the trainer, and to learners where noted) or what learners leave with. For hands-off interactions, what the activity establishes. Answer keys and feedback are written in advance.

---

## Session 1: AI in context (41 min hands-on, 49 min hands-off)

**Goal:** learners can explain in plain words what AI is and is not, have seen what assistants can do, have completed a first task, and have set a baseline of confidence, comfort and worry.

**Why this shape:** the audience is non-technical and some members are afraid of AI. Understanding how the tool works and fails reduces fear, so the first session carries explanation (54% hands-off). The only long practice block is the first prompt.

| Topic | Min | What it covers | Learning need it serves | Why it is designed this way |
|---|---|---|---|---|
| Introduction to AI | 22 | What an assistant is: it predicts the next likely word, so it can be fluent and wrong; how it differs from search, office tools and rule-based automation | Understand AI (main); Feel less fear | The sponsor asked for this. A poll comes before the explanation so the trainer sees the wrong beliefs in the room, and the explanation answers a question learners already hold. Architecture and training detail are left out because they change nothing learners do at work. |
| What assistants can do: a tour | 18 | A live tour of text, a long document, a photo of a form, a voice note and a table, and what the assistant can see in a conversation | Know what assistants can do (main); Judge which tasks suit AI | Learners predict first, so the demonstration tests their guesses. A demonstration fits the aim here, which is awareness, not skill. |
| A first prompt on own work | 22 | Running a given prompt on the learner's own harmless text, repeating it, and checking one claim | Feel less fear (main); Write and refine prompts | An early, safe, successful use lowers worry more than explanation does. A given prompt avoids failure from a poorly written first attempt. |
| First terms in use: model, prompt, hallucination | 10 | Three terms, each tied to something the learners just saw | Understand AI | A term learned from a case is remembered better than one from a list. Only three terms, to stay within working memory. |
| What stays human, and honest worries | 9 | The worries people raise: replacement, errors, safety; what the person still decides | Feel less fear | Fear is named, not avoided. Nothing is promised about jobs, because the evidence does not support a promise. |
| Wrap-up and baseline | 9 | One rule of thumb, then ratings of confidence, comfort and worry | Feel less fear; the overall objective | The ratings are the baseline that the last session compares against. |

| Topic | Interaction | Mode | Min | What it senses or produces |
|---|---|---|---|---|
| Introduction to AI | Short scene | Hands-off | 3 | Opens with a colleague who gets a confident wrong date from an assistant, which raises the question the topic answers. |
| | Poll | Hands-on | 5 | Senses which of four common beliefs learners hold: it browses the web, it looks things up, it knows the company's information, it gives the same answer twice. The trainer sees the spread and decides how long to dwell on the explanation. Kept as the misconception baseline for the retake in the last session. |
| | Explanation with one picture | Hands-off | 8 | Establishes that an assistant predicts the next likely word, which is why the same mechanism gives fluent answers and confident mistakes. |
| | Comparison | Hands-off | 6 | Shows AI, search, office tools and rule-based automation on the same task, so learners see what is different about each. |
| What assistants can do: a tour | Ranking | Hands-on | 5 | Senses what learners believe an assistant does reliably, across six tasks. The answers are kept and retested in the fourth session. |
| | Demonstration | Hands-off | 8 | Five live takes (rewrite, summarise a long document, read a photo of a form, voice note to text, tidy a table), with one deliberate miss. |
| | Breakdown | Hands-off | 5 | Takes a conversation apart: the user's message, what the assistant can see, its reply; why a new chat starts blank. |
| A first prompt on own work | Practice in the assistant | Hands-on | 18 | Produces the learner's own output from a given prompt, run twice. Senses whether learners get a usable result and what they notice changed between runs. |
| | Ranking | Hands-on | 4 | Senses which of the two outputs the learner judges better, and why. First practice of judging quality. |
| First terms in use | Case of something going wrong | Hands-off | 6 | A fabricated reference inside an otherwise good answer; how it looked and how it was found. The word "hallucination" is named from the case. |
| | Spot the flaw | Hands-on | 4 | Senses whether learners can find the unsupported statement in a short cited answer. First check of discernment. |
| What stays human, and honest worries | Questions and answers | Hands-off | 9 | Answers the worries people raise. The questions that come up show which worries are alive in this group. |
| Wrap-up and baseline | Wrap-up | Hands-off | 4 | One rule of thumb: fluent is not the same as true. |
| | Poll | Hands-on | 5 | Senses confidence, comfort and worry (ratings) plus one checkable item, so confidence can later be compared with accuracy. This is the baseline. |

**Cut on purpose:** tokens, context windows, model names, prompt frameworks, any tour of tool menus.

---

## Session 2: Writing and communicating (51 min hands-on, 39 min hands-off)

**Goal:** learners use an assistant to draft, rewrite, summarise and translate, and check the result before it is sent.

**Why this shape and place:** writing is the most common real use and is mostly editing the user's own text, so it delivers a useful result early. It follows the first session because learners now have a first success and a baseline.

| Topic | Min | What it covers | Learning need it serves | Why it is designed this way |
|---|---|---|---|---|
| Where AI helps most in writing | 15 | Which writing tasks gain most (summarising, tone, translation), which gain little (short emails), and why the gain is net of checking | Judge which tasks suit AI; Estimate net time | The benefit varies by task. A prediction before the evidence makes the result memorable, because a wrong guess sticks. |
| Draft, rewrite, summarise and translate own text | 18 | The core writing tasks on the learner's own non-sensitive text, timed with and without the assistant | Write and refine prompts; Estimate net time | A worked example, then practice on own text. Timing starts the habit of estimating net time, built on in the fourth session. |
| Prompt anatomy: a short routine | 17 | Five parts of a good prompt: task, context, format, constraints, one example | Write and refine prompts | A short routine is easier to remember than a framework. Judged on the output against a brief, because training that only raises felt skill did not clearly raise output quality. |
| Refine across turns | 10 | Three follow-up moves (narrow, add context, change format) and when to start a fresh chat | Write and refine prompts | The first answer is rarely final. A ranking is quicker and safer than open practice for a small skill. |
| Check before sending | 16 | Checking names, numbers, dates and tone; the cost of unchecked work to a customer and to a colleague | Check with calibrated trust; Estimate net time | Checking is the main worry for customer-facing and operations roles. Planted errors turn friction into feedback. |
| Personal data in emails | 8 | A first look at what may be pasted into a tool | Decide what data to share | A bridge, not a lecture. Detailed rules wait for the fourth session so they do not crowd out writing practice. |
| Wrap-up | 6 | The routine in one line | Write and refine prompts | A rating set beside what just happened is a cheap calibration check. |

| Topic | Interaction | Mode | Min | What it senses or produces |
|---|---|---|---|---|
| Where AI helps most in writing | Short scene | Hands-off | 3 | A customer reply and a set of minutes are both due before the next meeting; which is worth doing with AI? |
| | Comparison | Hands-off | 7 | The study evidence: which tasks gain most and least, the clean-up cost, and that the gain is net of checking. |
| | Ranking | Hands-on | 5 | Senses which of six writing tasks learners think save most time. The study results are then revealed, so the gap between belief and evidence is visible. |
| Draft, rewrite, summarise and translate own text | Demonstration | Hands-off | 6 | Two worked examples with the prompt shown (tone rewrite; thread summary) and the time each took with and without. |
| | Practice in the assistant | Hands-on | 12 | Produces the learner's rewritten, shortened, translated and summarised text. Senses the time taken against doing it unaided: the first net-time experience. |
| Prompt anatomy | Breakdown | Hands-off | 7 | An annotated prompt, part by part, and what each part changes in the output; why a vague request returns a generic answer. |
| | Before and after rewrite | Hands-on | 10 | Senses whether the learner's revised prompt contains the five parts and whether the new output meets a stated brief. |
| Refine across turns | Demonstration | Hands-off | 4 | Three follow-up moves on one example. |
| | Ranking | Hands-on | 6 | Senses whether learners choose the follow-up instruction that fixes the specific problem shown. |
| Check before sending | Case of something going wrong | Hands-off | 6 | A reply with a wrong name and amount; what it cost; low-substance work reaching a colleague (about two hours to fix in one survey). |
| | Spot the flaw | Hands-on | 10 | Senses the share of planted errors learners find in a customer reply, including a tone problem that needs a human. |
| Personal data in emails | Questions and answers | Hands-off | 3 | What may be pasted, which account is in use, who to ask. |
| | Decision case | Hands-on | 5 | Senses first-pass judgment on three short cases: may this email thread be pasted? The wrong answers show which ideas the fourth session must correct. |
| Wrap-up | Wrap-up | Hands-off | 3 | The routine in one line; where AI helped and where it did not. |
| | Poll | Hands-on | 3 | Senses confidence in writing with AI, to compare with what learners just found. |

**Cut on purpose:** prompt tricks, long frameworks, role-play prompts, image and voice work (the third session).

---

## Session 3: Reading and making sense of documents (46 min hands-on, 44 min hands-off)

**Goal:** learners use an assistant on long documents and scans, verify against the source, and know where it will miss things.

**Why this shape and place:** document work is the core task for case and document processing roles, and it is where the main risk sits: a summary that drops a condition. It comes after writing, which is lower risk and teaches the routine.

| Topic | Min | What it covers | Learning need it serves | Why it is designed this way |
|---|---|---|---|---|
| How a long document is read | 14 | Tokens and the context window; why material is dropped and the middle is missed | Know what assistants can do (limits); Check with calibrated trust | The two terms arrive through a document where they matter, not as a glossary. The prediction comes before the explanation. |
| Working with long documents | 17 | Asking for a table first, quotes with locations, splitting long files | Know what assistants can do; Write and refine prompts | Extraction with locations is the routine that makes verification possible. Synthetic documents keep real customer data out of the room. |
| Verify against the source | 22 | Four error types (dropped condition, changed number, fabricated reference, bland summary) and checking a summary against its source | Check with calibrated trust | The omission is the hardest error to see and the costliest in document roles. Verification is shown once before learners do it. |
| How scans and images are read | 15 | What reads well (printed text), what does not (handwriting, checkboxes, small print) and which fields to check | Know what assistants can do (images) | Claims files contain scans and photos, and the sponsor asked for image reading. The exercise targets the fields that matter most. |
| Which model, which option | 10 | Fast and thinking options and when each is worth its cost | Know what assistants can do (why models differ) | One rule of thumb with no model names, because names and menus change and the company's tools are not yet known. |
| Tidy a table (can be cut) | 8 | Reformatting messy data and checking changed cells | Write and refine prompts | Relevant mainly to specialist and operations roles, so the first topic to cut if time runs short. |
| Wrap-up | 4 | Verification against the source as a habit | Check with calibrated trust | A short close; the next session builds on it. |

| Topic | Interaction | Mode | Min | What it senses or produces |
|---|---|---|---|---|
| How a long document is read | Short scene | Hands-off | 3 | A case file where one condition in the middle changes the outcome. |
| | Poll | Hands-on | 4 | Senses where learners expect the assistant to miss content (start, middle or end). A live test then shows where it actually did. |
| | Breakdown | Hands-off | 7 | Text is cut into tokens; the context window is the amount read at once; material beyond it is dropped; inside it the middle is missed most; key instructions go at the start or end. |
| Working with long documents | Demonstration | Hands-off | 6 | Table first, summary second; quotes with locations; splitting files; one worked extraction. |
| | Practice in the assistant | Hands-on | 11 | Produces a table of exclusions, conditions and deadlines, with quotes and locations, from a synthetic document. Senses whether the learner asked for locations. |
| Verify against the source | Case of something going wrong | Hands-off | 5 | A real-style missed omission and what a check would have caught. |
| | Demonstration | Hands-off | 5 | One summary checked against its source step by step: ask for locations, then check them. |
| | Spot the flaw | Hands-on | 12 | Senses the share of planted errors found (dropped condition, changed number, fabricated reference, bland summary) and the confidence rating for each item, which gives calibration data. |
| How scans and images are read | Comparison | Hands-off | 5 | Printed text, handwriting and a checkbox grid side by side. Most fields come out right; the wrong one is often the one that matters. |
| | Practice in the assistant | Hands-on | 10 | Produces a transcription of a synthetic scan. Senses whether learners catch the wrong risky field (numbers, names, dates, amounts) against the original. |
| Which model, which option | Explanation | Hands-off | 6 | Families of options; thinking costs more and takes longer and does not always help; some tools choose automatically; ask which the company provides. |
| | Ranking | Hands-on | 4 | Senses how learners judge a fast and a thinking option on time, quality and effort for the same task. |
| Tidy a table | Demonstration | Hands-off | 3 | One worked clean-up; empty and text-filled cells are where it errs. |
| | Before and after rewrite | Hands-on | 5 | Senses whether the learner verifies two changed cells against the original. |
| Wrap-up | Wrap-up | Hands-off | 4 | Verify against the source as a habit; what comes next. |

**Cut on purpose:** model names and benchmarks, details of how scanning works, speech and audio (scope decision pending).

---

## Session 4: Judging and deciding responsibly (44 min hands-on, 46 min hands-off)

**Goal:** learners decide what to delegate, share or keep; find errors and make correct data calls; know who is accountable; and agree team practices for working with AI.

**Why this shape and place:** judgment needs examples to judge. By now learners have drafted, summarised and checked. This session differs most from other courses, which cover bias and privacy but rarely teach checking for omissions or deciding what to delegate. It is the densest session (18 new ideas over eight topics); net time saved and team practices are the first cuts if time runs short.

| Topic | Min | What it covers | Learning need it serves | Why it is designed this way |
|---|---|---|---|---|
| Where AI helps and where it harms | 14 | The uneven frontier: tasks inside it go faster and often better; outside it, answers are more likely wrong, and the boundary is hard to see | Judge which tasks suit AI; Check with calibrated trust | Turns the earlier experience into one idea. The retest makes the learner's own first-session guess the evidence. |
| The delegation test | 14 | Four questions (value, risk, data, cost of checking) to sort a task into delegate, share or keep | Judge which tasks suit AI | Delegation judgment is the central working skill. A worked sort comes before the learner's own. |
| How AI errors look; calibrated trust | 20 | Invented references, missed omissions, tools that agree with a wrong premise; forming an own answer before asking | Check with calibrated trust | The aim is appropriate trust, not blanket trust or distrust. Confidence per item is compared with the score. |
| Data decisions: share, redact, withhold | 17 | Personal, customer, confidential and public data; the rule regulators share; account types; reporting accidents | Decide what data to share | The company policy and approved tools are not yet known, so the session teaches the common rule and an account check. Cases make it a practised decision, not a memorised list. |
| Accountability and fairness | 8 | The person keeps the decision; the staff-literacy expectation in the EU AI Act (Article 4); fairness and oversight in insurance | Decide what data to share; Work as a team with AI | Insurance is a regulated sector. Depth is pending the owner's decision. |
| Net time saved | 7 | Net time is drafting plus checking plus fixing | Estimate net time | Perceived savings are unreliable, and the sponsor wants confidence grounded in evidence. |
| Working as a team with AI: best practices | 7 | Label AI-assisted work, name an owner, peer-check with three questions, keep a shared prompt library, agree what may be pasted, report errors found | Work as a team with AI | The owner asked for a team lens in place of a team-lead lens, so the practices apply to every role. |
| Wrap-up | 3 | Confidence against score; delegate, share or keep in one line | Check with calibrated trust | Closes the calibration comparison. |

| Topic | Interaction | Mode | Min | What it senses or produces |
|---|---|---|---|---|
| Where AI helps and where it harms | Short scene | Hands-off | 3 | An analyst relies on a fluent answer to a hard judgment task. |
| | Comparison | Hands-off | 7 | Tasks inside and outside the frontier (about 19% less likely to be correct outside it in one study); why fluent output hides the boundary. |
| | Ranking | Hands-on | 4 | Retests the first-session ranking: senses how learners' views have moved since their earlier prediction. |
| The delegation test | Demonstration | Hands-off | 4 | The four questions and one worked sort; "keep" means a person decides. |
| | Decision case | Hands-on | 10 | Senses delegate, share or keep calls on six tasks against an answer key, and the reasons given; shows the consequence of each. |
| How AI errors look; calibrated trust | Case of something going wrong | Hands-off | 6 | Invented references, a missed omission, a tool that agrees with a wrong premise, and why people trusted them. |
| | Explanation | Hands-off | 3 | Confidence in AI is linked to less checking; form an own answer first, then ask, then compare. |
| | Spot the flaw | Hands-on | 11 | Senses errors found (planted fabricated reference, changed number, dropped condition, bland summary) and confidence per item. The wrap-up compares confidence with score: the calibration gap. |
| Data decisions | Questions and answers | Hands-off | 4 | What may be typed, whether the tool is approved, whether the account trains on the input, who to ask. |
| | Breakdown | Hands-off | 3 | Four data categories and the regulators' common rule: no personal or confidential non-public data in public tools; anonymise before use; report accidents. |
| | Decision case | Hands-on | 10 | Senses share, redact or withhold accuracy on fictional customer and file cases; compared with the first-pass calls in the writing session. |
| Accountability and fairness | Explanation | Hands-off | 3 | The human keeps the decision; staff using AI are expected to be literate in it. |
| | Case of something going wrong | Hands-off | 5 | An AI-influenced decision goes wrong: who answers, and where a fairness problem could have been caught. |
| Net time saved | Demonstration | Hands-off | 2 | Net time equals drafting plus checking plus fixing; people felt faster while being slower in one trial. |
| | Slider | Hands-on | 5 | Learners change drafting time, checking time and error rate and watch net time move. Senses whether they find that checking time and error rate drive the result; no score. |
| Working as a team with AI | Demonstration | Hands-off | 3 | The six team practices, including the three peer-check questions: what was asked, what was checked, what is missing. |
| | Ranking | Hands-on | 4 | Senses which practices learners think would prevent most problems in their own team; starts the team conversation. |
| Wrap-up | Wrap-up | Hands-off | 3 | Confidence against score from the error drill; delegate, share or keep in one line. |

**Cut on purpose:** regulation detail beyond one fairness case, long ethics discussion, tool-specific privacy settings.

---

## Session 5: AI in my work (65 min hands-on, 25 min hands-off)

**Goal:** learners use an assistant with confidence on their own day-to-day tasks, and commit to a task and a trigger.

**Why this shape and place:** the topics are applications, not concepts, so the hands-on share is high (72%). The session adds no new concepts; it brings the earlier ones together and measures the change.

| Topic | Min | What it covers | Learning need it serves | Why it is designed this way |
|---|---|---|---|---|
| The loop in one worked example | 7 | One task from start to finish: delegate, share or keep; brief; run; check; decide; plus a one-page glossary | The overall objective; Write and refine prompts | The loop is one phrase learners can recall at work. A worked example precedes the learners' own attempt. |
| Mapping own tasks | 15 | Listing five recurring tasks, sorting them with the delegation test, choosing the first to try | Judge which tasks suit AI | The first task to try is chosen, not left to chance. Reuses the fourth session's test on the learners' own list. |
| Run the loop on one own task | 31 | Doing one real task with and without the assistant, timing both, checking the output | Estimate net time; Check with calibrated trust; Write and refine prompts | This is the transfer point for the objective. Timing gives each learner a personal net-time figure. |
| Personal prompt kit | 12 | Turning today's prompt into a reusable template | Write and refine prompts; Work as a team with AI | A reusable template beats a fresh prompt each time. Marking one to share serves the team lens. |
| Commitment: task, trigger, first step | 12 | A specific, small, triggered commitment | The overall objective; Feel less fear | A named task, trigger and first step make the commitment checkable. The follow-up pulse tests behaviour, not satisfaction. |
| Consolidation, retake and follow-up | 13 | Retaking the first-session poll and ratings against a short test; the 30 and 60 day follow-up | Feel less fear; Understand AI | The retake shows change. A confidence rise alone is not evidence of skill, so ratings are set against a test. |

| Topic | Interaction | Mode | Min | What it senses or produces |
|---|---|---|---|---|
| The loop in one worked example | Demonstration | Hands-off | 7 | One task from start to finish, with the data rule and the check in context; the one-page glossary. |
| Mapping own tasks | Demonstration | Hands-off | 3 | How to list five recurring tasks and sort them; one worked example. |
| | Ranking | Hands-on | 12 | Produces the learner's own tasks ranked by value and risk, and the first task chosen. |
| Run the loop on one own task | Demonstration | Hands-off | 4 | The four steps; how to time with and without; what to note. |
| | Practice in the assistant | Hands-on | 27 | Produces the learner's output and with-and-without times. Senses net time saved, what was checked and what to change next time. |
| Personal prompt kit | Demonstration | Hands-off | 2 | What to keep fixed and what to fill in each time. |
| | Before and after rewrite | Hands-on | 10 | Produces a reusable template, tested once, with one marked to share with the team. |
| Commitment | Explanation | Hands-off | 2 | A good commitment names the task, the trigger and the first step. |
| | Commitment card | Hands-on | 10 | Produces a task, a trigger, a first step and a check to run on the output. These are the basis for the 30 and 60 day follow-up. |
| Consolidation, retake and follow-up | Poll | Hands-on | 6 | Retakes the first-session misconception poll and ratings with a short test. Senses change from the baseline, and confidence against score. |
| | Wrap-up | Hands-off | 7 | What changed against the baseline; terms and habits; the follow-up pulse at 30 and 60 days; where to ask and how to keep learning. |

**Cut on purpose:** new content.

---

## Decisions this plan still needs from the owner

1. **Speech and audio** in the third session: keep (replaces the model choice topic, 6 min) or drop.
2. **Depth of bias and fairness** in the fourth session: the plan carries one case.
3. **Company inputs:** the AI policy, the approved assistant and the customer-disclosure rules. The plan teaches the common rule until they are known.
4. **Weakest need, "Understand AI"** (25 of 35 target minutes): option to add 5 minutes to the Introduction to AI topic.
5. **The approved analysis** still describes a need for leads; it needs revising once the owner confirms the team-practice change.

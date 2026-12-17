# My AI journey: session walkthrough, topic by topic

Status: draft for the owner's review (Gate 2 not approved). This page explains every topic in plain words: what happens in the room, whether learners act or watch, and why each choice was made. It describes the same plan as `02_design_options.md` (skeletons v2) and `02_blueprint.xlsx` (revision 4).

How to read it: **Hands-on** means learners do something and get a result. **Hands-off** means the trainer presents and learners follow. Both are intended; a concept needs a clear explanation before practice makes sense.

## The activities, in plain words

**Hands-off (the trainer presents)**
- **Short scene:** the trainer tells a two to three minute workplace moment to open a topic, so the idea has a place to land.
- **Explanation with one simple picture:** one idea, one diagram, no detail beyond what the next activity needs.
- **Side-by-side comparison:** two or more things shown on the same example, so the difference is visible.
- **Demonstration:** the trainer does a task step by step, saying aloud what is asked and what comes back.
- **Breakdown:** a finished example taken apart piece by piece, with labels.
- **Case of something going wrong:** a realistic error, how it looked, how it was found.
- **Questions and answers:** the trainer answers the worries and objections people really raise.
- **Wrap-up:** two to four minutes pulling the topic into one rule of thumb.

**Hands-on (learners act)**
- **Poll:** a short question answered on each learner's own device; the anonymous spread of answers is shown.
- **Ranking:** learners put options in order, then see the answer key and the reasons.
- **Practice in the assistant (prompt sandbox):** learners type or paste a prompt into the real assistant and look at what comes back. This is the only activity that uses a live assistant.
- **Spot the flaw:** a sample output contains planted errors; learners find them, and rate how sure they are.
- **Decision case:** a short realistic case; learners choose, then see the consequence of the choice.
- **Before and after rewrite:** learners improve a weak piece and compare the two versions.
- **Slider:** learners change settings (for example checking time) and watch the outcome move.
- **Commitment card:** learners write what they will do, when, and the first step.

Feedback and answer keys are written in advance and ship with each activity. Only the practice in the assistant depends on what the assistant returns.

## Reasons that apply to the whole plan

1. **Predict first, then explain.** Where possible a poll or ranking comes before the explanation, so the explanation answers a question learners already hold, and surprises are remembered.
2. **A worked example before a judgment.** Learners see a skill done once before they are asked to judge on their own.
3. **A learner acts at least every 10 to 15 minutes.** Concept topics may be mostly explanation as long as a short action follows. The longest stretch without acting in any session is 14 minutes.
4. **Own work as early as is safe.** Practice uses the learner's own harmless text or tasks, because learning sticks when practised in a work context (knowledge base: session 5 notes).
5. **Few new terms, introduced when needed.** Three terms in the first session, two in the third.
6. **Every session ends with a short check and a rating,** so confidence is compared with evidence, not just raised.

---

## Session 1: AI in context (41 min hands-on, 49 min hands-off)

**Goal.** Learners can explain in plain words what AI is and is not, have seen what assistants can do, have completed a first task, and have set a baseline of confidence, comfort and worry.

**Why this session is first, and mostly explanation.** The audience is non-technical and some members are afraid of AI. Fear and wrong beliefs are reduced by understanding how the tool works and where it fails, so the first session carries the explanation. About 54% is hands-off by design; the only long practice block is the first prompt.

### Introduction to AI (22 min, concept)
- **What happens:** A short scene (3 min): a colleague asks an assistant for a deadline and gets a confident wrong date. Then a **poll** (5 min): four statements, true or false (it browses the web, it looks things up, it knows the company's information, it gives the same answer twice). Then an explanation (8 min): an assistant predicts the next likely word, one word at a time, which is why it can be fluent and wrong. Then a comparison (6 min) of AI with search, office tools and rule-based automation.
- **Hands-on or off:** one poll in 22 minutes; mostly hands-off.
- **Why this topic:** the need to understand what AI is, how it differs from other tools and the key terms was a requirement of the sponsor, and the evidence shows many users assume assistants browse the web or work like databases.
- **Why these activities:** the poll comes before the explanation so the trainer sees which wrong beliefs are in the room and learners care about the answer. Detail about training and architecture is left out on purpose; it does not change what a learner does at work.

### What assistants can do: a tour (18 min, overview)
- **What happens:** Learners first **rank** six tasks by how reliably an assistant does them (5 min). The trainer then demonstrates five short takes live (8 min): rewrite a paragraph, summarise a long document, read a photo of a form, turn a voice note into text, tidy a table, with one deliberate miss. Then a breakdown of a conversation (5 min): the user's message, what the assistant can see, its reply, and why a new chat starts blank.
- **Hands-on or off:** one ranking, then watching; mostly hands-off.
- **Why this topic:** the sponsor asked that learners know what assistants can do with text, documents, images and speech, and that models and limits differ.
- **Why these activities:** the ranking is a prediction, kept and tested again in the fourth session, so the demonstration tests learners' guesses instead of just impressing them. A live demonstration is used because the aim is awareness, not skill; practice comes in the next topic.

### A first prompt on own work (22 min, skill)
- **What happens:** After a one-minute set-up (open the tool, paste only harmless text), learners run a given prompt on their own text (18 min): rewrite or summarise. They repeat the same prompt and note what changed, and check one statement in the answer. Then they **rank** the two outputs and say which they would use and why (4 min).
- **Hands-on or off:** almost entirely hands-on.
- **Why this topic:** an early, successful, low-risk use lowers worry more than any explanation does, and the evidence shows that learning sticks when practised in a work context.
- **Why these activities:** a given prompt avoids failure from a poorly written first attempt. Repeating it shows that the same question can give different answers, and checking one claim plants the habit of verification before it is taught.

### First terms in use: model, prompt, hallucination (10 min, concept)
- **What happens:** A case of something going wrong (6 min): a fabricated reference inside an otherwise good answer, how it looked and how it was found; the word "hallucination" is named from the case. Then learners **spot the flaw** (4 min): find the unsupported statement in a short cited answer.
- **Hands-on or off:** explanation, then a short action.
- **Why this topic:** three terms only, introduced after learners have just used an assistant, so each term attaches to something they saw.
- **Why these activities:** a term learned from a case is remembered better than a definition from a list. Tokens and context windows are held back until the third session, where a long document makes them matter.

### What stays human, and honest worries (9 min, discussion)
- **What happens:** The trainer answers the worries people raise, in questions and answers: will it replace the role (honest answer: uncertain, tasks change, the people who check and decide matter), what if it is wrong (the person checks, and the rest of the journey teaches how), is it safe to use (depends on what is typed and which account is used; covered in the fourth session).
- **Hands-on or off:** entirely hands-off.
- **Why this topic:** reducing fear is a stated goal, and employee evidence on fear is mixed, so it is better named than avoided.
- **Why this activity:** discussion-type topics suit questions and answers. Nothing is promised about jobs, because the evidence does not support a promise, and a false reassurance would cost trust later.

### Wrap-up and baseline (9 min, reflection)
- **What happens:** A wrap-up (4 min): fluent is not the same as true; check what matters. Then a **poll** (5 min): learners rate confidence, comfort and worry, and answer one checkable item.
- **Hands-on or off:** one short poll.
- **Why this topic:** the ratings are the baseline that the last session compares against. Confidence is only meaningful beside a checkable item.

**Cut on purpose:** tokens, context windows, model names, prompt frameworks, any tour of tool menus.

---

## Session 2: Writing and communicating (51 min hands-on, 39 min hands-off)

**Goal.** Learners use an assistant to draft, rewrite, summarise and translate, and check the result before it is sent.

**Why this session is second.** Writing is the most common real use, and it is mostly editing the user's own text, so it delivers a useful result early. It follows the first session because learners now have a first success and a baseline.

### Where AI helps most in writing (15 min, concept)
- **What happens:** A short scene (3 min): a customer reply and a set of minutes are both due before the next meeting; which is worth doing with AI? A comparison (7 min): summarising a thread, rewriting for tone and translating gain the most; a short email gains little; outputs get wordier; staff report clean-up work; the gain is net of checking. Then learners **predict** (5 min) which of six writing tasks saves most time, and the study results are revealed.
- **Hands-on or off:** one prediction; mostly hands-off.
- **Why this topic:** the benefit varies by task, so learners need a picture of where it pays off before they practise.
- **Why these activities:** the evidence is told through a comparison, and the prediction makes it memorable because a wrong guess sticks.

### Draft, rewrite, summarise and translate own text (18 min, skill)
- **What happens:** Two worked examples with the prompt shown (6 min): rewrite for tone; summarise a thread; how long each took with and without. Then learners work in the assistant on their own non-sensitive text (12 min): rewrite for tone, shorten, translate and summarise, noting the time taken against doing it unaided.
- **Hands-on or off:** one third demonstration, two thirds practice.
- **Why this topic:** these are the core writing tasks across customer-facing, operations and specialist roles.
- **Why these activities:** a worked example first, then practice on own text. Timing with and without starts the habit of estimating net time, which the fourth session builds on.

### Prompt anatomy: a short routine (17 min, skill)
- **What happens:** A breakdown (7 min): a good prompt taken apart (task, context, format, constraints, one example), what each part changes in the output, why a vague request returns a generic answer. Then a **before and after rewrite** (10 min): learners sharpen a vague prompt toward a stated brief and compare the two outputs.
- **Hands-on or off:** explanation, then practice.
- **Why this topic:** clear prompts are a core need, and a short routine is easier to remember than a framework.
- **Why these activities:** judged on the output against a brief, not on how the prompt looks, because training that only raises felt skill did not clearly raise output quality. Tricks and long templates are left out on purpose.

### Refine across turns (10 min, skill)
- **What happens:** A demonstration (4 min): three follow-up moves on one example (narrow, add context, change format) and when to start a fresh chat. Then learners **rank** three follow-up instructions by how well each fixes a specific problem (6 min).
- **Hands-on or off:** short demonstration, then ranking.
- **Why this topic:** the first answer is rarely the final one, and people often stop or start over.
- **Why these activities:** a ranking is quicker and safer than open practice for a small skill and shows why the best move works.

### Check before sending (16 min, judgment)
- **What happens:** A case of something going wrong (6 min): a reply with a wrong name and amount, what it cost, and low-substance work reaching a colleague (about two hours to fix in one survey). Then learners **spot the flaw** (10 min): planted errors in a customer reply, including one tone problem that needs a human.
- **Hands-on or off:** case, then practice.
- **Why this topic:** checking is the main worry for customer-facing and operations roles, and unchecked output has a cost for colleagues, too.
- **Why these activities:** planted errors turn friction into feedback; learners learn what errors look like by finding them.

### Personal data in emails (8 min, judgment)
- **What happens:** Questions and answers (3 min): what may be pasted, which account is in use, who to ask. Then a **decision case** (5 min): three short cases, may this email thread be pasted? Learners choose, then see the consequence.
- **Hands-on or off:** brief, then a short exercise.
- **Why this topic:** the data question starts here, where learners paste real text for the first time.
- **Why these activities:** a bridge, not a lecture. Detailed rules are taught in the fourth session, and front-loading them here would crowd out the writing practice.

### Wrap-up (6 min)
- **What happens:** A wrap-up (3 min): the routine in one line; where AI helped and where it did not. A **poll** (3 min): learners rate confidence in writing with AI and compare it with what they just found.
- **Why:** a confidence rating set beside what just happened is a cheap calibration check.

**Cut on purpose:** prompt tricks, long frameworks, role-play prompts, image and voice work (the third session).

---

## Session 3: Reading and making sense of documents (46 min hands-on, 44 min hands-off)

**Goal.** Learners use an assistant on long documents and scans, verify against the source, and know where it will miss things.

**Why this session is third.** Document work is the core task for case and document processing roles, and it is where the main risk sits: a summary that drops a condition. Writing comes first because it is lower risk and teaches the routine.

### How a long document is read (14 min, concept)
- **What happens:** A short scene (3 min): a case file in which one condition in the middle changes the outcome. A **poll** (4 min): where in a long document will the assistant miss something? Then a live test. A breakdown (7 min): text is cut into tokens, the context window is the amount read at once, material past it is dropped, and inside it the middle is missed most; put key instructions at the start or end.
- **Hands-on or off:** one prediction, then explanation.
- **Why this topic:** tokens and the context window are introduced here, through a document where they matter, not as a glossary item.
- **Why these activities:** the prediction comes before the explanation, so the explanation answers a question learners already have.

### Working with long documents (17 min, skill)
- **What happens:** A demonstration (6 min): ask for a table first and a summary second, ask for quotes with locations so the output can be checked, split very long files; one worked extraction. Then learners extract a table of exclusions, conditions and deadlines, with quotes and locations, from a synthetic document (11 min).
- **Hands-on or off:** demonstration, then practice.
- **Why this topic:** extraction with locations is the routine that makes verification possible.
- **Why these activities:** synthetic documents keep real customer data out of the room.

### Verify against the source (22 min, judgment)
- **What happens:** A case (5 min): a real-style missed omission and what the check would have caught. A step-by-step demonstration (5 min): one summary checked against its source, asking the assistant for locations and then checking them. Then learners **spot the flaw** (12 min): planted errors in AI summaries, found by checking against the source, with a confidence rating for each item.
- **Hands-on or off:** two short explanations, one long exercise.
- **Why this topic:** the omission is the hardest error to see and the most costly in document roles.
- **Why these activities:** verification is shown once before learners do it. The confidence rating per item supplies the data for the calibration comparison later.

### How scans and images are read (15 min, skill)
- **What happens:** A comparison (5 min): printed text, handwriting and a checkbox grid side by side; most fields come out right and the wrong one is often the one that matters; counting and small print are weak. Then learners transcribe a synthetic scan or photo and compare the risky fields with the original (10 min).
- **Hands-on or off:** comparison, then practice.
- **Why this topic:** claims files contain scans and photos, and the sponsor asked for image reading.
- **Why these activities:** the exercise checks the risky fields (numbers, names, dates, amounts), because those matter most.

### Which model, which option (10 min, concept)
- **What happens:** An explanation (6 min): options come in families (fast, thinking, ones that read images); thinking costs more and takes longer and does not always help; some tools choose automatically; ask which option the company provides. Then learners run the same task on both options and **rank** them on time, quality and effort (4 min).
- **Hands-on or off:** explanation, then a comparison.
- **Why this topic:** the sponsor asked why models differ.
- **Why these activities:** one rule of thumb, with no model names, because names and menus change and the company's tools are not yet known.

### Tidy a table (8 min, skill; can be cut)
- **What happens:** A demonstration (3 min): one worked table clean-up; empty and text-filled cells are where it errs. Then a **before and after** exercise (5 min): learners turn a messy table into a clean one and verify two cells against the original.
- **Why this topic:** relevant to specialist and operations roles only, so it is the first topic to cut if time runs short.

### Wrap-up (4 min)
- **What happens:** verification against the source as a habit, and what comes next. Hands-off, as a short close.

**Cut on purpose:** model names and benchmarks, details of how scanning works, speech and audio (scope decision pending).

---

## Session 4: Judging and deciding responsibly (44 min hands-on, 46 min hands-off)

**Goal.** Learners decide what to delegate, share or keep; find errors and make correct data calls; know who is accountable; and agree team practices for working with AI.

**Why this session is fourth.** Judgment needs examples to judge. By now learners have drafted, summarised and checked, so they have something to reflect on. This is also the session that differs most from other courses, which cover bias and privacy but rarely teach checking for omissions or deciding what to delegate.

**Watch item.** This is the densest session (18 new ideas over eight topics). The first cuts, if time runs short, are net time saved and the team practices topic.

### Where AI helps and where it harms (14 min, concept)
- **What happens:** A short scene (3 min): an analyst relies on a fluent answer to a hard judgment task. A comparison (7 min): tasks inside the "frontier" (faster, often better) and outside (more likely wrong; about 19% less likely to be correct in one study); the boundary is hard to see; fluent output hides it. Then learners retest the first-session ranking (4 min): re-rank six tasks and compare with the earlier prediction.
- **Why this topic:** it turns the earlier experience into one idea: AI is uneven, and fluent output hides the uneven parts.
- **Why these activities:** the retest makes the learner's own earlier guess the evidence.

### The delegation test (14 min, skill)
- **What happens:** A demonstration (4 min): four questions (value, risk, data, cost of checking); one worked sort; "keep" means a person decides. Then a **decision case** (10 min): learners sort six tasks into delegate, share or keep and see the consequence of each.
- **Why this topic:** delegation judgment is the central working skill.
- **Why these activities:** a worked sort before the learner's own sort.

### How AI errors look; calibrated trust (20 min, judgment)
- **What happens:** A case (6 min): invented references, a missed omission, a tool that agrees with a wrong premise, and why people trusted them. An explanation (3 min): confidence in AI is linked to less checking, and self-confidence to more; form an own answer first, then ask the assistant, then compare. Then learners **spot the flaw** (11 min): a planted fabricated reference, changed number, dropped condition and bland summary, rating confidence per item.
- **Why this topic:** the main skill is checking with appropriate trust, not blanket trust or blanket distrust.
- **Why these activities:** each item carries a confidence rating, and the closing wrap-up compares confidence with the score, which measures calibration directly.

### Data decisions: share, redact, withhold (17 min, judgment)
- **What happens:** Questions and answers (4 min): what may be typed, is this tool approved, does the account train on the input, who to ask. A breakdown (3 min): personal, customer, confidential and public data; the rule regulators share: no personal or confidential non-public data in public tools; anonymise before use; report accidents. Then a **decision case** (10 min): share, redact or withhold on fictional customer and file cases.
- **Why this topic:** the need to decide in the moment what may be shared is a core need, and about half of workers use unapproved tools.
- **Why these activities:** the company policy and approved tools are not yet known, so the session teaches the common rule and an account check, and the cases make it a practised decision, not a memorised list.

### Accountability and fairness (8 min, concept)
- **What happens:** An explanation (3 min): the human keeps the decision; staff using AI are expected to be literate in it (EU AI Act, Article 4); insurers are expected to keep fairness and human oversight. A case (5 min): an AI-influenced decision goes wrong; who answers for it, and where a fairness problem could have been caught.
- **Hands-on or off:** entirely hands-off.
- **Why this topic:** insurance is a regulated sector, and fairness is the most likely regulatory topic. Depth is pending your decision.

### Net time saved (7 min, skill)
- **What happens:** A short demonstration (2 min): net time is drafting plus checking plus fixing; people felt faster while being slower in one trial. Then a **slider** (5 min): learners change drafting time, checking time and error rate and watch net time saved move.
- **Why this topic:** perceived savings are unreliable, and the sponsor wants confidence grounded in evidence.
- **Why this activity:** the slider shows the effect of checking time without needing real data. It is also timed in the second and fifth sessions.

### Working as a team with AI: best practices (7 min, judgment)
- **What happens:** A demonstration (3 min): label AI-assisted work, name an owner, peer-check with three questions (what was asked, what was checked, what is missing), keep a shared library of prompts that work, agree what may be pasted, report errors found. Then learners **rank** team practices by which would prevent most problems in their own team (4 min).
- **Why this topic:** the owner asked for a team lens in place of a team-lead lens, so the practices apply to every role.
- **Why these activities:** a ranking is quick, and the discussion it triggers is the team conversation.
- **Open point:** the approved analysis still describes a need for leads; a late-feedback comment records the change.

### Wrap-up (3 min)
- **What happens:** confidence against score from the error drill; delegate, share or keep in one line. Hands-off.

**Cut on purpose:** regulation detail beyond one fairness case, long ethics discussion, tool-specific privacy settings.

---

## Session 5: AI in my work (65 min hands-on, 25 min hands-off)

**Goal.** Learners use an assistant with confidence on their own day-to-day tasks, and commit to a task and a trigger.

**Why this session is last, and mostly practice.** The topics are applications, not concepts, so the hands-on share is high (72%). The session adds no new concepts; it brings the earlier ones together and measures the change.

### The loop in one worked example (7 min, concept)
- **What happens:** One demonstration (7 min): one task from start to finish (delegate, share or keep; brief; run; check; decide), with the data rule and the check in context; a one-page glossary of terms.
- **Hands-on or off:** entirely hands-off.
- **Why this topic:** the loop (brief, run, check, decide) is one phrase learners can recall at work.
- **Why this activity:** a worked example precedes the learners' own attempt.

### Mapping own tasks (15 min, skill)
- **What happens:** A demonstration (3 min): list five recurring tasks and sort them; one worked example. Then learners **rank** their own tasks by value and risk and choose the first (12 min).
- **Why this topic:** the first task to try should be chosen, not left to chance.
- **Why this activity:** it reuses the delegation test from the fourth session on the learners' own list.

### Run the loop on one own task (31 min, application)
- **What happens:** A short demonstration (4 min): the four steps; how to time with and without; what to note. Then learners do one of their own tasks with the assistant and without, time both, check the output and note what to change (27 min).
- **Hands-on or off:** almost entirely hands-on.
- **Why this topic:** this is the transfer point; the objective is to use an assistant with confidence on day-to-day tasks.
- **Why this activity:** the with-and-without timing gives each learner a personal net-time figure.

### Personal prompt kit (12 min, skill)
- **What happens:** A short demonstration (2 min): what to keep fixed and what to fill in each time. Then a **before and after rewrite** (10 min): learners rewrite the prompt used today as a reusable template, test it once and mark one template to share with the team.
- **Why this activity:** a reusable template beats a fresh prompt each time, and the team link serves the team-practice lens.

### Commitment: task, trigger, first step (12 min, reflection)
- **What happens:** A short explanation (2 min): a good commitment names the task, the trigger and the first step. Then a **commitment card** (10 min): learners pledge a task, a trigger and a first step, and a check to run on the output.
- **Why this activity:** a named task, trigger and first step make the commitment checkable, and the follow-up pulse tests behaviour, not satisfaction.

### Consolidation, retake and follow-up (13 min, reflection)
- **What happens:** A **poll** (6 min): learners retake the first-session misconception poll and ratings with a short test and compare with the baseline. A wrap-up (7 min): what changed against the baseline; terms and habits; the follow-up pulse at 30 and 60 days; where to ask and how to keep learning.
- **Why this topic:** the retake shows a change, and a confidence rise alone is not evidence of skill, so ratings are set against a short test.

**Cut on purpose:** new content.

---

## Decisions this plan still needs from the owner

1. **Speech and audio** in the third session: keep (replaces the model choice topic, 6 min) or drop.
2. **Depth of bias and fairness** in the fourth session: the plan carries one case.
3. **Company inputs:** the AI policy, the approved assistant and the customer-disclosure rules. The plan teaches the common rule until they are known.
4. **The weakest need is "understand what AI is, how it differs, key terms"** (25 of 35 target minutes). Option: 5 more minutes in the first topic of the first session.
5. **The approved analysis** still describes a need for leads; it needs revising once the team-practice change is confirmed.

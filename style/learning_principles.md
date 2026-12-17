# Learning Principles, Convictions & Content Standards

This document defines the pedagogical convictions and quality standards that govern content creation across all ADDIE tiers and journeys.
It works alongside `style/voice_and_style.md` (tone and phrasing) and `kb/` (optional reference ideas and evidence).

## 1. Foundational Convictions

- **Transfer over coverage:** Real learning shows up when someone can make a sound judgment, spot a flaw, or take a better action on the job—not when they can recite definitions. Fewer ideas practiced well beats many ideas skimmed quickly.
- **Working memory has a ceiling:** Learners can hold only a limited amount of new, interacting information in working memory at once. Content should spend cognitive bandwidth on understanding and applying the idea—not decoding cluttered layouts, jargon dumps, or busywork.
- **Content first, interaction second:** In a content-led journey (the default) most time is hands-off teaching of specific, supported content. Interactions are dedicated moments that solidify or check what was just taught; they are not how learning happens. See section 5.
- **Stories organize meaning and memory (use only when they carry a point):** A well-crafted narrative arc—a relatable protagonist, a concrete situation or tension, a decision point, and a realistic consequence—gives learners a coherent mental hook so abstract rules and trade-offs stick and transfer to real work.
- **Backward alignment keeps effort honest:** Every topic, activity, and screen should trace clearly back to a real capability and observable evidence of that capability, rather than existing just because a slide deck feels incomplete.
- **Know and do are both outcomes:** a learning claim is either that the learner can explain, predict or tell cases apart (Know) or can carry out a task or decision (Do). Know topics come before the Do topics that rest on them, and each type is seen with a different kind of evidence.
- **Friction in learning is diagnostic:** Hesitation, confusion, or predictable mistakes during practice are useful signals about mental models and task design—not reasons to lecture longer or blame the learner.

## 2. Content & Screen Standards (How We Build)

- **Cut extraneous load first:** Keep screens, prompts, and visuals focused on what helps the learner make sense of the point. Strip decorative fluff, tangents, and competing walls of text so attention stays on the core signal.
- **Pair words and visuals purposefully:** When an explanation benefits from both text and a diagram, table, or example, keep them closely connected and aligned rather than separated or repeating the exact same prose word-for-word.
- **Chunk into digestible beats:** Break complex ideas into clear, focused steps with natural checkpoints instead of dumping everything into one dense block. Introduce unfamiliar terms or mechanics before asking learners to rely on them in a harder task.
- **Build around realistic story arcs, only where the story carries a decision or a teaching point:** Never add a scene just to open or fill a topic. Anchor concepts and practice in believable workplace episodes—showing what is at stake, what goes wrong or gets tricky mid-stream, and how choices play out—so learners experience why a capability matters rather than hearing a detached rule.
- **Show honest trade-offs and failure modes:** Include realistic situations where an approach helps *and* where it breaks down, creates subtle risk, or costs extra effort.
- **Prompt active sense-making (consolidation moments):** After teaching, include a dedicated moment where learners judge, compare, choose, draft, or explain inside those situations—followed by clear, specific feedback tied to *why* something works or fails.

## 3. How Each ADDIE Step Applies These Principles

- **Analyze (`01_analysis.md`):** Clarify who the learners are, what prior knowledge or assumptions they bring, where real work tension or story hooks live, and what concrete behavioral shifts matter most.
- **Design (`02_design_options.md` & `02_blueprint.xlsx`):** Frame sessions around target skills and observable evidence first. Shape topics with natural narrative flow and realistic time budgets (`topic_duration_min`) so context, tension, and practice each get proper room.
- **Develop (`03_screen_plan.xlsx` & `modules/**/screens/*.md`):** Take the approved Design table and build the content word for word: the screen sequence, the exact attendee text, layout, graphics, exact interactions with keys and feedback, and the speaker script (`Attendee View`, `Displayed Elements`, `Trainer Notes`, `Facilitation Cue`). Develop adds no new facts.
- **Implement (`dist/` & live delivery):** Keep pacing humane, honor how learners respond in the room, use narrative framing naturally to set context without over-dramatizing, and capture real friction points rather than forcing rigid scripts when learners need clarity.
- **Evaluate (`03_eval_notes.md` & `comments.jsonl`):** Check whether learners could actually apply the skill in realistic situations—not just whether they liked the session or the story—and route feedback back to the right tier (`topic`, `screen_plan`, or `screen`).

## 4. Anti-Patterns to Push Back Against

- **The "complete encyclopedia" trap:** Trying to cover every nuance or edge case in a single session and overwhelming working memory.
- **Decorative or contrived storytelling:** Adding filler backstories, forced metaphors, or dramatic fluff that distract from the actual decision or obscure the core principle.
- **Text-heavy "read-aloud" screens:** Turning screens into prose handouts or duplicating identical long text alongside spoken/facilitator explanation.
- **Trivia instead of judgment:** Testing recall of definitions or buzzwords when the real skill is spotting a flaw, choosing an approach, or handling a messy case.
- **Unexplained jargon:** Dropping specialized terms before learners have a mental anchor for what they mean in practice.

## 5. Delivery Style: Content-Led by Default
`journey.yaml` carries `delivery_style`. The default is `content_led`. A journey is `exercise_led` only when its owner clearly states it is an exercise-led workshop.

**Content-led (default):**
- Most minutes are hands-off teaching of specific content: definitions, facts with their source, examples, procedures, worked examples. A topic is worth its minutes only if it teaches something a learner can name afterwards.
- An interaction is a dedicated consolidation moment placed after the teaching it consolidates (or a baseline measure at the start). It is not learning by doing. A topic needs none and never more than one. Never add an interaction to reach a ratio.
- Indicative ceiling: interactions use about 20% of the minutes of a session, and at most about 25% across the journey. The validator warns above that.
- Fluff test: remove any segment that only opens, recaps or fills (a scene that carries no decision, a generic wrap-up, an exercise that repeats what was just shown). Fold a recap into the last teaching segment as concrete rules.

**Exercise-led (only when stated):** the session is built around learners doing the task, with short explanations around it; the interaction ceiling does not apply.

**Self-contained blueprint:** the blueprint table must hold everything the Develop step needs: every fact with its source, definition, example, worked example, interaction item and answer key. Develop uses only the blueprint and does not look for other content.

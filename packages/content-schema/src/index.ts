import { z } from "zod";

/**
 * The contract between the Claude content pipeline (producer) and the web app (consumer).
 * The pipeline must emit JSON that parses with `SessionSchema`.
 */

export const LearnerProfileSchema = z.object({
  id: z.string(),
  label: z.string(), // e.g. "Beginner", "Manager", "Technical expert"
  description: z.string().optional(),
});

/** Content adapted per learner profile; falls back to `default`. */
const Variants = <T extends z.ZodTypeAny>(t: T) =>
  z.object({ default: t }).catchall(t);

export const BlockSchema = z.discriminatedUnion("type", [
  z.object({ type: z.literal("text"), markdown: Variants(z.string()) }),
  z.object({ type: z.literal("image"), src: z.string(), alt: z.string() }),
  z.object({
    type: z.literal("quiz"),
    question: z.string(),
    options: z.array(z.string()).min(2),
    answerIndex: z.number().int().nonnegative(),
    explanation: z.string().optional(),
  }),
  z.object({ type: z.literal("exercise"), prompt: Variants(z.string()), durationMin: z.number().optional() }),
  z.object({ type: z.literal("discussion"), prompt: z.string() }),
]);

export const SectionSchema = z.object({
  id: z.string(),
  title: z.string(),
  durationMin: z.number().optional(),
  trainerNotes: z.string().optional(), // trainer surface only
  blocks: z.array(BlockSchema),
});

export const SessionSchema = z.object({
  schemaVersion: z.literal(1),
  id: z.string(),
  title: z.string(),
  summary: z.string().optional(),
  language: z.string().default("en"),
  profiles: z.array(LearnerProfileSchema).min(1),
  objectives: z.array(z.string()),
  sections: z.array(SectionSchema).min(1),
});

export type Session = z.infer<typeof SessionSchema>;
export type Section = z.infer<typeof SectionSchema>;
export type Block = z.infer<typeof BlockSchema>;
export type LearnerProfile = z.infer<typeof LearnerProfileSchema>;

import { z } from "zod";

/**
 * Contract between the ADDIE pipeline (producer: pipeline/scripts/export_web.py)
 * and the web app (consumer). Section fields are Markdown strings.
 */
export const ScreenSchema = z.object({
  screenId: z.string(),
  sessionId: z.string(),
  topicId: z.string(),
  interactionType: z.string(), // presentation, quiz, poll, scenario, ...
  durationMin: z.number(),
  status: z.string(), // draft | in_review | approved | rework_late | stale_upstream ...
  rev: z.string(),
  attendeeView: z.string(), // learner surface
  displayedElements: z.string(), // projector surface
  trainerNotes: z.string(), // trainer surface only
  facilitationCue: z.string(), // trainer surface only
});

export const SessionSchema = z.object({
  sessionId: z.string(),
  title: z.string(),
  budgetMin: z.number(),
  suggestedBreakMin: z.number().nullable(),
  screens: z.array(ScreenSchema),
});

export const JourneySchema = z.object({
  schemaVersion: z.literal(1),
  slug: z.string(),
  title: z.string(),
  audience: z.string(),
  sessions: z.array(SessionSchema),
});

export type Screen = z.infer<typeof ScreenSchema>;
export type Session = z.infer<typeof SessionSchema>;
export type Journey = z.infer<typeof JourneySchema>;

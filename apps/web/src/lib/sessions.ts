import { SessionSchema, type Session } from "@bulb/content-schema";

// Loads every pipeline-generated session at build time and validates it.
const files = import.meta.glob("@content/sessions/*.json", { eager: true, import: "default" });

export const sessions: Session[] = Object.values(files).map((j) => SessionSchema.parse(j));
export const getSession = (id: string) => sessions.find((s) => s.id === id);

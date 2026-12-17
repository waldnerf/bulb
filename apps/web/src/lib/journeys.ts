import { JourneySchema, type Journey } from "@bulb/content-schema";

// Pipeline output (npm run export:content), validated at load time.
const files = import.meta.glob("@content/journeys/*.json", { eager: true, import: "default" });

export const journeys: Journey[] = Object.values(files).map((j) => JourneySchema.parse(j));
export const getJourney = (slug?: string) => journeys.find((j) => j.slug === slug);

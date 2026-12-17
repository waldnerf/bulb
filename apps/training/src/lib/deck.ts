import type { Manifest } from "@bulb/content-schema";

type ManifestNode = Manifest["sessions"][number]["nodes"][number];
import { getPathway } from "./pathway";

export type Deck = { p: Manifest; all: ManifestNode[]; sessionOf: (id: string) => string; topicOf: (id: string) => string };

export function loadDeck(slug?: string): Deck | undefined {
  const p = getPathway(slug);
  if (!p) return undefined;
  const all = p.sessions.flatMap((s) => s.nodes);
  const sessionOf = (id: string) => p.sessions.find((s) => s.nodes.some((n) => n.id === id))?.title ?? "";
  const topicOf = (id: string) => p.sessions.flatMap((s) => s.topics).find((t) => t.id === all.find((n) => n.id === id)?.topicId)?.title ?? "";
  return { p, all, sessionOf, topicOf };
}

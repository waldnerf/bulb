import { GraphicSchema, ManifestSchema, type Graphic, type Manifest } from "@bulb/content-schema";

// Content package written by scripts/publish_journey.py, validated at load time.
const manifests = import.meta.glob("@content/*/manifest.json", { eager: true, import: "default" });
const nodeHtml = import.meta.glob("@content/*/nodes/*.html", { eager: true, query: "?raw", import: "default" }) as Record<string, string>;
const graphicJson = import.meta.glob("@content/*/graphics/*.json", { eager: true, import: "default" });

export const pathways: Manifest[] = Object.values(manifests).map((m) => ManifestSchema.parse(m));
export const getPathway = (slug?: string) => pathways.find((p) => p.slug === slug);

const find = <T,>(files: Record<string, T>, slug: string, tail: string) =>
  Object.entries(files).find(([k]) => k.includes(`/${slug}/`) && k.endsWith(tail))?.[1];

export const getNodeHtml = (slug: string, id: string) => find(nodeHtml, slug, `/nodes/${id}.html`) ?? "";
export const getTrainerHtml = (slug: string, id: string) => find(nodeHtml, slug, `/nodes/${id}.trainer.html`) ?? "";
export const getGraphic = (slug: string, id: string): Graphic | undefined => {
  const g = find(graphicJson, slug, `/graphics/${id}.json`);
  return g ? GraphicSchema.parse(g) : undefined;
};

import { GraphicSchema, ManifestSchema, PrimitiveSchema, type Graphic, type Manifest, type Primitive } from "@bulb/content-schema";

// Content package written by scripts/publish_journey.py, validated at load time.
const manifests = import.meta.glob("@content/*/manifest.json", { eager: true, import: "default" });
const nodeHtml = import.meta.glob("@content/*/nodes/*.html", { eager: true, query: "?raw", import: "default" }) as Record<string, string>;
const primitiveJson = import.meta.glob("@content/*/primitives/*.json", { eager: true, import: "default" });
const graphicJson = import.meta.glob("@content/*/graphics/*.json", { eager: true, import: "default" });

export const pathways: Manifest[] = Object.values(manifests).map((m) => ManifestSchema.parse(m));
export const getPathway = (slug?: string) => pathways.find((p) => p.slug === slug);

const find = <T,>(files: Record<string, T>, slug: string, tail: string) =>
  Object.entries(files).find(([k]) => k.includes(`/${slug}/`) && k.endsWith(tail))?.[1];

export const getNodeHtml = (slug: string, id: string) => find(nodeHtml, slug, `/nodes/${id}.html`) ?? "";
export const getGraphic = (slug: string, id: string): Graphic | undefined => {
  const g = find(graphicJson, slug, `/graphics/${id}.json`);
  return g ? GraphicSchema.parse(g) : undefined;
};
export const getPrimitive = (slug: string, id: string): Primitive | undefined => {
  const p = find(primitiveJson, slug, `/primitives/${id}.json`);
  return p ? PrimitiveSchema.parse(p) : undefined;
};

// Trainer notes and answer keys: written to content-private/, which is not part of a deployed learner bundle.
// With a backend they come from the content_private table instead (see privateStore.ts).
const privateFiles = import.meta.glob("@private/*/*", { query: "?raw", import: "default" }) as Record<string, () => Promise<string>>;
export async function loadPrivate(slug: string, file: string): Promise<string | null> {
  const f = Object.entries(privateFiles).find(([k]) => k.includes(`/${slug}/`) && k.endsWith(`/${file}`))?.[1];
  return f ? f() : null;
}

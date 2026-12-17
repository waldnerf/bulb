import { PrimitiveSchema, type Primitive } from "@bulb/content-schema";

export type Key = Record<string, unknown>;
const LISTS = ["items", "options", "statements", "omissions", "checklist"];

/** Public primitive plus the released key part (answers, feedback, model answer), joined by item id. */
export function mergeKey(pub: Primitive, key: Key | null): Primitive {
  if (!key) return pub;
  const out: Record<string, unknown> = { ...pub };
  for (const [k, v] of Object.entries(key)) {
    const list = out[k];
    if (LISTS.includes(k) && Array.isArray(list) && v && typeof v === "object")
      out[k] = list.map((it: { id: string }) => ({ ...it, ...((v as Record<string, object>)[it.id] ?? {}) }));
    else out[k] = v;
  }
  return PrimitiveSchema.parse(out);
}

export type Cue = { at: number; text: string };

/** Splits the trainer HTML of a node into its named panes (script, KPIs, deep dive, facilitation cue and so on). */
export function splitTrainer(html: string): Record<string, string> {
  const doc = new DOMParser().parseFromString(`<div id="r">${html}</div>`, "text/html");
  const out: Record<string, string> = {};
  let name = "";
  for (const el of Array.from(doc.getElementById("r")?.children ?? [])) {
    if (/^H[23]$/.test(el.tagName)) {
      name = (el.textContent ?? "").trim().toLowerCase();
      if (name === "trainer notes") name = "";
      continue;
    }
    if (name) out[name] = (out[name] ?? "") + el.outerHTML;
  }
  return out;
}

/** Script lines start with [mm:ss]; returns them in order, or none if the script carries no timestamps. */
export function parseCues(scriptHtml: string): Cue[] {
  const text = new DOMParser().parseFromString(scriptHtml, "text/html").body.textContent ?? "";
  const cues: Cue[] = [];
  for (const m of text.matchAll(/\[(\d{1,2}):(\d{2})\]\s*([\s\S]*?)(?=\[\d{1,2}:\d{2}\]|$)/g)) {
    cues.push({ at: Number(m[1]) * 60 + Number(m[2]), text: m[3].trim() });
  }
  return cues;
}

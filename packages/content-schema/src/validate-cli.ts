import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join, resolve } from "node:path";
import { GraphicSchema, JourneySchema, ManifestSchema, PrimitiveSchema, ThemeSchema, themeProblems } from "./index.js";

const dir = resolve(process.argv[2] ?? "../../apps/training/content/pathways");
let failed = false;
const read = (p: string) => JSON.parse(readFileSync(p, "utf8"));
const check = (label: string, r: { success: boolean; error?: { message: string } }) => {
  if (!r.success) { console.log(`FAIL  ${label}\n${r.error?.message}`); failed = true; }
  return r.success;
};

const PRIVATE = new Set(["key", "verdict", "why", "consequence", "model_rewrite", "senses", "trainer_use", "feedback"]);
const leaks = (v: unknown, out = new Set<string>()): string[] => {
  if (Array.isArray(v)) v.forEach((x) => leaks(x, out));
  else if (v && typeof v === "object") for (const [k, x] of Object.entries(v)) { if (PRIVATE.has(k)) out.add(k); leaks(x, out); }
  return [...out];
};

for (const f of readdirSync(dir)) {
  const p = join(dir, f);
  if (f.endsWith(".json")) { // legacy single-file journeys
    console.log(check(f, JourneySchema.safeParse(read(p))) ? `ok    ${f}` : "");
  } else if (statSync(p).isDirectory() && existsSync(join(p, "manifest.json"))) {
    const m = ManifestSchema.safeParse(read(join(p, "manifest.json")));
    if (!check(`${f}/manifest.json`, m) || !m.success) continue;
    let n = 0, prims = 0, graphics = new Set<string>();
    for (const s of m.data.sessions) for (const node of s.nodes) {
      n++;
      if (!existsSync(join(p, "nodes", node.id + ".html"))) { console.log(`FAIL  ${f}: missing nodes/${node.id}.html`); failed = true; }
      if (existsSync(join(p, "nodes", node.id + ".trainer.html"))) { console.log(`FAIL  ${f}: trainer notes for ${node.id} are in the learner bundle (they belong in content-private)`); failed = true; }
      const pf = join(p, "primitives", node.id + ".json");
      if (node.interactive !== existsSync(pf)) { console.log(`FAIL  ${f}: ${node.id} interactive=${node.interactive} but primitive file ${existsSync(pf) ? "exists" : "missing"}`); failed = true; }
      if (existsSync(pf)) {
        prims++; check(`${f}/primitives/${node.id}.json`, PrimitiveSchema.safeParse(read(pf)));
        const leaked = leaks(read(pf));
        if (leaked.length) { console.log(`FAIL  ${f}: ${node.id} public primitive carries answer data: ${leaked.join(", ")}`); failed = true; }
      }
      for (const g of node.graphics) graphics.add(g);
      const html = readFileSync(join(p, "nodes", node.id + ".html"), "utf8");
      if (/<\s*(script|iframe|svg)\b|\son\w+\s*=/i.test(html)) { console.log(`FAIL  ${f}: unsafe markup in ${node.id}`); failed = true; }
    }
    const tf = join(p, "theme.json");
    if (existsSync(tf)) {
      const th = ThemeSchema.safeParse(read(tf));
      if (check(`${f}/theme.json`, th) && th.success) {
        const bad = themeProblems(th.data);
        if (bad.length) { console.log(`FAIL  ${f}/theme.json\n  ${bad.join("\n  ")}`); failed = true; }
        const logo = th.data.brand?.logo;
        if (logo && !existsSync(join(p, logo))) { console.log(`FAIL  ${f}/theme.json: logo ${logo} is not in the package`); failed = true; }
      }
    }
    let g = 0;
    for (const id of graphics) {
      const gf = join(p, "graphics", id + ".json");
      if (!existsSync(gf)) continue; // tables are inline HTML, no spec file
      g++; check(`${f}/graphics/${id}.json`, GraphicSchema.safeParse(read(gf)));
    }
    console.log(failed ? `FAIL  ${f}` : `ok    ${f}: ${n} nodes, ${prims} primitives, ${g} graphics`);
  }
}
const samples = resolve(dir, "../../../../packages/content-schema/samples");
if (existsSync(samples)) {
  for (const f of readdirSync(samples).filter((x) => x.endsWith(".json"))) {
    console.log(check(`samples/${f}`, GraphicSchema.safeParse(read(join(samples, f)))) ? `ok    samples/${f}` : "");
  }
}
process.exit(failed ? 1 : 0);

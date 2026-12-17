import { readdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { JourneySchema } from "./index.js";

const dir = resolve(process.argv[2] ?? "../../apps/training/content/pathways");
let failed = false;
for (const f of readdirSync(dir).filter((f) => f.endsWith(".json"))) {
  const r = JourneySchema.safeParse(JSON.parse(readFileSync(join(dir, f), "utf8")));
  console.log(r.success ? `ok    ${f}` : `FAIL  ${f}\n${r.error.message}`);
  failed ||= !r.success;
}
process.exit(failed ? 1 : 0);

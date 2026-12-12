// npx tsx scripts/validate.ts data/cast.json  -> exits 1 and prints JSON paths on any schema error
import fs from "node:fs";
import { castFile } from "../src/schema/cast";
const file = process.argv[2];
// keys starting with "_" (_meta, _note: library notes) are not characters
const raw = Object.fromEntries(Object.entries(JSON.parse(fs.readFileSync(file, "utf8")) as Record<string, unknown>).filter(([k]) => !k.startsWith("_")));
const r = castFile.safeParse(raw);
if (!r.success) {
  for (const i of r.error.issues) console.error(`${file}: ${i.path.join(".") || "(root)"}: ${i.message}`);
  process.exit(1);
}
console.log(`${file}: ok (${Object.keys(r.data).length} characters)`);

// Dry run of the ORIGINAL fileSelector() (detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs, imported as is) on version folders,
// to see where it can select and where the agent has to step in. Nothing is indexed.
// usage: node probe_selector.mjs <root with <name>@<version> folders> <out.json>
// out: { "<folder>": { files: [rel...], missing: [rel...], fallback: bool, error: string|null } }
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../../..");
const { fileSelector } = await import(path.join(REPO, "detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs"));
const [root, out] = process.argv.slice(2);
const res = {};
for (const d of fs.readdirSync(root).sort()) {
    const dir = path.join(root, d);
    try {
        const { files, fallback } = await fileSelector(dir);
        const rel = files.map((f) => path.relative(dir, f));
        res[d] = { files: rel.filter((f) => fs.existsSync(path.join(dir, f))), missing: rel.filter((f) => !fs.existsSync(path.join(dir, f))),
            fallback: Boolean(fallback), error: null };
    } catch (e) {
        res[d] = { files: [], missing: [], fallback: false, error: String(e?.message ?? e).slice(0, 300) };
    }
}
fs.writeFileSync(out, JSON.stringify(res, null, 1));
console.log(`probed ${Object.keys(res).length} folders -> ${out}`);

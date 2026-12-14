// three.js only: hand-picked files instead of all files (all files ran out of memory: 356 versions x ~1000 files).
// Kept: build/*, root *.js (old releases), examples/js/** and examples/jsm/** (official addons).
// Dropped: */libs/* (vendored copies of other libraries), src/ (same code as build/), test/editor/docs/utils/...
import fs from "node:fs";
import path from "node:path";
import { extractPackage } from "../../../pipeline/js/extract_units.mjs";
const [mirror, out, versFile] = process.argv.slice(2);
const vers = JSON.parse(fs.readFileSync(versFile, "utf8"));
const keep = (rel) => /\.(m|c)?js$/.test(rel) && !/(^|\/)libs\//.test(rel) &&
    (rel.startsWith("build/") || !rel.includes("/") || rel.startsWith("examples/js/") || rel.startsWith("examples/jsm/"));
function files(dir) {
    const res = [];
    const walk = (rel) => {
        for (const e of fs.readdirSync(path.join(dir, rel), { withFileTypes: true })) {
            const r = rel ? path.join(rel, e.name) : e.name;
            if (e.isDirectory()) { if (e.name !== "node_modules") walk(r); } else if (e.isFile() && keep(r)) res.push(r);
        }
    };
    walk("");
    return res.sort();
}
const t0 = Date.now();
const s = extractPackage(mirror, "three", vers.three, out, { filesFor: (v, dir) => files(dir) });
s.fileSelection = "hand-picked: build/, root *.js, examples/js(m)/ without libs/";
fs.writeFileSync(path.join(out, "three.summary.json"), JSON.stringify(s, null, 1));
console.log(`units three: ${s.versions} versions, ${s.files} files, ${s.unique} unique units, ${((Date.now() - t0) / 1000).toFixed(0)} s`);

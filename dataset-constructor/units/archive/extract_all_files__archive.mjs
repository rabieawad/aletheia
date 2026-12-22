// ARCHIVE (side study; nothing calls it, the reported results do not use it; only the *-allfiles experiments did).
// Units from ALL JavaScript files of each version (.js / .mjs / .cjs anywhere in the package, no node_modules),
// instead of Aletheia's fileSelector() choice. Same units, ids and output format as extract_units.mjs.
// usage: node dataset-constructor/units/archive/extract_all_files__archive.mjs --mirror DIR --out DIR --packages pkgs.json --versions {pkg:[versions]}.json
import fs from "node:fs";
import path from "node:path";
import { extractPackage } from "../extract_units.mjs";

const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
const mirror = arg("--mirror"), out = arg("--out");
const pkgs = JSON.parse(fs.readFileSync(arg("--packages"), "utf8"));
const vers = JSON.parse(fs.readFileSync(arg("--versions"), "utf8"));

function allJs(dir) {
    const res = [];
    const walk = (rel) => {
        for (const e of fs.readdirSync(path.join(dir, rel), { withFileTypes: true })) {
            const r = rel ? path.join(rel, e.name) : e.name;
            if (e.isDirectory()) { if (e.name !== "node_modules") walk(r); }
            else if (e.isFile() && /\.(m|c)?js$/.test(e.name)) res.push(r);
        }
    };
    walk("");
    return res.sort();
}

for (const p of pkgs) {
    const t0 = Date.now();
    const s = extractPackage(mirror, p, vers[p], out, { filesFor: (v, dir) => allJs(dir) });
    s.fileSelection = "all .js/.mjs/.cjs files";
    fs.writeFileSync(path.join(out, `${p.replace("/", "+")}.summary.json`), JSON.stringify(s, null, 1));
    console.log(`units ${p}: ${s.versions} versions, ${s.files} files, ${s.unique} unique units, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
}

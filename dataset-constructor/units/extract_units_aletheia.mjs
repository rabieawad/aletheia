// The units of extract_units.mjs, but from the files ALETHEIA fingerprints, not from the readable sources.
//
// The files of each version come from one of two places:
//   default        Aletheia's ORIGINAL fileSelector() (aletheia-original-code/scripts/file-selector.mjs), called as is:
//                  unpkg / jsdelivr / browser file, else exports / main / module / index of each package.json, then
//                  every relative import followed; a .json file is read as `module.exports = <json>`
//   --selection    the record file-selector-capture.mjs wrote while the preprocessor built each pseudo-bundle
//                  (<dir>/<pkg>/<version>.json): exactly the files that were fingerprinted. Each file's sha256 must
//                  match the record; a version without a record or with a changed file gets no units.
// Units, ids and output are those of extract_units.mjs.
//
// usage: node extract_units_aletheia.mjs --mirror <dir> --out <dir> --packages <json> [--versions <json>]
//                                        [--selection <dir>] [--kinds function,object,...]
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { extractPackage, mirrorVersions, packagesCli } from "./extract_units.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
// file-selector.mjs runs itself when process.argv[1] contains "file-selector": no file importing it may be named so
const { fileSelector } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs"));

// Aletheia's selection for one version folder, as sorted relative paths. A selected file that does not exist is left
// out (fileSelector() returns the unpkg / browser file unchecked; Aletheia then cannot index that version either).
export async function aletheiaFiles(dir) {
    const root = path.resolve(dir);
    const { files } = await fileSelector(root);
    return [...new Set(files.filter((f) => fs.existsSync(f) && fs.statSync(f).isFile()).map((f) => path.relative(root, f)))].sort();
}

// the files the preprocessor recorded for one version, or null (no record, or a file differs from it)
export function recordedFiles(selectionDir, pkg, version, dir, counts) {
    const rec = path.join(selectionDir, pkg.replace("/", "+"), `${version}.json`);
    if (!fs.existsSync(rec)) { counts.versionsWithoutSelection++; return null; }
    const out = [];
    for (const f of JSON.parse(fs.readFileSync(rec, "utf8")).files) {
        if (!f.exists) continue;                    // Aletheia could not read it either
        let sha = null;
        try { sha = crypto.createHash("sha256").update(fs.readFileSync(path.join(dir, f.path))).digest("hex"); } catch { /* missing */ }
        if (sha !== f.sha256) { counts.versionsSelectionMismatch++; counts.mismatched.push(`${version}:${f.path}`); return null; }
        out.push(f.path);
    }
    return [...new Set(out)];
}

export async function extractPackageAletheia(mirror, pkg, onlyVersions, outDir, selectionDir, kinds) {
    const counts = { versionsWithoutSelection: 0, versionsSelectionMismatch: 0, mismatched: [] };
    const files = new Map();
    for (const v of mirrorVersions(mirror, pkg, onlyVersions, false)) {   // folder order, as before
        const dir = path.join(mirror, pkg.replace("/", "+") + "@" + v);
        if (selectionDir) files.set(v, recordedFiles(selectionDir, pkg, v, dir, counts) ?? []);
        else files.set(v, await aletheiaFiles(dir).catch(() => []));   // e.g. no package.json: not indexable
    }
    const stats = extractPackage(mirror, pkg, onlyVersions, outDir, { filesFor: (v) => files.get(v) ?? [], kinds });
    stats.fileSelection = selectionDir ? "preprocessor" : "aletheia";
    if (selectionDir) {
        stats.versionsWithoutSelection = counts.versionsWithoutSelection;
        stats.versionsSelectionMismatch = counts.versionsSelectionMismatch;
        if (counts.mismatched.length) stats.selectionMismatches = counts.mismatched.slice(0, 50);
    }
    fs.writeFileSync(path.join(outDir, `${pkg.replace("/", "+")}.summary.json`), JSON.stringify(stats, null, 1));
    return stats;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1]))
    await packagesCli(async (mirror, p, versions, out, kinds, selection) => {
        const s = await extractPackageAletheia(mirror, p, versions, out, selection, kinds);
        if (selection && (s.versionsWithoutSelection || s.versionsSelectionMismatch))
            console.log(`units ${p}: WARNING ${s.versionsWithoutSelection} version(s) without a recorded selection, ` +
                `${s.versionsSelectionMismatch} whose files differ from the recorded ones: no units for them`);
        return s;
    }, ["--selection"]);

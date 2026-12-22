// ARCHIVE (replaced by the shorter ../extract_units_aletheia.mjs; same output, see archive/README.md).
// EXTENSION (not part of Aletheia): the same units as extract_units.mjs, but from the files ALETHEIA selects.
//
// extract_units.mjs reads a package's readable sources (src/ > lib/ > esm/, never dist/). Webpack usually bundles
// the built entry file instead (often in dist/), so those units missed much of the bundled code. This variant reads
// exactly the files Aletheia packs into its pseudo-bundle for the index: the ORIGINAL fileSelector() of
// detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs, called as is (not re-implemented, so it cannot drift):
//   unpkg / jsdelivr (a string)  -> that one file
//   browser (a string)           -> that one file
//   else exports (string, array, subpath and conditional: browser > default > import > production > require > node),
//   else main / module / index, of every package.json in the version; then every relative import / require /
//   export-from of those files, followed recursively; no entry at all -> every index.(m|c)js; nothing readable ->
//   Aletheia's fallback (all .js outside test/example/vendor; dist/ only if any; .min. only if any)
// A selected .json file is read as `module.exports = <json>` (Aletheia wraps it as `_$__e.exports=<json>`).
// Units, normalisation, ids and the output format are those of extract_units.mjs; only the files differ.
// Files over 8 MB are still skipped (filesSkippedTooLarge in the summary), as in extract_units.mjs.
//
// With --selection <dir> (units_files: preprocessor) fileSelector() is NOT run again: each version's files are read
// from the record detection-methods/aletheia/run-aletheia/helpers/file-selector-capture.mjs wrote while the preprocessor built that version's pseudo-bundle
// (<dir>/<pkg>/<version>.json), i.e. exactly the files that were fingerprinted. Every file's sha256 is checked
// against the record; a version without a record or with a file that differs gets no units (counted in the summary:
// versionsWithoutSelection, versionsSelectionMismatch).
//
// usage: node extract_units_aletheia.mjs --mirror <NPM_DIR> --out <units dir> --packages <json file: ["name", ...]>
//                                        [--versions <json file: {name: [versions]}>] [--selection <dir>]
//                                        [--kinds function,object,...]   (as in extract_units.mjs; default all)
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { extractPackage, KIND_LETTER } from "./extract_units__archive.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
// NOTE: file-selector.mjs runs itself on cwd when process.argv[1] contains "file-selector": no script or test that
// imports it may have that in its name
const { fileSelector } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs"));

/** Aletheia's selection for one package folder, as sorted paths relative to it. A selected file that does not exist
 * is left out: fileSelector() returns the unpkg / jsdelivr / browser file without checking it (e.g. "cdn.js" that is
 * not in the package), Aletheia then fails to read it and cannot index that version, so it has no files here either.
 * (Every other file fileSelector() returns has been read by it, so it exists.) */
export async function aletheiaFiles(dir) {
    const root = path.resolve(dir);
    const { files } = await fileSelector(root);
    return [...new Set(files.filter((f) => fs.existsSync(f) && fs.statSync(f).isFile()).map((f) => path.relative(root, f)))].sort();
}

/** The files the preprocessor selected for one version, from its record (null: no usable record). */
export function recordedFiles(selectionDir, pkg, version, dir, counts) {
    const rec = path.join(selectionDir, pkg.replace("/", "+"), `${version}.json`);
    if (!fs.existsSync(rec)) { counts.versionsWithoutSelection++; return null; }
    const { files } = JSON.parse(fs.readFileSync(rec, "utf8"));
    const out = [];
    for (const f of files) {
        if (!f.exists) continue; // Aletheia could not read it either (that version is then not in the index)
        const full = path.join(dir, f.path);
        let sha = null;
        try { sha = crypto.createHash("sha256").update(fs.readFileSync(full)).digest("hex"); } catch { /* missing */ }
        if (sha !== f.sha256) { counts.versionsSelectionMismatch++; counts.mismatched.push(`${version}:${f.path}`); return null; }
        out.push(f.path);
    }
    return [...new Set(out)];
}

/** Like extractPackage of extract_units.mjs, with Aletheia's file selection for every version: from the
 * preprocessor's record when `selectionDir` is given, else by calling the original fileSelector() here. */
export async function extractPackageAletheia(mirror, pkg, onlyVersions, outDir, selectionDir, kinds) {
    const prefix = pkg.replace("/", "+") + "@";
    let versions = fs.readdirSync(mirror).filter((d) => d.startsWith(prefix) && /^\d+(\.\d+)*$/.test(d.slice(prefix.length)))
        .map((d) => d.slice(prefix.length));
    if (onlyVersions) { const keep = new Set(onlyVersions); versions = versions.filter((v) => keep.has(v)); }
    const files = new Map();
    const counts = { versionsWithoutSelection: 0, versionsSelectionMismatch: 0, mismatched: [] };
    for (const v of versions) {
        if (selectionDir) {
            files.set(v, recordedFiles(selectionDir, pkg, v, path.join(mirror, prefix + v), counts) ?? []);
            continue;
        }
        try {
            files.set(v, await aletheiaFiles(path.join(mirror, prefix + v)));
        } catch {
            files.set(v, []); // e.g. no package.json: Aletheia cannot index this version either
        }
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

// ---------------------------------------------------------------- CLI
if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
    const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
    const mirror = arg("--mirror"), out = arg("--out"), pkgsFile = arg("--packages"), versFile = arg("--versions"),
        selection = arg("--selection");
    const kinds = arg("--kinds")?.split(",").map((k) => k.trim()).filter(Boolean);
    for (const k of kinds ?? []) if (!(k in KIND_LETTER)) { console.error(`unknown unit kind ${k}`); process.exit(2); }
    if (!mirror || !out || !pkgsFile) { console.error("usage: --mirror DIR --out DIR --packages FILE [--versions FILE]"); process.exit(2); }
    const pkgs = JSON.parse(fs.readFileSync(pkgsFile, "utf8"));
    const vers = versFile ? JSON.parse(fs.readFileSync(versFile, "utf8")) : {};
    let failed = 0;
    for (const p of pkgs) {
        const t0 = Date.now();
        try {
            const s = await extractPackageAletheia(mirror, p, vers[p], out, selection, kinds);
            if (selection && (s.versionsWithoutSelection || s.versionsSelectionMismatch))
                console.log(`units ${p}: WARNING ${s.versionsWithoutSelection} version(s) without a recorded selection, ` +
                    `${s.versionsSelectionMismatch} whose files differ from the recorded ones: no units for them`);
            console.log(`units ${p}: ${s.versions} versions, ${s.files} files, ${s.occurrences} occurrences -> ${s.unique} unique ` +
                `(${(s.perVersionBytes / 1e6).toFixed(2)} MB -> ${(s.uniqueBytes / 1e6).toFixed(2)} MB) in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
        } catch (e) {
            failed++;
            console.log(`units ${p}: FAILED ${e?.stack ?? e}`);
        }
    }
    process.exit(failed ? 1 : 0);
}

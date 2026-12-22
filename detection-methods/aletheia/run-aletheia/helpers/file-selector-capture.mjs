// Wraps the ORIGINAL detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs. alias-loader.mjs redirects only
// aletheia-preprocessor.mjs's import of "../file-selector.mjs" here, so this is the very fileSelector() call whose
// files become the pseudo-bundle that dolospy fingerprints.
//
// If ALETHEIA_SELECTION_DIR is set, every selection is also written down, as
//     <dir>/<pkg>/<version>.json   (<pkg> as in the version folder name: '/' is '+')
//     { package, version, selected_at, fallback, files: [{ path, exists, bytes, sha256 }] }
// path is relative to the version folder, in the order fileSelector() returned it (= the order in the pseudo-bundle).
// The unit extractor (units_files: preprocessor) takes exactly these files instead of selecting again, and checks the
// sha256. A selection that differs from the one already recorded (the package was indexed again) is kept as
// <version>.replaced-<time>.json, so the record shows everything that happened.
// If fileSelector() throws, the crash is written to <dir>/<pkg>/<version>.error.json
//     { package, version, at, stage: "fileSelector", error, stack }
// and the error is thrown on unchanged (the preprocessor then answers 500 and dolospy skips the version, as before).
// A record that a later run replaces (success after a crash or the reverse) is kept as *.replaced-<time>.json.
// The result is passed on unchanged, and a failure to record never fails the selection.
// Without the variable this module behaves exactly like the original.
//
// SELECTION OVERRIDE (bridging the gap where the original fileSelector() cannot select, e.g. CDN or GitHub folders
// without a usable package.json): if ALETHEIA_SELECTION_OVERRIDE is set and <override dir>/<pkg>/<version>.json exists,
//     { files: ["rel/path.js", ...], method, by, rule, note }
// those files (relative to the version folder, in this order) are returned INSTEAD of calling fileSelector(); every
// later step (wrapping, rewriteImports, swc minify, dolospy, this record, the unit extractor) is unchanged. The record
// then carries selected_by "override" and the override's method / by / rule / note; otherwise selected_by is
// "fileSelector". A listed file that does not exist is an error (the override is wrong), recorded like a crash.
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileSelector as original } from "../../aletheia-original-code/scripts/file-selector.mjs";

const dir = process.env.ALETHEIA_SELECTION_DIR;
const overrideDir = process.env.ALETHEIA_SELECTION_OVERRIDE;

/** The override for this version folder, or null. */
function overrideFor(dirname) {
    if (!overrideDir) return null;
    const n = nameOf(dirname);
    if (!n) return null;
    const f = path.join(overrideDir, n[0], `${n[1]}.json`);
    if (!fs.existsSync(f)) return null;
    const o = JSON.parse(fs.readFileSync(f, "utf8"));
    const root = path.resolve(dirname);
    const files = o.files.map((r) => path.join(root, r));
    const missing = files.filter((x) => !fs.existsSync(x));
    if (missing.length) throw new Error(`selection override ${f}: missing file(s) ${missing.map((x) => path.relative(root, x)).join(", ")}`);
    return { result: { fallback: false, files }, info: { method: o.method ?? null, by: o.by ?? null, rule: o.rule ?? null,
        note: o.note ?? null, file: f } };
}

function describe(root, file) {
    const rel = path.relative(root, file);
    try {
        const data = fs.readFileSync(file);
        return { path: rel, exists: true, bytes: data.length, sha256: crypto.createHash("sha256").update(data).digest("hex") };
    } catch {
        return { path: rel, exists: false, bytes: null, sha256: null };
    }
}

function nameOf(dirname) {
    const base = path.basename(path.resolve(dirname));
    const at = base.lastIndexOf("@");
    return at <= 0 ? null : [base.slice(0, at), base.slice(at + 1)];
}

/** Move an existing record aside (kept, never deleted). */
export function retire(file) {
    if (!fs.existsSync(file)) return;
    let stamp = new Date().toISOString();
    try { stamp = JSON.parse(fs.readFileSync(file, "utf8")).selected_at ?? JSON.parse(fs.readFileSync(file, "utf8")).at ?? stamp; } catch { /* keep now */ }
    fs.renameSync(file, file.replace(/\.json$/, `.replaced-${String(stamp).replace(/[:.]/g, "-")}.json`));
}

export function writeAtomic(dest, obj) {
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    const tmp = `${dest}.${process.pid}.part`;
    fs.writeFileSync(tmp, JSON.stringify(obj));
    fs.renameSync(tmp, dest);
}

function recordError(dirname, e) {
    const n = nameOf(dirname);
    if (!n) return;
    const [pkg, version] = n;
    const dest = path.join(dir, pkg, `${version}.error.json`);
    retire(dest);
    writeAtomic(dest, { package: pkg, version, at: new Date().toISOString(), stage: "fileSelector",
        error: String(e?.message ?? e), stack: String(e?.stack ?? "") });
}

function record(dirname, result, override = null) {
    const root = path.resolve(dirname);
    const n = nameOf(dirname);
    if (!n) return;
    const [pkg, version] = n;
    retire(path.join(dir, pkg, `${version}.error.json`)); // an earlier crash of this version is kept aside
    const rec = {
        package: pkg, version, selected_at: new Date().toISOString(), fallback: Boolean(result.fallback),
        selected_by: override ? "override" : "fileSelector", ...(override ? { override } : {}),
        files: (result.files ?? []).map((f) => describe(root, f)),
    };
    const pkgDir = path.join(dir, pkg);
    fs.mkdirSync(pkgDir, { recursive: true });
    const dest = path.join(pkgDir, `${version}.json`);
    if (fs.existsSync(dest)) {
        try {
            const old = JSON.parse(fs.readFileSync(dest, "utf8"));
            const key = (r) => JSON.stringify([r.fallback, r.files]);
            if (key(old) !== key(rec)) {
                fs.renameSync(dest, path.join(pkgDir, `${version}.replaced-${old.selected_at.replace(/[:.]/g, "-")}.json`));
            }
        } catch { /* unreadable old record: overwrite it */ }
    }
    writeAtomic(dest, rec);
}

export async function fileSelector(dirname, log) {
    let result, override = null;
    try {
        const o = overrideFor(dirname);
        if (o) { result = o.result; override = o.info; } else result = await original(dirname, log);
    } catch (e) {
        if (dir) {
            try { recordError(dirname, e); } catch (e2) { console.warn(`file-selector-capture: could not record crash of ${dirname}: ${e2}`); }
        }
        throw e;
    }
    if (dir) {
        try {
            record(dirname, result, override);
        } catch (e) {
            console.warn(`file-selector-capture: could not record ${dirname}: ${e}`);
        }
    }
    return result;
}

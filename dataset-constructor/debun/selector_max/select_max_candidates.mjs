// "Max" file selector, candidate stage (our extension; Aletheia's original fileSelector() is NOT changed or used here
// except through the recorded "original" selection the caller passes in).
//
// For one package version folder it lists every plausible entry point, follows each one's relative imports, and
// builds each candidate's pseudo-bundle exactly as the ORIGINAL preprocessor's readDir() would (same module wrapper,
// the original rewriteImports() and swc minify(), imported from aletheia-code). The caller (Python) counts each
// candidate's fingerprints with dolospy and picks the winner (dataset-constructor/debun/selector_max/select.py).
//
// Candidates
//   original          the files Aletheia's fileSelector() chose for the existing index (passed in): reference only,
//                     never selectable (select.py)
//   field:<f>         root package.json unpkg | jsdelivr | browser (string) | module | main (default "index")
//   exports           root package.json exports["."] (or exports as a string), conditions browser > default >
//                     import > production > require > node (the original's order)
//   build:<rel>       a self-contained build file of the library (dist/<name>.js, <name>.js, *.global.js, umd/...);
//                     minified builds only where no unminified build exists
//   tree:<dir>        all .js files under ui/ or src/, only when the version has NO build file
// Every candidate except "original" follows relative require()/import/export-from (also from unpkg/browser picks,
// which the original does not), uses the ROOT package.json only (no sub-package race), and drops files under
// test / server / compiler-sfc / examples / devtools / debug / ... folders, and .min files when a non-minified file is in
// the same candidate. JSON files are not taken (data, not code). "node" = a file of the candidate requires a Node-only builtin (fs, child_process, vm, ...).
//
// Usage: NODE_OPTIONS="--import <repo>/aletheia/tools/js/alias-hook.mjs" node select_max_candidates.mjs <jobs.json> <outdir>
//   jobs.json: [{"dir": "<version folder>", "id": "<pkg>@<version>", "original": ["rel/file.js", ...]}]
//   -> <outdir>/<id>/candidates.json  [{name, files, node, bytes, code}]   code = file name of the minified bundle
import fs from "node:fs";
import path from "node:path";
import * as walk from "acorn-walk";
import { minify, rewriteImports } from "../../../detection-methods/aletheia/aletheia-code/scripts/identification/aletheia-preprocessor.mjs";
import { parseLoose } from "../../../detection-methods/aletheia/aletheia-code/scripts/identification/identify_bundler.mjs";

const EXCLUDED_DIRS = new Set(["test", "tests", "__tests__", "spec", "specs", "example", "examples", "demo", "demos",
    "doc", "docs", "benchmark", "benchmarks", "bench", "bin", "scripts", "server", "server-renderer",
    "compiler-sfc", "compiler-ssr", "compiler-dom", "packages", "devtools", "debug", "test-utils", "node_modules",
    "i18n", "locale", "locales", "types", "typings", "coverage", "fixtures", "tasks", "grunt", "gulp"]);
const NODE_ONLY = new Set(["fs", "child_process", "vm", "net", "module", "worker_threads", "cluster", "dgram", "tls",
    "readline", "repl", "inspector", "perf_hooks"]);
const BUILD_DIRS = ["", "dist", "build", "builds", "umd", "dist/umd", "dist/js", "browser", "dist/browser", "build/output"];
const BUILD_SUFFIX = ["", ".global", ".umd", ".browser", "-src", ".debug", "-debug", ".development", ".dev", ".module",
    ".esm", "-latest.debug", "-with-data"];
const MIN_SUFFIX = [".min", "-min", ".production.min", ".global.prod", ".prod"];

const isExcluded = (rel) => rel.split("/").slice(0, -1).some((s) => EXCLUDED_DIRS.has(s.toLowerCase()));
const isMin = (rel) => /([.-]min|\.prod|\.production\.min)\.js$/.test(rel);

function readJson(f) {
    try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return null; }
}

function fileIf(f) {
    try { return fs.statSync(f).isFile() ? f : null; } catch { return null; }
}

function addExt(full) {
    for (const f of [full, `${full}.js`, `${full}.mjs`, `${full}.cjs`]) if (fileIf(f) && !f.endsWith(".json")) return f;
    return null;
}

/** Resolve a relative specifier like the original resolveModule (no node_modules; directories via package.json/index). */
function resolve(root, fromFile, spec, pkgname) {
    if (pkgname && spec === pkgname) spec = path.relative(path.dirname(fromFile), root) || ".";
    else if (pkgname && spec.startsWith(pkgname + "/")) spec = path.relative(path.dirname(fromFile), path.join(root, spec.slice(pkgname.length + 1))) || ".";
    if (!spec.startsWith(".")) return null;
    const full = path.normalize(path.join(path.dirname(fromFile), spec));
    if (!full.startsWith(root)) return null;
    const direct = addExt(full);
    if (direct) return direct;
    try {
        if (fs.statSync(full).isDirectory()) {
            const pj = readJson(path.join(full, "package.json"));
            const main = pj && typeof (pj.main || pj.module) === "string" ? pj.main || pj.module : "index";
            return addExt(path.normalize(path.join(full, main))) || addExt(path.join(full, "index"));
        }
    } catch { /* missing */ }
    return null;
}

/** Specifiers of require("x"), import ... from "x", export ... from "x", import("x"). */
function specifiers(code) {
    const out = [];
    let ast;
    try { ast = parseLoose(code); } catch { return out; }
    try {
        walk.full(ast, (n) => {
            if ((n.type === "ImportDeclaration" || n.type === "ExportAllDeclaration" || n.type === "ExportNamedDeclaration")
                && n.source && typeof n.source.value === "string") out.push(n.source.value);
            else if (n.type === "ImportExpression" && n.source?.type === "Literal") out.push(n.source.value);
            else if (n.type === "CallExpression" && n.callee?.type === "Identifier" && n.callee.name === "require"
                && n.arguments?.[0]?.type === "Literal" && typeof n.arguments[0].value === "string") out.push(n.arguments[0].value);
        });
    } catch { /* partial */ }
    return out;
}

/** Breadth-first closure over relative imports, skipping excluded folders. Returns {files (abs), node}. */
function closure(root, entries, pkgname) {
    const seen = new Set(), files = [];
    let node = false;
    const queue = entries.filter(Boolean);
    while (queue.length) {
        const f = queue.shift();
        if (seen.has(f)) continue;
        seen.add(f);
        const rel = path.relative(root, f);
        if (isExcluded(rel)) continue;
        files.push(f);
        let code;
        try { code = fs.readFileSync(f, "utf8"); } catch { continue; }
        if (code.length > 8 * 2 ** 20) continue;
        for (const s of specifiers(code)) {
            const bare = s.replace(/^node:/, "").split("/")[0];
            if (NODE_ONLY.has(bare)) node = true;
            const r = resolve(root, f, s, pkgname);
            if (r && !seen.has(r)) queue.push(r);
        }
    }
    return { files, node };
}

function evaluateConditionals(c) {
    for (const key of ["browser", "default", "import", "production", "require", "node"]) {
        if (typeof c?.[key] === "string") return c[key];
        if (c?.[key] && typeof c[key] === "object") return evaluateConditionals(c[key]);
    }
    return undefined;
}

function rootExport(exp) {
    if (typeof exp === "string") return exp;
    if (Array.isArray(exp)) return exp.find((e) => typeof e === "string");
    if (exp && typeof exp === "object") {
        if ("." in exp) return typeof exp["."] === "string" ? exp["."] : evaluateConditionals(exp["."]);
        if (!Object.keys(exp).some((k) => k.startsWith("."))) return evaluateConditionals(exp);
    }
    return undefined;
}

function baseNames(pkg, pj) {
    const names = new Set();
    for (const n of [pkg, pj?.name]) {
        if (typeof n !== "string") continue;
        const b = n.split("/").pop();
        names.add(b);
        names.add(b.replace(/[.-]?js$/i, ""));
        names.add("jquery." + b);
    }
    return [...names].filter(Boolean);
}

function buildFiles(root, pkg, pj) {
    const found = [], mins = [];
    for (const d of BUILD_DIRS)
        for (const b of baseNames(pkg, pj)) {
            for (const s of BUILD_SUFFIX) {
                const rel = path.join(d, `${b}${s}.js`);
                if (fileIf(path.join(root, rel)) && !found.includes(rel)) found.push(rel);
            }
            for (const s of MIN_SUFFIX) {
                const rel = path.join(d, `${b}${s}.js`);
                if (fileIf(path.join(root, rel)) && !mins.includes(rel)) mins.push(rel);
            }
        }
    return found.length ? found : mins;
}

function allJs(root, dir) {
    const out = [];
    const rec = (d) => {
        for (const e of fs.readdirSync(d, { withFileTypes: true })) {
            const p = path.join(d, e.name);
            if (e.isDirectory()) { if (!EXCLUDED_DIRS.has(e.name.toLowerCase())) rec(p); }
            else if (/\.(m|c)?js$/.test(e.name)) out.push(p);
        }
    };
    rec(path.join(root, dir));
    return out.sort().filter((f) => !isExcluded(path.relative(root, f)));
}

function dropMinDuplicates(root, files) {
    const nonMin = files.filter((f) => !isMin(path.relative(root, f)));
    return nonMin.length ? nonMin : files;
}

function candidates(root, pkg, original) {
    const pj = readJson(path.join(root, "package.json"));
    const pkgname = pj?.name;
    const out = [];
    if (original?.length) out.push({ name: "original", files: original.map((r) => path.join(root, r)), node: false, keepAsIs: true });
    if (pj) {
        for (const f of ["unpkg", "jsdelivr", "browser", "module", "main"]) {
            const v = f === "main" ? (typeof pj.main === "string" ? pj.main : "index") : pj[f];
            if (typeof v !== "string") continue;
            const e = addExt(path.normalize(path.join(root, v))) || resolve(root, path.join(root, "package.json"), "./" + v.replace(/^\.\//, ""), null);
            if (e) out.push({ name: `field:${f}`, ...closure(root, [e], pkgname) });
        }
        const ex = rootExport(pj.exports);
        if (typeof ex === "string" && !ex.includes("*")) {
            const e = addExt(path.normalize(path.join(root, ex)));
            if (e) out.push({ name: "exports", ...closure(root, [e], pkgname) });
        }
    }
    const builds = buildFiles(root, pkg, pj);
    for (const rel of builds) out.push({ name: `build:${rel}`, ...closure(root, [path.join(root, rel)], pkgname) });
    if (!builds.length)
        for (const d of ["ui", "src"])
            if (fs.existsSync(path.join(root, d))) {
                const files = allJs(root, d);
                if (files.length) out.push({ name: `tree:${d}`, files, node: false });
            }
    // de-duplicate identical file sets (keep the first name, list the others)
    const byKey = new Map();
    for (const c of out) {
        if (!c.keepAsIs) c.files = dropMinDuplicates(root, c.files);
        if (!c.files.length) continue;
        const key = c.files.join("\n");
        if (byKey.has(key)) byKey.get(key).alias.push(c.name);
        else byKey.set(key, { ...c, alias: [] });
    }
    return [...byKey.values()];
}

/** The original readDir() wrapping + rewriteImports + swc minify, for a given file list. */
async function pseudoBundle(files) {
    const parts = files.map((file) => {
        const content = fs.readFileSync(file, "utf8");
        return "(function(_$__e){\n" + (file.slice(-5) === ".json" ? "_$__e.exports=" + wrapJson(content) + ";" : rewriteImports(content)) + "\n})";
    });
    const content = "module([" + parts.join("\n,") + "])";
    return await minify(content).catch(() => content);
}

const [jobsFile, outDir] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jobsFile, "utf8"));
for (const job of jobs) {
    const dest = path.join(outDir, job.id);
    if (fs.existsSync(path.join(dest, "candidates.json"))) continue;
    fs.mkdirSync(dest, { recursive: true });
    const root = path.resolve(job.dir);
    const pkg = job.id.slice(0, job.id.lastIndexOf("@")).replace("+", "/");
    const res = [];
    let i = 0;
    for (const c of candidates(root, pkg, job.original)) {
        const rec = { name: c.name, alias: c.alias, files: c.files.map((f) => path.relative(root, f)), node: c.node,
            bytes: c.files.reduce((s, f) => s + fs.statSync(f).size, 0) };
        try {
            const code = await pseudoBundle(c.files);
            rec.code = `c${i++}.js`;
            fs.writeFileSync(path.join(dest, rec.code), code);
        } catch (e) {
            rec.error = String(e?.message ?? e).slice(0, 300);
        }
        res.push(rec);
    }
    fs.writeFileSync(path.join(dest, "candidates.json.part"), JSON.stringify(res));
    fs.renameSync(path.join(dest, "candidates.json.part"), path.join(dest, "candidates.json"));
    console.log(job.id, res.length);
}

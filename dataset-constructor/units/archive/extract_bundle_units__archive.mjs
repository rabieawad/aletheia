// ARCHIVE (replaced by the shorter ../extract_bundle_units.mjs; same output, see archive/README.md).
// EXTENSION (not part of Aletheia): EVERY unit of each BUNDLE (the query side): functions, top-level object and
// array literals, regular expressions, class outlines and export lists, one record per occurrence, in file order,
// NO deduplication, extracted and normalised exactly like the package units (extract_units.mjs: comments/blank
// lines/indentation removed, inner function bodies -> ⟨fn⟩), so they can be embedded and matched the same way.
//
// Per bundle <work>/bundles/<id>/bundle.js (+ bundle.js.map, meta.json), writes:
//   <out>/<id>.bundle.jsonl   one line per unit occurrence of the bundle:
//     {"id": "<bundle>#<n>", "kind", "index": n, "name", "text", "bytes",
//      "textId": the id a package unit with this exact text has (kind letter + sha256), "line", "column" (in
//      bundle.js), "path" (enclosing functions), "parent": index of the enclosing function or null,
//      "source": {"source", "package", "version", "file", "line"} from the source map,
//      "original": {"id", "inPackageUnits", "inPackageVersion"} or null}
//   <out>/<id>.originals.jsonl   the ORIGINAL (unminified) units the bundle units come from, taken from the
//     source file the bundler consumed (sourcesContent of the map), extracted exactly like the package units:
//     {"id","kind","name","text","bytes","package","version","file","line"}. "original.id" points here;
//     "inPackageUnits"/"inPackageVersion": that original text is also in <units dir>/<pkg>.units.jsonl (in any
//     version / in this version); not when the bundler used e.g. dist/ and the package side src/.
//   <out>/<id>.summary.json      counts, and "groundTruth": the bundle's package@version list from meta.json
// - Version strings: every string literal that looks like a version (1.2.3, v1.2.3-beta) -> "⟨version⟩".
//
// usage: node extract_bundle_units.mjs --bundles <work/bundles> --out <dir> [--units <work/units>] [--ids a,b] [--kinds function,...]
// --kinds: write only units of these kinds (default all); "index" stays the unit's position among all units.
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";
import { fileUnits, isFn, visit, outsideKind, KIND_LETTER } from "./extract_units__archive.mjs";
import crypto from "node:crypto";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
const { SourceMapConsumer } = await import(path.join(ROOT, "node_modules/source-map-js/source-map.js")).then((m) => m.default ?? m);

const VERSION_RE = /^v?\d+\.\d+\.\d+([-+][0-9A-Za-z.+-]*)?$/;

// ---------------------------------------------------------------- module-level statements of a bundle
const unparen = (e) => (e?.type === "ParenthesizedExpression" ? e.expression : e);

// A minified statement often holds several module-level parts: `var a={..},b=/x/` or `e=n(1),t.x={..},define(..)`.
// Split it into one pseudo-statement per declarator / per comma-separated expression (same start/end in the code).
function splitStatement(st) {
    if (st.type === "VariableDeclaration" && st.declarations.length > 1)
        return st.declarations.map((d) => ({ type: "VariableDeclaration", kind: st.kind, declarations: [d], start: d.start, end: d.end, loc: d.loc }));
    if (st.type === "ExpressionStatement") {
        const flat = (e) => { e = unparen(e); return e?.type === "SequenceExpression" ? e.expressions.flatMap(flat) : [e]; };
        const parts = flat(st.expression);
        if (parts.length > 1) return parts.map((e) => ({ type: "ExpressionStatement", expression: e, start: e.start, end: e.end, loc: e.loc }));
    }
    return [st];
}

// functions a part wraps module code in: IIFE callee (also !function(){}(), (function(){}).call(this)) and
// function arguments (UMD factory, define()/ace.define() factories, $(function(){..}))
function wrappedFunctions(part) {
    let e = part.type === "ExpressionStatement" ? part.expression
        : part.type === "VariableDeclaration" && part.declarations.length === 1 ? part.declarations[0].init : null;
    while (e && (e.type === "UnaryExpression" || e.type === "ParenthesizedExpression"))
        e = e.type === "UnaryExpression" ? e.argument : e.expression;
    if (e?.type !== "CallExpression") return [];
    const block = (f) => isFn(f) && f.body.type === "BlockStatement";
    const callee = unparen(e.callee);
    const fns = [];
    if (block(callee)) fns.push(callee);
    else if (callee?.type === "MemberExpression" && block(unparen(callee.object))) fns.push(unparen(callee.object));
    for (const a of e.arguments) { const f = unparen(a); if (block(f)) fns.push(f); }
    return fns;
}

// a webpack module table: object keyed by numbers/paths, or array, with >= 2 function values and nothing else
function moduleTable(node) {
    node = unparen(node);
    if (node?.type === "ObjectExpression") {
        const vals = node.properties.filter((p) => p.type === "Property");
        if (vals.length >= 1 && vals.length === node.properties.length && vals.every((p) => isFn(unparen(p.value)) &&
            (p.key.type === "Literal" ? (typeof p.key.value === "number" || /^[./]|\//.test(String(p.key.value))) : /^\d+$/.test(p.key.name ?? ""))))
            return vals.map((p) => unparen(p.value));
    }
    if (node?.type === "ArrayExpression") {
        const els = node.elements.filter(Boolean);
        if (els.length >= 2 && els.every((e) => isFn(unparen(e)))) return els.map(unparen);
    }
    return null;
}

// Module-level parts of a bundle: the bodies of wrappers and module functions count as top level, so the
// object/array literals, regexes, classes and export lists of every bundled module are found, as in a package file.
function bundleStatements(ast) {
    const out = [];
    const take = (body) => {
        for (const st of body) {
            for (const part of splitStatement(st)) {
                const fns = wrappedFunctions(part);
                const tables = [];
                visit(part, null, (n) => {
                    if (isFn(n)) return false;
                    const t = moduleTable(n);
                    if (t) { tables.push(...t); return false; }
                });
                if (fns.length || tables.length) {
                    for (const f of [...fns, ...tables]) if (f.body.type === "BlockStatement") take(f.body.body);
                    continue; // a part that only holds wrappers / module tables is not a unit itself
                }
                out.push(part);
            }
        }
    };
    take(ast.body);
    return out;
}

// For looking up ORIGINAL units by line only: every statement of every block (top level and inside any function),
// split like bundle statements, so a module-level part is found wherever the original file keeps it (e.g. inside
// jquery's factory function).
function allStatements(ast) {
    const out = [];
    visit(ast, null, (n) => {
        if (n.type === "Program" || n.type === "BlockStatement" || n.type === "StaticBlock")
            for (const st of n.body) out.push(...splitStatement(st));
    });
    return out;
}

// outsideKind plus the export lists bundlers write: webpack `n.d(t, {name: () => x, ...})`, esbuild
// `__export(t, {...})`, and `e.exports = {...}` (CommonJS module object renamed by the bundler)
function bundleKind(st, code) {
    if (st.type === "ExpressionStatement") {
        const e = unparen(st.expression);
        if (e?.type === "CallExpression" && e.arguments.length >= 2) {
            const o = unparen(e.arguments.at(-1));
            if (o?.type === "ObjectExpression" && o.properties.length && o.properties.every((p) => p.type === "Property" &&
                unparen(p.value)?.type === "ArrowFunctionExpression" && unparen(p.value).body.type !== "BlockStatement"))
                return ["exports", code.slice(e.callee.start, e.callee.end).slice(0, 80)];
        }
        if (e?.type === "AssignmentExpression" && unparen(e.right)?.type === "ObjectExpression") {
            const left = code.slice(e.left.start, e.left.end).replace(/\s+/g, "");
            if (/(^|\.)exports$/.test(left) && unparen(e.right).properties.length) return ["exports", left.slice(0, 80)];
        }
    }
    return outsideKind(st, code);
}

// ---------------------------------------------------------------- ground truth from the source map
function sourceInfo(src) {
    const s = src.replace(/^webpack:\/\/\/?/, "").replace(/^\.\//, "");
    const pn = s.match(/node_modules\/\.pnpm\/([^/]+)\/node_modules\/((?:@[^/]+\/)?[^/]+)\/(.*)$/);
    if (pn) {
        const [, dir, name, file] = pn;
        const pre = name.replace("/", "+") + "@";
        const version = dir.startsWith(pre) ? dir.slice(pre.length).split("_")[0] : null;
        return { source: s, package: name, version, file };
    }
    const nm = s.match(/node_modules\/((?:@[^/]+\/)?[^/]+)\/(.*)$/);
    if (nm) return { source: s, package: nm[1], version: null, file: nm[2] };
    return { source: s, package: null, version: null, file: null }; // webpack runtime or the entry file
}

// For the packages of ONE bundle (pkg -> its version in the bundle): package unit id -> true if the unit occurs
// in that version, false if only in other versions. Read line by line, one bundle at a time (memory).
async function loadPackageUnits(unitsDir, pkgVersions) {
    const index = new Map(); // pkg -> Map(id -> bool)
    for (const [pkg, version] of pkgVersions) {
        const f = path.join(unitsDir, `${pkg.replace("/", "+")}.units.jsonl`);
        if (!fs.existsSync(f)) continue;
        const ids = new Map();
        const needle = JSON.stringify(version);
        const rl = readline.createInterface({ input: fs.createReadStream(f), crlfDelay: Infinity });
        for await (const line of rl) {
            if (!line) continue;
            // line starts with {"id":"<id>"; copy the id: a slice would keep the whole (long) line in memory
            const id = JSON.parse(line.slice(6, line.indexOf('"', 7) + 1));
            const vs = line.indexOf('"versions":[');
            const ve = vs < 0 ? -1 : line.indexOf("]", vs);
            ids.set(id, vs >= 0 && line.slice(vs, ve).includes(needle));
        }
        index.set(pkg, ids);
    }
    return index;
}

const unitId = (kind, text) => KIND_LETTER[kind] + crypto.createHash("sha256").update(text).digest("hex").slice(0, 20);

// ---------------------------------------------------------------- one bundle
function lineStarts(code) { const s = [0]; for (let i = 0; i < code.length; i++) if (code.charCodeAt(i) === 10) s.push(i + 1); return s; }
function lineCol(starts, pos) { let lo = 0, hi = starts.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (starts[m] <= pos) lo = m; else hi = m - 1; } return [lo + 1, pos - starts[lo]]; }

export function extractBundle(bundleDir, bid, outDir, packageUnits, groundTruth = [], opts = {}) {
    const keepKind = opts.kinds?.length ? new Set(opts.kinds) : null; // --kinds: write only these kinds
    const code = fs.readFileSync(path.join(bundleDir, "bundle.js"), "utf8");
    const mapFile = path.join(bundleDir, "bundle.js.map");
    const smc = fs.existsSync(mapFile) ? new SourceMapConsumer(JSON.parse(fs.readFileSync(mapFile, "utf8"))) : null;
    const recs = fileUnits(code, null, { isVersion: (s) => VERSION_RE.test(s), statements: (ast) => bundleStatements(ast), kindOf: bundleKind });
    const starts = lineStarts(code);
    const stats = { bundle: bid, occurrences: 0, mapped: 0, inGroundTruthPackage: 0, withOriginal: 0,
        originalInPackageUnits: 0, originalInPackageVersion: 0, sameTextAsOriginal: 0, byKind: {} };
    // original units per source file (parsed lazily from sourcesContent), by line
    const originalsBySource = new Map();
    const originals = new Map(); // id -> record
    const allBySource = new Map(); // source -> Map(line -> non-function units of all statements)
    const originalAt = (source, info, line, kind, name) => {
        let byLine = originalsBySource.get(source);
        if (byLine === undefined) {
            byLine = null;
            const content = smc.sourceContentFor(source, true);
            if (content) {
                try {
                    byLine = new Map();
                    for (const o of fileUnits(content, info.version ?? "", info.version ? {} : { isVersion: (x) => VERSION_RE.test(x) })) {
                        if (!o.text) continue;
                        const arr = byLine.get(o.line) ?? []; arr.push(o); byLine.set(o.line, arr);
                    }
                } catch { byLine = null; }
            }
            originalsBySource.set(source, byLine);
        }
        let cands = (byLine?.get(line) ?? []).filter((o) => o.kind === kind);
        if (!cands.length && kind !== "function" && byLine) {
            // not a top-level statement of the original file: look among all its statements
            let all = allBySource.get(source);
            if (all === undefined) {
                all = new Map();
                try {
                    const content = smc.sourceContentFor(source, true);
                    const vopt = info.version ? {} : { isVersion: (x) => VERSION_RE.test(x) };
                    for (const o of fileUnits(content, info.version ?? "", { ...vopt, statements: allStatements, kindOf: bundleKind })) {
                        if (!o.text || o.kind === "function") continue;
                        const arr = all.get(o.line) ?? []; arr.push(o); all.set(o.line, arr);
                    }
                } catch { /* keep what we have */ }
                allBySource.set(source, all);
            }
            cands = (all.get(line) ?? []).filter((o) => o.kind === kind);
        }
        const o = cands.find((c) => c.name === name) ?? cands[0];
        if (!o) return null;
        const id = unitId(o.kind, o.text);
        if (!originals.has(id)) originals.set(id, { id, kind: o.kind, name: o.name, text: o.text, bytes: Buffer.byteLength(o.text),
            package: info.package, version: info.version, file: info.file, line });
        return id;
    };
    // EVERY unit of the bundle, one record each, in file order (no deduplication)
    const fns = recs.filter((r) => r.text);
    const index = new Map(fns.map((r, i) => [r, i]));
    const rows = [];
    for (const [i, r] of fns.entries()) {
        const [line, col] = lineCol(starts, r.start);
        const textId = unitId(r.kind, r.text);
        let source = null, original = null;
        if (smc) {
            const o = smc.originalPositionFor({ line, column: col });
            if (o?.source) {
                source = { ...sourceInfo(o.source), line: o.line };
                stats.mapped++;
                if (source.package && source.version) stats.inGroundTruthPackage++;
                const orig = originalAt(o.source, source, o.line, r.kind, r.name);
                if (orig) {
                    const vs = source.package ? packageUnits?.get(source.package)?.get(orig) : undefined;
                    original = { id: orig, inPackageUnits: vs !== undefined, inPackageVersion: vs === true };
                    stats.withOriginal++;
                    if (orig === textId) stats.sameTextAsOriginal++;
                    if (vs !== undefined) stats.originalInPackageUnits++;
                    if (vs === true) stats.originalInPackageVersion++;
                }
            }
        }
        if (keepKind && !keepKind.has(r.kind)) continue; // "index" stays the position among ALL units
        rows.push({ id: `${bid}#${i}`, kind: r.kind, index: i, name: r.name, text: r.text, bytes: Buffer.byteLength(r.text),
            textId, line, column: col, path: r.path, parent: r.parent ? (index.get(r.parentRec) ?? null) : null, source, original });
        stats.occurrences++;
        stats.byKind[r.kind] = (stats.byKind[r.kind] ?? 0) + 1;
    }
    fs.mkdirSync(outDir, { recursive: true });
    const fsName = bid.replace("/", "+");
    const tmp = path.join(outDir, `${fsName}.bundle.jsonl.tmp`);
    const fd = fs.openSync(tmp, "w");
    for (const u of rows) fs.writeSync(fd, JSON.stringify(u) + "\n");
    fs.closeSync(fd);
    fs.renameSync(tmp, path.join(outDir, `${fsName}.bundle.jsonl`));
    fs.writeFileSync(path.join(outDir, `${fsName}.originals.jsonl`), [...originals.values()].map((u) => JSON.stringify(u)).join("\n") + (originals.size ? "\n" : ""));
    Object.assign(stats, { kinds: keepKind ? [...keepKind] : "all", units: rows.length, originals: originals.size, bundleBytes: Buffer.byteLength(code), groundTruth });
    fs.writeFileSync(path.join(outDir, `${fsName}.summary.json`), JSON.stringify(stats, null, 1));
    return stats;
}

// ---------------------------------------------------------------- CLI
if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
    const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
    const bundlesDir = arg("--bundles"), out = arg("--out"), unitsDir = arg("--units"), only = arg("--ids");
    const kinds = arg("--kinds")?.split(",").map((k) => k.trim()).filter(Boolean);
    for (const k of kinds ?? []) if (!(k in KIND_LETTER)) { console.error(`unknown unit kind ${k}`); process.exit(2); }
    if (!bundlesDir || !out) { console.error("usage: --bundles DIR --out DIR [--units DIR] [--ids a,b]"); process.exit(2); }
    let ids = fs.readdirSync(bundlesDir).filter((d) => fs.existsSync(path.join(bundlesDir, d, "bundle.js"))).sort();
    if (only) { const keep = new Set(only.split(",")); ids = ids.filter((d) => keep.has(d)); }
    let failed = 0;
    const tot = { units: 0, originals: 0, mapped: 0, inGroundTruthPackage: 0, withOriginal: 0,
        originalInPackageUnits: 0, originalInPackageVersion: 0, sameTextAsOriginal: 0 };
    for (const id of ids) {
        try {
            // packages of this bundle and their versions, from its ground truth (meta.json)
            const meta = JSON.parse(fs.readFileSync(path.join(bundlesDir, id, "meta.json"), "utf8") || "{}");
            const pv = new Map();
            for (const gt of meta.groundTruth ?? []) { const i = gt.lastIndexOf("@"); if (i > 0) pv.set(gt.slice(0, i), gt.slice(i + 1)); }
            const packageUnits = unitsDir ? await loadPackageUnits(unitsDir, pv) : null;
            const s = extractBundle(path.join(bundlesDir, id), id, out, packageUnits, meta.groundTruth ?? [], { kinds });
            for (const k in tot) tot[k] += s[k];
            console.log(`bundle-units ${id}: ${s.units} units ${JSON.stringify(s.byKind)}; ${s.inGroundTruthPackage} from a known package version, ` +
                `${s.withOriginal} with their original, ${s.originalInPackageVersion} of those in the package units of that version`);
        } catch (e) { failed++; console.log(`bundle-units ${id}: FAILED ${e?.stack ?? e}`); }
    }
    console.log(`bundle-units total: ${ids.length} bundles, ${JSON.stringify(tot)}`);
    process.exit(failed ? 1 : 0);
}

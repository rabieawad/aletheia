// Units of each BUNDLE (the query side), extracted exactly like the package units (extract_units.mjs), but EVERY
// occurrence, in file order, no deduplication. Each unit also gets its ground truth from the bundle's source map.
//
// Per bundle <bundles>/<id>/bundle.js (+ bundle.js.map, meta.json), writes to --out:
//   <id>.bundle.jsonl     one line per unit: {"id": "<id>#<n>", "kind", "index": n, "name", "text", "bytes",
//                         "textId" (the id a package unit with this text has), "line", "column", "path",
//                         "parent" (index of the enclosing function or null),
//                         "source": {"source","package","version","file","line"} (source map),
//                         "original": {"id","inPackageUnits","inPackageVersion"} or null}
//   <id>.originals.jsonl  the ORIGINAL units the bundle's units come from (from the map's sourcesContent, extracted
//                         like package units); "inPackageUnits" / "inPackageVersion": that text is also in
//                         <units>/<pkg>.units.jsonl (any version / the bundled version)
//   <id>.summary.json     counts, and "groundTruth" from meta.json
// Every string that looks like a version (1.2.3, v1.2.3-beta) becomes "⟨version⟩".
//
// usage: node extract_bundle_units.mjs --bundles <dir> --out <dir> [--units <package units dir>] [--ids a,b] [--kinds function,...]
//        --kinds: write only these kinds ("index" stays the position among all units)
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";
import { fileUnits, isFn, visit, outsideKind, KIND_LETTER } from "./extract_units.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const { SourceMapConsumer } = await import(path.join(ROOT, "node_modules/source-map-js/source-map.js")).then((m) => m.default ?? m);

const VERSION_RE = /^v?\d+\.\d+\.\d+([-+][0-9A-Za-z.+-]*)?$/;
const anyVersion = { isVersion: (s) => VERSION_RE.test(s) };
const unparen = (e) => (e?.type === "ParenthesizedExpression" ? e.expression : e);
const unitId = (kind, text) => KIND_LETTER[kind] + crypto.createHash("sha256").update(text).digest("hex").slice(0, 20);

// ------------------------------------------------------------------ module-level statements of a bundle
// minifiers join statements: `var a={..},b=/x/` or `e=n(1),t.x={..}`; one pseudo-statement per declarator / expression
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

// functions that wrap module code: an IIFE (also !function(){}(), (function(){}).call(this)) and function
// arguments (UMD factory, define() factories, $(function(){..}))
function wrappedFunctions(part) {
    let e = part.type === "ExpressionStatement" ? part.expression
        : part.type === "VariableDeclaration" && part.declarations.length === 1 ? part.declarations[0].init : null;
    while (e && (e.type === "UnaryExpression" || e.type === "ParenthesizedExpression")) e = e.type === "UnaryExpression" ? e.argument : e.expression;
    if (e?.type !== "CallExpression") return [];
    const block = (f) => isFn(f) && f.body.type === "BlockStatement";
    const callee = unparen(e.callee), fns = [];
    if (block(callee)) fns.push(callee);
    else if (callee?.type === "MemberExpression" && block(unparen(callee.object))) fns.push(unparen(callee.object));
    for (const a of e.arguments) if (block(unparen(a))) fns.push(unparen(a));
    return fns;
}

// a webpack module table: an object keyed by numbers / paths, or an array, whose values are all functions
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

// the module-level parts of a bundle: the bodies of wrappers and module functions count as top level
function bundleStatements(ast) {
    const out = [];
    const take = (body) => {
        for (const part of body.flatMap(splitStatement)) {
            const inner = wrappedFunctions(part);
            visit(part, null, (n) => {
                if (isFn(n)) return false;
                const t = moduleTable(n);
                if (t) { inner.push(...t); return false; }
            });
            if (!inner.length) out.push(part);       // a part holding only wrappers / tables is not a unit itself
            else for (const f of inner) if (f.body.type === "BlockStatement") take(f.body.body);
        }
    };
    take(ast.body);
    return out;
}

// every statement of every block (to find an ORIGINAL unit by its line, wherever the original file keeps it)
function allStatements(ast) {
    const out = [];
    visit(ast, null, (n) => {
        if (n.type === "Program" || n.type === "BlockStatement" || n.type === "StaticBlock") out.push(...n.body.flatMap(splitStatement));
    });
    return out;
}

// outsideKind plus the export lists bundlers write: webpack n.d(t, {a: () => x}), esbuild __export(t, {...}),
// and e.exports = {...}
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

// ------------------------------------------------------------------ ground truth
// package, version and file of a source-map source (webpack://./node_modules/.pnpm/<pkg>@<v>/node_modules/<pkg>/<file>)
function sourceInfo(src) {
    const s = src.replace(/^webpack:\/\/\/?/, "").replace(/^\.\//, "");
    const pn = s.match(/node_modules\/\.pnpm\/([^/]+)\/node_modules\/((?:@[^/]+\/)?[^/]+)\/(.*)$/);
    if (pn) {
        const [, dir, name, file] = pn, pre = name.replace("/", "+") + "@";
        return { source: s, package: name, version: dir.startsWith(pre) ? dir.slice(pre.length).split("_")[0] : null, file };
    }
    const nm = s.match(/node_modules\/((?:@[^/]+\/)?[^/]+)\/(.*)$/);
    if (nm) return { source: s, package: nm[1], version: null, file: nm[2] };
    return { source: s, package: null, version: null, file: null };   // webpack runtime or the entry file
}

// for the packages of one bundle: pkg -> Map(unit id -> true if in the bundled version, false if only in others)
async function loadPackageUnits(unitsDir, pkgVersions) {
    const index = new Map();
    for (const [pkg, version] of pkgVersions) {
        const f = path.join(unitsDir, `${pkg.replace("/", "+")}.units.jsonl`);
        if (!fs.existsSync(f)) continue;
        const ids = new Map(), needle = JSON.stringify(version);
        for await (const line of readline.createInterface({ input: fs.createReadStream(f), crlfDelay: Infinity })) {
            if (!line) continue;
            const id = JSON.parse(line.slice(6, line.indexOf('"', 7) + 1));   // {"id":"<id>",...; parsed = a copy, not a slice
            const vs = line.indexOf('"versions":[');
            ids.set(id, vs >= 0 && line.slice(vs, line.indexOf("]", vs)).includes(needle));
        }
        index.set(pkg, ids);
    }
    return index;
}

// ------------------------------------------------------------------ one bundle
const groupByLine = (units) => { const m = new Map(); for (const o of units) { if (!m.has(o.line)) m.set(o.line, []); m.get(o.line).push(o); } return m; };
const lineStarts = (code) => { const s = [0]; for (let i = 0; i < code.length; i++) if (code.charCodeAt(i) === 10) s.push(i + 1); return s; };
const lineCol = (starts, pos) => {
    let lo = 0, hi = starts.length - 1;
    while (lo < hi) { const m = (lo + hi + 1) >> 1; if (starts[m] <= pos) lo = m; else hi = m - 1; }
    return [lo + 1, pos - starts[lo]];
};

export function extractBundle(bundleDir, bid, outDir, packageUnits, groundTruth = [], opts = {}) {
    const keepKind = opts.kinds?.length ? new Set(opts.kinds) : null;
    const code = fs.readFileSync(path.join(bundleDir, "bundle.js"), "utf8");
    const mapFile = path.join(bundleDir, "bundle.js.map");
    const smc = fs.existsSync(mapFile) ? new SourceMapConsumer(JSON.parse(fs.readFileSync(mapFile, "utf8"))) : null;
    const recs = fileUnits(code, null, { ...anyVersion, statements: bundleStatements, kindOf: bundleKind });
    const starts = lineStarts(code);
    const stats = { bundle: bid, occurrences: 0, mapped: 0, inGroundTruthPackage: 0, withOriginal: 0,
        originalInPackageUnits: 0, originalInPackageVersion: 0, sameTextAsOriginal: 0, byKind: {} };

    // the original units of a source file, by line: its top-level units, and (fallback, not for functions) the
    // units of all its statements. Parsed once per source.
    const topUnits = new Map(), allUnits = new Map(), originals = new Map();
    const originalAt = (source, info, line, kind, name) => {
        const vopt = info.version ? {} : anyVersion;
        if (!topUnits.has(source)) {
            const content = smc.sourceContentFor(source, true);
            let units = null;
            try { if (content) units = groupByLine(fileUnits(content, info.version ?? "", vopt).filter((o) => o.text)); } catch { /* unparsable */ }
            topUnits.set(source, units);
        }
        const top = topUnits.get(source);
        let cands = (top?.get(line) ?? []).filter((o) => o.kind === kind);
        if (!cands.length && kind !== "function" && top) {
            if (!allUnits.has(source)) {
                let units = new Map();
                try {
                    units = groupByLine(fileUnits(smc.sourceContentFor(source, true), info.version ?? "",
                        { ...vopt, statements: allStatements, kindOf: bundleKind }).filter((o) => o.text && o.kind !== "function"));
                } catch { /* none */ }
                allUnits.set(source, units);
            }
            cands = (allUnits.get(source).get(line) ?? []).filter((o) => o.kind === kind);
        }
        const o = cands.find((c) => c.name === name) ?? cands[0];
        if (!o) return null;
        const id = unitId(o.kind, o.text);
        if (!originals.has(id)) originals.set(id, { id, kind: o.kind, name: o.name, text: o.text, bytes: Buffer.byteLength(o.text),
            package: info.package, version: info.version, file: info.file, line });
        return id;
    };

    const units = recs.filter((r) => r.text);
    const indexOf = new Map(units.map((r, i) => [r, i]));
    const rows = [];
    for (const [i, r] of units.entries()) {
        const [line, col] = lineCol(starts, r.start);
        const textId = unitId(r.kind, r.text);
        let source = null, original = null;
        const o = smc?.originalPositionFor({ line, column: col });
        if (o?.source) {
            source = { ...sourceInfo(o.source), line: o.line };
            stats.mapped++;
            if (source.package && source.version) stats.inGroundTruthPackage++;
            const orig = originalAt(o.source, source, o.line, r.kind, r.name);
            if (orig) {
                const inVersion = source.package ? packageUnits?.get(source.package)?.get(orig) : undefined;
                original = { id: orig, inPackageUnits: inVersion !== undefined, inPackageVersion: inVersion === true };
                stats.withOriginal++;
                if (orig === textId) stats.sameTextAsOriginal++;
                if (inVersion !== undefined) stats.originalInPackageUnits++;
                if (inVersion === true) stats.originalInPackageVersion++;
            }
        }
        if (keepKind && !keepKind.has(r.kind)) continue;
        rows.push({ id: `${bid}#${i}`, kind: r.kind, index: i, name: r.name, text: r.text, bytes: Buffer.byteLength(r.text),
            textId, line, column: col, path: r.path, parent: r.parent ? (indexOf.get(r.parentRec) ?? null) : null, source, original });
        stats.occurrences++;
        stats.byKind[r.kind] = (stats.byKind[r.kind] ?? 0) + 1;
    }

    fs.mkdirSync(outDir, { recursive: true });
    const out = path.join(outDir, bid.replace("/", "+"));
    fs.writeFileSync(out + ".bundle.jsonl.tmp", rows.map((u) => JSON.stringify(u) + "\n").join(""));
    fs.renameSync(out + ".bundle.jsonl.tmp", out + ".bundle.jsonl");
    fs.writeFileSync(out + ".originals.jsonl", [...originals.values()].map((u) => JSON.stringify(u) + "\n").join(""));
    Object.assign(stats, { kinds: keepKind ? [...keepKind] : "all", units: rows.length, originals: originals.size, bundleBytes: Buffer.byteLength(code), groundTruth });
    fs.writeFileSync(out + ".summary.json", JSON.stringify(stats, null, 1));
    return stats;
}

// ------------------------------------------------------------------ command line
if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
    const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
    const [bundlesDir, out, unitsDir, only] = ["--bundles", "--out", "--units", "--ids"].map(arg);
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
            const meta = JSON.parse(fs.readFileSync(path.join(bundlesDir, id, "meta.json"), "utf8") || "{}");
            const pv = new Map();                   // package -> version, from the ground truth "pkg@version"
            for (const gt of meta.groundTruth ?? []) { const i = gt.lastIndexOf("@"); if (i > 0) pv.set(gt.slice(0, i), gt.slice(i + 1)); }
            const s = extractBundle(path.join(bundlesDir, id), id, out, unitsDir ? await loadPackageUnits(unitsDir, pv) : null,
                meta.groundTruth ?? [], { kinds });
            for (const k in tot) tot[k] += s[k];
            console.log(`bundle-units ${id}: ${s.units} units ${JSON.stringify(s.byKind)}; ${s.inGroundTruthPackage} from a known package version, ` +
                `${s.withOriginal} with their original, ${s.originalInPackageVersion} of those in the package units of that version`);
        } catch (e) { failed++; console.log(`bundle-units ${id}: FAILED ${e?.stack ?? e}`); }
    }
    console.log(`bundle-units total: ${ids.length} bundles, ${JSON.stringify(tot)}`);
    process.exit(failed ? 1 : 0);
}

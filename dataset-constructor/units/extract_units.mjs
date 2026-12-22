// Units of every version of a package (not part of Aletheia; its parser parseLoose is reused).
//
// A unit is a piece of code we embed / normalise / match:
//   function  every function, inner ones too; an inner function's BODY becomes ⟨fn⟩ in its parent's text
//   object, array, regex, class   a top-level literal or class outline
//   exports   an export list (export {a, b}, module.exports = {...})
// "Top level" also means inside a module wrapper (an IIFE / UMD / define() covering >= 80 % of the file).
// Each text: comments, blank lines, trailing spaces and shared indentation removed; the package's own version
// string literal becomes "⟨version⟩".
//
// Files read per version (the readable code): src/ if present, else lib/, else esm/ (outside dist/), else the
// non-minified .js files outside dist/ (dist/ only if nothing else); tests, docs, examples, build configs skipped.
// extract_units_aletheia.mjs reads Aletheia's file selection instead and reuses everything else here.
//
// Output in --out, per package:
//   <pkg>.units.jsonl   one line per DISTINCT unit (same kind + same text = one unit):
//                       {"id","kind","name","text","bytes","versions":[...],"where":[[version,file,line,path,parentId],...]}
//                       id = kind letter + first 20 hex of sha256(text)
//   <pkg>.summary.json  counts and sizes
//
// usage: node extract_units.mjs --mirror <dir of pkg@version folders> --out <dir> --packages <["name", ...] json>
//                               [--versions <{name: [versions]} json>] [--kinds function,object,...]
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const { parseLoose } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/identification/identify_bundler.mjs"));
const acorn = await import(path.join(ROOT, "node_modules/acorn/dist/acorn.mjs"));

const MAX_FILE_BYTES = 8_000_000;   // larger files are skipped
const WRAPPER_SHARE = 0.8;          // a function this share of the file long is a module wrapper
export const KIND_LETTER = { function: "f", object: "o", array: "a", regex: "r", class: "c", exports: "e" };

// ------------------------------------------------------------------ which files
const SKIP_DIR = /(^|\/)(node_modules|tests?|__tests__|__mocks__|spec|examples?|demos?|docs?|grunt|build|scripts|locales?|l10n|i18n|types|typings|benchmarks?|coverage)\//i;
const SKIP_FILE = /(^|\/)(Gruntfile|gulpfile|karma[^/]*|[^/]*\.conf(ig)?\.(c|m)?js|rollup[^/]*|webpack[^/]*|babel[^/]*|jest[^/]*|eslint[^/]*|[^/]*\.(test|spec)\.(c|m)?js|[^/]*\.cov\.[^/]*)$/i;

export function readableFiles(dir) {
    const all = fs.readdirSync(dir, { recursive: true }).map(String).filter((f) =>
        /\.(c|m)?js$/.test(f) && !/\.min\.|[.-]min\.js$|\.d\.ts$/.test(f) && !SKIP_DIR.test(f) && !SKIP_FILE.test(f)
        && fs.statSync(path.join(dir, f)).isFile());                       // some versions have folders named *.js
    const own = all.filter((f) => !/(^|\/)(dist|umd|bundles?|browser)\//.test(f));   // not built bundles
    for (const seg of ["src", "lib", "esm"]) {
        const sub = own.filter((f) => f.split("/").includes(seg));
        if (sub.length) return sub.sort();
    }
    return (own.length ? own : all).sort();
}

// ------------------------------------------------------------------ syntax tree helpers
export const isFn = (n) => n && (n.type === "FunctionDeclaration" || n.type === "FunctionExpression" || n.type === "ArrowFunctionExpression");

// depth-first walk; cb returning false skips that node's children
export function visit(node, parent, cb) {
    if (!node || typeof node.type !== "string" || cb(node, parent) === false) return;
    for (const k in node) {
        if (k === "loc" || k === "start" || k === "end" || k === "type") continue;
        const v = node[k];
        if (Array.isArray(v)) { for (const x of v) if (x && typeof x === "object") visit(x, node, cb); }
        else if (v && typeof v === "object" && typeof v.type === "string") visit(v, node, cb);
    }
}

// every function with its range, name and nesting (kids / parent); methods and properties keep their key
function functionUnits(ast, code) {
    const units = [];
    visit(ast, null, (n, p) => {
        if (!isFn(n)) return;
        let s = n.start, e = n.end, name = n.id?.name;
        if (p && /^(Property|MethodDefinition|PropertyDefinition)$/.test(p.type) && p.value === n) {
            s = p.start; e = p.end; name = p.key ? (p.key.name ?? (p.key.value !== undefined ? String(p.key.value) : "?")) : "?";
        } else if (p?.type === "VariableDeclarator" && p.init === n) name = p.id?.name;
        else if (p?.type === "AssignmentExpression" && p.right === n) name = code.slice(p.left.start, p.left.end).replace(/\s+/g, "").slice(0, 80);
        units.push({ s, e, name: name || "", node: n, line: n.loc?.start.line ?? 0, kids: [], parent: null });
    });
    units.sort((a, b) => a.s - b.s || b.e - a.e);
    const root = { s: -1, e: Infinity, kids: [] }, stack = [root];
    for (const u of units) {
        while (stack.length > 1 && u.s >= stack.at(-1).e) stack.pop();
        if (u.e > stack.at(-1).e) continue;                       // overlaps its would-be parent: left unnested
        u.parent = stack.at(-1) === root ? null : stack.at(-1);
        stack.at(-1).kids.push(u);
        stack.push(u);
    }
    return { units, root };
}

// top-level statements, looking inside a module wrapper
function topStatements(ast, len) {
    const out = [];
    const take = (body) => {
        for (const st of body) {
            let wrapper = null;
            visit(st, null, (n) => {
                if (n.type !== "CallExpression") return;
                const callee = n.callee.type === "ParenthesizedExpression" ? n.callee.expression : n.callee;
                const cands = [callee];
                if (isFn(callee) || (callee.type === "Identifier" && callee.name === "define")) cands.push(...n.arguments);
                for (let c of cands) {
                    if (c?.type === "ParenthesizedExpression") c = c.expression;
                    if (isFn(c) && c.body.type === "BlockStatement" && c.end - c.start >= WRAPPER_SHARE * len) { wrapper = c; return false; }
                }
            });
            if (wrapper) take(wrapper.body.body);
            else out.push(st);
        }
    };
    take(ast.body);
    return out;
}

// [kind, name] of a top-level statement, or null if it is not a unit
export function outsideKind(st, code) {
    if (st.type === "ExportNamedDeclaration" && !st.declaration) return ["exports", "export"];
    if (st.type === "ExportAllDeclaration") return ["exports", "export *"];
    const decl = /^Export(Named|Default)Declaration$/.test(st.type) && st.declaration ? st.declaration : st;
    if (decl.type === "ClassDeclaration" || decl.type === "ClassExpression") return ["class", decl.id?.name ?? "default"];
    const kindOfValue = (v) => {
        if (v?.type === "ParenthesizedExpression") v = v.expression;
        if (!v) return null;
        if (v.type === "ObjectExpression") return v.properties.length ? "object" : null;
        if (v.type === "ArrayExpression") return v.elements.length ? "array" : null;
        if ((v.type === "Literal" && v.regex) || (v.type === "NewExpression" && v.callee.name === "RegExp")) return "regex";
        if (v.type === "ClassExpression") return "class";
        return null;
    };
    if (decl.type === "VariableDeclaration") {
        const d = decl.declarations.find((x) => kindOfValue(x.init));
        return d ? [kindOfValue(d.init), d.id.name ?? code.slice(d.id.start, d.id.end)] : null;
    }
    if (st.type === "ExportDefaultDeclaration") { const k = kindOfValue(st.declaration); return k ? [k, "default"] : null; }
    if (st.type === "ExpressionStatement" && st.expression.type === "AssignmentExpression") {
        const left = code.slice(st.expression.left.start, st.expression.left.end).replace(/\s+/g, "");
        const k = kindOfValue(st.expression.right);
        if (!k) return null;
        return left === "module.exports" && k === "object" ? ["exports", left] : [k, left.slice(0, 80)];
    }
    return null;
}

// ------------------------------------------------------------------ the text of a unit
// code[s, e) with inner functions' bodies -> ⟨fn⟩, comments removed, version literals -> "⟨version⟩"; then blank
// lines and trailing spaces dropped and the indentation lines 2..n share removed
function render(code, s, e, holes, comments, versionLits) {
    const edits = holes.map((h) => [h.node.body.start, h.node.body.end, "⟨fn⟩"]);
    for (const c of comments) if (c[0] >= s && c[1] <= e) edits.push([c[0], c[1], ""]);
    for (const v of versionLits) if (v[0] >= s && v[1] <= e) edits.push([v[0], v[1], '"⟨version⟩"']);
    edits.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
    let out = "", pos = s;
    for (const [a, b, r] of edits) { if (a < pos) continue; out += code.slice(pos, a) + r; pos = b; }
    out += code.slice(pos, e);
    const lines = out.replace(/\r\n?/g, "\n").split("\n").map((l) => l.replace(/[ \t]+$/, "")).filter((l) => l.length);
    if (!lines.length) return "";
    let indent = null;
    for (const l of lines.slice(1)) {
        const w = l.match(/^[ \t]*/)[0];
        if (indent === null) indent = w;
        else { let i = 0; while (i < indent.length && i < w.length && indent[i] === w[i]) i++; indent = indent.slice(0, i); }
    }
    indent ??= "";
    return [lines[0].trimStart(), ...lines.slice(1).map((l) => l.slice(indent.length))].join("\n");
}

// ------------------------------------------------------------------ one file -> its units
// opts (for bundles): isVersion(string) instead of the package's own version; statements(ast, code, units) the
// statements that count as top level; kindOf(statement, code) instead of outsideKind
export function fileUnits(code, version, opts = {}) {
    const ast = parseLoose(code);
    const comments = [];
    try {
        for (const _ of acorn.tokenizer(code, { ecmaVersion: "latest", sourceType: "module", allowHashBang: true,
            allowImportExportEverywhere: true, allowReturnOutsideFunction: true, onComment: (b, t, s, e) => comments.push([s, e]) })) { /* read all */ }
    } catch { /* keep the comments found so far */ }
    const own = new Set([version, "v" + version]);
    const isVersion = opts.isVersion ?? ((x) => own.has(x));
    const versionLits = [];
    visit(ast, null, (n) => { if (n.type === "Literal" && typeof n.value === "string" && isVersion(n.value)) versionLits.push([n.start, n.end]); });

    const { units, root } = functionUnits(ast, code);
    const pathOf = new Map();                       // "/outer/inner~1": the names of the enclosing functions
    const walk = (u, parentPath) => {
        const seen = new Map();
        for (const k of u.kids) {
            const nm = k.name || "#", i = seen.get(nm) ?? 0;
            seen.set(nm, i + 1);
            pathOf.set(k, `${parentPath}/${nm}${i ? "~" + i : ""}`);
            walk(k, pathOf.get(k));
        }
    };
    walk(root, "");
    const out = [], recOf = new Map();
    for (const u of units) {
        const rec = { kind: "function", name: u.name, text: render(code, u.s, u.e, u.kids, comments, versionLits), line: u.line,
            start: u.node.start, path: pathOf.get(u) ?? "", parent: u.parent };
        recOf.set(u, rec);
        out.push(rec);
    }
    const outermostIn = (s, e) => {                 // the functions in [s, e) not inside another one there
        const res = []; let end = -1;
        for (const u of units) if (u.s >= s && u.e <= e && u.s >= end) { res.push(u); end = u.e; }
        return res;
    };
    for (const st of (opts.statements ? opts.statements(ast, code, units) : topStatements(ast, code.length))) {
        const k = (opts.kindOf ?? outsideKind)(st, code);
        if (!k) continue;
        const text = render(code, st.start, st.end, outermostIn(st.start, st.end), comments, versionLits);
        if (text) out.push({ kind: k[0], name: k[1] ?? "", text, line: st.loc?.start.line ?? 0, start: st.start, path: "", parent: null });
    }
    for (const r of out) r.parentRec = r.parent ? recOf.get(r.parent) : null;
    return out;
}

// ------------------------------------------------------------------ one package
const vcmp = (a, b) => {
    const x = a.split(".").map(Number), y = b.split(".").map(Number);
    for (let i = 0; i < Math.max(x.length, y.length); i++) { const d = (x[i] ?? 0) - (y[i] ?? 0); if (d) return d; }
    return 0;
};

// the versions of pkg in the mirror (folders <pkg>@<x.y.z>), only `onlyVersions` if given, oldest first (sorted)
export function mirrorVersions(mirror, pkg, onlyVersions, sorted = true) {
    const prefix = pkg.replace("/", "+") + "@";
    let versions = fs.readdirSync(mirror).filter((d) => d.startsWith(prefix)).map((d) => d.slice(prefix.length))
        .filter((v) => /^\d+(\.\d+)*$/.test(v));
    if (onlyVersions) { const keep = new Set(onlyVersions); versions = versions.filter((v) => keep.has(v)); }
    return sorted ? versions.sort(vcmp) : versions;
}

// opts.kinds: the unit kinds to keep (default all). opts.filesFor(version, dir): the files to read (default
// readableFiles); a .json file is read as `module.exports = <json>`, as Aletheia's pseudo-bundle wraps it.
// Unit texts go to a temporary file, not memory: some packages (bitmovin-player) have GBs of distinct text.
export function extractPackage(mirror, pkg, onlyVersions, outDir, opts = {}) {
    const fsName = pkg.replace("/", "+");
    const versions = mirrorVersions(mirror, pkg, onlyVersions);
    const keepKind = opts.kinds?.length ? new Set(opts.kinds) : null;
    const stats = { package: pkg, versions: versions.length, versionsWithoutFiles: 0, files: 0, filesSkippedTooLarge: 0,
        parseFailures: 0, inputBytes: 0, occurrences: 0 };
    fs.mkdirSync(outDir, { recursive: true });
    const textsFile = path.join(outDir, `${fsName}.texts.tmp`), tfd = fs.openSync(textsFile, "w+");
    let tpos = 0;
    const units = new Map();                        // kind + sha256(text) -> unit
    const unitFor = (kind, name, text) => {
        const digest = crypto.createHash("sha256").update(text).digest("hex"), key = kind + "\0" + digest;
        if (!units.has(key)) {
            const raw = Buffer.from(JSON.stringify(text), "utf8");
            fs.writeSync(tfd, raw, 0, raw.length, tpos);
            if (typeof name === "string") name = JSON.parse(JSON.stringify(name));   // a copy, not a slice of the file
            units.set(key, { id: KIND_LETTER[kind] + digest.slice(0, 20), kind, name, at: tpos, len: raw.length,
                bytes: Buffer.byteLength(text), versions: [], where: "", n: 0 });
            tpos += raw.length;
        }
        return units.get(key);
    };
    const byKind = {};
    let uniqueBytes = 0, perVersionBytes = 0;
    try {
        for (const v of versions) {
            const dir = path.join(mirror, fsName + "@" + v);
            const files = opts.filesFor ? opts.filesFor(v, dir) : readableFiles(dir);
            if (!files.length) stats.versionsWithoutFiles++;
            for (const rel of files) {
                const size = fs.statSync(path.join(dir, rel)).size;
                if (size > MAX_FILE_BYTES) { stats.filesSkippedTooLarge++; continue; }
                let code = fs.readFileSync(path.join(dir, rel), "utf8");
                if (rel.endsWith(".json")) code = "module.exports = " + code;
                stats.files++; stats.inputBytes += size;
                let recs;
                try { recs = fileUnits(code, v); } catch { stats.parseFailures++; continue; }
                for (const r of recs) r.unit = r.text && (!keepKind || keepKind.has(r.kind)) ? unitFor(r.kind, r.name, r.text) : null;
                for (const r of recs.filter((x) => x.unit)) {   // after all ids exist: a parent's id is needed
                    const u = r.unit;
                    if (u.versions.at(-1) !== v) u.versions.push(v);       // versions come in order: stays sorted
                    u.where += (u.n++ ? "," : "") + JSON.stringify([v, rel, r.line, r.path, r.parentRec?.unit?.id ?? null]);
                    stats.occurrences++;
                }
            }
        }
        const owner = new Map();                    // the same id for two kinds = a sha256 prefix collision
        for (const [key, u] of units) {
            if (owner.has(u.id) && owner.get(u.id) !== key) throw new Error(`id collision ${u.id}`);
            owner.set(u.id, key);
        }
        const tmp = path.join(outDir, `${fsName}.units.jsonl.tmp`), fd = fs.openSync(tmp, "w");
        for (const u of units.values()) {
            const raw = Buffer.alloc(u.len);
            fs.readSync(tfd, raw, 0, u.len, u.at);
            fs.writeSync(fd, JSON.stringify({ id: u.id, kind: u.kind, name: u.name }).slice(0, -1) + ',"text":' + raw.toString("utf8") +
                ',"bytes":' + u.bytes + ',"versions":' + JSON.stringify(u.versions) + ',"where":[' + u.where + "]}\n");
            const k = (byKind[u.kind] ??= { unique: 0, uniqueBytes: 0, occurrences: 0 });
            k.unique++; k.uniqueBytes += u.bytes; k.occurrences += u.n;
            uniqueBytes += u.bytes; perVersionBytes += u.bytes * u.versions.length;
            u.where = null;
        }
        fs.closeSync(fd);
        fs.renameSync(tmp, path.join(outDir, `${fsName}.units.jsonl`));
    } finally {
        fs.closeSync(tfd);
        fs.rmSync(textsFile, { force: true });
    }
    Object.assign(stats, { kinds: keepKind ? [...keepKind] : "all", unique: units.size, uniqueBytes, perVersionBytes, byKind,
        versionList: versions, extractedAt: new Date().toISOString() });
    fs.writeFileSync(path.join(outDir, `${fsName}.summary.json`), JSON.stringify(stats, null, 1));
    return stats;
}

// ------------------------------------------------------------------ command line (also used by extract_units_aletheia.mjs)
export async function packagesCli(extract, extraArgs = []) {
    const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
    const [mirror, out, pkgsFile, versFile] = ["--mirror", "--out", "--packages", "--versions"].map(arg);
    const kinds = arg("--kinds")?.split(",").map((k) => k.trim()).filter(Boolean);
    for (const k of kinds ?? []) if (!(k in KIND_LETTER)) { console.error(`unknown unit kind ${k}`); process.exit(2); }
    if (!mirror || !out || !pkgsFile) { console.error("usage: --mirror DIR --out DIR --packages FILE [--versions FILE]"); process.exit(2); }
    const vers = versFile ? JSON.parse(fs.readFileSync(versFile, "utf8")) : {};
    const extra = extraArgs.map(arg);
    let failed = 0;
    for (const p of JSON.parse(fs.readFileSync(pkgsFile, "utf8"))) {
        const t0 = Date.now();
        try {
            const s = await extract(mirror, p, vers[p], out, kinds, ...extra);
            console.log(`units ${p}: ${s.versions} versions, ${s.files} files, ${s.occurrences} occurrences -> ${s.unique} unique ` +
                `(${(s.perVersionBytes / 1e6).toFixed(2)} MB -> ${(s.uniqueBytes / 1e6).toFixed(2)} MB) in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
        } catch (e) {
            failed++;
            console.log(`units ${p}: FAILED ${e?.stack ?? e}`);
        }
    }
    process.exit(failed ? 1 : 0);
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1]))
    await packagesCli((mirror, p, versions, out, kinds) => extractPackage(mirror, p, versions, out, { kinds }));

// ARCHIVE (replaced by the shorter ../extract_units.mjs; same output, see archive/README.md).
// EXTENSION (not part of Aletheia): extracts the units to embed from every version of a package.
//
// Runs on the npm mirror that the ORIGINAL npm_mirror.py writes while indexing (<NPM_DIR>/<pkg>@<version>/,
// only *.js and *.json). Aletheia's own files and logic are not touched; its parser (parseLoose) is reused.
//
// Units, each stored ONCE per package (exact string match) with every place it occurs:
//   function  every function, inner functions included, as its own unit. The BODY of each inner function is
//             replaced by ⟨fn⟩ (its signature/key stays); inner functions are units of their own and each
//             occurrence links child -> parent.
//   object    top-level object literal   (default options, selectors, config tables)
//   array     top-level array literal    (tag lists, event names)
//   regex     top-level regular expression
//   class     top-level class outline    (class name, fields, method names and parameters; bodies are ⟨fn⟩)
//   exports   export list                (export { a, b } / module.exports = { ... })
// "Top level" includes the body of a module wrapper (IIFE/UMD/define() spanning >= 80% of the file).
// Every unit: comments removed, blank lines removed, trailing spaces removed, shared indentation removed,
// and the package's own version string literal replaced by "⟨version⟩" (no version signal).
//
// Files per version: the package's readable (not minified) code: src/ if present, else lib/, else esm/ (outside dist/),
// else its non-minified .js files outside dist/ (dist/ only when nothing else exists); tests, examples, docs, locales,
// coverage builds, type and build-config files are skipped.
//
// Output per package, in --out:
//   <pkg>.units.jsonl   one line per unique unit:
//       {"id","kind","name","text","bytes","versions":[...],"where":[[version,file,line,path,parentId],...]}
//       id = kind letter + first 20 hex chars of sha256(text); `where` traces every occurrence back to its source.
//   <pkg>.summary.json  counts and sizes
//
// usage: node extract_units.mjs --mirror <NPM_DIR> --out <units dir> --packages <json file: ["name", ...]>
//                               [--versions <json file: {name: [versions]}>] [--kinds function,object,...]
// --kinds (opts.kinds): keep only units of these kinds (default: all). The others are not written; a function's
// `parentId` still names its parent function (functions only nest in functions).
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
const { parseLoose } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/identification/identify_bundler.mjs"));
const acorn = await import(path.join(ROOT, "node_modules/acorn/dist/acorn.mjs"));

const MAX_FILE_BYTES = 8_000_000;
const WRAPPER_SHARE = 0.8;

// ---------------------------------------------------------------- files
const SKIP_DIR = /(^|\/)(node_modules|tests?|__tests__|__mocks__|spec|examples?|demos?|docs?|grunt|build|scripts|locales?|l10n|i18n|types|typings|benchmarks?|coverage)\//i;
const SKIP_FILE = /(^|\/)(Gruntfile|gulpfile|karma[^/]*|[^/]*\.conf(ig)?\.(c|m)?js|rollup[^/]*|webpack[^/]*|babel[^/]*|jest[^/]*|eslint[^/]*|[^/]*\.(test|spec)\.(c|m)?js|[^/]*\.cov\.[^/]*)$/i;

export function readableFiles(dir) {
    const all = fs.readdirSync(dir, { recursive: true }).map(String).filter((f) =>
        /\.(c|m)?js$/.test(f) && !/\.min\.|[.-]min\.js$|\.d\.ts$/.test(f) && !SKIP_DIR.test(f) && !SKIP_FILE.test(f)
        && fs.statSync(path.join(dir, f)).isFile()); // some versions have folders named *.js
    // prefer the package's own files over built bundles (which may contain bundled dependencies)
    const own = all.filter((f) => !/(^|\/)(dist|umd|bundles?|browser)\//.test(f));
    for (const seg of ["src", "lib", "esm"]) {
        const sub = own.filter((f) => f.split("/").includes(seg));
        if (sub.length) return sub.sort();
    }
    return (own.length ? own : all).sort();
}

// ---------------------------------------------------------------- syntax helpers
export const isFn = (n) => n && (n.type === "FunctionDeclaration" || n.type === "FunctionExpression" || n.type === "ArrowFunctionExpression");
export function visit(node, parent, cb) {
    if (!node || typeof node.type !== "string") return;
    if (cb(node, parent) === false) return;
    for (const k in node) {
        if (k === "loc" || k === "start" || k === "end" || k === "type") continue;
        const v = node[k];
        if (Array.isArray(v)) { for (const x of v) if (x && typeof x === "object") visit(x, node, cb); }
        else if (v && typeof v === "object" && typeof v.type === "string") visit(v, node, cb);
    }
}
const keyName = (k) => (k ? (k.name ?? (k.value !== undefined ? String(k.value) : "?")) : "?");

// function units: range (method/property functions keep their key), name
export function functionUnits(ast, code) {
    const units = [];
    visit(ast, null, (n, p) => {
        if (!isFn(n)) return;
        let s = n.start, e = n.end, name = n.id?.name;
        if (p && /^(Property|MethodDefinition|PropertyDefinition)$/.test(p.type) && p.value === n) { s = p.start; e = p.end; name = keyName(p.key); }
        else if (p?.type === "VariableDeclarator" && p.init === n) name = p.id?.name;
        else if (p?.type === "AssignmentExpression" && p.right === n) name = code.slice(p.left.start, p.left.end).replace(/\s+/g, "").slice(0, 80);
        units.push({ s, e, name: name || "", node: n, line: n.loc?.start.line ?? 0, kids: [], parent: null });
    });
    units.sort((a, b) => a.s - b.s || b.e - a.e);
    const root = { s: -1, e: Infinity, kids: [] }, stack = [root];
    for (const u of units) {
        while (stack.length > 1 && u.s >= stack.at(-1).e) stack.pop();
        if (u.e > stack.at(-1).e) continue;
        u.parent = stack.at(-1) === root ? null : stack.at(-1);
        stack.at(-1).kids.push(u);
        stack.push(u);
    }
    return { units: units.filter((u) => u.parent !== undefined), root };
}

// top-level statements, descending into a module wrapper
export function topStatements(ast, len) {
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

export function outsideKind(st, code) {
    const decl = /^Export(Named|Default)Declaration$/.test(st.type) && st.declaration ? st.declaration : st;
    if (st.type === "ExportNamedDeclaration" && !st.declaration) return ["exports", "export"];
    if (st.type === "ExportAllDeclaration") return ["exports", "export *"];
    if (decl.type === "ClassDeclaration" || decl.type === "ClassExpression") return ["class", decl.id?.name ?? "default"];
    const value = (v) => {
        if (!v) return null;
        if (v.type === "ParenthesizedExpression") v = v.expression;
        if (v.type === "ObjectExpression") return v.properties.length ? "object" : null;
        if (v.type === "ArrayExpression") return v.elements.length ? "array" : null;
        if (v.type === "Literal" && v.regex) return "regex";
        if (v.type === "ClassExpression") return "class";
        if (v.type === "NewExpression" && v.callee.name === "RegExp") return "regex";
        return null;
    };
    if (decl.type === "VariableDeclaration") {
        const d = decl.declarations.find((x) => value(x.init));
        if (d) return [value(d.init), d.id.name ?? code.slice(d.id.start, d.id.end)];
        return null;
    }
    if (st.type === "ExportDefaultDeclaration") { const k = value(st.declaration); return k ? [k, "default"] : null; }
    if (st.type === "ExpressionStatement" && st.expression.type === "AssignmentExpression") {
        const left = code.slice(st.expression.left.start, st.expression.left.end).replace(/\s+/g, "");
        const k = value(st.expression.right);
        if (!k) return null;
        if (left === "module.exports" && k === "object") return ["exports", left];
        return [k, left.slice(0, 80)];
    }
    return null;
}

// ---------------------------------------------------------------- text of a unit
// code[s,e) with: inner function units -> ⟨fn⟩, comments removed, version literals -> "⟨version⟩",
// then blank lines and trailing spaces removed and the shared indentation of lines 2..n removed.
export function render(code, s, e, holes, comments, versionLits) {
    const edits = [];
    for (const h of holes) edits.push([h.node.body.start, h.node.body.end, "⟨fn⟩"]);
    for (const c of comments) if (c[0] >= s && c[1] <= e) edits.push([c[0], c[1], ""]);
    for (const v of versionLits) if (v[0] >= s && v[1] <= e) edits.push([v[0], v[1], '"⟨version⟩"']);
    edits.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
    let out = "", pos = s;
    for (const [a, b, r] of edits) { if (a < pos) continue; out += code.slice(pos, a) + r; pos = b; }
    out += code.slice(pos, e);
    const lines = out.replace(/\r\n?/g, "\n").split("\n").map((l) => l.replace(/[ \t]+$/, "")).filter((l) => l.length);
    if (!lines.length) return "";
    let indent = null;
    for (const l of lines.slice(1)) { const w = l.match(/^[ \t]*/)[0]; indent = indent === null ? w : common(indent, w); }
    indent ??= "";
    return [lines[0].trimStart(), ...lines.slice(1).map((l) => l.slice(indent.length))].join("\n");
}
const common = (a, b) => { let i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++; return a.slice(0, i); };

// ---------------------------------------------------------------- one file -> units
// opts (used for bundles): isVersion(string) -> bool instead of the package's own version;
// statements(ast, code, units) -> statements that count as top level (default: topStatements);
// kindOf(statement, code) -> [kind, name] or null (default: outsideKind).
export function fileUnits(code, version, opts = {}) {
    const ast = parseLoose(code);
    const comments = [];
    try {
        for (const _ of acorn.tokenizer(code, { ecmaVersion: "latest", sourceType: "module", allowHashBang: true,
            allowImportExportEverywhere: true, allowReturnOutsideFunction: true, onComment: (b, t, s, e) => comments.push([s, e]) })) { /* consume */ }
    } catch { /* keep the comments found so far */ }
    const versionLits = [];
    const vset = new Set([version, "v" + version]);
    const isVersion = opts.isVersion ?? ((x) => vset.has(x));
    visit(ast, null, (n) => { if (n.type === "Literal" && typeof n.value === "string" && isVersion(n.value)) versionLits.push([n.start, n.end]); });

    const { units, root } = functionUnits(ast, code);
    const out = [];
    const pathOf = new Map();
    const walkUnits = (u, parentPath) => {
        const seen = new Map();
        for (const k of u.kids) {
            const nm = k.name || "#"; const i = seen.get(nm) ?? 0; seen.set(nm, i + 1);
            const p = `${parentPath}/${nm}${i ? "~" + i : ""}`;
            pathOf.set(k, p);
            walkUnits(k, p);
        }
    };
    walkUnits(root, "");
    const byUnit = new Map();
    for (const u of units) {
        const text = render(code, u.s, u.e, u.kids, comments, versionLits);
        const rec = { kind: "function", name: u.name, text, line: u.line, start: u.node.start, path: pathOf.get(u) ?? "", parent: u.parent };
        byUnit.set(u, rec);
        out.push(rec);
    }
    // outermost function units inside a range
    const outermostIn = (s, e) => {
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
    for (const r of out) r.parentRec = r.parent ? byUnit.get(r.parent) : null;
    return out;
}

// ---------------------------------------------------------------- one package
export const KIND_LETTER = { function: "f", object: "o", array: "a", regex: "r", class: "c", exports: "e" };
const vkey = (v) => v.split(".").map(Number);
const vcmp = (a, b) => { const x = vkey(a), y = vkey(b); for (let i = 0; i < Math.max(x.length, y.length); i++) { const d = (x[i] ?? 0) - (y[i] ?? 0); if (d) return d; } return 0; };

// opts.kinds: array of unit kinds to keep (default all, see --kinds)
// opts.filesFor(version, dir) -> relative file list (default: readableFiles(dir)); a ".json" file is read as
// `module.exports = <json>`, as Aletheia's pseudo-bundle wraps JSON (extract_units_aletheia.mjs uses both)
export function extractPackage(mirror, pkg, onlyVersions, outDir, opts = {}) {
    const fsName = pkg.replace("/", "+");
    const prefix = fsName + "@";
    let versions = fs.readdirSync(mirror).filter((d) => d.startsWith(prefix) && /^\d+(\.\d+)*$/.test(d.slice(prefix.length)))
        .map((d) => d.slice(prefix.length));
    if (onlyVersions) { const keep = new Set(onlyVersions); versions = versions.filter((v) => keep.has(v)); }
    versions.sort(vcmp);

    // Texts are kept on disk, not in memory (big minified packages such as bitmovin-player have GBs of unique
    // text): each new unit's text is appended, JSON-encoded, to a temp file and read back when the output is
    // written. Occurrences are kept as ready JSON strings. The output is the same as JSON.stringify of each unit.
    fs.mkdirSync(outDir, { recursive: true });
    const textsTmp = path.join(outDir, `${fsName}.texts.tmp`);
    const tfd = fs.openSync(textsTmp, "w+");
    let tpos = 0;
    let byKind = {}, uniqueBytes = 0, perVersionBytes = 0;
    const units = new Map(); // kind + sha256(text) -> unit
    const keepKind = opts.kinds?.length ? new Set(opts.kinds) : null;
    const stats = { package: pkg, versions: versions.length, versionsWithoutFiles: 0, files: 0, filesSkippedTooLarge: 0,
        parseFailures: 0, inputBytes: 0, occurrences: 0 };
    const unitFor = (kind, name, text) => {
        const digest = crypto.createHash("sha256").update(text).digest("hex");
        const key = kind + "\0" + digest;
        let u = units.get(key);
        if (!u) {
            const raw = Buffer.from(JSON.stringify(text), "utf8");
            fs.writeSync(tfd, raw, 0, raw.length, tpos);
            // copy the name: a slice of the source would keep the whole file in memory
            if (typeof name === "string") name = JSON.parse(JSON.stringify(name));
            u = { id: KIND_LETTER[kind] + digest.slice(0, 20), kind, name, at: tpos, len: raw.length,
                bytes: Buffer.byteLength(text), versions: [], where: "", n: 0 };
            tpos += raw.length;
            units.set(key, u);
        }
        return u;
    };
    try {
        for (const v of versions) {
            const dir = path.join(mirror, prefix + v);
            const files = opts.filesFor ? opts.filesFor(v, dir) : readableFiles(dir);
            if (!files.length) stats.versionsWithoutFiles++;
            for (const rel of files) {
                const full = path.join(dir, rel);
                const size = fs.statSync(full).size;
                if (size > MAX_FILE_BYTES) { stats.filesSkippedTooLarge++; continue; }
                let code = fs.readFileSync(full, "utf8");
                if (rel.endsWith(".json")) code = "module.exports = " + code;
                stats.files++; stats.inputBytes += size;
                let recs;
                try { recs = fileUnits(code, v); } catch { stats.parseFailures++; continue; }
                // ids first (parents need them)
                for (const r of recs) r.unit = r.text && (!keepKind || keepKind.has(r.kind)) ? unitFor(r.kind, r.name, r.text) : null;
                for (const r of recs) {
                    if (!r.unit) continue;
                    const u = r.unit; // versions are visited in order, so this list stays sorted and unique
                    if (u.versions[u.versions.length - 1] !== v) u.versions.push(v);
                    u.where += (u.n++ ? "," : "") + JSON.stringify([v, rel, r.line, r.path, r.parentRec?.unit?.id ?? null]);
                    stats.occurrences++;
                }
            }
        }
        // two kinds can share an id prefix only by a sha256 prefix collision: refuse, as before
        const seen = new Map();
        for (const [key, u] of units) {
            const other = seen.get(u.id);
            if (other !== undefined && other !== key) throw new Error(`id collision ${u.id}`);
            seen.set(u.id, key);
        }

        const tmp = path.join(outDir, `${fsName}.units.jsonl.tmp`);
        const fd = fs.openSync(tmp, "w");
        for (const u of units.values()) {
            const vs = u.versions;
            const raw = Buffer.alloc(u.len);
            fs.readSync(tfd, raw, 0, u.len, u.at);
            const head = JSON.stringify({ id: u.id, kind: u.kind, name: u.name });
            fs.writeSync(fd, head.slice(0, -1) + ',"text":' + raw.toString("utf8") + ',"bytes":' + u.bytes +
                ',"versions":' + JSON.stringify(vs) + ',"where":[' + u.where + "]}\n");
            const k = (byKind[u.kind] ??= { unique: 0, uniqueBytes: 0, occurrences: 0 });
            k.unique++; k.uniqueBytes += u.bytes; k.occurrences += u.n;
            uniqueBytes += u.bytes; perVersionBytes += u.bytes * vs.length;
            u.where = null; // free as we go
        }
        fs.closeSync(fd);
        fs.renameSync(tmp, path.join(outDir, `${fsName}.units.jsonl`));
    } finally {
        fs.closeSync(tfd);
        fs.rmSync(textsTmp, { force: true });
    }
    Object.assign(stats, { kinds: keepKind ? [...keepKind] : "all", unique: units.size, uniqueBytes, perVersionBytes, byKind, versionList: versions,
        extractedAt: new Date().toISOString() });
    fs.writeFileSync(path.join(outDir, `${fsName}.summary.json`), JSON.stringify(stats, null, 1));
    return stats;
}

// ---------------------------------------------------------------- CLI
if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
    const arg = (n) => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : undefined; };
    const mirror = arg("--mirror"), out = arg("--out"), pkgsFile = arg("--packages"), versFile = arg("--versions");
    const kinds = arg("--kinds")?.split(",").map((k) => k.trim()).filter(Boolean);
    for (const k of kinds ?? []) if (!(k in KIND_LETTER)) { console.error(`unknown unit kind ${k}`); process.exit(2); }
    if (!mirror || !out || !pkgsFile) { console.error("usage: --mirror DIR --out DIR --packages FILE [--versions FILE]"); process.exit(2); }
    const pkgs = JSON.parse(fs.readFileSync(pkgsFile, "utf8"));
    const vers = versFile ? JSON.parse(fs.readFileSync(versFile, "utf8")) : {};
    let failed = 0;
    for (const p of pkgs) {
        const t0 = Date.now();
        try {
            const s = extractPackage(mirror, p, vers[p], out, { kinds });
            console.log(`units ${p}: ${s.versions} versions, ${s.files} files, ${s.occurrences} occurrences -> ${s.unique} unique ` +
                `(${(s.perVersionBytes / 1e6).toFixed(2)} MB -> ${(s.uniqueBytes / 1e6).toFixed(2)} MB) in ${((Date.now() - t0) / 1000).toFixed(1)} s`);
        } catch (e) {
            failed++;
            console.log(`units ${p}: FAILED ${e?.stack ?? e}`);
        }
    }
    process.exit(failed ? 1 : 0);
}

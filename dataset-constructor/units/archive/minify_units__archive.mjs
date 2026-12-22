// ARCHIVE (replaced by the shorter ../minify_units.mjs; same output, see archive/README.md).
// Minified copies of the unit files, for embedding less text. The originals are never touched.
//
// Every unit text is minified with the SAME function and settings the Aletheia index uses for its database
// (minify() of aletheia-preprocessor.mjs: swc, compress.unsafe, isModule "unknown"), and wrapped in module(...)
// like the index does, so swc keeps the code (an unused expression would be dropped).
//
// A unit is a fragment, not a program, so it is wrapped by its shape (first one swc parses wins):
//   var|let|const a = x, b = y  -> module((a = x, b = y)), printed back as  var a=<min>,b=<min>
//   expression / function / class / assignment (module.exports = ...)   -> module((TEXT))
//   object member  (load: function(){}, get x(){}, foo(){})              -> module({TEXT})
//   class member   (static foo(){}, constructor(){}, #x(){})              -> module(class{TEXT})
//   export default EXPR                                                  -> module((EXPR))
//   anything else (export {...}, regexes that do not parse)              -> kept as it is ("minified": false)
// The ⟨fn⟩ hole of an inner function body is swapped for a call swc keeps, and put back afterwards.
//
// Output lines are the input lines with "text" replaced, plus
//   "textId"    kind letter + 20 hex of sha256(minified text): the embedding cache key, so units whose minified
//               texts are equal are embedded once
//   "origBytes" bytes of the original text, "minified": the wrapper used or false
// <pkg>.units.jsonl copies drop "where" (it can be large; the original line has it, same "id"). Bundle files
// (.bundle.jsonl, .originals.jsonl) keep every field; their old "textId" is kept as "origTextId".
//
// Usage:
//   node minify_units.mjs <in.jsonl> <out.jsonl>
//   node minify_units.mjs --dir <in-dir> <out-dir> [--only names.json] [--force]
//                                                       every *.units.jsonl/.bundle.jsonl/.originals.jsonl,
//                                                       resumable: finished outputs are skipped (--force: redo);
//                                                       --only: a JSON list of package fs names / bundle ids
//   env: MINIFY_MODE (aletheia | mangle), MINIFY_WORKERS (child processes, default: CPUs), MINIFY_CONCURRENCY (default 64 units in flight), MINIFY_MAX_BYTES (default 4 MB; larger texts are kept)
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import crypto from "node:crypto";
import os from "node:os";
import { fork } from "node:child_process";
import { minify as aletheiaMinify } from "../../../detection-methods/aletheia/aletheia-original-code/scripts/identification/aletheia-preprocessor.mjs";
import * as swc from "@swc/core";

// MINIFY_MODE=mangle: a DIFFERENT minifier setting for contrastive training views (detection-methods/embeddings/contrastive):
// names mangled, two compress passes, ES2015 target. Default: Aletheia's own minify() (the index settings).
const MODE = process.env.MINIFY_MODE || "aletheia";
const minify = MODE === "mangle"
    ? (src) => swc.minify(src, { compress: { passes: 2 }, mangle: { toplevel: false }, ecma: 2015, module: false })
        .then((o) => o.code)
    : aletheiaMinify;

const HOLE = "⟨fn⟩";
const PH = "__ALETHEIA_FN__()";
const LETTER = { function: "f", object: "o", array: "a", regex: "r", class: "c", exports: "e" };
const SUFFIXES = [".units.jsonl", ".bundle.jsonl", ".originals.jsonl"];
const CONCURRENCY = +(process.env.MINIFY_CONCURRENCY || 64);
const MAX_BYTES = +(process.env.MINIFY_MAX_BYTES || 4e6);
const WORKERS = +(process.env.MINIFY_WORKERS || os.cpus().length);
const DECL = /^(var|let|const)\s+(?=[\w$\[{])/;

const sha = (s) => crypto.createHash("sha256").update(s).digest("hex");

async function tryWrap(open, body, close) {
    let out;
    try {
        out = (await minify("module(" + open + body + close + ")")).trim();
    } catch {
        return null;
    }
    out = out.replace(/;$/, "");
    // swc prints module((x)) as module(x); module({...}) and module(class{...}) keep their wrapper
    const head = "module(" + (open === "(" ? "" : open), tail = (close === ")" ? "" : close) + ")";
    if (!out.endsWith(tail)) return null;
    // swc's es5 transform may put helpers (function _type_of(obj){...}) before the module(...) statement, as it
    // does in the index; they are dropped, the calls to them stay in the unit
    let at = -1;
    for (let i = out.indexOf(head); i >= 0; i = out.indexOf(head, i + 1)) {
        if (i === 0 || out[i - 1] === "}" || out[i - 1] === ";") { at = i; break; }
    }
    if (at < 0) return null;
    let inner = out.slice(at + head.length, out.length - tail.length);
    inner = inner.trim().replace(/,$/, "");
    return inner.length ? inner : null;
}

function unhole(s) {
    return s.split("{" + PH + "}").join(HOLE).split(PH).join(HOLE);
}

async function minifyText(text) {
    if (text.length > MAX_BYTES) return [text, false];
    // a trailing ";" (module.exports = {...};) would not parse inside module(( ))
    const t = text.split(HOLE).join("{" + PH + "}").replace(/;\s*$/, "");
    // var a = x, b = y  ->  module((a = x, b = y)): assignments to undeclared names are kept by swc
    const d = DECL.exec(t);
    if (d) {
        const m = await tryWrap("(", t.slice(d[0].length), ")");
        // swc keeps the parentheses of a sequence (a=x,b=y) or a destructuring ({a}=x): drop them
        if (m != null) return [d[1] + " " + unhole(/^\(.*\)$/s.test(m) ? m.slice(1, -1) : m), "decl"];
    }
    // export default {...} -> module(({...})), printed back as  export default <min>
    const ed = /^export\s+default\s+/.exec(t);
    if (ed) {
        const m = await tryWrap("(", t.slice(ed[0].length), ")");
        if (m != null) return ["export default " + unhole(m), "export-default"];
    }
    for (const [open, close, name] of [["(", ")", "expr"], ["{", "}", "member"], ["class{", "}", "class-member"]]) {
        const m = await tryWrap(open, t, close);
        if (m != null) return [unhole(m), name];
    }
    return [text, false];
}

// swc can panic on some inputs (Rust "unreachable code"), which aborts the whole process. So the minifying runs in
// child processes, one unit at a time each; a unit whose child dies keeps its original text ("minified": false)
// and the child is replaced.
class Pool {
    constructor(n) {
        this.idle = [];
        this.queue = [];
        this.crashed = 0;
        for (let i = 0; i < n; i++) this.spawn();
    }
    spawn() {
        const c = fork(new URL(import.meta.url).pathname, ["--worker"], { serialization: "advanced" });
        c.job = null;
        c.on("message", (r) => {
            const job = c.job;
            c.job = null;
            job.resolve(r);
            this.release(c);
        });
        c.on("exit", () => {
            if (this.closing) return;
            if (c.job) {
                this.crashed++;
                c.job.resolve([c.job.text, false]);
            }
            this.idle = this.idle.filter((x) => x !== c);
            this.spawn();
        });
        this.release(c);
    }
    release(c) {
        const job = this.queue.shift();
        if (!job) return void this.idle.push(c);
        c.job = job;
        c.send(job.text);
    }
    run(text) {
        return new Promise((resolve) => {
            const job = { text, resolve };
            const c = this.idle.pop();
            if (c) { c.job = job; c.send(text); } else this.queue.push(job);
        });
    }
    close() {
        this.closing = true;
        for (const c of this.idle) c.kill();
    }
}
let pool;

async function minifyLine(line, isPackage) {
    // the text is copied out of the line so the parsed record does not keep the whole line alive
    const rec = JSON.parse(line);
    const text = rec.text;
    if (typeof text !== "string" || !text) return [line, null];
    const [min, how] = text.length > MAX_BYTES ? [text, false] : await pool.run(text);
    const out = {};
    for (const [k, v] of Object.entries(rec)) {
        if (k === "text") out.text = min;
        else if (k === "textId") out.origTextId = v;
        else if (k === "where" && isPackage) continue;
        else out[k] = v;
    }
    out.textId = (LETTER[rec.kind] ?? "x") + sha(min).slice(0, 20);
    out.origBytes = Buffer.byteLength(text);
    out.bytes = Buffer.byteLength(min);
    out.minified = how;
    return [JSON.stringify(out), out];
}

async function minifyFile(inPath, outPath) {
    const isPackage = inPath.endsWith(".units.jsonl");
    const tmp = outPath + ".tmp";
    const fd = fs.openSync(tmp, "w");
    const stats = { units: 0, minified: 0, origBytes: 0, bytes: 0, byWrap: {} };
    const rl = readline.createInterface({ input: fs.createReadStream(inPath, "utf8"), crlfDelay: Infinity });
    const pending = [];
    const crashed0 = pool.crashed;
    const flush = async (all) => {
        while (pending.length && (all || pending.length >= CONCURRENCY)) {
            const [s, o] = await pending.shift();
            fs.writeSync(fd, s + "\n");
            if (!o) continue;
            stats.units++;
            stats.origBytes += o.origBytes;
            stats.bytes += o.bytes;
            stats.byWrap[o.minified] = (stats.byWrap[o.minified] || 0) + 1;
            if (o.minified) stats.minified++;
        }
    };
    for await (const line of rl) {
        if (!line.trim()) continue;
        pending.push(minifyLine(line, isPackage));
        await flush(false);
    }
    await flush(true);
    fs.closeSync(fd);
    fs.renameSync(tmp, outPath);
    stats.swcCrashes = pool.crashed - crashed0;
    return stats;
}

const args = process.argv.slice(2);
if (args[0] === "--worker") {
    process.on("message", async (text) => process.send(await minifyText(text)));
    process.on("disconnect", () => process.exit(0));
} else {
pool = new Pool(WORKERS);
if (args[0] === "--dir") {
    const [inDir, outDir] = args.slice(1, 3);
    // --only <names.json>: only files whose name before the suffix is in the list (a package fs name or bundle id)
    // --force: minify again even if the output exists (written to a new file, then renamed: hard links stay intact)
    const oi = args.indexOf("--only"), force = args.includes("--force");
    const only = oi > 0 ? new Set(JSON.parse(fs.readFileSync(args[oi + 1], "utf8"))) : null;
    const base = (f) => f.replace(/\.(units|bundle|originals|summary)\.jsonl?$/, "");
    const pick = (f) => !only || only.has(base(f));
    fs.mkdirSync(outDir, { recursive: true });
    const files = fs.readdirSync(inDir).filter((f) => SUFFIXES.some((s) => f.endsWith(s)) && pick(f)).sort();
    for (const f of fs.readdirSync(inDir).filter((f) => f.endsWith(".summary.json") && pick(f))) {  // unchanged
        const tmp = path.join(outDir, f + ".tmp");
        fs.copyFileSync(path.join(inDir, f), tmp);
        fs.renameSync(tmp, path.join(outDir, f));
    }
    const total = { files: 0, units: 0, minified: 0, origBytes: 0, bytes: 0 };
    for (const f of files) {
        const out = path.join(outDir, f);
        if (!force && fs.existsSync(out)) continue;
        const t0 = Date.now();
        const s = await minifyFile(path.join(inDir, f), out);
        for (const k of ["units", "minified", "origBytes", "bytes"]) total[k] += s[k];
        total.files++;
        console.log(JSON.stringify({ file: f, ...s, ratio: +(s.bytes / Math.max(1, s.origBytes)).toFixed(3), sec: (Date.now() - t0) / 1000 }));
    }
    console.log(JSON.stringify({ done: true, ...total, ratio: +(total.bytes / Math.max(1, total.origBytes)).toFixed(3) }));
} else {
    const s = await minifyFile(args[0], args[1]);
    console.log(JSON.stringify({ ...s, ratio: +(s.bytes / Math.max(1, s.origBytes)).toFixed(3) }));
}
if (pool.crashed) console.log(JSON.stringify({ swcCrashes: pool.crashed }));
pool.close();
process.exit(0);
}

// Minified copies of unit files (what gets embedded). The originals are never touched.
//
// Each unit text is minified with Aletheia's own minify() (aletheia-preprocessor.mjs: the swc settings of its index).
// A unit is a fragment, not a program, so it is wrapped in module(...) by its shape (the first that swc parses):
//   var|let|const a = x, b = y   -> module((a = x, b = y)),  printed back as  var a=<min>,b=<min>
//   export default EXPR          -> module((EXPR)),          printed back as  export default <min>
//   expression / function / class / assignment -> module((TEXT));  object member -> module({TEXT});
//   class member -> module(class{TEXT});  nothing parses -> kept as it is ("minified": false)
// The ⟨fn⟩ of an inner function body is swapped for a call swc keeps, and put back afterwards.
//
// Each output line = the input line with the new "text", plus "textId" (kind letter + 20 hex of sha256(minified
// text)), "origBytes", "bytes" and "minified" (the wrapper used, or false). Package files drop "where" (the
// original line keeps it, same "id"); in bundle files an old "textId" is kept as "origTextId".
//
// usage: node minify_units.mjs <in.jsonl> <out.jsonl>
//        node minify_units.mjs --dir <in-dir> <out-dir> [--only names.json] [--force]
//             every *.units.jsonl / .bundle.jsonl / .originals.jsonl; finished outputs are skipped unless --force;
//             --only: a JSON list of package fs names / bundle ids. *.summary.json files are copied.
// env: MINIFY_MODE aletheia (default) | mangle (another setting, for contrastive training: names mangled, 2 passes,
//      ES2015), MINIFY_WORKERS (child processes, default: CPUs), MINIFY_CONCURRENCY (units in flight, default 64),
//      MINIFY_MAX_BYTES (longer texts are kept, default 4 MB)
import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import crypto from "node:crypto";
import os from "node:os";
import { fork } from "node:child_process";
import { minify as aletheiaMinify } from "../../detection-methods/aletheia/aletheia-original-code/scripts/identification/aletheia-preprocessor.mjs";
import * as swc from "@swc/core";

const minify = process.env.MINIFY_MODE === "mangle"
    ? (src) => swc.minify(src, { compress: { passes: 2 }, mangle: { toplevel: false }, ecma: 2015, module: false }).then((o) => o.code)
    : aletheiaMinify;
const HOLE = "⟨fn⟩", PH = "__ALETHEIA_FN__()";
const LETTER = { function: "f", object: "o", array: "a", regex: "r", class: "c", exports: "e" };
const CONCURRENCY = +(process.env.MINIFY_CONCURRENCY || 64);
const MAX_BYTES = +(process.env.MINIFY_MAX_BYTES || 4e6);
const WORKERS = +(process.env.MINIFY_WORKERS || os.cpus().length);

// minify module(<open>TEXT<close>) and cut the minified TEXT back out (null: swc failed or changed the wrapper)
async function tryWrap(open, body, close) {
    let out;
    try { out = (await minify("module(" + open + body + close + ")")).trim().replace(/;$/, ""); } catch { return null; }
    const head = "module(" + (open === "(" ? "" : open), tail = (close === ")" ? "" : close) + ")";   // swc prints module((x)) as module(x)
    if (!out.endsWith(tail)) return null;
    // swc may put helpers (function _type_of(obj){...}) before module(...): they are dropped
    let at = -1;
    for (let i = out.indexOf(head); i >= 0; i = out.indexOf(head, i + 1)) if (i === 0 || out[i - 1] === "}" || out[i - 1] === ";") { at = i; break; }
    if (at < 0) return null;
    const inner = out.slice(at + head.length, out.length - tail.length).trim().replace(/,$/, "");
    return inner.length ? inner : null;
}

const unhole = (s) => s.split("{" + PH + "}").join(HOLE).split(PH).join(HOLE);

// [minified text, wrapper used] or [text, false]
async function minifyText(text) {
    if (text.length > MAX_BYTES) return [text, false];
    const t = text.split(HOLE).join("{" + PH + "}").replace(/;\s*$/, "");   // a trailing ";" would not parse in module(( ))
    const decl = /^(var|let|const)\s+(?=[\w$\[{])/.exec(t);
    if (decl) {
        const m = await tryWrap("(", t.slice(decl[0].length), ")");
        // swc keeps the parentheses of a sequence (a=x,b=y) or a destructuring ({a}=x): drop them
        if (m != null) return [decl[1] + " " + unhole(/^\(.*\)$/s.test(m) ? m.slice(1, -1) : m), "decl"];
    }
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

// swc can panic on some inputs and kill the process, so units are minified in child processes; a unit whose child
// dies keeps its text ("minified": false) and the child is replaced
class Pool {
    constructor(n) { this.idle = []; this.queue = []; this.crashed = 0; for (let i = 0; i < n; i++) this.spawn(); }
    spawn() {
        const c = fork(new URL(import.meta.url).pathname, ["--worker"], { serialization: "advanced" });
        c.job = null;
        c.on("message", (r) => { const job = c.job; c.job = null; job.resolve(r); this.release(c); });
        c.on("exit", () => {
            if (this.closing) return;
            if (c.job) { this.crashed++; c.job.resolve([c.job.text, false]); }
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
            const job = { text, resolve }, c = this.idle.pop();
            if (c) { c.job = job; c.send(text); } else this.queue.push(job);
        });
    }
    close() { this.closing = true; for (const c of this.idle) c.kill(); }
}
let pool;

async function minifyLine(line, isPackage) {
    const rec = JSON.parse(line);
    const text = rec.text;
    if (typeof text !== "string" || !text) return [line, null];
    const [min, how] = text.length > MAX_BYTES ? [text, false] : await pool.run(text);
    const out = {};
    for (const [k, v] of Object.entries(rec)) {     // same field order as the input
        if (k === "text") out.text = min;
        else if (k === "textId") out.origTextId = v;
        else if (!(k === "where" && isPackage)) out[k] = v;
    }
    Object.assign(out, { textId: (LETTER[rec.kind] ?? "x") + crypto.createHash("sha256").update(min).digest("hex").slice(0, 20),
        origBytes: Buffer.byteLength(text), bytes: Buffer.byteLength(min), minified: how });
    return [JSON.stringify(out), out];
}

async function minifyFile(inPath, outPath) {
    const isPackage = inPath.endsWith(".units.jsonl");
    const fd = fs.openSync(outPath + ".tmp", "w");
    const stats = { units: 0, minified: 0, origBytes: 0, bytes: 0, byWrap: {} };
    const crashed0 = pool.crashed, pending = [];
    const flush = async (all) => {                  // write finished lines in input order
        while (pending.length && (all || pending.length >= CONCURRENCY)) {
            const [s, o] = await pending.shift();
            fs.writeSync(fd, s + "\n");
            if (!o) continue;
            stats.units++; stats.origBytes += o.origBytes; stats.bytes += o.bytes;
            stats.byWrap[o.minified] = (stats.byWrap[o.minified] || 0) + 1;
            if (o.minified) stats.minified++;
        }
    };
    for await (const line of readline.createInterface({ input: fs.createReadStream(inPath, "utf8"), crlfDelay: Infinity })) {
        if (!line.trim()) continue;
        pending.push(minifyLine(line, isPackage));
        await flush(false);
    }
    await flush(true);
    fs.closeSync(fd);
    fs.renameSync(outPath + ".tmp", outPath);       // new file, then renamed: hard links to the old one stay intact
    stats.swcCrashes = pool.crashed - crashed0;
    return stats;
}

const ratio = (s) => +(s.bytes / Math.max(1, s.origBytes)).toFixed(3);
const args = process.argv.slice(2);
if (args[0] === "--worker") {
    process.on("message", async (text) => process.send(await minifyText(text)));
    process.on("disconnect", () => process.exit(0));
} else {
    pool = new Pool(WORKERS);
    if (args[0] === "--dir") {
        const [inDir, outDir] = args.slice(1, 3);
        const oi = args.indexOf("--only"), force = args.includes("--force");
        const only = oi > 0 ? new Set(JSON.parse(fs.readFileSync(args[oi + 1], "utf8"))) : null;
        const pick = (f) => !only || only.has(f.replace(/\.(units|bundle|originals|summary)\.jsonl?$/, ""));
        fs.mkdirSync(outDir, { recursive: true });
        const names = fs.readdirSync(inDir);
        for (const f of names.filter((f) => f.endsWith(".summary.json") && pick(f))) {   // copied unchanged
            fs.copyFileSync(path.join(inDir, f), path.join(outDir, f + ".tmp"));
            fs.renameSync(path.join(outDir, f + ".tmp"), path.join(outDir, f));
        }
        const total = { files: 0, units: 0, minified: 0, origBytes: 0, bytes: 0 };
        for (const f of names.filter((f) => [".units.jsonl", ".bundle.jsonl", ".originals.jsonl"].some((s) => f.endsWith(s)) && pick(f)).sort()) {
            const out = path.join(outDir, f);
            if (!force && fs.existsSync(out)) continue;
            const t0 = Date.now();
            const s = await minifyFile(path.join(inDir, f), out);
            for (const k of ["units", "minified", "origBytes", "bytes"]) total[k] += s[k];
            total.files++;
            console.log(JSON.stringify({ file: f, ...s, ratio: ratio(s), sec: (Date.now() - t0) / 1000 }));
        }
        console.log(JSON.stringify({ done: true, ...total, ratio: ratio(total) }));
    } else {
        const s = await minifyFile(args[0], args[1]);
        console.log(JSON.stringify({ ...s, ratio: ratio(s) }));
    }
    if (pool.crashed) console.log(JSON.stringify({ swcCrashes: pool.crashed }));
    pool.close();
    process.exit(0);
}

// Tests for extract_units_aletheia.mjs: it must read exactly the files Aletheia reads.
//
//   node --test detection-methods/aletheia/run-aletheia/helpers/test/                             offline tests (fixtures)
//   ALETHEIA_NET_TESTS=1 node --test detection-methods/aletheia/run-aletheia/helpers/test/        also the real-package tests: downloads one version of
//                                                             every package with a saved pseudo-bundle (npm registry)
//
// 1. Fixtures, one per branch of Aletheia's fileSelector(): the expected files are written out by hand, and must
//    equal both aletheiaFiles() and the ORIGINAL fileSelector() on the same folder.
// 2. Extraction: units come from the selected files only (not from src/, which extract_units.mjs would read).
// 3. Real packages (network): a version is laid out like the ORIGINAL npm_mirror.py does (only *js / *json files,
//    "package/" stripped), then
//      - the number of files selected = the number of modules in the pseudo-bundle Aletheia saved while indexing
//        (detection-methods/aletheia/indexes/top-50/pseudobundles/<pkg>/<version>.js.gz), and
//      - Aletheia's own readDirOrFile() on that folder rebuilds that saved pseudo-bundle byte for byte,
//    so the folder is the one that was indexed and the selection is the one that went into the index.
// NOTE: no file here may have "file-selector" in its name (file-selector.mjs then runs itself on import).
import { test, describe } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import zlib from "node:zlib";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
await import(path.join(ROOT, "detection-methods/aletheia/run-aletheia/helpers/alias-hook.mjs")); // wrapJson, as the pipeline's preprocessor has it
const { aletheiaFiles, extractPackageAletheia } = await import(path.join(ROOT, "dataset-constructor/units/extract_units_aletheia.mjs"));
const { readableFiles } = await import(path.join(ROOT, "dataset-constructor/units/extract_units.mjs"));
const { fileSelector } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/file-selector.mjs"));

function tmpdir() {
    return fs.mkdtempSync(path.join(os.tmpdir(), "units-af-"));
}
function writeTree(dir, files) {
    for (const [rel, content] of Object.entries(files)) {
        const full = path.join(dir, rel);
        fs.mkdirSync(path.dirname(full), { recursive: true });
        fs.writeFileSync(full, typeof content === "string" ? content : JSON.stringify(content));
    }
    return dir;
}
async function original(dir) {
    const { files } = await fileSelector(path.resolve(dir));
    return [...new Set(files.map((f) => path.relative(path.resolve(dir), f)))].sort();
}

// ------------------------------------------------------------------ 1. fixtures
const FIXTURES = {
    "unpkg wins over everything, imports are not followed": [{
        "package.json": { name: "a", unpkg: "dist/a.min.js", browser: "dist/b.js", main: "lib/index.js" },
        "dist/a.min.js": "require('./other')", "dist/other.js": "", "dist/b.js": "", "lib/index.js": "",
    }, ["dist/a.min.js"]],
    "jsdelivr": [{
        "package.json": { name: "a", jsdelivr: "./dist/x.js", main: "lib/index.js" }, "dist/x.js": "", "lib/index.js": "",
    }, ["dist/x.js"]],
    "browser string": [{
        "package.json": { name: "a", browser: "dist/b.js", main: "lib/i.js" }, "dist/b.js": "", "lib/i.js": "",
    }, ["dist/b.js"]],
    "subpath export: conditional priority browser > default > import > ..., imports followed": [{
        "package.json": { name: "a", exports: { ".": { node: "./n.js", import: { browser: "./esm/br.mjs" }, default: "./cjs/d.js" } } },
        "cjs/d.js": "const h = require('./helper'); module.exports = h;", "cjs/helper.js": "module.exports = function h() {}",
        "esm/br.mjs": "", "n.js": "",
    }, ["cjs/d.js", "cjs/helper.js"]],
    "root conditional export": [{
        "package.json": { name: "a", exports: { require: "./r.js", browser: "./br.js" } }, "br.js": "", "r.js": "",
    }, ["br.js"]],
    "subpath exports with ./package.json, wildcard targets not queued": [{
        "package.json": { name: "a", exports: { ".": "./index.js", "./utils/*": "./src/utils/*.js", "./package.json": "./package.json" } },
        "index.js": "import x from './lib/a.js'; export default x;", "lib/a.js": "export default 1;", "src/utils/u.js": "",
    }, ["index.js", "lib/a.js", "package.json"]],
    "exports array": [{
        "package.json": { name: "a", exports: ["./a.js", { default: "./b.js" }] }, "a.js": "", "b.js": "",
    }, ["a.js"]],
    "exports string": [{
        "package.json": { name: "a", exports: "./main.mjs" }, "main.mjs": "export * from './x.mjs'", "x.mjs": "export const x = 1",
    }, ["main.mjs", "x.mjs"]],
    "main without extension, directory import, JSON require, bare imports ignored": [{
        "package.json": { name: "a", main: "lib/main" },
        "lib/main.js": "require('./dir'); require('./data.json'); require('lodash'); require(dynamic);",
        "lib/dir/index.js": "", "lib/data.json": { x: 1 }, "lib/unused.js": "",
    }, ["lib/data.json", "lib/dir/index.js", "lib/main.js"]],
    "module field when no main": [{
        "package.json": { name: "a", module: "esm/index.mjs" },
        "esm/index.mjs": "export * from './x.mjs'; export { y } from './y.mjs';", "esm/x.mjs": "", "esm/y.mjs": "",
    }, ["esm/index.mjs", "esm/x.mjs", "esm/y.mjs"]],
    "default index.js": [{
        "package.json": { name: "a" }, "index.js": "module.exports = require('./lib')", "lib/index.js": "", "other.js": "",
    }, ["index.js", "lib/index.js"]],
    "nested package.json of a directory import": [{
        "package.json": { name: "a", main: "main.js" }, "main.js": "require('./sub')",
        "sub/package.json": { main: "impl.js" }, "sub/impl.js": "", "sub/index.js": "",
    }, ["main.js", "sub/impl.js"]],
    "no entry point: every index file": [{
        "package.json": { name: "a", main: "missing.js" }, "a/index.js": "", "b/index.mjs": "", "c.js": "",
    }, ["a/index.js", "b/index.mjs"]],
    "fallback: dist only, then .min. only; test files excluded": [{
        "package.json": { name: "a", main: "missing.js" },
        "dist/a.js": "", "dist/a.min.js": "", "lib/b.js": "", "test/t.min.js": "",
    }, ["dist/a.min.js"]],
};

describe("file selection = Aletheia's fileSelector()", () => {
    for (const [name, [tree, expected]] of Object.entries(FIXTURES)) {
        test(name, async () => {
            const dir = writeTree(tmpdir(), tree);
            try {
                assert.deepEqual(await original(dir), expected, "Aletheia's fileSelector() itself");
                assert.deepEqual(await aletheiaFiles(dir), expected, "aletheiaFiles()");
            } finally {
                fs.rmSync(dir, { recursive: true, force: true });
            }
        });
    }
});

test("unpkg file missing from the package: no files (Aletheia cannot read it, the version is not indexed)", async () => {
    const dir = writeTree(tmpdir(), { "package.json": { name: "a", unpkg: "cdn.js", main: "index.js" }, "index.js": "" });
    try {
        assert.deepEqual(await original(dir), ["cdn.js"], "fileSelector() returns it unchecked");
        assert.deepEqual(await aletheiaFiles(dir), []);
    } finally {
        fs.rmSync(dir, { recursive: true, force: true });
    }
});

// ------------------------------------------------------------------ 2. extraction
describe("extractPackageAletheia", () => {
    test("units come only from the selected files, JSON included", async () => {
        const mirror = tmpdir(), out = tmpdir();
        try {
            for (const v of ["1.0.0", "1.1.0"]) {
                writeTree(path.join(mirror, `demo@${v}`), {
                    "package.json": { name: "demo", version: v, main: "dist/demo.js" },
                    "dist/demo.js": `var util = require('./util'); var data = require('./data.json');
                        function foo(a) { return util.bar(a) + data.size; } module.exports = foo;`,
                    "dist/util.js": "exports.bar = function bar(x) { return x * 2; };",
                    "dist/data.json": { size: 3, names: ["a", "b"] },
                    "src/source.js": "export function baz() { return 'not bundled'; }",
                });
            }
            const dir = path.join(mirror, "demo@1.0.0");
            assert.deepEqual(readableFiles(dir), ["src/source.js"], "extract_units.mjs reads src/ only");
            assert.deepEqual(await aletheiaFiles(dir), ["dist/data.json", "dist/demo.js", "dist/util.js"]);

            const s = await extractPackageAletheia(mirror, "demo", undefined, out);
            assert.equal(s.versions, 2);
            assert.equal(s.files, 6);
            assert.equal(s.fileSelection, "aletheia");
            const units = fs.readFileSync(path.join(out, "demo.units.jsonl"), "utf8").trim().split("\n").map(JSON.parse);
            const files = new Set(units.flatMap((u) => u.where.map((w) => w[1])));
            assert.deepEqual([...files].sort(), ["dist/data.json", "dist/demo.js", "dist/util.js"]);
            const names = units.map((u) => u.name);
            assert.ok(names.includes("foo") && names.includes("exports.bar"), names.join(","));
            assert.ok(!names.includes("baz"));
            assert.ok(units.some((u) => u.kind === "exports" && u.text.includes('"size":3')), "JSON read as module.exports");
            assert.ok(units.every((u) => u.versions.join() === "1.0.0,1.1.0"), "identical units are stored once");
            const summary = JSON.parse(fs.readFileSync(path.join(out, "demo.summary.json"), "utf8"));
            assert.equal(summary.fileSelection, "aletheia");
        } finally {
            fs.rmSync(mirror, { recursive: true, force: true });
            fs.rmSync(out, { recursive: true, force: true });
        }
    });

    test("a version without package.json gets no files (Aletheia cannot index it either)", async () => {
        const mirror = tmpdir(), out = tmpdir();
        try {
            writeTree(path.join(mirror, "bare@1.0.0"), { "index.js": "function f() {}" });
            const s = await extractPackageAletheia(mirror, "bare", undefined, out);
            assert.equal(s.files, 0);
            assert.equal(s.versionsWithoutFiles, 1);
        } finally {
            fs.rmSync(mirror, { recursive: true, force: true });
            fs.rmSync(out, { recursive: true, force: true });
        }
    });
});

// ------------------------------------------------------------------ 3. real packages vs. the index
const PSEUDO = path.join(ROOT, "detection-methods/aletheia/indexes/top-50/pseudobundles");
const NET = process.env.ALETHEIA_NET_TESTS === "1";

// the folder npm_mirror.py writes for one version: only names ending in "js" or "json", the first 8 characters
// of the tar path ("package/") stripped
async function mirrorVersion(pkg, ver, into) {
    const r = await fetch(`https://registry.npmjs.org/${pkg}/-/${pkg.split("/").pop()}-${ver}.tgz`);
    assert.ok(r.ok, `download ${pkg}@${ver}: ${r.status}`);
    const tgz = path.join(into, "p.tgz"), raw = path.join(into, "raw");
    fs.writeFileSync(tgz, Buffer.from(await r.arrayBuffer()));
    fs.mkdirSync(raw);
    execFileSync("tar", ["xzf", tgz, "-C", raw]);
    const dir = path.join(into, `${pkg.replace("/", "+")}@${ver}`);
    for (const f of fs.readdirSync(raw, { recursive: true }).map(String)) {
        const full = path.join(raw, f);
        if (!fs.statSync(full).isFile() || !(f.endsWith("js") || f.endsWith("json"))) continue;
        const dest = path.join(dir, f.slice(8));
        fs.mkdirSync(path.dirname(dest), { recursive: true });
        fs.copyFileSync(full, dest);
    }
    return dir;
}

function modulesInPseudoBundle(code, acorn, walk) {
    let n = -1;
    walk.simple(acorn.parse(code, { ecmaVersion: "latest" }), {
        CallExpression(c) {
            if (n < 0 && c.callee.name === "module" && c.arguments[0]?.type === "ArrayExpression") n = c.arguments[0].elements.length;
        },
    });
    return n;
}

describe("real packages: same files as the saved pseudo-bundles", { skip: NET ? false : "set ALETHEIA_NET_TESTS=1" }, () => {
    const cases = fs.existsSync(PSEUDO) ? fs.readdirSync(PSEUDO).filter((d) => !d.startsWith("_")).flatMap((d) => {
        const vers = fs.readdirSync(path.join(PSEUDO, d)).filter((f) => f.endsWith(".js.gz")).map((f) => f.slice(0, -6));
        vers.sort((a, b) => a.localeCompare(b, undefined, { numeric: true }));
        return vers.length ? [[d.replace("+", "/"), vers.at(-1)]] : [];
    }) : [];
    for (const [pkg, ver] of cases) {
        test(`${pkg}@${ver}`, async () => {
            const acorn = await import(path.join(ROOT, "node_modules/acorn/dist/acorn.mjs"));
            const walk = await import(path.join(ROOT, "node_modules/acorn-walk/dist/walk.mjs"));
            const { readDirOrFile } = await import(path.join(ROOT, "detection-methods/aletheia/aletheia-original-code/scripts/identification/aletheia-preprocessor.mjs"));
            const into = tmpdir();
            try {
                const dir = await mirrorVersion(pkg, ver, into);
                const saved = zlib.gunzipSync(fs.readFileSync(path.join(PSEUDO, pkg.replace("/", "+"), `${ver}.js.gz`))).toString();
                const ours = await aletheiaFiles(dir);
                assert.deepEqual(ours, await original(dir));
                assert.equal(ours.length, modulesInPseudoBundle(saved, acorn, walk), "files = modules in the indexed pseudo-bundle");
                assert.ok((await readDirOrFile(dir)).content === saved, "readDirOrFile() rebuilds the indexed pseudo-bundle");
            } finally {
                fs.rmSync(into, { recursive: true, force: true });
            }
        });
    }
});

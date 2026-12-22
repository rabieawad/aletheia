// Wraps the ORIGINAL detection-methods/aletheia/aletheia-original-code/scripts/bun-serve.mjs (the Bun.serve polyfill the original preprocessor uses
// under node). alias-loader.mjs redirects only aletheia-preprocessor.mjs's import of "../bun-serve.mjs" here.
//
// If ALETHEIA_PSEUDOBUNDLE_DIR is set, every pseudo-bundle the preprocessor returns (HTTP 200 on /preprocess) is
// also saved, gzipped, as <dir>/<pkg>/<version>.js.gz, where <pkg> is the name the indexer asked for ('/' is '+').
// The response itself is passed on unchanged, and a failure to save never fails the request.
// If ALETHEIA_SELECTION_DIR is set, every /preprocess request that does not answer 200 (the version cannot be
// indexed: e.g. a selected file that does not exist, a syntax error in rewriteImports, a crash) is written to
// <ALETHEIA_SELECTION_DIR>/<pkg>/<version>.error.json with the status and the error text the preprocessor returned.
// If fileSelector() itself crashed during this request, file-selector-capture.mjs has already written that record
// (stage "fileSelector", with the stack); the status is then added to it.
// Without the variables this module behaves exactly like the original.
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import original from "../../aletheia-original-code/scripts/bun-serve.mjs";
import { retire, writeAtomic } from "./file-selector-capture.mjs";

const dir = process.env.ALETHEIA_PSEUDOBUNDLE_DIR;
const selDir = process.env.ALETHEIA_SELECTION_DIR;
const SAFE = /^[A-Za-z0-9@+._~-]+$/;

function save(pkg, version, body) {
    if (!SAFE.test(pkg) || !SAFE.test(version) || pkg.startsWith(".") || version.startsWith(".")) return;
    const pkgDir = path.join(dir, pkg);
    const dest = path.join(pkgDir, `${version}.js.gz`);
    if (fs.existsSync(dest)) return;
    const code = JSON.parse(body); // the original responds with JSON.stringify(pseudoBundle)
    fs.mkdirSync(pkgDir, { recursive: true });
    const tmp = `${dest}.${process.pid}.part`;
    fs.writeFileSync(tmp, zlib.gzipSync(Buffer.from(code, "utf8")));
    fs.renameSync(tmp, dest);
}

function recordFailure(pkg, version, started, status, text) {
    const dest = path.join(selDir, pkg, `${version}.error.json`);
    let rec = null;
    try {
        const old = JSON.parse(fs.readFileSync(dest, "utf8"));
        if (old.stage === "fileSelector" && old.at >= started) rec = old; // written during this very request
    } catch { /* none */ }
    if (rec) {
        rec.status = status;
    } else {
        retire(dest);
        rec = { package: pkg, version, at: new Date().toISOString(), stage: "preprocess", status,
            error: String(text).slice(0, 4000) };
    }
    writeAtomic(dest, rec);
}

export default {
    serve(opts) {
        if (!dir && !selDir) return original.serve(opts);
        const inner = opts.fetch;
        return original.serve({
            ...opts,
            fetch: async (request, server) => {
                const started = new Date().toISOString();
                const response = await inner(request, server);
                if (response.status !== 200 && selDir) {
                    try {
                        const url = new URL(request.url);
                        const pkg = url.searchParams.get("pkg");
                        const version = url.searchParams.get("version");
                        if (url.pathname === "/preprocess" && pkg && version && SAFE.test(pkg) && SAFE.test(version)) {
                            recordFailure(pkg, version, started, response.status, await response.clone().text());
                        }
                    } catch (e) {
                        console.warn("failure not recorded:", request.url, e?.message ?? e);
                    }
                }
                if (response.status === 200 && dir) {
                    try {
                        const url = new URL(request.url);
                        const pkg = url.searchParams.get("pkg");
                        const version = url.searchParams.get("version");
                        if (url.pathname === "/preprocess" && pkg && version) {
                            save(pkg, version, await response.clone().text());
                        }
                    } catch (e) {
                        console.warn("pseudo-bundle not saved:", request.url, e?.message ?? e);
                    }
                }
                return response;
            },
        });
    },
};

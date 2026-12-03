// Wraps the ORIGINAL aletheia-code/scripts/bun-serve.mjs (the Bun.serve polyfill the original preprocessor uses
// under node). alias-loader.mjs redirects only aletheia-preprocessor.mjs's import of "../bun-serve.mjs" here.
//
// If ALETHEIA_PSEUDOBUNDLE_DIR is set, every pseudo-bundle the preprocessor returns (HTTP 200 on /preprocess) is
// also saved, gzipped, as <dir>/<pkg>/<version>.js.gz, where <pkg> is the name the indexer asked for ('/' is '+').
// The response itself is passed on unchanged, and a failure to save never fails the request.
// Without the variable this module behaves exactly like the original.
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import original from "../../aletheia-code/scripts/bun-serve.mjs";

const dir = process.env.ALETHEIA_PSEUDOBUNDLE_DIR;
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

export default {
    serve(opts) {
        if (!dir) return original.serve(opts);
        const inner = opts.fetch;
        return original.serve({
            ...opts,
            fetch: async (request, server) => {
                const response = await inner(request, server);
                if (response.status === 200) {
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

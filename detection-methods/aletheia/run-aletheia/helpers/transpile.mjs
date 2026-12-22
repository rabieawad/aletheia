// Optional (config: query_transpile). Applies the ORIGINAL swc transpilation (minify() exported by
// aletheia-preprocessor.mjs, used for the index side) to the query side too, as described in §3.2 of the
// paper (IR(s) = IR(min(s))). The published identify.mjs matches the untranspiled bundle instead.
//
// Usage: node transpile.mjs <in.json> <out.json>
//   in:  { "bundle": "<code>" | null, "packages": { "<pkg>": "<compartment code>" } }
//   out: same shape, transpiled. Compartments are wrapped as module(<code>) like the index side does,
//        so swc does not drop an effect-free top-level array.
import fs from "node:fs/promises";
import { minify } from "../../aletheia-original-code/scripts/identification/aletheia-preprocessor.mjs";

const input = JSON.parse(await fs.readFile(process.argv[2], "utf8"));
const out = { bundle: null, packages: {}, errors: {} };

async function safe(key, code) {
    try {
        return await minify(code);
    } catch (e) {
        out.errors[key] = `${e}`.slice(0, 300);
        return code; // same fallback as the original preprocessor
    }
}

if (input.bundle != null) out.bundle = await safe("bundle", input.bundle);
for (const [pkg, code] of Object.entries(input.packages ?? {})) {
    out.packages[pkg] = await safe(pkg, `module(${code})`);
}
await fs.writeFile(process.argv[3], JSON.stringify(out));
process.exit(0); // the imported module keeps no server open, but exit explicitly anyway

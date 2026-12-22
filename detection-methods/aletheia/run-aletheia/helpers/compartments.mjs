// Splits a bundle into per-npm-package compartments using the ORIGINAL bundler fingerprints
// and compartment extraction code (same dispatch as the original identify.mjs server).
//
// Usage: node compartments.mjs <bundle.js> <bundle.js.map|-> <out.json>
// Output: { bundlers: [...], bundler: "webpack"|..|null, packages: { "<npm name>": "<code>" } }
import fs from "node:fs/promises";

import identifyBundler from "../../aletheia-original-code/scripts/identification/identify_bundler.mjs";
import {
    extractGroupedNpmModules,
    identifyBrowserifyParcelCompartments,
    identifyEsbuildBunCompartments,
    identifyWebpackChunkCompartments,
    identifyWebpackCompartments,
} from "../../aletheia-original-code/scripts/identification/identify_compartments.mjs";

// Same table as in the original identify.mjs
const compartmentIdentification = {
    webpack: identifyWebpackCompartments,
    webpackChunk: identifyWebpackChunkCompartments,
    browserify: identifyBrowserifyParcelCompartments,
    bun: identifyEsbuildBunCompartments,
    esbuild: identifyEsbuildBunCompartments,
    parcel: identifyBrowserifyParcelCompartments,
};

const [bundlePath, mapPath, outPath] = process.argv.slice(2);
const source = await fs.readFile(bundlePath, { encoding: "utf8" });
const map = mapPath && mapPath !== "-" ? await fs.readFile(mapPath, { encoding: "utf8" }).catch(() => undefined) : undefined;

let result = { bundlers: [], bundler: null, packages: {}, error: null };
try {
    // Same selection logic as the original /identify/versions/compartments endpoint
    const detected = [...new Set(identifyBundler(source, map).map((b) => b[0]))];
    const bundlers = detected.filter((b) => compartmentIdentification[b]);
    result.bundlers = detected;
    if (bundlers.length > 0) {
        result.bundler = bundlers[0];
        const { modules } = compartmentIdentification[bundlers[0]](source, map);
        result.packages = extractGroupedNpmModules(modules);
    }
} catch (e) {
    result.error = `${e}`;
}
await fs.writeFile(outPath, JSON.stringify(result));

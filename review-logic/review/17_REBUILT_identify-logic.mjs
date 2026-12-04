// REBUILT — Aletheia detection logic for one bundle (the unpublished part of the authors' analysis server)
//
// What it does
//   For one bundle and its source map:
//   1. ground truth: package@version names from the pnpm paths in the source map;
//   2. with compartments: split the bundle into one piece per npm package and match each piece against
//      that package's index;
//      without compartments: match the whole bundle against the index of every ground-truth package;
//   3. return the similarity of every indexed version: {package: {version: {covered, leftTotal, rightTotal}}}.
//
// Why it had to be rebuilt
//   The published identify.mjs matches with the old Dolos-JS index format, but the authors built their index with
//   dolospy (notebooks: `python -m dolospy preindexer`), and the notebooks score dolospy's result fields
//   (covered, leftTotal, rightTotal). The version they ran was never published.
//
// Why it is faithful
//   - Steps 1 and 2 are the published server's steps, using the ORIGINAL functions (imported unchanged):
//     fetchPnpmVersions (copied verbatim, see below), bundler fingerprints, the bundler table, "first supported
//     bundler", compartment extraction. Without compartments, the packages are the ground-truth packages, as in
//     the published /identify/versions/no_compartments.
//   - Matching is the ORIGINAL dolospy (C++), see dolospy_matching.py.
//   - Scoring is not done here; the authors' notebooks do it (shared fingerprints / bundle fingerprints, paper §3).
//
// Our own decisions (not visible in any published code)
//   1. Results include groundTruth, because the notebooks read it from every result.
//   2. A result is marked noCompartments when no package compartment was found (the notebooks skip those in
//      compartment mode), and always without compartments.

import identifyBundler from "../../../aletheia-code/scripts/identification/identify_bundler.mjs";
import {
    extractGroupedNpmModules,
    identifyBrowserifyParcelCompartments,
    identifyEsbuildBunCompartments,
    identifyWebpackChunkCompartments,
    identifyWebpackCompartments,
} from "../../../aletheia-code/scripts/identification/identify_compartments.mjs";
import "../../../aletheia-code/scripts/identification/utils.mjs"; // ORIGINAL: adds String.prototype.rsplit

// Same table as in the published identify.mjs
const compartmentIdentification = {
    webpack: identifyWebpackCompartments,
    webpackChunk: identifyWebpackChunkCompartments,
    browserify: identifyBrowserifyParcelCompartments,
    bun: identifyEsbuildBunCompartments,
    esbuild: identifyEsbuildBunCompartments,
    parcel: identifyBrowserifyParcelCompartments,
};

// Copied from the published identify.mjs: package@version names from pnpm paths in the source map
function fetchPnpmVersions(rawMap) {
    let versions = [];
    try {
        const map = JSON.parse(rawMap);
        const pnpmMatcher = new RegExp(/\/.pnpm\/(?<version>[^\/]+@[^\/@]+)\/node_modules/);
        versions =
            map.sources
                ?.map((path) => pnpmMatcher.exec(path)?.groups.version)
                .filter((v) => !!v)
                .flatMap((v) => v.split("_"))
                .filter((v) => !!v)
                .map((p) => p.replace("+", "/")) ?? [];
    } catch (e) {
        // ignore
    }
    // Deduplicate
    return [...new Set(versions)];
}

// Split a bundle into {package name: code}, as the published /identify/versions/compartments endpoint does
function splitIntoCompartments(source, map) {
    const bundlers = [...new Set(identifyBundler(source, map).map((b) => b[0]))].filter(
        (b) => compartmentIdentification[b],
    );
    if (bundlers.length === 0) return {};
    const { modules } = compartmentIdentification[bundlers[0]](source, map);
    return extractGroupedNpmModules(modules);
}

/**
 * @param match  function that runs dolospy (dolospy_matching.py) and returns {similarities}
 */
export async function detectWithCompartments(source, map, match) {
    const groundTruth = fetchPnpmVersions(map);
    const compartments = splitIntoCompartments(source, map);
    const { similarities } = await match({ compartments });
    const result = { groundTruth, similarities };
    if (Object.keys(compartments).length === 0) result.noCompartments = true;
    return result;
}

export async function detectWithoutCompartments(source, map, match) {
    const groundTruth = fetchPnpmVersions(map);
    const packages = [...new Set(groundTruth.map((pkgVers) => pkgVers.rsplit("@", 1)[0]))];
    const { similarities } = await match({ bundle: source, packages });
    return { groundTruth, similarities, noCompartments: true };
}

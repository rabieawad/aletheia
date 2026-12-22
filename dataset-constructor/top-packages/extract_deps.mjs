// Reads a source map and prints the packages it references (ground truth).
//
// fetchPnpmVersions / fetchNpmLibraries are VERBATIM copies of the functions in the original
// detection-methods/aletheia/aletheia-original-code/scripts/identification/identify.mjs. They are not exported there, and importing
// identify.mjs would start its server, so they are duplicated here. `detection-methods/aletheia/run-aletheia/check_original_unchanged.py`
// checks that both bodies still appear unchanged in the original file.
//
// Usage: node extract_deps.mjs <bundle.js.map>
import fs from "node:fs/promises";

// --- BEGIN COPY fetchPnpmVersions ---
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
// --- END COPY fetchPnpmVersions ---

// --- BEGIN COPY fetchNpmLibraries ---
function fetchNpmLibraries(rawMap) {
    let libraries = [];
    try {
        const map = JSON.parse(rawMap);
        const nodeModulesMatcher = new RegExp(/\/node_modules\/(?<library>(@[^\/@]+\/)?[^\/@]+)/g);
        const findAllMatches = (haystack, pattern) => {
            pattern.lastIndex = 0;
            const m = [];
            do {
                m.push(pattern.exec(haystack)?.groups.library);
            } while (m[m.length - 1]);
            return m.slice(0, -1);
        };

        libraries = map.sources
            .map((path) => findAllMatches(path, nodeModulesMatcher))
            .flat()
            .filter((v) => !!v);
    } catch (e) {
        // ignore
    }
    // Deduplicate
    return [...new Set(libraries)];
}
// --- END COPY fetchNpmLibraries ---

const rawMap = await fs.readFile(process.argv[2], { encoding: "utf8" }).catch(() => "");
process.stdout.write(
    JSON.stringify({
        groundTruth: fetchPnpmVersions(rawMap),
        npmLibraries: fetchNpmLibraries(rawMap),
    }),
);

// Starts the ORIGINAL aletheia-preprocessor.mjs server unchanged.
//
// The original only starts its server when process.argv[1] contains "dolos-preprocessor.mjs"
// (its name before the rename). We set argv[1] accordingly and then import the original file.
// Run with: NODE_OPTIONS="--import <abs path>/alias-hook.mjs" NPM_DIR=... INDEX_DIR=... PORT=... node run-preprocessor.mjs
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const target = path.resolve(here, "../../aletheia-original-code/scripts/identification/aletheia-preprocessor.mjs");

process.argv[1] = target.replace("aletheia-preprocessor.mjs", "dolos-preprocessor.mjs");
await import(pathToFileURL(target).href);

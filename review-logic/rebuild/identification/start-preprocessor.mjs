// REBUILT (infrastructure only) — starts the ORIGINAL preprocessor server unchanged.
//
// The notebooks start it with `node identification/aletheia-preprocessor.mjs`, but the ORIGINAL file only starts
// its server when the script name contains "dolos-preprocessor.mjs" (its name before the rename), so that command
// does nothing. We set the script name the file checks for, then load the original file.
//
// Run: NPM_DIR=... INDEX_DIR=... PORT=55555 LOAD=0.5 \
//      NODE_OPTIONS="--import ./identification/preprocessor-fixes.mjs" node identification/start-preprocessor.mjs
const original = new URL("../../../aletheia-code/scripts/identification/aletheia-preprocessor.mjs", import.meta.url);

process.argv[1] = original.pathname.replace("aletheia-preprocessor.mjs", "dolos-preprocessor.mjs");
await import(original);

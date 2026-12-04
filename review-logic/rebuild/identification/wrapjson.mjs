// REBUILT — wrapJson(), which the ORIGINAL preprocessor calls but the published code never defines
//
// The ORIGINAL aletheia-preprocessor.mjs calls wrapJson() for every selected .json file of a package version.
// The function is defined nowhere in the published code, so every version whose file selection contains a .json
// file fails (about 1 in 5 versions, e.g. current react, zod, uuid). The paper reports results for such packages,
// so the authors had a definition; it was not published.
//
// Our definition (a guess): a JSON document is a valid JavaScript expression, so it is wrapped in parentheses.
// The file then becomes one expression inside the module array, and swc processes it like any other file.
globalThis.wrapJson = (content) => "(" + String(content).trim() + ")";

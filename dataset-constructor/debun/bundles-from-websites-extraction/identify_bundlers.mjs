// Which bundler made each file? Aletheia's ORIGINAL identifyBundler() (identify_bundler.mjs), without a source map.
// stdin: a JSON list of file paths; stdout: a JSON object {path: ["webpack", ...]} ([] = no bundler found).
import fs from "node:fs";
import identifyBundler from "../../../detection-methods/aletheia/aletheia-original-code/scripts/identification/identify_bundler.mjs";

const out = {};
for (const file of JSON.parse(fs.readFileSync(0, "utf8"))) {
  let found;
  try { found = identifyBundler(fs.readFileSync(file, "utf8"), null); } catch { found = []; }
  out[file] = [...new Set(found.map((b) => b[0]))];
}
console.log(JSON.stringify(out));

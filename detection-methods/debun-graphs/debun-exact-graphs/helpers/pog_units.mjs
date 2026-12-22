// DEBUN's property-order graph (POG) fingerprint of each of our function units, computed with DEBUN's own compiled
// code (upstream/debun/dist, ku-plrg/debun): function-collector (meriyah parse, nested functions stripped to empty
// bodies), pog-generator (extractPOG) and hash-function (generatePOGHash: rapidhash of the graph, node count).
//
// Our units already have every nested function's body replaced by ⟨fn⟩ (dataset-constructor/units/extract_units.mjs), which is
// what DEBUN's collector does (empty body), so "⟨fn⟩" -> "{}" gives DEBUN's view of the function. A unit is parsed
// as an expression "(...)"; method-shaped units ("name(a) {...}", "get x() {...}") inside an object literal; the
// outermost function (the LAST one DEBUN's collector records) is the unit.
//
// stdin: JSON lines {"id", "kind", "text", ...}; stdout: JSON lines {"id", "nodes", "hash"} (hash null if the unit
// is not a function or does not parse).   NODE_PATH=detection-methods/debun-graphs/debun-exact-graphs/install/node_modules node pog_units.mjs
import { createRequire } from "node:module";
import readline from "node:readline";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const dist = path.join(here, "../../debun-original-code/debun/dist/fingerprint-collector");
const extractFunctions = require(path.join(dist, "function-collector.js")).default;
const { extractPOG } = require(path.join(dist, "pog-generator.js"));
const { generatePOGHash } = require(path.join(dist, "hash-function.js"));

function pogOf(text) {
  const src = text.replaceAll("⟨fn⟩", "{}").replaceAll("⟨version⟩", "0");
  for (const wrap of [s => `(${s})`, s => `({${s}})`, s => `(class{${s}})`]) {
    let fns;
    try { fns = extractFunctions(wrap(src)); } catch { continue; }
    if (!fns.length) continue;
    const f = fns[fns.length - 1];
    const g = extractPOG(f.body);
    return generatePOGHash({ graph: g.nodes });
  }
  return null;
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
for await (const line of rl) {
  if (!line.trim()) continue;
  const r = JSON.parse(line);
  let out = { id: r.id, nodes: 0, hash: null };
  if (r.kind === "function" && typeof r.text === "string") {
    try {
      const h = pogOf(r.text);
      if (h) out = { id: r.id, nodes: h.nodes, hash: h.hash };
    } catch { /* unparsable: no fingerprint */ }
  }
  process.stdout.write(JSON.stringify(out) + "\n");
}

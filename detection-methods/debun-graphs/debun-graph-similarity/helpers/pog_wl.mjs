// Weisfeiler-Lehman (WL) features of DEBUN's property-order graph (POG) of each function unit.
// The graph is DEBUN's own (upstream/debun/dist: function-collector + extractPOG, exactly as pog_units.mjs); only
// the nodes reachable from the start node count (as DEBUN's hash). WL subtree features, following DEBUN's edges
// (successors, branch "then" and "else" kept apart):
//   round 0  label(n) = node type + its property operations in order ("_.x", "_.x = _")
//   round i  label(n) = hash(label(n), label(next))           block / start
//                       hash(label(n), label(then), label(else))   branch
// Feature vector = the count of every label over rounds 0..ROUNDS (the WL subtree feature map; similarity in
// detect.py: the normalised WL subtree kernel = cosine of these count vectors). Labels are 32-bit hashes of
// (round, label), written sorted WITH repeats (a label occurring 3 times is written 3 times).
//
// stdin: JSON lines {"id", "kind", "text"}; stdout: {"id", "nodes", "hash", "wl"?}: "wl" (sorted uint32 multiset) only
// for graphs with more than 6 nodes, and only the first time a graph hash occurs in this input (same hash = same graph).
//   NODE_PATH=detection-methods/debun-graphs/debun-exact-graphs/install/node_modules node pog_wl.mjs [rounds=3]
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
const ROUNDS = Number(process.argv[2] ?? 3);
const MIN_NODES = 6;

function h32(s) {            // FNV-1a, 32 bit
  let h = 0x811c9dc5;
  for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); }
  return h >>> 0;
}

function wl(graph) {
  const seen = new Set(), order = [], stack = [0];
  while (stack.length) {     // nodes reachable from start
    const id = stack.pop();
    if (id === undefined || seen.has(id) || !graph.has(id)) continue;
    seen.add(id); order.push(id);
    const n = graph.get(id);
    if (n.type === "branch") stack.push(n.else, n.then); else stack.push(n.next);
  }
  let lab = new Map();
  for (const id of order) {
    const n = graph.get(id);
    const ops = (n.op || []).map(o => (o.type === "property-update" ? `_.${o.value}=_` : `_.${o.value}`)).join(",");
    lab.set(id, h32(`${n.type}:${ops}`));
  }
  const feats = [];
  const add = (r, l) => feats.push(`${r}:${l}`);
  for (const id of order) add(0, lab.get(id));
  for (let r = 1; r <= ROUNDS; r++) {
    const nl = new Map();
    for (const id of order) {
      const n = graph.get(id);
      const s = n.type === "branch" ? `${lab.get(id)}|${lab.get(n.then) ?? "-"}|${lab.get(n.else) ?? "-"}`
                                    : `${lab.get(id)}|${lab.get(n.next) ?? "-"}`;
      nl.set(id, h32(s));
    }
    lab = nl;
    for (const id of order) add(r, lab.get(id));
  }
  return Uint32Array.from(feats.map(h32)).sort();
}

function pogOf(text) {
  const src = text.replaceAll("⟨fn⟩", "{}").replaceAll("⟨version⟩", "0");
  for (const wrap of [s => `(${s})`, s => `({${s}})`, s => `(class{${s}})`]) {
    let fns;
    try { fns = extractFunctions(wrap(src)); } catch { continue; }
    if (!fns.length) continue;
    const g = extractPOG(fns[fns.length - 1].body).nodes;
    return { g, ...generatePOGHash({ graph: g }) };
  }
  return null;
}

const done = new Set();
const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
for await (const line of rl) {
  if (!line.trim()) continue;
  const r = JSON.parse(line);
  let out = { id: r.id, nodes: 0, hash: null };
  if (r.kind === "function" && typeof r.text === "string") {
    try {
      const p = pogOf(r.text);
      if (p) {
        out = { id: r.id, nodes: p.nodes, hash: p.hash };
        if (p.nodes > MIN_NODES && !done.has(p.hash)) { done.add(p.hash); out.wl = Array.from(wl(p.g)); }
      }
    } catch { /* unparsable: no fingerprint */ }
  }
  process.stdout.write(JSON.stringify(out) + "\n");
}

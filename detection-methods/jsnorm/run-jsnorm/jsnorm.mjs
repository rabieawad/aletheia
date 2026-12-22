// JSNorm: bring a JavaScript function to one canonical shape, so that the same function minified by different tools
// (package side: swc compress, names kept; bundle side: the site's minifier, names mangled) gives the same text.
//
//   - nested functions folded by the unit extractor ("⟨fn⟩") become "{}"
//   - local names (variables, parameters, functions) -> v0, v1, ... in order of first occurrence; property names
//     (after "." / "?.") and object keys ("{a:" / ",a:") are kept, since minifiers do not mangle them
//   - global built-ins (Object, Error, document, ...) kept; "new" dropped before Error / Array / Object / ...
//   - a function's own name dropped; === / !== written as == / != (minifiers swap them when types are known)
//   - true / false -> !0 / !1, undefined -> void 0 (what minifiers write)
//   - strings re-quoted canonically ("..."), numbers written as their value (1e3 = 1000, .5 = 0.5)
//   - tokens joined by single spaces (whitespace and semicolon placement no longer matter)
//
// stdin: JSON lines {"id", "text"}; stdout: JSON lines {"id", "norm", "ntok"}.
// Usage: node detection-methods/jsnorm/run-jsnorm/jsnorm.mjs < units.jsonl > norm.jsonl
import { createRequire } from "node:module";
import readline from "node:readline";

const require = createRequire(import.meta.url);
const acorn = require("acorn");
const tt = acorn.tokTypes;
// global built-ins (not names libraries also use for locals, like self / document): never mangled by minifiers, so kept as they are (more information than a canonical name)
const GLOBALS = new Set(("Object Array Function String Number Boolean Symbol BigInt Math JSON Date RegExp Promise Map Set " +
  "WeakMap WeakSet Proxy Reflect Error TypeError RangeError SyntaxError ReferenceError EvalError URIError parseInt " +
  "parseFloat isNaN isFinite NaN Infinity encodeURIComponent decodeURIComponent encodeURI decodeURI").split(" "));
// "new" is dropped before these (swc and terser write Error(...) for new Error(...))
const NEW_OPTIONAL = new Set("Error TypeError RangeError SyntaxError ReferenceError EvalError URIError Array Object Function RegExp".split(" "));

// JSNORM_MASK_VERSIONS=1: strings that contain a version number ("3.0.0") become "<ver>" (leakage check: the
// version a library writes into its own code must not be what finds the version)
const MASK_VERSIONS = process.env.JSNORM_MASK_VERSIONS === "1";
const VERSION_RE = /\d+\.\d+(\.\d+)?/;
// JSNORM_LEVEL: "full" (default, everything below) or "raw" (tokens as written; a baseline)
const LEVEL = process.env.JSNORM_LEVEL || "full";

export function jsnorm(text) {
  const src = text.replaceAll("⟨fn⟩", "{}");
  const toks = [];
  try {
    for (const t of acorn.tokenizer(src, { ecmaVersion: "latest", allowHashBang: true, allowReturnOutsideFunction: true })) toks.push(t);
  } catch {
    // not tokenizable (rare): whitespace-collapsed text
    return { norm: src.replace(/\s+/g, " ").trim(), ntok: src.split(/\s+/).length };
  }
  // JSNORM_LEVEL=raw (baseline for comparison): rudimentary normalisation only, the tokens as written, joined by
  // single spaces (whitespace, comments and line breaks no longer matter; names, literals, operators unchanged)
  if (LEVEL === "raw") {
    const out = toks.map((t) => src.slice(t.start, t.end));
    return { norm: out.join(" "), ntok: out.length };
  }
  const names = new Map();
  const out = [];
  for (let i = 0; i < toks.length; i++) {
    const t = toks[i], prev = toks[i - 1], next = toks[i + 1];
    const ty = t.type;
    if (ty === tt._new && next && next.type === tt.name && NEW_OPTIONAL.has(next.value)) continue;
    // the function's own name (function f(...) / function* f(...)) is dropped: one tool keeps it, the other not
    if (ty === tt.name && prev && (prev.type === tt._function || (prev.type === tt.star && toks[i - 2]?.type === tt._function))
        && next && next.type === tt.parenL) continue;
    if (ty === tt.equality) { out.push(t.value.length === 3 ? t.value.slice(0, 2) : t.value); continue; }
    if (ty === tt.name) {
      const v = t.value;
      const isProp = prev && (prev.type === tt.dot || prev.type === tt.questionDot);
      const isKey = prev && (prev.type === tt.braceL || prev.type === tt.comma) && next && next.type === tt.colon;
      if (isProp || isKey) out.push(v);
      else if (v === "undefined") out.push("void", "0");
      else if (GLOBALS.has(v)) out.push(v);
      else {
        if (!names.has(v)) names.set(v, "v" + names.size);
        out.push(names.get(v));
      }
    } else if (ty === tt._true) out.push("!", "0");
    else if (ty === tt._false) out.push("!", "1");
    else if (ty === tt.string) out.push(MASK_VERSIONS && VERSION_RE.test(t.value) ? '"<ver>"' : JSON.stringify(t.value));
    else if (ty === tt.num) out.push(typeof t.value === "bigint" ? t.value + "n" : String(t.value));
    else if (ty === tt.regexp) out.push(src.slice(t.start, t.end));
    else if (ty === tt.template || ty === tt.invalidTemplate) out.push(JSON.stringify(t.value ?? ""));
    else if (ty.keyword) out.push(ty.keyword);
    else if (ty.label === "privateId") out.push("#" + t.value);
    else out.push(src.slice(t.start, t.end));
  }
  return { norm: out.join(" "), ntok: out.length };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
  for await (const line of rl) {
    if (!line.trim()) continue;
    const r = JSON.parse(line);
    process.stdout.write(JSON.stringify({ id: r.id, ...jsnorm(r.text ?? "") }) + "\n");
  }
}

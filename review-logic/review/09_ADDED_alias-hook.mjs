// Loaded with `--import` (via NODE_OPTIONS so forked worker processes inherit it).
import { register } from "node:module";

register("./alias-loader.mjs", import.meta.url);

// The ORIGINAL aletheia-preprocessor.mjs calls wrapJson() for every selected .json file, but wrapJson is not
// defined anywhere in the published code (since the first commit). Every package version whose file selection
// includes a JSON file (common: modern packages export "./package.json") then fails with
// "ReferenceError: wrapJson is not defined" and cannot be indexed. We provide the missing global instead of
// editing the original. A JSON document is a valid JavaScript expression, so it is returned parenthesised;
// swc re-prints the code afterwards. The authors' definition is unknown.
// Disable with ALETHEIA_DEFINE_WRAPJSON=0 to reproduce the published behaviour.
if (process.env.ALETHEIA_DEFINE_WRAPJSON !== "0" && typeof globalThis.wrapJson === "undefined") {
    globalThis.wrapJson = (content) => "(" + String(content).trim() + ")";
}

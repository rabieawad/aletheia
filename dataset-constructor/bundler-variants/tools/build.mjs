// Build one package directory (index.js + node_modules from pnpm) with one bundler variant -> <out>/bundle.js(.map)
//
//   node build.mjs <variant> <pkgdir> <outdir>
//
// Variants (all: one file, source map, browser target, every module of the package included):
//   webpack-orig     Aletheia's lab setting (generate_bundles.py): production, minified (terser), no export analysis,
//                    hence no scope hoisting
//   webpack-hoist    production with export analysis on: ModuleConcatenationPlugin (scope hoisting), minified
//   webpack-nomin    Aletheia's setting without minification
//   rollup-min       rollup (always scope hoists) + node-resolve + commonjs + json, IIFE, minified with terser
//   rollup-nomin     the same, not minified
//   esbuild-min      esbuild --bundle (scope hoisting for ESM), IIFE, minified (esbuild's own minifier)
//   esbuild-nomin    the same, not minified
//   webpack-aggressive  scope hoisting + tree shaking (as webpack-hoist), then terser at its most aggressive:
//                    3 compress passes, every unsafe* option, pure getters, top-level names mangled, properties
//                    starting with "_" mangled (private by convention), comments dropped, ES2020 output
// The entry is `import * as pkg0 from "<pkg>"; globalThis.__pkg0 = pkg0;` (generate_bundles.py's import, plus a use
// so that bundlers with tree shaking keep the package's exports).
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const [variant, pkgdir, outdir] = process.argv.slice(2).map((p, i) => (i ? path.resolve(p) : p));
fs.mkdirSync(outdir, { recursive: true });
const entry = path.join(pkgdir, "index.js");
const outfile = path.join(outdir, "bundle.js");
const ASSETS = [".css", ".scss", ".less", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".webp", ".woff", ".woff2",
  ".ttf", ".eot", ".otf", ".wasm", ".node", ".html", ".md", ".txt"];

async function webpackBuild(opt) {
  const webpack = require("webpack");
  const cfg = {
    context: pkgdir,
    entry: "./index.js",
    mode: "production",
    devtool: "source-map",
    target: "web",
    optimization: opt,
    output: { path: path.resolve(outdir), filename: "bundle.js" },
    module: { rules: [{ test: /\.(css|scss|less|png|jpe?g|gif|svg|ico|webp|woff2?|ttf|eot|otf|html|md|txt)$/i, type: "asset/source" }] },
    resolve: { fallback: Object.fromEntries(["fs", "path", "crypto", "stream", "os", "util", "buffer", "http", "https",
      "zlib", "url", "net", "tls", "child_process", "worker_threads", "vm", "assert", "events", "querystring",
      "string_decoder", "punycode", "process", "constants", "module", "perf_hooks", "readline", "dns", "dgram",
      "cluster", "tty", "v8", "async_hooks", "inspector", "http2", "timers"].map((m) => [m, false])) },
    resolveLoader: { modules: [path.join(path.dirname(new URL(import.meta.url).pathname), "node_modules")] },
    plugins: [new webpack.optimize.LimitChunkCountPlugin({ maxChunks: 1 })],
    performance: { hints: false },
  };
  await new Promise((res, rej) => webpack(cfg, (err, st) => {
    if (err) return rej(err);
    if (st.hasErrors()) return rej(new Error(st.toString({ all: false, errors: true }).slice(0, 2000)));
    res();
  }));
}

async function rollupBuild(minify) {
  const { rollup } = require("rollup");
  const resolve = require("@rollup/plugin-node-resolve").default;
  const commonjs = require("@rollup/plugin-commonjs").default;
  const json = require("@rollup/plugin-json").default;
  const terser = require("@rollup/plugin-terser").default;
  const assets = {
    name: "assets-as-empty",
    load(id) { return ASSETS.some((e) => id.toLowerCase().endsWith(e)) ? "export default '';" : null; },
  };
  const bundle = await rollup({
    input: entry,
    plugins: [assets, resolve({ browser: true, preferBuiltins: false }), json(), commonjs({ transformMixedEsModules: true })],
    onwarn() {},
    treeshake: true,
  });
  await bundle.write({ file: outfile, format: "iife", name: "__bundle", sourcemap: true, inlineDynamicImports: true,
    plugins: minify ? [terser()] : [] });
  await bundle.close();
}

async function esbuildBuild(minify) {
  const esbuild = require("esbuild");
  await esbuild.build({
    entryPoints: [entry], bundle: true, outfile, format: "iife", platform: "browser", sourcemap: true, minify,
    logLevel: "silent", loader: Object.fromEntries(ASSETS.map((e) => [e, "empty"])),
  });
}

try {
  switch (variant) {
    case "webpack-orig": await webpackBuild({ usedExports: false, providedExports: false, sideEffects: false, minimize: true, splitChunks: false, runtimeChunk: false }); break;
    case "webpack-hoist": await webpackBuild({ concatenateModules: true, usedExports: true, providedExports: true, sideEffects: true, minimize: true, splitChunks: false, runtimeChunk: false }); break;
    case "webpack-nomin": await webpackBuild({ usedExports: false, providedExports: false, sideEffects: false, minimize: false, splitChunks: false, runtimeChunk: false }); break;
    case "rollup-min": await rollupBuild(true); break;
    case "rollup-nomin": await rollupBuild(false); break;
    case "esbuild-min": await esbuildBuild(true); break;
    case "esbuild-nomin": await esbuildBuild(false); break;
    case "webpack-aggressive": {
      const TerserPlugin = createRequire(require.resolve("webpack"))("terser-webpack-plugin");
      await webpackBuild({ concatenateModules: true, usedExports: true, providedExports: true, sideEffects: true,
        innerGraph: true, mangleExports: "size", minimize: true, splitChunks: false, runtimeChunk: false,
        minimizer: [new TerserPlugin({ extractComments: false, terserOptions: {
          ecma: 2020, toplevel: true,
          compress: { passes: 3, unsafe: true, unsafe_arrows: true, unsafe_comps: true, unsafe_Function: true,
            unsafe_math: true, unsafe_methods: true, unsafe_proto: true, unsafe_regexp: true, unsafe_symbols: true,
            unsafe_undefined: true, pure_getters: true, hoist_funs: true, booleans_as_integers: true, toplevel: true },
          mangle: { toplevel: true, properties: { regex: /^_/ } },
          format: { comments: false } } })] });
      break;
    }
    default: throw new Error("unknown variant " + variant);
  }
  const map = path.join(outdir, "bundle.js.map");
  if (!fs.existsSync(map)) throw new Error("no source map written");
  console.log(JSON.stringify({ variant, ok: true, bytes: fs.statSync(outfile).size }));
} catch (e) {
  console.log(JSON.stringify({ variant, ok: false, error: String(e?.message ?? e).slice(0, 500) }));
  process.exitCode = 1;
}

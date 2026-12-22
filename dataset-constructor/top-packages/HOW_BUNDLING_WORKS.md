# How the lab bundles are built: our wrapper around the original code

`make_bundles.py` builds the lab bundles and their ground truth. It does no bundling itself: it runs the authors'
original code and only prepares its input and collects its output.

| File | Whose | What it does |
|---|---|---|
| `top-packages/generate_bundles.py` | **original**, byte-for-byte copy of `aletheia-original-code/scripts/generate_bundles.py` | installs a package with pnpm and bundles it with webpack: `bundle-0000.js` + its source map |
| `aletheia-original-code/scripts/identification/identify.mjs` | **original**, unchanged | holds `fetchPnpmVersions()` and `fetchNpmLibraries()`: read a source map, return the packages inside |
| `top-packages/extract_deps.mjs` | ours (a few lines) + **word-for-word copies** of those two functions | reads `bundle.js.map`, calls the two functions, prints `{groundTruth, npmLibraries}` |
| `top-packages/bin/pnpm` | ours (a few lines) | pins webpack to 5.99.5 (see below); every other pnpm call passes through |
| `top-packages/make_bundles.py` | ours | the wrapper below |

## What `make_bundles.py` does, per package

It reads the package list (`input_path`) and the output folder (`bundles_path`) from the Aletheia config.

**1. Prepare the input.** `generate_bundles.py` decides what to bundle from the folder names in `NPM_DIR`. So
`make_bundles.py` makes one empty folder `pkg@version` and points `NPM_DIR` at it.

**2. Run the original.** Inside `top-packages/` (where the copy is):

```bash
python generate_bundles.py -o <out> -1 -n 1 -p 1
```

`-1`: every package in `NPM_DIR` gets a bundle. `-n 1`: one bundle. `-p 1`: one package in it. pnpm install,
the webpack configuration and the build are all the authors' code.

**3. Collect the output.** The original writes `bundle-0000.js` and `bundle-0000.js.map`. They are moved to
`<bundles_path>/<pkg>@<version>/bundle.js` and `bundle.js.map`.

**4. Ground truth.** `node extract_deps.mjs bundle.js.map`. The authors' two functions find, in the source map's
file paths (`node_modules/.pnpm/jquery@4.1.0/node_modules/...`), every package and version that has code in the
bundle. The result is saved as `meta.json`:

```
groundTruth:  ["@accessible360/accessible-slick@1.0.1", "jquery@4.1.0"]
npmLibraries: [".pnpm", "@accessible360/accessible-slick", "jquery"]
```

Packages whose `meta.json` already exists are skipped, so the script can be rerun.

## The one change: webpack is pinned

The original installs the newest webpack. From webpack 5.104 on, the output uses method shorthand in the module
table, which Aletheia's own compartment detector rejects. `bin/pnpm`, put first on `PATH`, turns that one
`pnpm install -D webpack webpack-cli` into `webpack@5.99.5 webpack-cli@6.0.1` (config keys `webpack_version`,
`webpack_cli_version`).

## Why copies, and how they are kept honest

`identify.mjs` does not export the two functions, and importing it starts its server, so they are copied.
`generate_bundles.py` is copied whole, so this folder runs on its own.
`detection-methods/aletheia/run-aletheia/check_original_unchanged.py` checks that both functions still appear
unchanged in the original file, that `generate_bundles.py` is byte-for-byte the original, and that every original
file matches its recorded checksum.

## Checked

Five real bundles rebuilt with `make_bundles.py` (`bootstrap`, `swiper`, `hls.js`, `@splidejs/splide`,
`@glidejs/glide`) are byte-for-byte identical to the dataset's `bundle.js`, `bundle.js.map` and `meta.json`.
A rebuild can differ only where npm has published newer dependency versions since (pnpm takes the newest one the
version range allows): `@floating-ui/dom` now pulls `@floating-ui/core` 1.8.1 instead of 1.8.0.

## Who reads `meta.json` next

`download_versions.py` (which packages to download), `index_top50.py --from-bundles` (which to index),
and Aletheia's detect and evaluate (the true versions to score against). All four read it with the same
function, `truth_pairs()`, which splits `name@version` as the authors' `parse_pnpm_names()` does.

`archive/make_bundle__archive.py` is the earlier, larger wrapper (it also imports existing bundles and resolves "latest"). It is
kept because the bundler-variant experiment scripts still call it.

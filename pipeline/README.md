# Aletheia pipeline

A runnable pipeline around the **original** Aletheia code (Swierzy et al.). The original files in `aletheia-code/`
are never modified: `python pipeline/run.py verify` checks them against `pipeline/ORIGINALS.sha256`.

```
input (npm packages or existing bundles)
  → bundle      original generate_bundles.py (webpack, source maps)
  → deps        ground truth from the source map (pnpm paths)
  → index       original local_version_fetcher.py → npm_mirror.py → aletheia-preprocessor.mjs → dolospy preindexer
  → detect      original bundler fingerprints + compartment splitting, dolospy matching, both modes
  → evaluate    real_version_detection() executed from the original real-aletheia.ipynb
```

## Install

```bash
python3 -m venv .venv && source .venv/bin/activate      # recommended
bash pipeline/setup/install.sh
```
It installs tree-sitter, tree-sitter-javascript and Boost headers into `./.deps`, builds dolospy from a copy of
`aletheia-code/dolospy`, installs the Node dependencies of the original scripts at the project root, writes
`pipeline/config.yaml` and runs `verify`. It needs git, curl, cmake ≥ 3.25, a C++23 compiler (g++ ≥ 13),
Python ≥ 3.10, Node ≥ 20 and pnpm. No root is needed (works on Marvin after loading GCC/CMake/Node modules).

## Run

**UI**
```bash
streamlit run pipeline/ui/app.py -- --config pipeline/config.yaml
# on a cluster: ssh -L 8501:localhost:8501 <node>, then open http://localhost:8501
```
Tabs: Input (package list or bundle folder) · Run (batch, stream, stop, live log) · Results (per package,
similarity per version) · Metrics (Table 2 numbers, CSV/JSON export) · Storage (index/bundle/scratch sizes).

**CLI**
```bash
python pipeline/run.py batch  --config pipeline/config.yaml                  # all steps
python pipeline/run.py batch  --config pipeline/config.yaml --steps detect,evaluate --force-detect
python pipeline/run.py stream --config pipeline/config.yaml                  # resumable
python pipeline/run.py stop   --config pipeline/config.yaml                  # halts after the current bundle
python pipeline/run.py evaluate --config pipeline/config.yaml
```

### Batch vs. stream
- **batch**: each step over all inputs, then the next. Indexes the union of all dependencies once.
- **stream**: one input at a time through every step. After each bundle, all scratch data is deleted
  (downloaded package sources, seeds, the pnpm store, compartment code). Kept: `bundles/<id>/bundle.js`,
  `bundle.js.map`, `meta.json`, `fingerprints.json`, `result.<mode>.json`, and the shared `index/`.
  The index grows over the stream: packages indexed for earlier bundles are reused. A package is re-indexed
  only when a bundle needs a version its index lacks. Progress is logged to `work/stream.jsonl`, and a
  restart continues where it stopped.

Both run **compartments** and **no-compartments** detection by default (`modes` in the config).
Both modes use the same index; only the query differs: one compartment per package vs. the whole bundle.

### Inputs
- `input_type: packages`: a text file, one `name` (latest) or `name@x.y.z` per line (the paper's lab setting).
- `input_type: bundles`: a folder of existing `*.js` with `<file>.js.map`. The originals are copied, never
  changed. Without a source map, Aletheia cannot tell which packages to check, so nothing is detected,
  as in the paper.

### Output (`work/`)
```
bundles/<id>/      bundle.js, bundle.js.map, meta.json, fingerprints.json, result.compartments.json, result.no-compartments.json
index/             <pkg>.index.json (dolospy format, all versions), _manifest.json
results/           metrics.json, detections.csv (one row per package instance and mode, for comparison with other tools)
logs/              pipeline.log, preprocessor.log
```
`result.*.json` uses the result format the original notebooks read: `groundTruth`,
`similarities[pkg][version] = {covered, leftTotal, rightTotal}`, and `noCompartments`.

## What is original and what is added

| Part | Source |
|---|---|
| Bundling, version fetching, npm mirror, file selection, swc preprocessing, bundler fingerprints, compartment splitting, dolospy indexing/matching, metric code | **original, unchanged** |
| `js/compartments.mjs` | imports the original modules; same dispatch as `identify.mjs` |
| `js/extract_deps.mjs` | verbatim copy of two non-exported functions from `identify.mjs` (checked by `verify`) |
| `js/run-preprocessor.mjs`, `js/alias-*.mjs` | start the original preprocessor despite its stale `dolos-preprocessor.mjs` name (no file added to the original folder) |
| `aletheia_pipeline/detect.py` | **new (thin glue)**: implements the matching step described in §3 with dolospy's `matchExternal`/`matchTokens`, writing the notebooks' result format |
| `aletheia_pipeline/evaluate.py` | executes the original notebook functions; adds "correct & unique" and "mean tied versions" |
| `bin/pnpm`, `py/run_with_registry.py` | runtime shims (webpack version pin, registry host) |

## Deviations and caveats (read before reporting numbers)

1. **Detection follows the paper's description (§3), using the authors' components.** dolospy builds the index
   and does the matching (`matchExternal`/`matchTokens`, score = shared fingerprints / query fingerprints). The
   top-scoring versions are kept, as in the notebooks. Only the code connecting these steps (about 60 lines in
   `detect.py`) was unpublished and written here. The open points are the ones the paper leaves unspecified:
   see 3 and 5.
2. **`webpack_version` is pinned to 5.99.5.** The original installs whatever webpack is newest, so the version
   depends on when it ran. The notebook timestamps show the lab evaluation ran on 2025-04-11..14, after the
   Nov–Dec 2024 crawl, so the bundles were built with 5.97.1, 5.98.0 or 5.99.0–5.99.5. 5.98.0 through 5.99.5
   produce byte-identical bundles. 5.97.1 orders modules differently: 82–88% of the fingerprints are
   unchanged on axios/semver. If in doubt, run both. From 5.104 (Dec 2025), webpack writes module tables in
   method syntax, which the original compartment detector rejects, so `latest` breaks compartment mode. The
   same applies to your own bundles built with webpack ≥ 5.104.
3. **`query_transpile` (default false).** The paper (§3.2) runs swc over both sides; the published code only
   runs it over the package side. On axios 1.6.0 the score of the true version rose from 0.035 to 0.21 with it
   on. Report which setting you used; changing it needs `--force-detect`.
4. **Ties count as correct** in the original metric (the true version is among the top-scoring ones). Tiny
   packages, smaller than one k-gram window, tie across many versions. Check "correct & unique" and
   "mean tied versions".
5. **Index contents depend on the tree-sitter grammar version** (token IDs). Do not mix indexes built with
   different dolospy builds; `install.sh` pins tree-sitter v0.24.7 and tree-sitter-javascript v0.23.1.
   The authors' versions are unknown.
6. **`define_wrapjson` (default true).** The published `aletheia-preprocessor.mjs` calls `wrapJson()` for every
   selected `.json` file, but that function is defined nowhere in the published code. Modern packages that export
   `./package.json` (current react, zod, uuid, …) then fail with `ReferenceError` and cannot be indexed. On the
   top-70 run, 1,577 of 7,175 versions failed this way and about 40% of package instances were silently skipped
   by the evaluation. `pipeline/js/alias-hook.mjs` supplies the function (JSON wrapped in parentheses; the
   authors' definition is unknown). Set false to reproduce the published behaviour.
7. `generate_bundles.py` uses fixed paths in `/tmp` (metadata CSV, pnpm store), so do not run two pipelines
   on the same machine at the same time.
8. Indexing downloads **all** plain `x.y.z` versions of every dependency, as in the paper. That is the slow
   part. `max_versions_per_package` can cap it, but then results are no longer comparable to the paper.

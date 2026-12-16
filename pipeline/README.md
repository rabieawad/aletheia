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
units/             <pkg>.units.jsonl, <pkg>.summary.json (extension: embedding units, see below)
bundle-units/      <id>.bundle.jsonl, <id>.originals.jsonl, <id>.summary.json (extension: bundle units)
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
| `js/extract_units.mjs`, `js/extract_units_aletheia.mjs`, `js/extract_bundle_units.mjs`, `aletheia_pipeline/units.py` | **extension, not Aletheia**: embedding units per package (below). Reads the downloaded package files only; the index and results are unchanged |

## Extension: embedding units per package

While indexing (`extract_units: true`, default), after the original `npm_mirror.py` has downloaded every version
of a package and before the download is deleted, `js/extract_units.mjs` writes `work/units/<pkg>.units.jsonl`:
one line per **unique** unit of that package (exact string match after normalisation), with every place it occurs.

| kind | what | id prefix |
|---|---|---|
| `function` | every function, inner functions included, as its own unit; inner function bodies inside it are `⟨fn⟩` | `f` |
| `object` / `array` | top-level object / array literals (default options, selectors, tag lists) | `o` / `a` |
| `regex` | top-level regular expressions | `r` |
| `class` | top-level class outlines: name, fields, method names and parameters, bodies `⟨fn⟩` | `c` |
| `exports` | export lists (`export { … }`, `module.exports = { … }`) | `e` |

```json
{"id": "f244d3302d4b214ea98df", "kind": "function", "name": "invokeResolver", "text": "…", "bytes": 210,
 "versions": ["0.1.0", "…"], "where": [["0.1.0", "dist/axios.amd.js", 680, "/#/#~11/invokeResolver", "f56acbbe…"], …]}
```
- `id` = kind letter + 20 hex chars of sha256(text): key an embedding by it to trace it back.
- `where` = every occurrence: `[version, file, line, path of enclosing functions, parent unit id]`.
- Normalisation: comments, blank lines, trailing spaces and shared indentation removed; the package's own version
  string literal replaced by `"⟨version⟩"` (no version signal).
- Files: the readable code of each version: `src/`, else `lib/`, else `esm/`, else non-minified `.js` outside
  `dist/` (`dist/` only if nothing else); tests, examples, docs, locales, coverage and build-config files skipped.
  Only `.js` files exist in the mirror (the original `npm_mirror.py` keeps `*.js` / `*.json`).

**Variant with Aletheia's file selection: `js/extract_units_aletheia.mjs`.** The same units, ids and output
format, but from exactly the files Aletheia packs into its pseudo-bundle: it calls the ORIGINAL `fileSelector()`
of `aletheia-code/scripts/file-selector.mjs` (unpkg/jsdelivr > browser > exports > main/module/index, then every
relative import followed; not re-implemented). A selected `.json` file is read as `module.exports = <json>`. Why:
on 17 bundled packages, the readable-code selection above covered 40% of the bundled code (webpack mostly bundles
the built `dist/` entry), Aletheia's selection 67%, both together 83%. Same CLI as `extract_units.mjs`:
`node pipeline/js/extract_units_aletheia.mjs --mirror <NPM_DIR> --out <dir> --packages <json> [--versions <json>]`
(write to a different `--out` than `work/units/`). Tests, `pipeline/js/test/extract_units_aletheia.test.mjs`:
```bash
node --test pipeline/js/test/*.test.mjs                          # fixtures, one per fileSelector() branch
ALETHEIA_NET_TESTS=1 node --test pipeline/js/test/*.test.mjs     # + every package with a saved pseudo-bundle:
#   rebuilt like npm_mirror.py, the selected files = the modules of the indexed pseudo-bundle, and readDirOrFile()
#   rebuilds that pseudo-bundle byte for byte
```

**Default since 2026-12-12: `units_files: preprocessor`, the preprocessor's own selection, recorded.**
`fileSelector()` is not deterministic (the order in which it reads a version's `package.json` files depends on
timing, and decides the "main" one on ties), so calling it a second time in the unit extractor could pick other
files than the ones that were fingerprinted (htm, tippy.js, ...: fingerprints but no units). Now nothing selects
twice:
- While indexing, `js/alias-loader.mjs` redirects the preprocessor's import of `../file-selector.mjs` to
  `js/file-selector-capture.mjs`, which calls the ORIGINAL `fileSelector()`, passes its result on unchanged and
  writes it down (`record_file_selection: true`, the default):
  `work/selected-files/<pkg>/<version>.json` = `{package, version, selected_at, fallback, files: [{path, exists,
  bytes, sha256}]}`, paths relative to the version folder, in pseudo-bundle order. If a package is indexed again
  and a version's selection differs, the old record is kept as `<version>.replaced-<time>.json`.
- After dolospy has indexed the packages (before the staging folder is deleted), the units are extracted from
  exactly those files, only for the versions that are in the index (`extract_units_aletheia.mjs --selection
  work/selected-files`). Every file's sha256 is checked against the record; a version without a record, or with a
  file that differs, gets no units (`versionsWithoutSelection`, `versionsSelectionMismatch` in the package's
  `.summary.json`). Fingerprints and units therefore cover the same versions and the same bytes.
- **Failures are recorded too.** If `fileSelector()` throws, `file-selector-capture.mjs` writes
  `work/selected-files/<pkg>/<version>.error.json` (`stage: "fileSelector"`, the error and its stack) and rethrows.
  If the selection worked but the pseudo-bundle could not be built (e.g. a selected file that does not exist),
  `bun-serve-capture.mjs` writes the same file with `stage: "preprocess"`, the HTTP status and the preprocessor's
  error text. Before, such a version was only a stack trace in `logs/preprocessor.log` and a "Preprocessor
  returned error" line from dolospy. After every indexing run the pipeline writes
  `work/selected-files/failures.csv` (package, version, stage, status, error) and `report.md` (counts per stage and
  per error), so a later variation of the file selector can be run on exactly those versions.
- The `units` backfill command uses the records too (it downloads the versions again and checks the sha256), so it
  only works for versions indexed with recording on. Projects indexed before (top-50) have no records: use
  `units_files: aletheia` for them (their configs say so).

For packages indexed before this existed: `python pipeline/run.py units --config <config>` downloads them again
(original version fetcher and npm mirror, limited to the versions in the index) into a temporary folder, a few
packages at a time, extracts their units and deletes the download.

**Bundles (query side).** While detecting, `js/extract_bundle_units.mjs` writes the same units for each bundle
(`python pipeline/run.py bundle-units --config <config>` for bundles detected earlier):
- `work/bundle-units/<id>.bundle.jsonl`: EVERY unit of the minified bundle, one line per occurrence, in file
  order, no deduplication (functions, object/array literals, regexes, class outlines, export lists), same
  normalisation as the package side (any version-like string literal becomes `"⟨version⟩"`). "Top level" = the
  program and the bodies of every wrapper and module factory (IIFE/UMD, `define`/`ace.define` factories, webpack
  module functions); minified `var a=…,b=…` and comma sequences are split into one part each. Export lists also
  include the bundlers' forms (webpack `n.d(t,{…})`, esbuild `__export`, `e.exports={…}`). Each line:
  `{id: "<bundle>#<n>", kind, index, name, text, bytes, textId (the id a package unit with this text has), line,
  column, path, parent, source: {source, package, version, file, line}, original: {id, inPackageUnits,
  inPackageVersion}}`, ground truth from the source map.
- `work/bundle-units/<id>.summary.json`: counts per kind and the bundle's `groundTruth` (package@version list).
- `work/bundle-units/<id>.originals.jsonl`: for each bundle unit, its **original** unit: the same function or
  literal in the source file the bundler consumed (the map's `sourcesContent`), extracted exactly like the
  package units. `original` in the occurrence is its id; `inPackageVersion` says whether that text is also in
  the package units of that version (it is not when the bundler used e.g. `dist/` and the package side `src/`).

- `work/units-min/`, `work/bundle-units-min/`: minified copies of the files above (`js/minify_units.mjs`, same
  swc settings as Aletheia's index), for embedding less text. See `embeddings/README.md`.

**Current unit data (2026-12-10):** the units of the first round (our own "readable" file selection: `work/units/`,
`work/units-min/`, `embed_input_min/`) were deleted. The units made with Aletheia's file selection (all rounds,
completed index) are unified in `work/dataset/`: `before-min/{packages,bundles}/` and `after-min/{packages,bundles}/`
(see `work/dataset/README.md`). With `units_files: aletheia`, the `units` and `bundle-units` commands write to
`work/dataset/before-min/`.

### Download, retry, repair (`download`) and the three ways to get the files (`units --mode`)

The `units` backfill used to download with the original `npm_mirror.py`, which **silently drops** a version when
npm answers with an error (e.g. 429 too many requests) or the connection breaks, and deletes its mirror afterwards.
In the first re-extraction with Aletheia's file selection this lost 727 of the 32,930 indexed versions (e.g.
`bitmovin-player` 335 of 455, `mermaid` 100 of 183, `jquery-ui` 2 of 11), and nothing reported it.
`aletheia_pipeline/download.py` downloads the same files, but resumably, with retries and repair:

```bash
python pipeline/run.py download --config projects/top-50/config.yaml               # every indexed version, kept
python pipeline/run.py download --config ... --packages mermaid,htm --workers 8     # some packages
python pipeline/run.py download --config ... --repair local                         # check folders, fix damaged
python pipeline/run.py download --config ... --repair online                        # compare with npm, fix
python pipeline/run.py download --config ... --report-only                          # only the report
python pipeline/run.py units --config ... --units-files aletheia --mode download --force   # download all, then extract
python pipeline/run.py units --config ... --units-files aletheia --mode stream --force     # per batch, deleted after
python pipeline/run.py units --config ... --units-files aletheia --mode original --force   # Aletheia's npm_mirror.py
python pipeline/run.py units --config ... --units-files aletheia --mirror DIR --force      # extract only
```

- **metadata**: each package's registry document (versions, tarball URLs, hashes) is saved to
  `work/download/meta/<pkg>.json.gz` (`--refresh-meta`: fetch again). Failed fetches are retried in later rounds.
- **versions**: those in Aletheia's index (`index/_manifest.json`); `--all-versions`: every plain version npm has.
- **download**: checked against npm's sha512 / sha1, unpacked exactly like `npm_mirror.py` (names ending in `js` /
  `json`, `package/` stripped; tested to give the same files as the original) into
  `work/download/mirror/<pkg>@<version>/`, atomically. Each version's files and sha256 go to
  `work/download/manifests/<pkg>@<version>.json`.
- **retries**: every request is retried at once a few times (429 / 5xx / broken connection, honouring
  `Retry-After`); what still failed is retried **later in the same run**, in up to `--passes` rounds (default 3)
  with growing pauses.
- **progress**: every attempt is appended at once to `work/download/state.jsonl`. Stop it any time (Ctrl-C,
  crash, reboot) and run the same command again: it skips what is done and retries what is missing.
- **what was NOT downloaded**: `work/download/missing.txt` (one `package@version reason` per line) and
  `report.md` / `report.json` (per package: wanted, downloaded, missing with reasons), after every run; exit code
  1 while anything is missing. The next run retries all of it, except what npm does not have (404, version not in
  the registry); `--retry-all` tries those too.
- **repair**: `--repair local` checks every finished folder against its manifest without network (changed,
  missing or extra file, deleted folder) and downloads the damaged ones again; `--repair online` downloads every
  finished version again, compares, replaces what differs and writes missing manifests (a version it cannot
  download stays as it is). A folder that was unpacked but not recorded (a stop at that moment) is redone. The
  result is in `work/download/repair.json` and in the report.
- **units modes**: `download` (default) downloads everything first into `work/download` and keeps it, then
  extracts; `stream` downloads one batch of packages at a time into `work/tmp`, extracts and deletes it (what was
  not downloaded: `work/download-stream/missing.txt`); `original` is the old behaviour with Aletheia's own scripts.
- Tests: `.venv/bin/python -m unittest discover -s pipeline/tests -v` (`ALETHEIA_NET_TESTS=1`: also a real npm
  download compared with the original `npm_mirror.py`).

### Downloads inside the Aletheia workflow (`batch` / `stream`, index step)

By default the index step does what Aletheia does: `local_version_fetcher.py` lists the versions, `npm_mirror.py`
downloads them into `work/tmp/staging`, and the folder is deleted after indexing. These config keys (or the flags,
for one run) switch it to the persistent mirror above and control what is kept:

| Config key | Flag | Values (default first) | Effect |
|---|---|---|---|
| `download_source` | `--download-source` | `original`, `mirror` | `mirror`: download.py into `<download_dir>/mirror` (resumable, retried, `missing.txt`); versions already there are not downloaded again; staging gets hard links to them |
| `download_dir` | `--download-dir` | `<work_dir>/download` | where the mirror, manifests, state and report live (shared by `download`, `units`, `complete-index`) |
| `redownload` | `--redownload` | `none`, `local`, `online` | before downloading what is missing: reuse / re-download damaged folders (manifest check) / re-download everything and replace what differs |
| `download_workers` | `--workers` | `8` | tarballs at the same time |
| `keep_downloads` | `--[no-]keep-downloads` | `true` | `false`: delete a package's versions from the mirror once it is indexed (downloaded again if a later run needs them) |
| `keep_mirror` | `--[no-]keep-mirror` | `false` | keep `work/tmp/staging` after indexing |
| `extract_units` | `--[no-]units` | `true` | extract embedding units while indexing / detecting |
| `units_overwrite` | `--overwrite-units` / `--keep-units` | `false` | `false`: a package that already has a units file keeps it; `true`: extracted again (also for `units`, like `--force`) |

```bash
python pipeline/run.py batch --config projects/top-50/config.yaml --download-source mirror              # reuse + keep
python pipeline/run.py batch --config ... --download-source mirror --redownload local                   # fix damaged first
python pipeline/run.py batch --config ... --download-source mirror --redownload online --overwrite-units  # fresh files + units
python pipeline/run.py stream --config ... --download-source mirror --no-keep-downloads --no-units      # nothing kept
```

The `mirror` source gives the same index as `npm_mirror.py` (checked on `is-number`, 15 versions: identical index
file and units), except that versions `npm_mirror.py` would drop silently are retried and listed in `missing.txt`.
The project configs keep `download_source: original`, so earlier results are unchanged.

## Deviations and caveats (read before reporting numbers)

1. **Detection follows the paper's description (§3), using the authors' components.** dolospy builds the index
   and does the matching (`matchExternal`/`matchTokens`, score = shared fingerprints / query fingerprints). The
   top-scoring versions are kept, as in the notebooks. The authors' drivers (`aletheia_speed_eval*.py`) are
   published and were the scripts actually run, but the `identify.mjs` version they queried is not (CODE_MAP.md
   item 1), so the code connecting these steps (about 60 lines in `detect.py`) was written here. The open points are the ones the paper leaves unspecified:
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

# Running Aletheia

Our scripts that run the **original** Aletheia code (Swierzy et al., in `../aletheia-original-code/`) on our datasets, one step
at a time. The authors' code is never modified: `check_original_unchanged.py` checks every file of it against
`original-files.sha256`. These scripts only call it in the right order and handle the plumbing (downloads, paths,
saving and resuming).

| File / folder | What it does |
|---|---|
| `index-builders/` | **step 1:** build the fingerprint indexes: `index_top50.py` (top-50) and `index_debun_npm.py`, `index_debun_custom.py` (the parts of the DEBUN index). See [`index-builders/README.md`](index-builders/README.md) |
| `detect.py` | **step 2:** match each bundle against the fingerprints, with and without compartments |
| `evaluate.py` | **step 3:** score the answers with `real_version_detection()`, run from the authors' notebook `real-aletheia.ipynb` |
| `detect_sites.py` | DEBUN: steps 2 and 3 on the 139 crawled website files of the clean ground truth (no compartments: the files have no source maps), against the DEBUN index; -> `results/debun/work-detect/` |
| `check_original_unchanged.py` | checks `../aletheia-original-code/` is byte-identical to the original, and that everything needed is installed |
| `rebuild_pseudobundles.py` | rebuilds the pseudo-bundles (the code that was fingerprinted) of an index |
| `config.example.yaml` | template of a run's settings; the real ones are in `detection-methods/aletheia/configs/<dataset>/aletheia*.yaml` |
| `aletheia_runner/` | the internals of the step scripts (settings, indexing, detection, evaluation, merging indexes) |
| `helpers/` | small programs that run the authors' JavaScript and Python scripts and record what they did (file selection, pseudo-bundles) |
| `install/install.sh` | installs everything Aletheia needs (tree-sitter, Boost, dolospy, Node packages) |
| `tests/` | unit tests |

Building the datasets (top packages, lab bundles, ground truth, downloads, units, DEBUN) is not here: it is in
[`dataset-constructor/`](../../../dataset-constructor/README.md), and the data it makes is in `dataset/`.

```
step 1  index      original local_version_fetcher.py -> versions from the downloaded mirror -> aletheia-preprocessor.mjs -> dolospy preindexer
step 2  detect     original bundler fingerprints + compartment splitting, dolospy matching, both modes
step 3  evaluate   real_version_detection() executed from the original real-aletheia.ipynb
```

## Install

**Python environment.** Creates the project's Python environment and switches it on.

```bash
python3 -m venv .venv && source .venv/bin/activate
```

**Install.** Builds what Aletheia needs into `.deps/` (no root rights needed).

```bash
bash detection-methods/aletheia/run-aletheia/install/install.sh
```

It installs tree-sitter, tree-sitter-javascript and Boost headers into `./.deps`, builds dolospy from a copy of
`detection-methods/aletheia/aletheia-original-code/dolospy`, installs the Node dependencies of the original scripts at the project root, writes
`detection-methods/aletheia/run-aletheia/config.yaml` and runs `check_original_unchanged.py`. It needs git, curl, cmake >= 3.25, a C++23 compiler (g++ >= 13),
Python >= 3.10, Node >= 20 and pnpm. No root is needed (works on Marvin after loading GCC/CMake/Node modules).

## Run

All step scripts take the same config (`config.example.yaml`; one per run in [`../configs/`](../configs/README.md)):

| Config | Run |
|---|---|
| `detection-methods/aletheia/configs/top-50/aletheia.yaml` | top-50 lab bundles, the index with all 33,855 versions (the standard) |
| `detection-methods/aletheia/configs/debun/aletheia.yaml` | DEBUN, the 25 npm packages (the variants are made by `dataset-constructor/debun/`) |
| `detection-methods/aletheia/configs/top-50/aletheia-<variant>.yaml` | the 7 bundler variants: same index, bundles from `dataset/top-50/bundles-bundler-variants/<variant>/` |

**Check.** The authors' code is byte-identical to the original; the copied functions match; Node, pnpm and dolospy are found.

```bash
python detection-methods/aletheia/run-aletheia/check_original_unchanged.py \
    --config C
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--record` | optional: write the checksums again (only after a deliberate change) |

**1. Index.** Fingerprints package versions. It never downloads: the versions come from the folder in the config's `mirror_dir` (made by `dataset-constructor/top-packages/download_versions.py`).

```bash
python detection-methods/aletheia/run-aletheia/index-builders/index_top50.py \
    --config C \
    --from-bundles
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--from-bundles` | every package the bundles contain (in compartments mode also the packages found in them) |
| `--packages react,axios` | instead: only these packages, every version |
| `--mirror DIR` | optional: take the versions from this folder instead of the config's `mirror_dir` |
| `--complete` | instead: only add the versions in `--mirror` that the index lacks, into a copy of the index |
| `--index-out DIR` | with `--complete`: where the copy goes (default `<work>/index-complete`) |
| `--dry-run` | with `--complete`: only list what would be added |
| `--batch 8, --chunk N` | with `--complete`: packages / versions per dolospy run |

**2. Detect.** Matches every bundle against the index, in both of Aletheia's modes (compartments: per package; no-compartments: the whole bundle).

```bash
python detection-methods/aletheia/run-aletheia/detect.py \
    --config C
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--bundles id,id` | optional: only these bundles (default all) |
| `--force` | optional: detect again even if results exist |

**3. Evaluate.** Scores with the authors' `real_version_detection()`; the table is printed and saved in the config's `results_path`.

```bash
python detection-methods/aletheia/run-aletheia/evaluate.py \
    --config C
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |

**Optional: rebuild the pseudo-bundles.** Rebuilds the code that was fingerprinted, for an existing index.

```bash
python detection-methods/aletheia/run-aletheia/rebuild_pseudobundles.py \
    --config C
```

| Flag | Meaning |
|---|---|
| `--config C` | the Aletheia config of the dataset, e.g. `detection-methods/aletheia/configs/top-50/aletheia.yaml`: where the bundles, downloads, index and results are, and Aletheia's settings |
| `--port 55556` | optional: port of its own preprocessor |
| `--load 0.17` | optional: preprocessor workers per CPU core |
| `--parallel 4` | optional: versions processed at once |
| `--follow-pid PID` | optional: keep going while that indexing process runs |

Indexing never downloads. Download first with `dataset-constructor/top-packages/download_versions.py` (the
same files as Aletheia's `npm_mirror.py`, but retried, checked and reported); the index builder hard-links the
versions from that folder (`mirror_dir:` in the config, or `--mirror`). Both give the same index (checked:
identical index files); `npm_mirror.py` is no longer used because it skips versions silently on errors.

Both detection modes run by default (`modes` in the config): **compartments** (one query per package) and
**no-compartments** (the whole bundle); they use the same index.

### Where things go

Each part has its own setting; unset, it is the folder of that name inside `work_dir` (the old layout, still used
by the DEBUN variants and the bundler variants). `detection-methods/aletheia/configs/top-50/aletheia.yaml` sets them all:

| Setting | Holds | top-50 |
|---|---|---|
| `bundles_path` | `<id>/bundle.js`, `bundle.js.map`, `meta.json` (ground truth), or flat `<id>.js`, `<id>.js.map`, `<id>.meta.json` (then shown to Aletheia through links in `<work_dir>/bundles/`); only read | `dataset/top-50/bundles-bundler-variants/original-aletheia-lab-settings` |
| `detections_path` | detect's output: `<id>/fingerprints.json`, `result.compartments.json`, `result.no-compartments.json` | `detection-methods/aletheia/runs/top-50/detections` |
| `index_path` | `<pkg>.index.json` (dolospy format, all versions), `_manifest.json` | `detection-methods/aletheia/indexes/top-50/fingerprints` |
| `pseudobundles_path` | `<pkg>/<version>.js.gz`: every pseudo-bundle as fingerprinted | `detection-methods/aletheia/indexes/top-50/pseudobundles` |
| `units_path` | the units dataset (`before-min/`, `after-min/`) | `dataset/top-50/units` |
| `results_path` | evaluate's `metrics.json`, `detections.csv` | `results/top-50/aletheia/results` |
| `download_dir`, `mirror_dir` | downloaded package versions | `dataset/top-50/dependencies-of-bundles-downloads/npm` |
| `work_dir` | `logs/` (aletheia.log, preprocessor.log), `tmp/`, `selected-files/` | `results/top-50/aletheia` |

`Config.with_work_dir(dir)` makes the config of another run (a DEBUN variant): new `work_dir`, every part inside it
again, downloads shared.
`result.*.json` uses the format the original notebooks read: `groundTruth`,
`similarities[pkg][version] = {covered, leftTotal, rightTotal}`, and `noCompartments`.

## What is original and what is added

| Part | Source |
|---|---|
| Version fetching, npm mirror, file selection, swc preprocessing, bundler fingerprints, compartment splitting, dolospy indexing/matching, metric code | **original, unchanged** |
| `helpers/compartments.mjs` | imports the original modules; same dispatch as `identify.mjs` |
| `helpers/run-preprocessor.mjs`, `helpers/alias-loader.mjs` | start the original preprocessor despite its stale `dolos-preprocessor.mjs` name (no file added to the original folder) |
| `helpers/alias-hook.mjs` | defines the `wrapJson` the original calls but never defines (**changes results**, see 6 below) |
| `helpers/file-selector-capture.mjs`, `helpers/bun-serve-capture.mjs` | call the original `fileSelector()` / `bun-serve.mjs` unchanged and record the selection and pseudo-bundle |
| `aletheia_runner/index.py` | glue: runs the original fetcher, mirror, preprocessor and dolospy preindexer |
| `aletheia_runner/detect.py` | **new (thin glue)**: the matching step described in §3 with dolospy's `matchExternal`/`matchTokens`, writing the notebooks' result format |
| `aletheia_runner/evaluate.py` | executes the original notebook functions; adds "correct & unique" and "mean tied versions" |
| `aletheia_runner/reindex.py` | completes an index with versions from a mirror (original preprocessor + dolospy `Index`) |
| `helpers/run_with_registry.py` | runtime shim (registry host) |
| `dataset-constructor/top-packages/extract_deps.mjs` | verbatim copy of two non-exported functions from `identify.mjs` (checked by `check_original_unchanged.py`) |

Tests: `cd detection-methods/aletheia/run-aletheia && python -m unittest discover -s tests`.

## Deviations and caveats (read before reporting numbers)

1. **Detection follows the paper's description (§3), using the authors' components.** dolospy builds the index
   and does the matching (`matchExternal`/`matchTokens`, score = shared fingerprints / query fingerprints). The
   top-scoring versions are kept, as in the notebooks. The authors' drivers (`aletheia_speed_eval*.py`) are
   published and were the scripts actually run, but the `identify.mjs` version they queried is not (CODE_MAP.md
   item 1), so the code connecting these steps (about 60 lines in `aletheia_runner/detect.py`) was written here. The open points are the ones the paper leaves unspecified:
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
   on. Report which setting you used; changing it needs `detect.py --force`.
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
   by the evaluation. `detection-methods/aletheia/run-aletheia/helpers/alias-hook.mjs` supplies the function (JSON wrapped in parentheses; the
   authors' definition is unknown). Set false to reproduce the published behaviour.
7. `generate_bundles.py` uses fixed paths in `/tmp` (metadata CSV, pnpm store), so do not run two bundling jobs
   on the same machine at the same time.
8. Indexing downloads **all** plain `x.y.z` versions of every dependency, as in the paper. That is the slow
   part. `max_versions_per_package` can cap it, but then results are no longer comparable to the paper.

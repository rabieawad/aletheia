# Aletheia: the logic, in the order it runs

Only code that computes results is listed. Code that only starts servers or connects processes is left out
(see "Not listed" below).

- **ORIGINAL**: the authors' file, copied byte for byte. Nothing in it is changed.
  The authors' notebooks (`.ipynb`) are shown as `.py` files for reading: every cell exactly as written,
  markdown cells (which hold the authors' run commands) as `#` comments, `# %%` between cells. The script
  checks that each cell equals the notebook.
- **REBUILT**: our file, plugged in where the authors' logic is missing. It never edits an original file.
  Each REBUILT file explains at its top what it does and why.

## What had to be rebuilt, and why

The authors' code (DOI 10.60507/FK2/F4VQRH, GitHub commit 9c70e05) is missing two pieces of logic:

1. **Matching a bundle against the index (the core of the method).** The index is built with dolospy, the
   authors' C++ version of Dolos (notebooks: `python -m dolospy preindexer`). The published `identify.mjs`
   still matches with the older JavaScript Dolos and cannot read dolospy's index, and the notebooks score
   dolospy's result fields (`covered`, `leftTotal`, `rightTotal`). The version the authors ran was never
   published. -> REBUILT `identify-logic.mjs` and `dolospy_matching.py`.
2. **`wrapJson()`.** The preprocessor calls it for every selected `.json` file, but it is defined nowhere, so about
   1 in 5 package versions cannot be indexed. -> REBUILT `wrapjson.mjs`.

Plus one setting: the newest webpack breaks the compartment splitter, so webpack is pinned. -> REBUILT `pnpm`.

## Why the result is faithful to Aletheia

- **Everything that computes a number is ORIGINAL:** file selection (paper 3.1), swc normalisation (3.2), the
  module-array file (3.3), tokenizer, k-grams (k=27) and winnowing (w=15), counting shared fingerprints (dolospy),
  bundler fingerprints and compartments (4), ground truth from pnpm paths (4.2.2), and the scoring
  `covered / leftTotal` and version differences (3, 4.3) in the authors' notebooks.
- **`identify-logic.mjs` keeps the published server's steps** (same functions, same bundler choice, same packages
  without compartments) and changes only the matcher, from JavaScript Dolos to the original dolospy. That the
  authors used dolospy here is shown by the notebooks: dolospy index, dolospy result fields, and dolospy's library
  folder on `LD_LIBRARY_PATH` when their drivers run.
- **The run follows the notebooks' own commands** (preprocessor -> `dolospy preindexer` -> drivers ->
  `aletheia_speed_eval_recover.py` -> notebook), so results are counted per domain, as in the paper's tables.

## Our own decisions (not in any published code)

- `wrapJson()` wraps a JSON file in parentheses. The authors' version is unknown.
- Results include `groundTruth` (the notebooks read it) and `noCompartments` when no package compartment was
  found (the notebooks skip those in compartment mode).
- webpack 5.99.5, chosen from the notebooks' run dates.

## Which bundles are analysed

These rules sit in the ORIGINAL drivers, which are not listed because they otherwise only send bundles to the
analysis and store the answers:

- Lab and real-world (`aletheia_speed_eval_real_vd.py`, Table 2): only JavaScript files that have a source map,
  and only if that source map contains pnpm paths (`/.pnpm/`); all others are marked `ignore` and skipped by
  the notebooks. Each distinct file+map pair is analysed once.
- Update patterns (`aletheia_speed_eval.py`, Figure 5): all JavaScript files except those loaded from CDNs
  (jsDelivr, cdnjs, unpkg, Google, Microsoft, jQuery); with `--requires-sourcemap` (as in the notebook) only
  files with a source map. `aletheia_speed_eval_recover.py` applies the same CDN rule.

## Not listed (servers and connections only; no results computed)

- ORIGINAL: the drivers `aletheia_speed_eval_real_vd.py` and `aletheia_speed_eval.py` (send bundles to the
  server; their selection rules are described above), `aletheia-preprocessor.worker.mjs`, `bun-serve.mjs`, dolospy's Python binding `python.cpp`, the
  published `identify.mjs` (replaced), `vulnerability-database.py` (Snyk scraper for Metric 3).
- REBUILT, in `review-logic/rebuild/`: `identify.mjs` (web server around identify-logic.mjs),
  `dolospy_matcher.py` (process around dolospy_matching.py), `start-preprocessor.mjs`, `preprocessor-fixes.mjs`,
  `preprocessor-loader.mjs` (start the original preprocessor; fix its worker's old import name),
  `pack_bundles.py` (packs lab bundles in the drivers' input format), `vulnerability_database.py` (import name).

## The sequence

| # | Step | Origin | File | What it does | Real path |
|---|---|---|---|---|---|
| 01 | 1 Reference set | ORIGINAL | `01_ORIGINAL_local_version_fetcher.py` | Lists all x.y.z versions of each package. | `aletheia-code/scripts/local_version_fetcher.py` |
| 02 | 1 Reference set | ORIGINAL | `02_ORIGINAL_npm_mirror.py` | Downloads every version into the mirror and keeps its .js/.json files (folders <package>@<version>). | `aletheia-code/scripts/npm_mirror.py` |
| 03 | 2 Lab bundles | **REBUILT** | `03_REBUILT_pnpm` | Pins webpack 5.99.5 for the next file. | `review-logic/rebuild/bin/pnpm` |
| 04 | 2 Lab bundles | ORIGINAL | `04_ORIGINAL_generate_bundles.py` | Bundles the latest version of each package in the mirror with webpack (one package per bundle). | `aletheia-code/scripts/generate_bundles.py` |
| 05 | 3 Index | ORIGINAL | `05_ORIGINAL_dolospy_preindexer.py` | For every package: gets each version's file from the preprocessor (next files) and builds <package>.index.json with k=27, w=15. | `aletheia-code/dolospy/dolospy/__main__.py` |
| 06 | 3 Index | ORIGINAL | `06_ORIGINAL_aletheia-preprocessor.mjs` | Turns one version into one file (module array, paper 3.3) and normalises it with swc (3.2). Its main() only starts a server. | `aletheia-code/scripts/identification/aletheia-preprocessor.mjs` |
| 07 | 3 Index | ORIGINAL | `07_ORIGINAL_file-selector.mjs` | Selects the version's relevant files (paper 3.1). | `aletheia-code/scripts/file-selector.mjs` |
| 08 | 3 Index | ORIGINAL | `08_ORIGINAL_utils.mjs` | String helpers: countChar (file selector; counts spaces instead of its argument, CODE_MAP item 17) and rsplit (step 4). | `aletheia-code/scripts/identification/utils.mjs` |
| 09 | 3 Index | ORIGINAL | `09_ORIGINAL_identify_bundler.mjs` | JavaScript parser for the file selector and preprocessor; bundler fingerprints for step 4. | `aletheia-code/scripts/identification/identify_bundler.mjs` |
| 10 | 3 Index | **REBUILT** | `10_REBUILT_wrapjson.mjs` | wrapJson(): called by the preprocessor for .json files but defined nowhere in the published code. | `review-logic/rebuild/identification/wrapjson.mjs` |
| 11 | 3 Index | ORIGINAL | `11_ORIGINAL_tokenizer.h` | Tokenizer interface. | `aletheia-code/dolospy/src/tokenizer.h` |
| 12 | 3 Index | ORIGINAL | `12_ORIGINAL_tokenizer.cpp` | Code -> syntax tree -> sequence of node types. | `aletheia-code/dolospy/src/tokenizer.cpp` |
| 13 | 3 Index | ORIGINAL | `13_ORIGINAL_hashing.h` | k-gram hashes and winnowing -> fingerprints. | `aletheia-code/dolospy/src/hashing.h` |
| 14 | 3 Index | ORIGINAL | `14_ORIGINAL_hashing.cpp` | Hashing helpers. | `aletheia-code/dolospy/src/hashing.cpp` |
| 15 | 3 Index | ORIGINAL | `15_ORIGINAL_index.h` | Index and match result (Pair) definitions. | `aletheia-code/dolospy/src/index.h` |
| 16 | 3 Index | ORIGINAL | `16_ORIGINAL_index.cpp` | Stores fingerprints per version (index); counts shared fingerprints (used again in step 4). | `aletheia-code/dolospy/src/index.cpp` |
| 17 | 4 Detection | **REBUILT** | `17_REBUILT_identify-logic.mjs` | For one bundle: ground truth, bundler, compartments, then matching. Replaces the unpublished version. | `review-logic/rebuild/identification/identify-logic.mjs` |
| 18 | 4 Detection | ORIGINAL | `18_ORIGINAL_identify_compartments.mjs` | Splits a bundle into one compartment per npm package. | `aletheia-code/scripts/identification/identify_compartments.mjs` |
| 19 | 4 Detection | **REBUILT** | `19_REBUILT_dolospy_matching.py` | Matching with the original dolospy (matchExternal / matchTokens in index.cpp). | `review-logic/rebuild/identification/dolospy_matching.py` |
| 20 | 5 Results | ORIGINAL | `20_ORIGINAL_aletheia_speed_eval_recover.py` | Copies each bundle's result back to every domain that loaded it (results are counted per domain). | `aletheia-code/scripts/aletheia_speed_eval_recover.py` |
| 21 | 5 Results | ORIGINAL | `21_ORIGINAL_common.py` | Helpers: pnpm names, version differences. | `aletheia-code/evaluation/common.py` |
| 22 | 5 Results | ORIGINAL | `22_ORIGINAL_lab-aletheia.py` | Scores the lab results (Table 2). | `aletheia-code/evaluation/lab-aletheia.ipynb` |
| 23 | 5 Results | ORIGINAL | `23_ORIGINAL_real-aletheia.py` | Scores the real-world results (Table 2). | `aletheia-code/evaluation/real-aletheia.ipynb` |
| 24 | 5 Results | ORIGINAL | `24_ORIGINAL_update-patterns-aletheia.py` | Update patterns (Figure 5). | `aletheia-code/evaluation/update-patterns-aletheia.ipynb` |

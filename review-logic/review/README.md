# Code that affects the logic, in run order

All code that can change results, numbered in the order it runs.

- **ORIGINAL**: the Aletheia authors' file, unchanged (whole file; `python pipeline/run.py verify` checks it).
- **ADDED**: written for this pipeline.
- **COPY**: added file whose logic is copied verbatim from the authors' code.

16 original, 5 added, 2 copied. Left out: code that only starts servers, connects steps or reports results (run loop, config, UI, launchers, the preprocessor's worker and HTTP shim, dolospy's Python binding). Files are copies for reading; the pipeline runs them at their real paths. Regenerate with `python pipeline/setup/make_review.py`.

| # | Step | File | Origin | What it does | Real path |
|---|---|---|---|---|---|
| 01 | 1 Bundling | `01_ORIGINAL_generate_bundles.py` | ORIGINAL | Builds one webpack bundle + source map per package (webpack config template inside). | `aletheia-code/scripts/generate_bundles.py` |
| 02 | 1 Bundling | `02_ADDED_pnpm` | **ADDED** | Pins webpack to 5.99.5. The original installs the newest webpack, whose output (>= 5.104) the original compartment splitter cannot parse. | `pipeline/bin/pnpm` |
| 03 | 2 Ground truth | `03_COPY_extract_deps.mjs` | **COPY** | Reads package names and true versions from the source map. Both functions are verbatim copies of fetchPnpmVersions/fetchNpmLibraries in identify.mjs (checked by `run.py verify`). | `pipeline/js/extract_deps.mjs` |
| 04 | 2 Ground truth | `04_ADDED_steps_excerpt.py` | **ADDED** | Splits the pnpm names into package@version (like common.parse_pnpm_names), and picks the packages matched in no-compartment mode (pnpm names, else node_modules names), as the original no_compartments endpoint does. | `pipeline/aletheia_pipeline/steps.py` |
| 05 | 3 Index | `05_ORIGINAL_local_version_fetcher.py` | ORIGINAL | Lists the versions to index: all plain x.y.z versions of a package. | `aletheia-code/scripts/local_version_fetcher.py` |
| 06 | 3 Index | `06_ORIGINAL_npm_mirror.py` | ORIGINAL | Downloads each version and keeps its .js/.json files. | `aletheia-code/scripts/npm_mirror.py` |
| 07 | 3 Index | `07_ORIGINAL_file-selector.mjs` | ORIGINAL | Selects which files of a version are used (jsdelivr/unpkg/browser, exports, main/module/index, imports). | `aletheia-code/scripts/file-selector.mjs` |
| 08 | 3 Index | `08_ORIGINAL_aletheia-preprocessor.mjs` | ORIGINAL | Wraps the selected modules into one module([...]) file and transpiles it with swc (the IR). | `aletheia-code/scripts/identification/aletheia-preprocessor.mjs` |
| 09 | 3 Index | `09_ADDED_alias-hook.mjs` | **ADDED** | Defines wrapJson(), which the original preprocessor calls for .json files but never defines. Returns the JSON wrapped in parentheses. A guess: the authors' definition is unknown. | `pipeline/js/alias-hook.mjs` |
| 10 | 3 Index | `10_ORIGINAL_identify_bundler.mjs` | ORIGINAL | JS parser used by the file selector and preprocessor; bundler fingerprints used in step 4. | `aletheia-code/scripts/identification/identify_bundler.mjs` |
| 11 | 3 Index | `11_ORIGINAL_dolospy_preindexer.py` | ORIGINAL | Preindexer: preprocesses every version and builds <pkg>.index.json (k=27, w=15). | `aletheia-code/dolospy/dolospy/__main__.py` |
| 12 | 3 Index | `12_ORIGINAL_tokenizer.h` | ORIGINAL | Tokenizer interface. | `aletheia-code/dolospy/src/tokenizer.h` |
| 13 | 3 Index | `13_ORIGINAL_tokenizer.cpp` | ORIGINAL | Code -> tree-sitter tree -> sequence of node types (names and values dropped). | `aletheia-code/dolospy/src/tokenizer.cpp` |
| 14 | 3 Index | `14_ORIGINAL_hashing.h` | ORIGINAL | Rolling hash over k=27 node types and winnowing over w=15 hashes -> fingerprints. | `aletheia-code/dolospy/src/hashing.h` |
| 15 | 3 Index | `15_ORIGINAL_hashing.cpp` | ORIGINAL | Hashing helpers. | `aletheia-code/dolospy/src/hashing.cpp` |
| 16 | 3 Index | `16_ORIGINAL_index.h` | ORIGINAL | Index and match result (Pair) definitions. | `aletheia-code/dolospy/src/index.h` |
| 17 | 3 Index | `17_ORIGINAL_index.cpp` | ORIGINAL | Stores fingerprints per version; matchExternal/matchTokens count shared fingerprints (used in step 6). | `aletheia-code/dolospy/src/index.cpp` |
| 18 | 4 Compartments | `18_ORIGINAL_identify_compartments.mjs` | ORIGINAL | Splits a bundle into per-package compartments using the module table and the source map. | `aletheia-code/scripts/identification/identify_compartments.mjs` |
| 19 | 4 Compartments | `19_COPY_compartments.mjs` | **COPY** | Calls the original bundler detection and compartment splitting; the bundler table and selection are copied from identify.mjs. | `pipeline/js/compartments.mjs` |
| 20 | 5 Query transpile | `20_ADDED_transpile.mjs` | **ADDED** | Optional, OFF by default: runs the original swc step on the bundle side too, as paper 3.2 suggests. | `pipeline/js/transpile.mjs` |
| 21 | 6 Detection | `21_ADDED_detect.py` | **ADDED** | Matches each compartment (or the whole bundle) against the package's index with dolospy, scores covered/leftTotal, keeps the top-scoring version(s). Replaces the unpublished code that connected the server to dolospy. | `pipeline/aletheia_pipeline/detect.py` |
| 22 | 7 Evaluation | `22_ORIGINAL_real-aletheia.ipynb` | ORIGINAL | metric() and real_version_detection(): the scoring, executed as-is by pipeline/aletheia_pipeline/evaluate.py. | `aletheia-code/evaluation/real-aletheia.ipynb` |
| 23 | 7 Evaluation | `23_ORIGINAL_common.py` | ORIGINAL | Helpers for the scoring: pnpm name parsing, version differences. | `aletheia-code/evaluation/common.py` |

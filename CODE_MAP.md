# Aletheia: code behind the paper's results (crawler excluded)

`detection-methods/aletheia/aletheia-original-code/` holds only original files. The tools that run them are in `detection-methods/aletheia/run-aletheia/` (see `detection-methods/aletheia/run-aletheia/README.md`); the code that builds the datasets is in `dataset-constructor/`.

## Sources
- `scripts/`, `evaluation/`, `readme.txt`, `USAGE.md` come from the DOI archive 10.60507/FK2/F4VQRH and are unchanged. They are byte-identical to GitHub `BlobbyBob/AletheiaJSVersionDetection`, commit 9c70e05.
- `dolospy/` comes from that GitHub repo, commit 9c70e05. This is the C++ reimplementation of Dolos with Python bindings; it is not in the DOI zip.
- `recovered-from-git-history/identify.initial-commit.mjs` is the analysis server as of the repo's first commit (45c8bb3, Apr 2025). The authors later removed about 200 lines from it, including the `/identify/without_truths/compartments` endpoint that the `aletheia_speed_eval*.py` drivers call.
- Removed: `crawler/` (data collection) and the BundlerStudy baseline notebooks (`lab-/real-bundler-study.ipynb`).

## Paper section → code

| Paper | What | File(s) |
|---|---|---|
| §3.1 File selection | Uses jsdelivr/unpkg, then main/module/index with Webpack-style resolution, then naming heuristics | `scripts/file-selector.mjs` (+ `file-selection.pdf`) |
| §3.2 Transpilation | swc as the IR | `scripts/identification/aletheia-preprocessor.mjs` (+ `.worker.mjs`) |
| §3.3 Bundling | Wraps files into an array of functions and rewrites ESM to CJS | `scripts/identification/aletheia-preprocessor.mjs` |
| §3 Index building (k=27, w=15) | `python -m dolospy preindexer --preprocessor-url …/preprocess` | `dolospy/dolospy/__main__.py`, `dolospy/src/index.cpp` |
| §3 Tokenizer and winnowing in C++ | Uses tree-sitter-javascript and skips leaf nodes, as Dolos does | `dolospy/src/tokenizer.cpp`, `hashing.*`, `index.*` |
| §3 Similarity metric | Shared fingerprints divided by bundle fingerprints (`leftCovered/leftTotal`) | `evaluation/common.py::metric` |
| §4 Bundler fingerprints and compartments | | `scripts/identification/identify_bundler.mjs`, `identify_compartments.mjs` |
| §4.2.2 Ground truth (npm names, pnpm versions) | | `scripts/identification/identify.mjs` |
| Reference set | | `scripts/local_version_fetcher.py`, `scripts/npm_mirror.py` |
| §4.1 Lab bundles | | `scripts/generate_bundles.py`, `scripts/pack_bundles.py` |
| Running on the dataset | | `scripts/aletheia_speed_eval*.py`, `scripts/analyze_bundle_dataset.py` |
| Vulnerabilities | | `scripts/vulnerability-database.py` |
| RQ1 (Figs. 3–4) | | `evaluation/bundler-prevalence.ipynb`, `cdn-urls.ipynb` |
| RQ2 (Table 2, Aletheia rows) | | `evaluation/{lab,real}-aletheia.ipynb` |
| RQ3 (Fig. 5, vuln. rates) | | `evaluation/update-patterns-{cdn,pnpm,aletheia}.ipynb` |

The notebooks show the run order (`lab-aletheia.ipynb`, `real-aletheia.ipynb`):
1. Start `aletheia-preprocessor` on port 55555.
2. Run `python -m dolospy preindexer`.
3. Run `aletheia_speed_eval_real_vd.py` / `aletheia_speed_eval.py` with dolospy on `LD_LIBRARY_PATH`.

## Still missing / inconsistent

1. **The evaluation drivers are published; the server version they queried is not.** The `aletheia_speed_eval*.py` scripts are exactly the scripts the authors ran for the evaluation (confirmed by the first author, Ben Swierzy). They send each bundle to the `identify.mjs` server (default endpoint `/identify/without_truths/compartments`, or another one via `--endpoint`). The published `identify.mjs`, however, does not match those results: (a) it lacks the default endpoint (only the first-commit version in `recovered-from-git-history/` has it); (b) it reads indexes with `aletheia-serializer.mjs`, which expects Dolos-JS fields (`kgramLength`, `kgramsInWindow`, `partMap`), while dolospy writes `{k, w, index, identifiers}`; (c) it returns Dolos-JS pairs (`leftCovered`, `longest`, a list per index file), while the notebooks' own `metric()` reads `covered` / `leftTotal` / `rightTotal` per package and version, which are the fields of dolospy's `Pair`. So the results the notebooks score came from a server that matched with dolospy (the run commands put dolospy on `LD_LIBRARY_PATH`), and that server version is not in the publication. The matching itself (`dolospy.Index.matchExternal`, §3 of the paper) is published. `detection-methods/aletheia/run-aletheia/aletheia_runner/detect.py` reproduces the server step around it.
2. **Two modules imported by the first-commit server were never published:** `identify_libraries.mjs` and `find_candidate_strings.mjs`. They only cover the no-source-map path, which identifies packages from strings. The paper's results use source maps, so this path doesn't affect them.
3. **The worker imports a file that no longer exists.** `aletheia-preprocessor.worker.mjs` imports `./dolos-preprocessor.mjs`, the file's old name from before a rename.
4. **The notebooks import `vulnerability_database`**, but the file is named `vulnerability-database.py`.
5. **The raw dataset is only available on request.** The DOI 10.60507/FK2/AHYGMN has metadata only, because the crawled third-party JS can't be relicensed (`datasets/README.md`).
7. **The no-compartment endpoint works, but only with the old index format.** `/identify/versions/no_compartments` in `identify.mjs` calls `pkgVers.rsplit("@", 1)`. That works: `utils.mjs`, which `identify.mjs` imports, adds `rsplit` to `String.prototype`, and `fetchPnpmVersions` has already split pnpm names on `_`, so each entry is one `package@version`. (Earlier versions of this note said the endpoint crashes, then that it breaks on peer-dependency names; both were wrong.) Like the rest of the published server, it reads indexes with the Dolos-JS serializer, so it can't use dolospy indexes (item 1).

## Found while building the tools

8. **`generate_bundles.py -n -1` can't be parsed.** The script also defines `-1` as a flag, so argparse rejects `-1` as the value of `-n`. The pipeline passes the actual count instead. The notebook command also passes `-r`, which doesn't exist.
9. **`pack_bundles.py` doesn't accept the notebook's arguments.** It has no `--v2` or `-s` options and writes an older data format than `aletheia_speed_eval*.py` reads. The pipeline doesn't use it.
10. **Webpack version.** `generate_bundles.py` installs the newest webpack. Since webpack 5.104 (Dec 2025), module tables use method syntax (`639(e){...}`), which `identify_compartments.mjs` rejects (`!cur.method`). 5.103.0 is the last version it can parse. The notebook execution timestamps (lab: 2025-04-11..14) narrow the authors' version to 5.97.1–5.99.5; 5.98.0–5.99.5 give byte-identical bundles. The pipeline defaults to 5.99.5.
11. **The dolospy preindexer crashes when it indexes exactly one package.** Its closing `statistics.stdev` call fails. This happens after the index file is written.
12. **`local_version_fetcher.py` hard-codes `registry.npmjs.com`.** Some proxies only allow `registry.npmjs.org`.
13. **Query-side transpilation.** The paper (§3.2) applies swc to both inputs; the published `identify.mjs` matches the untranspiled bundle.
14. **The real-world notebook scores dolospy output.** `real-aletheia.ipynb` redefines `metric()` with the fields `covered`, `leftTotal` and `rightTotal`, which are dolospy's `Pair` fields. The paper's real-world numbers therefore came from dolospy output; the published JS server returns other fields.
15. **The preprocessor calls a function that doesn't exist.** `aletheia-preprocessor.mjs` calls `wrapJson()` for selected `.json` files, but it is defined nowhere in the published code (present since the first commit). Every version whose file selection includes a JSON file, such as a modern package exporting `./package.json`, fails with `ReferenceError: wrapJson is not defined`. On the top-70 run this affected 1,577 of 7,175 versions, including the current releases of react, zod and uuid. The pipeline supplies the missing global (`define_wrapjson`).
16. **dolospy's winnowing comparison is inverted** relative to the algorithm it cites (Schleimer et al. 2003): it records when `h[min] < h[r]` instead of `h[r] <= h[min]`. Matching stays consistent because both sides use the same rule, but more fingerprints are kept (e.g. 6 instead of 4 for is-number 6.0.0), and the k+w−1 detection guarantee no longer holds. Left unchanged.
17. **The file selector may pick the wrong `package.json`.** `file-selector.mjs` sorts all `package.json` files of a version by `countChar("/")` to take the top-level one. `countChar` in `utils.mjs` ignores its argument and counts spaces, so every path normally scores 0 and the sort changes nothing. Which file wins then depends on insertion order, and the entries are added as their asynchronous `readFile` calls finish, so the order is not guaranteed. For a version with nested `package.json` files (e.g. `esm/package.json` with `{"type": "module"}`), a nested one can be taken as the package's manifest, which changes the file selection (unpkg/jsdelivr/browser, exports, main/module) and so the index for that version. Packages with a single `package.json` are not affected. Left unchanged.

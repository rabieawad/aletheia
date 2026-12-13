# Bridge report: versions processed outside the standard pipeline (2026-12-12)

The standard run (`scripts/index_npm.py`, `work/`) downloads npm versions and lets Aletheia's ORIGINAL code do
everything: `fileSelector()` picks the files, the original preprocessor builds the pseudo-bundle, dolospy
fingerprints it, and function units are extracted from exactly those files. This report covers the versions that run
could not take, and what was done so that they still go through the same code as far as possible.

**Rule: replace only the step that cannot run; everything after it is the standard code.** In almost every case the
missing step was file selection (no `package.json`, or one that describes the repository's tooling rather than the
library). Once files are chosen, wrapping, `rewriteImports()`, swc minify, dolospy (k=27, w=15), the selection
record and the unit extraction are the unchanged originals.

Per-version answers: **`provenance.csv`** (one row per version: source, selection method, script, files,
fingerprints, units, status). Rebuild it with `python3 scripts/provenance.py`.

## Results

| Part | Work folder | Versions | Indexed | Selection | Unique functions |
|---|---|---|---|---|---|
| npm, standard | `work/` | 2,537 planned | 2,533 | original fileSelector | 165,403 |
| cdnjs, versions npm lacks | `work-cdn/` | 256 downloaded | 254 (+2 duplicates) | agent rule (252), agent by hand (2) | 29,448 |
| GitHub tags only | `work-github/` | 207 downloaded | 201 (+6 skipped) | original fileSelector, reviewed (18); agent rule: built file (128), sources (55) | 11,043 |
| npm repairs | `work-repair/` | 7 cases | 4 (+3 have no code) | original fileSelector after a fixed unpack (3); agent rule (1) | 367 |

- **All 85 versions the websites use are indexed with fingerprints** (80 npm, 4 cdnjs, 1 GitHub): all 164 rows of
  `ground-truth/ground-truth-clean.csv` have their exact version in an index.
- 0 preprocessor or selector failures in any run; 0 parse failures; every unit file was read from the recorded
  selection with matching sha256.
- Each work folder has its own `index/`, `selected-files/`, `pseudobundles/` and `dataset/` (units). The four indexes
  are separate; `work/index/` is unchanged by this work. (Merging them into one index for detection is a later step.)

## How the gap was bridged (code)

| What | File |
|---|---|
| Selection override in the glue wrapper: when `ALETHEIA_SELECTION_OVERRIDE` is set and `<dir>/<pkg>/<version>.json` exists, its files are returned instead of calling the original `fileSelector()`. The record then says `selected_by: "override"` with method / by / rule / note. Without the variable, nothing changes. | `pipeline/js/file-selector-capture.mjs` |
| Driver: hard-links each version into staging, writes the overrides, runs the ORIGINAL preprocessor + dolospy preindexer, writes the manifest and the selection report, extracts function units from the recorded files. An entry with `use_file_selector: true` gets no override, so the original selector runs. | `scripts/bridge/index_custom.py` |
| Dry run of the original `fileSelector()` on version folders (where can it select, where not) | `scripts/bridge/probe_selector.mjs` (result for GitHub: `plans/probe-github-fileselector.json`) |
| cdnjs selection (rule `cdn-main-v1` + 2 hand choices) | `scripts/bridge/select_cdn.py` → `plans/selection-cdn.json` |
| GitHub selection (3 tiers, below) | `scripts/bridge/select_github.py` → `plans/selection-github.json` |
| npm repairs | `scripts/bridge/select_repair.py` → `plans/selection-repair.json`, files in `repair-download/` |
| Downloads | `scripts/download_cdn.py` (`cdn-download/`), `scripts/download_github.py` (`github-download/`) |
| Overview | `scripts/provenance.py` → `provenance.csv` |

Run order (repository root): `select_*.py` → `.venv/bin/python projects/debun/scripts/bridge/index_custom.py
projects/debun/plans/selection-<x>.json work-<x>` → `scripts/provenance.py`.

## Protocol: the agent's decisions

"Agent" = Claude, in this session. Every decision is a rule or a per-version entry in a script, so it can be rerun and
checked. On every affected version's selection record, `override.by` names the script.

### cdnjs (254 indexed)
- **Gap:** cdnjs folders have no `package.json`. The original selector crashes (`file-selector.mjs:44`).
- **How the rule was found:** for each library I compared the cdnjs folders with what the original selector picked
  for the same library's npm versions (`work/selected-files/`). Examples: npm jquery → `dist/jquery.js`, npm vue →
  `dist/vue.js`, npm moment → `moment.js`.
- **Rule `cdn-main-v1`:** one file, the library's main browser build, unminified first. Aletheia's own fallback, too,
  uses `.min` files only when nothing else exists. The minified build is used where cdnjs serves only that (55
  versions, noted per row). cdnjs builds are self-contained UMD files, so there are no relative imports to follow.
- **By hand (2):** three.js r41 (its build is only under `ROME/Three.js`) and modernizr 1.7 (its only file is
  `modernizr-1.7.min.js`).
- **Version labels:** cdnjs `1.7` is indexed as `1.7.0`, and three.js revision `N` as `0.N.0`, as npm names it.
- **Duplicates (2, not indexed):** flot `0.7`/`0.8` are the same releases as `0.7.0`/`0.8.0`. `0.7` holds only the
  minified files; `0.7.0` and `0.8.0` were indexed.

### GitHub tags (201 indexed, 6 skipped)
- **Gap:** most tags have no root `package.json` (the original selector crashes on 133 of 207). Where it has one, the
  file often describes the repository's tooling rather than the library: the selector picked bootstrap
  `docs/build/index.js` (a docs build script) and modernizr `lib/cli.js` (the build tool). Tags hold committed files
  only; no build step was run.
- **Tier 1, original fileSelector (18):** used where it ran without crash or fallback AND I reviewed its pick as the
  library's code: backbone, d3 (`d3.js`, `index.js` + `d3.v2.js`), moment (`underscore.date.js`, `moment.js`),
  moment-timezone, bootstrap 4.2.0 (`dist/js/bootstrap.js`). These run through the real selector again in the
  pipeline (no override).
- **Tier 2, agent rule `github-built-v1` (128):** the committed build file, if the tag has one:
  - d3 `d3.js` / `d3.v2.js`
  - jquery `jquery.js` (1.5.0, 1.5.2, 1.6.0)
  - knockout `build/output/knockout-latest.debug.js`
  - leaflet `dist/leaflet-src.js`
  - bootstrap `docs/assets/js/bootstrap.js` / `dist/js/bootstrap.js`
  - modernizr 2.5.0 `modernizr.js`
  - riot `jquery.riot.js`
  - swfobject 2.1 `swfobject/src/swfobject.js` (unminified source of the published file)
  - moment `moment.js`
- **Tier 3, agent rule `github-sources-v1` (55):** no build committed, so the library's source files are used:
  - jquery 1.0–1.2.x `src/**` (without `intro.js`/`outro.js` and tests)
  - jquery-ui `ui/*.js`
  - bootstrap 1.4 and 2.x `js/bootstrap-*.js`
  - modernizr 3.x `src/*.js` + all `feature-detects/**` (about 300 files; a full build includes them all)
  - three.js r1 `src/**`

  **Caveat:** a pseudo-bundle of sources is not what a site ships. Fingerprints of these versions are closer to the
  code than to a shipped build, and some sources are fragments of a concatenated build.
- **Skipped (6):** react `1.2.5` (that tag is React DevTools, merged into facebook/react; React never had a 1.x) and
  bootstrap 1.0.0–1.3.0 (CSS-only releases, no library JavaScript).

### npm repairs (4 indexed, 3 not repairable)
- **backbone 0.3.1–0.3.3:** the npm tarballs use top folder `backbone/` instead of `package/`. Aletheia's unpack
  rule strips the first 8 characters, so nothing was left. **Bridged:** the same tarball is unpacked with its real top
  folder stripped (still `*js`/`*json` only). The ORIGINAL fileSelector then selects `backbone.js` by itself.
- **vue 0.8.6:** the npm tarball returns 404. **Bridged:** the cdnjs build of 0.8.6 (`vue.js`, rule `cdn-main-v1`).
- **riot 0.0.0, bootstrap 0.0.1, 0.0.2:** not repairable. The tarballs contain no code (only `package.json`); the
  bootstrap ones are a different project (a node-app bootstrapper). They stay in `work/index` with 0 fingerprints.

## What could not be done

| Version | Why | Bridged? |
|---|---|---|
| hammerjs 0.6.4 (cdnjs) | 0 fingerprints. The file only declares a global `function Hammer(){…}`. Inside Aletheia's module wrapper this is an unused local, and swc minify removes it. This is the ORIGINAL preprocessor's behaviour, not a selection problem | No: it would change Aletheia's preprocessing |
| vue 0.0.0 (npm) | 0 fingerprints: an npm placeholder (`// placeholder, sorry`) | Nothing to bridge |
| riot 0.0.0, bootstrap 0.0.1, 0.0.2 (npm) | no code in the tarball | Nothing to bridge |
| modernizr 3.10.0–3.13.1 (13, cdnjs) | cdnjs lists them, but serves no files | Nothing to download |
| react "1.2.5", bootstrap 1.0–1.3 (GitHub) | not React / no JavaScript | Skipped |
| GitHub source pseudo-bundles (55) | no build in the tag; sources used instead of a shipped build | Partly: indexed, flagged |
| modernizr from npm | npm `modernizr` is the build tool, not the library; its npm versions are not used | Library versions come from cdnjs + GitHub |

## Unified function units across sources (`work-units/`, 2026-12-12)

`scripts/unify_units.py` extracts each package's units once over ALL its versions from every source (npm, cdnjs,
GitHub, repairs). It reads exactly the files recorded for each version's pseudo-bundle (selection records copied into
`work-units/selected-files/`, sha256-checked), so a function shared by, say, an npm version and a GitHub tag is one
unit. `work-units/version-sources.json` maps every version to its run, so each occurrence in `where` can be traced to
its source. **Use `work-units/dataset/` for embeddings** (one unit file per package, which `embeddings/match.py`
expects); the per-run `dataset/` folders remain as they were.

- 2,989 versions of 26 packages (every indexed version with a non-empty selection), 130,898 files, functions only.
- 2,141,372 occurrences, the same total as the four separate runs. **192,681 unique functions**, against 206,261
  summed over the separate runs: 12,119 functions occur in more than one source and are now stored once.
- 0 versions without a selection record, 0 sha256 mismatches, 0 parse failures. Minified copies are in
  `work-units/dataset/after-min/packages/` (26 files).

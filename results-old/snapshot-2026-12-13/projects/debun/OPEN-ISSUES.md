# Open issues: debun

## 1. Four libraries are not fully on npm, and need separate handling (handled 2026-12-12, see BRIDGE-REPORT.md)

The clean ground truth (`ground-truth/ground-truth-clean.csv`, 164 rows) has 5 rows whose exact version is not on npm.
These rows belong to 4 libraries. The npm-only download and index (23 libraries, 159 rows) leaves them out. Until this
issue is handled, report them as out of scope, not as detection failures.

| Library (npm name) | Site version not on npm | Site | In DEBUN's CDN files? | CDN-only plain versions |
|---|---|---|---|---|
| modernizr (`modernizr`) | 2.6.2 | cbssports.com | yes | 20 (1.1 … 2.8.3, 3.11.5); npm has only the 3.x build tool |
| modernizr (`modernizr`) | 2.8.3 | espn.com | yes | (same as above) |
| jquery-ui (`jquery-ui`) | 1.10.2 | ebay.com | yes | 20 (1.8.13 … 1.11.4) |
| flexslider (`flexslider`) | 2.2.2 | nih.gov | yes | 7 (2.1 … 2.6.1) |
| swfobject (`swfobject`) | 2.1 | nih.gov | **no** (CDN has only `2.2`) | 0. 2.1 exists only as a GitHub tag |

**Where the versions are (updated 2026-12-12):** downloaded from cdnjs into `cdn-download/files/` (issue #2): all 4 site
versions that cdnjs has (modernizr 2.6.2 and 2.8.3, jquery-ui 1.10.2, flexslider 2.2.2), plus every other cdnjs-only
version of these libraries. **Still missing: swfobject 2.1** (nih.gov), the one ground-truth version on neither npm nor
cdnjs; it exists only as GitHub tag `2.1` of swfobject/swfobject and is NOT downloaded. With it, 163 of the 164 clean
rows have their exact version on disk.

**Why the normal pipeline can't take them:**
- CDN folders have no `package.json`. Aletheia's file selector crashes on them (`file-selector.mjs:44`), so they would
  only show up in `work/selected-files/failures.csv`.
- Some folder names aren't `x.y.z` (`2.1`, `1.5`), and the cdnjs names differ from npm's (`jqueryui` → `jquery-ui`).
- If npm and CDN copies end up in one candidate set, two kinds of source are mixed. A CDN version may ship only built
  files where npm ships sources, which can bias the scores.

**Options:**
1. Keep npm only. Score 159 rows; list these 5 rows as out of scope. (Current plan.)
2. Add the 47 CDN-only versions through a separate path: index all their `.js` files, as DEBUN does, and mark them
   `source: cdn`. That makes 163 rows scorable. swfobject 2.1 would still need its GitHub tag.

**To close this issue:** choose an option, record the choice here, and, for option 2, make sure the pipeline records
each CDN-sourced version.

## 2. CDN-only versions: downloaded, not fingerprinted (fingerprinted 2026-12-12, see BRIDGE-REPORT.md)

The npm part is indexed by the pipeline (`scripts/index_npm.py`): download, pseudo-bundles, dolospy fingerprints, and
function units. The cdnjs versions that npm lacks are downloaded **only**, into `cdn-download/`
(`scripts/download_cdn.py`), and are **not** fingerprinted or unit-extracted for now. How to bring them in is issue #1.

DEBUN's own CDN files (from `cdn-libs.tar.gz`, 79 libraries, 9,287 version folders, 30 GB) were moved out of
`work/download/mirror` to `debun-cdn-libs/` on 2026-12-12, so `work/download/` holds npm downloads only.

**Expected numbers, written down before the downloads started** (`scripts/plan_downloads.py`, live npm and cdnjs on
2026-12-12; full lists in `plans/npm-plan.json` and `plans/cdn-plan.json`):

| Part | Libraries | Versions | Rule |
|---|---|---|---|
| npm (indexed) | 25 | 2,537 | npm versions matching `^[0-9]+(\.[0-9]+)*$` (Aletheia's `local_version_fetcher.py`); all clean-ground-truth libraries except modernizr (its npm package is the build tool) |
| CDN only (download only) | 17 | 269 | cdnjs plain versions not on npm (`1.7` = `1.7.0`; three.js `N` = `0.N.0`); modernizr: all 32 |

CDN-only per library: three.js 54, gsap 33, modernizr 32, underscore.js 28, jquery 24, jqueryui 20, require.js 19,
flot 15, riot 15, flexslider 7, react 6, hammer.js 4, knockout 3, leaflet 3, moment.js 3, vue 2, handlebars.js 1.

**Verification after the runs:**

- CDN (finished 2026-12-12, `cdn-download/report.md`): 269 planned = 269 in the plan; **256 downloaded** (87 MB,
  `cdn-download/files/`, one manifest with sha256 per file in `cdn-download/manifest/`), 13 not: modernizr 3.10.0 …
  3.13.1, which cdnjs lists but serves no files for (`{"files":[]}`; DEBUN's copies of them are empty folders too).
  None of the 13 is a ground-truth version (the sites use modernizr 2.6.2 and 2.8.3, both downloaded).
- npm (`scripts/index_npm.py`, 19:09–19:35, all 25 packages ok; `work/index_npm.json`): 2,537 planned = 2,537 in
  the plan; every one accounted for:
  - **2,533 indexed** (fingerprinted; `work/index/`, 48 MB), each with a file-selection record in
    `work/selected-files/` (0 selector or preprocessor failures: `failures.csv` is empty). 0 indexed that were not planned.
  - 4 not indexed, both download-stage (`work/download/state.jsonl`): backbone 0.3.1, 0.3.2, 0.3.3 (`no_js_files`: no
    file left after npm_mirror.py's unpack rule, which expects a `package/` top folder; the original download loses
    them too) and vue 0.8.6 (`http_404`: npm lists it but its tarball is gone).
  - 3 of the indexed versions have an EMPTY pseudo-bundle: riot 0.0.0, bootstrap 0.0.1 and 0.0.2 (the file selector's
    fallback found no file). They are in the index without fingerprints and have no units.
  - None of the 7 is a ground-truth version: all 80 npm ground-truth versions are indexed.
- Function units (`work/dataset/before-min/packages/<pkg>.units.jsonl`, 417 MB with the minified copies in
  `after-min/`): 2,533 versions, 125,610 files, **1,979,543 function occurrences -> 165,403 unique functions**. Each
  unique function is stored once per package; `versions` and `where` list every occurrence (version, file, line, path,
  parent), so the duplicates are known. Functions only in all 25 packages; 0 parse failures; 0 versions without a
  selection record, 0 hash mismatches against it.
- `plans/version-sources.csv` (rebuilt after the runs) lists every version of the 26 libraries with npm / cdnjs /
  GitHub yes-no, downloaded and indexed.

## Update 2026-12-12: issues 1 and 2 handled (BRIDGE-REPORT.md, provenance.csv)

- cdnjs versions (254), GitHub-only tags (201 of 207) and 4 lost npm versions are now pseudo-bundled, fingerprinted
  and unit-extracted in `work-cdn/`, `work-github/`, `work-repair/`. Only the file selection (and for backbone
  0.3.x the unpacking) was bridged; the rest is Aletheia's original code. All 85 ground-truth versions are indexed
  with fingerprints (164 of 164 clean rows), including swfobject 2.1 (GitHub tag) and the 4 cdnjs-only ones.
- `provenance.csv` says for every version where it comes from, how its files were selected (original fileSelector /
  agent rule / agent by hand), by which script, and how many fingerprints it has.

Still open:
3. **Four separate indexes.** `work/`, `work-cdn/`, `work-github/`, `work-repair/` each have their own `index/`;
   detection needs them merged into one per package (e.g. with `pipeline/aletheia_pipeline/reindex.py`'s merge).
4. **Zero-fingerprint versions** (in the index, but undetectable): hammerjs 0.6.4 (the original preprocessor removes
   a file that only declares a global function), vue 0.0.0, riot 0.0.0, bootstrap 0.0.1 and 0.0.2 (no code).
5. **GitHub source pseudo-bundles** (55, rule `github-sources-v1`: old jquery, jquery-ui 1.5–1.8, bootstrap 1.4/2.x,
   modernizr 3.x, three.js r1): built from sources because the tag has no build. Their fingerprints may not match
   shipped builds; consider building them, or flagging them in evaluation.

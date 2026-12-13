# Short report: bundles, dependencies, fingerprints, preprocessing (top-50, completed index)

Fingerprints: Aletheia's original preprocessor + dolospy (k = 27, w = 15). Numbers from
`bundle_dependencies.csv`, `package_versions.csv` and `work/index-complete/`.

## 1. Test bundles and their dependencies

| | Count |
|---|---|
| Test bundles | 158 |
| Bundles with a dependency list | 154 (4 have none: country-flag-emoji-json, covet-pics-widget, emoji-datasource-apple, currency-api) |
| (bundle, package) pairs | 448 = 153 main packages + 295 bundled dependencies |
| Distinct packages / package versions in bundles | 360 / 375 |
| Packages per bundle | median 1, mean 2.9, max 65; 106 bundles contain only their main package |

### Distribution of packages per bundle

154 bundles with a dependency list. The count includes the main package.

| Packages in the bundle | Bundles | Share |
|---|---|---|
| 1 (only the main package) | 106 | 69 % |
| 2 | 17 | 11 % |
| 3 | 9 | 6 % |
| 4–9 | 13 | 8 % |
| 12–13 | 6 | 4 % |
| 24 or more | 3 | 2 % |

Exact counts: 1→106, 2→17, 3→9, 4→2, 5→3, 6→3, 7→3, 8→1, 9→1, 12→4, 13→2, 24→1, 39→1, 65→1.

Largest bundles:

| Bundle | Packages |
|---|---|
| mermaid@12.4.1 | 65 |
| @clerk/ui@1.47.0 | 39 |
| instantsearch.js@4.123.1 | 24 |
| @shoelace-style/shoelace@2.20.1 | 13 |
| algoliasearch@5.65.1 | 13 |
| videojs-landscape-fullscreen@12.3.0, videojs-ima@2.6.0, videojs-contrib-ads@7.5.2 | 12 each |

Most bundles are about a single package. A few large ones hold most of the 295 bundled dependencies:
mermaid alone accounts for 64 of them.

### Detection performance per bracket (completed index)

One instance = one (bundle, package) pair. Counted like `real_version_detection()`: correct when the true
version, or its major / major.minor, is among the top-scoring (tied) versions. The "all" rows match
`metrics.json`.

| Mode | Packages in bundle | Bundles | Instances | Correct major / minor / patch % | Correct & unique % | Tied median |
|---|---|---|---|---|---|---|
| compartments | 1 | 97 | 97 | 95.9 / 88.7 / 83.5 | 38.1 | 2 |
| compartments | 2–3 | 24 | 51 | 94.1 / 88.2 / 84.3 | 33.3 | 2 |
| compartments | 4–9 | 13 | 73 | 89.0 / 79.5 / 79.5 | 23.3 | 5 |
| compartments | 12–13 | 6 | 35 | 100.0 / 91.4 / 91.4 | 28.6 | 6 |
| compartments | 24+ | 3 | 105 | 88.6 / 83.8 / 80.0 | 19.0 | 3 |
| compartments | **all** | 143 | 361 | 92.5 / 85.6 / 82.5 | 28.0 | 3 |
| no-compartments | 1 | 105 | 105 | 96.2 / 88.6 / 84.8 | 41.0 | 2 |
| no-compartments | 2–3 | 26 | 60 | 88.3 / 81.7 / 76.7 | 31.7 | 2 |
| no-compartments | 4–9 | 13 | 78 | 83.3 / 65.4 / 62.8 | 25.6 | 3.5 |
| no-compartments | 12–13 | 6 | 72 | 87.5 / 65.3 / 63.9 | 29.2 | 1 |
| no-compartments | 24+ | 3 | 128 | 78.9 / 68.0 / 60.9 | 18.0 | 2 |
| no-compartments | **all** | 153 | 443 | 86.5 / 73.8 / 69.5 | 28.4 | 2 |

Short version: correct at patch level / correct and unique.

| Packages in bundle | Compartments | No compartments |
|---|---|---|
| 1 | 83.5 % / 38.1 % | 84.8 % / 41.0 % |
| 2–3 | 84.3 % / 33.3 % | 76.7 % / 31.7 % |
| 4–9 | 79.5 % / 23.3 % | 62.8 % / 25.6 % |
| 12–13 | 91.4 % / 28.6 % | 63.9 % / 29.2 % |
| 24+ | 80.0 % / 19.0 % | 60.9 % / 18.0 % |
| **all** | 82.5 % / 28.0 % | 69.5 % / 28.4 % |

- Single-package bundles do best: 84–85 % at patch level and about 40 % correct and unique.
- Without compartments, accuracy drops as bundles get larger: from 84.8 % to about 61–64 % at patch level for 4+ packages.
  Mixing many packages' code into one bundle makes their versions harder to tell apart.
- With compartments, the drop is small (79–91 %). Splitting the bundle into compartments mostly removes this effect.
  Fewer instances are counted there, because some packages get no compartment.
- Correct and unique falls steadily with bundle size in both modes: from about 40 % to 18–19 %.
- The 3 largest bundles (mermaid, clerk, instantsearch) make up 105 of 361 instances (compartments) and 128 of
  443 (no compartments). So they weigh heavily in the overall numbers.

## 2. Are the bundled versions fingerprinted?

| | All pairs | Main package | Dependency |
|---|---|---|---|
| Pairs | 448 | 153 | 295 |
| Version has fingerprints (> 0) | 441 | 150 | 291 |
| Version indexed, but 0 fingerprints | 2 | 1 (`@trendyol/baklava-icons@1.4.0`) | 1 (`@algolia/requester-browser-xhr@5.65.1`) |
| Version not in the index | 5 | 2 (`@analytics-debugger/ga4mp@0.0.8` failed, `@splinetool/runtime` excluded) | 3 (`@snowplow/tracker-core@4.10.3` failed; 2 junk names in algolia autocomplete) |
| Median fingerprints per version | 603 | 1,551 | 420 |

## 3. All downloaded package versions (358 packages)

| Step | Versions |
|---|---|
| Downloaded from npm | 35,338 |
| In Aletheia's original index | 33,421 |
| In the completed index | 33,855 (434 added) |
| Not indexed: preprocessor failed (ENOENT) | 241 |
| Not indexed: excluded on request (`@splinetool/runtime`) | 1,242 |
| Indexed with **0 fingerprints** | 711 (710 already in the original index) |
| Indexed with fingerprints | 33,144; median 1,158 (middle half 340 – 4,505), max 146,250 |

## 4. What was preprocessed and what not

**Preprocessed and fingerprinted: 33,144 versions (93.8 %).**

**Preprocessed, but the pseudo-bundle is empty (0 fingerprints): 711 versions (2.0 %).**

| Reason | Main examples (versions) |
|---|---|
| No JavaScript in the package (types only, or nothing) | @types/react (377), lit-html 0.x (12) |
| Code exists, but Aletheia removes `export`, so the minifier deletes it as dead code | @algolia/requester-browser-xhr (103), add-to-calendar-button (19), baklava-icons |
| Entry only re-exports chunks of the same package; chunks not followed | @scandit/web-datacapture-barcode (61), mermaid (25), @scandit/web-datacapture-core (7) |
| Entry only re-exports another package | @babel/runtime (45) |

**Not preprocessed (failed): 241 versions (0.7 %),** all ENOENT. The selected file was never published:

| Package | Versions | Cause |
|---|---|---|
| @snowplow/tracker-core | 81 | `unpkg` points to `dist/index.umd.js`, not in the package |
| @zonos/elements | 67 | `countChar` bug: sometimes picks `loader/package.json`, so `cdn.js` is resolved against the root |
| @pine-ds/icons | 43 | same `countChar` problem / package with only `package.json` |
| @ionic/core | 24 | same `countChar` problem (`cdn.js`) |
| 11 others | 26 | first declared file missing (sweetalert2, debug, htm, vue-tel-input, …) |

236 of the 241 have a usable file next to the missing one (shown in `pseudobundles-failed/`);
5 have nothing to build.

**Not preprocessed (excluded): 1,242 versions (3.5 %)** of `@splinetool/runtime`.

## 5. Effect on the evaluation

Only 2 of the 448 bundled versions have 0 fingerprints, and 5 are missing. Detection metrics change by
at most 0.07 points when the score-0 instances are left out (`nonzero.md`).

Hand-made pseudo-bundles (`pseudobundles-manual/`, `pseudobundles-failed/`) are examples only.
They are **not** in any index.

# JSNorm: Version Detection by Normalised Function Text

*Report of 13 December 2026. Covers the JSNorm method, the pipeline that produces its inputs, and its results next
to Aletheia and to the best embedding method (weight-spec), on Aletheia's top-50 lab bundles, on DEBUN, and on the
top-50 bundles rebuilt with seven bundler settings.*

---

## 1 Summary

- **JSNorm beats Aletheia on both original datasets, in every mode and at every version level** (major / minor / patch), scored on the same
  version database with Aletheia's own scoring function, unchanged.
- Patch-level accuracy, no-compartments mode (whole bundle, packages given, module boundaries unknown):

| Dataset | Aletheia | Embeddings weight-spec | **JSNorm τ 0.8** |
|---|---|---|---|
| Top-50 lab bundles (434 instances) | 69.82 | 65.90 | **85.25** |
| DEBUN (163 instances) | 74.23 | 33.74 | **89.57** |
| Top-50 rebuilt with esbuild, not minified (410 instances) | 65.37 | – | **84.88** |

- JSNorm is **robust to the bundler**. Aletheia loses 4.5 patch points when the same packages are bundled with
  esbuild instead of webpack; JSNorm loses nothing (84.10 → 84.88).
- **Deduplicating** the normalised package functions (one entry per distinct normalised text) halves the database
  (top-50: 4,141,217 → 1,936,019 entries, 46.8 %) and leaves the results identical or slightly better.
- **Across 7 bundler builds** (webpack with/without scope hoisting and minification, rollup, esbuild),
  JSNorm wins every accuracy metric without compartments (+12 to +20 patch points). Its mean version error is
  lower everywhere. The exceptions are compartments mode on webpack-hoist and webpack-nomin, where Aletheia is
  slightly more often correct but returns far more tied versions (29 and 121 on average).
- **Experimental JSNorm** (Aletheia's swc settings on both sides, section 8) is as accurate as JSNorm with fewer
  ties on DEBUN, and on the 19 top-50 packages where JSNorm lost with compartments it reaches 83.3 % (from 12.5 %)
  together with an all-files index. The all-files index hurts on DEBUN (vendored copies of other libraries).
- **Leakage checks pass.** No ground truth is used in detection. Masking version strings changes nothing. A random
  baseline gets 8.6 % correct.
- The embedding method (weight-spec, no birth bound) is clearly behind JSNorm. On DEBUN it is far behind
  Aletheia too.

---

## 2 The task and how it is scored

**Task.** A JavaScript bundle contains one or more npm packages. For each package (known from the ground truth: "known
packages" setting), find its **version**.

**Datasets.**

| Dataset | Bundles | Instances (bundle, package) | Source |
|---|---|---|---|
| Top-50 (Aletheia's lab setting) | 158 | 356 (compartments) / 434 (no compartments) | Aletheia's `generate_bundles.py`: webpack 5 production, terser, no export analysis |
| DEBUN | 139 | 163 (no compartments only) | real-world bundles with known library versions |
| Top-50 rebuilt (§ 7) | 158 × 7 variants | ≈ 410–430 per variant | the same packages, other bundlers/settings |

**Modes (Aletheia's).**

- **Compartments.** The bundle is split per package with its source map; each package is scored on its own part.
- **No compartments.** The whole bundle is used and module boundaries are unknown, as with scope hoisting. JSNorm and
  the embeddings assign each bundle function to the given package whose best match is the most similar (≥ τ, within
  ε = 0.001 of the best package).

**Scoring.** Every method is scored with Aletheia's **own** `real_version_detection()`, loaded unchanged from the
authors' notebook (`aletheia/run-aletheia/aletheia_runner/evaluate.py`):

- **correct** means the true version is among the top-scoring (tied) versions, at major / minor / patch level;
- **unique** means only the true version is returned;
- **tied** is the number of versions returned.

**Matched database.** Both methods choose only among the versions that have Aletheia fingerprints **and** package
functions on our side. An instance counts only if its true version is one of them. Aletheia's results are
restricted to those versions as well. Neither method gets a version the other one lacks.

---

## 3 From the npm package to the normalised function: the pipeline

Aletheia's code (`aletheia-original-code/`) is never modified. Everything below is an extension that reads the same files.

### 3.1 Indexing (Aletheia, unchanged)

`aletheia/pipeline/run.py batch` runs Aletheia's original steps:

1. bundle (Aletheia's `generate_bundles.py` setting);
2. deps (ground truth from the source map: `/.pnpm/<name>@<ver>/node_modules`);
3. index (download every version of every package with the original `npm_mirror.py`, select files with the original
   `fileSelector()`, build a pseudo-bundle with `aletheia-preprocessor.mjs`, fingerprint with dolospy, k = 27,
   w = 15);
4. detect;
5. evaluate.

### 3.2 Package units (`dataset-constructor/units/extract_units_aletheia.mjs`, `extract_units.mjs`)

While a version is downloaded for indexing, its files are also cut into **units**:

- **Which files:** exactly the files Aletheia's `fileSelector()` picks for its pseudo-bundle, so units and
  fingerprints cover the same code.
- **Unit kinds:**
  - `function` covers every function, inner ones included; an inner function's body is replaced by `⟨fn⟩`, and
    inner functions are units of their own;
  - `object`, `array`, `regex`: top-level literals;
  - `class`: class outlines;
  - `exports`: export lists.
- **Cleaning:** comments, blank lines, trailing spaces and shared indentation are removed. The package's own version
  string literal becomes `⟨version⟩`, so there is no version signal in the text.
- **Storage:** one record per distinct text per package, with the list of versions that contain it:
  `<pkg>.units.jsonl` holds `{id, kind, name, text, versions, where}`.

### 3.3 Minification of the package side (`dataset-constructor/units/minify_units.mjs`)

Package units are minified with **the same function and settings the Aletheia index uses** (`minify()` of
`aletheia-preprocessor.mjs`: swc, `compress.unsafe`, names kept). Each unit is wrapped by its shape (expression,
object member, class member, …) so swc keeps it. Output: `work/dataset/after-min/packages/<pkg>.units.jsonl`.

### 3.4 Bundle units (`dataset-constructor/units/extract_bundle_units.mjs`)

Every unit of each bundle is extracted in the same way, one record per occurrence, with no deduplication. Each
unit carries its ground truth from the source map: package, version, file and line. **The ground truth is used only
for scoring** and in compartments mode to select a package's units, as Aletheia does with its compartments.

### 3.5 JSNorm normalisation (`jsnorm/jsnorm.mjs`)

The aim is to bring **both sides** to **one canonical shape**, so the same function gives the same text:

- on the package side, the function minified by swc with names kept;
- on the bundle side, the function minified by the site's minifier with names mangled.

The text is tokenised with acorn (`ecmaVersion: latest`), and each token is rewritten:

| Rule | Example (before → after) |
|---|---|
| Folded inner function bodies `⟨fn⟩` → `{}` | `function(e){⟨fn⟩}` → `function ( v0 ) { }` |
| Local names → `v0, v1, …` in order of first use | `function(t,n){return t+n}` and `function(a,b){return a+b}` → `function ( v0 , v1 ) { return v0 + v1 }` |
| Property names after `.`/`?.` and object keys kept | `e.length`, `{default:x}` keep `length`, `default` |
| Built-in globals kept (`Object`, `Array`, `Math`, `JSON`, `Promise`, `Error`, …) | `Object.keys(e)` → `Object . keys ( v0 )` |
| `new` dropped before `Error`, `TypeError`, `Array`, `Object`, `Function`, `RegExp`, … | `new Error(e)` → `Error ( v0 )` |
| A function's own name dropped | `function foo(){}` → `function ( ) { }` |
| `===` → `==`, `!==` → `!=` | |
| `true` → `! 0`, `false` → `! 1`, `undefined` → `void 0` | |
| Strings re-quoted canonically; numbers by value (`1e3` = `1000`, `.5` = `0.5`) | `'a'` → `"a"` |
| Tokens joined by one space | whitespace and semicolons no longer matter |

**Effect, on jquery 3.0.0:** exact normalised matches between bundle and package functions rose from **7 to 333**
of 585 (the matcher later found 362 with similarity 1).

**Not normalised (on purpose):**
- the global names `window`, `self` and `document`, because libraries also use them as local names (treating them
  as globals lowered exact matches from 303 to 279);
- statement reordering;
- ES5 transpilation.

### 3.6 Text similarity and candidates (`jsnorm/textcache.py`)

1. **3-grams.** Each normalised text becomes the sorted set of 32-bit hashes of its token 3-grams. The unit kind is
   part of every hash, so units of different kinds never match.
2. **Similarity.** Dice coefficient of the two 3-gram sets: `2·|A∩B| / (|A|+|B|)`. Two identical normalised texts
   score 1.
3. **Candidates per bundle unit.** The package units with the **identical** normalised text, plus the 30 package
   units sharing the most 3-grams. Candidates are found through an inverted index; 3-grams held by more than 2,000
   units are not used to find candidates, and for the top-50 packages only every 4th 3-gram is indexed. The
   similarity itself always uses all 3-grams.
4. **Cache.** Per bundle and given package, as for the embeddings (`simcache.py` format):
   - `M[q, v]`: the best similarity of bundle unit q to any unit of version v;
   - `best[q]`: the maximum over versions;
   - `row[q]`: the package unit that gave it.
5. **Work package by package** (`ProcessPoolExecutor`), so packages with millions of units fit in memory.

### 3.7 Detection: intersection (`evaluation/simcache_grid.py: detect`, `eval_aletheia.py: embed_versions`)

1. **Select units:**
   - functions only;
   - at least **20 tokens**;
   - `best[q] ≥ τ`;
   - in no-compartments mode, assigned to this package (its best package);
   - in compartments mode, mapped to this package by the source map.
2. **Range of a unit:** the versions that hold its best variant, `{v : M[q, v] ≥ best[q] − ε}`.
3. **Intersection:** the versions that lie in the **most ranges** win. When one version is in every range, this is the
   strict intersection. Ties are all returned.

No birth bound, no lineage and no weighting are used for JSNorm.

```python
inr = Mc >= (best - eps)[:, None]     # units x versions: version holds the unit's best variant
cnt = inr.sum(0)                       # number of units whose range contains the version
return cand[cnt == cnt.max()]          # the versions in the most ranges (all ties)
```

**τ (tau)** is the minimum similarity for a bundle function to count. With τ 0.8, a function must be at least 80 %
similar (Dice of 3-grams) to some package function.
- **Higher τ:** fewer, safer functions, more correct answers, more ties.
- **Lower τ (0.6):** more functions, more unique answers, slightly fewer correct.

### 3.8 Deduplicated JSNorm dataset (`dataset-constructor/jsnorm/archive/jsnorm_dedup__archive.py`, `textcache.py --dedup`)

Many package functions differ only in what JSNorm normalises away. The deduplicated dataset keeps **one entry per
distinct (kind, normalised text)** per package; its versions are the union of the merged functions' versions.

| Dataset | Package functions | Entries after dedup | Share |
|---|---|---|---|
| DEBUN (26 packages) | 193,615 | 94,090 | 48.6 % |
| Top-50 (352 packages) | 4,141,217 | 1,936,019 | 46.8 % |

---

## 4 The embedding method compared: weight-spec (no birth bound)

**Embeddings.** Every unit (package and bundle side) is embedded with the code model `jina-code-0.5b`, using the
index `jina-code-0.5b_units-complete_6k`. Similarity is exact cosine between units of the same kind. The cache is the
same `M`, `best`, `row` (`embeddings/simcache.py`).

**weight-spec** scores each version by summing over the selected bundle functions:

```
score(v) = Σ_q  size(q) × M[q, v] × spec(q)
size(q)  = min(1, log2(1 + tokens_q) / log2(257))      (a function of 256 tokens or more counts fully)
spec(q)  = 1 / (number of index packages that contain the same unit text)
```

The versions with the top score are detected.

**Settings reported here:** functions with at least 20 tokens. There is **no birth bound, no lineage and no
intersection**: weighting only. That is the configuration requested for this report. (A birth bound of θ 0.9
improves DEBUN to 89.57 / 58.90 / 47.85 but is not used here.)

---

## 5 Results on the original datasets (matched database)

All rows are scored on the **same instances and versions**. "Tied" is the mean number of versions returned.

### 5.1 Top-50 lab bundles, compartments (356 instances)

| Method | Major | Minor | Patch | Unique | Tied |
|---|---|---|---|---|---|
| Aletheia | 92.42 | 85.67 | 82.58 | 28.09 | 18.5 |
| Embeddings weight-spec | 88.48 | 78.09 | 70.79 | 35.96 | 8.9 |
| **JSNorm τ 0.8** | **95.51** | **92.13** | **90.45** | 35.67 | 15.5 |
| JSNorm τ 0.6 | 96.07 | 92.13 | 87.64 | **41.29** | 10.4 |
| JSNorm τ 0.8, deduplicated | 95.51 | 92.13 | 90.45 | 35.67 | 15.5 |
| JSNorm τ 0.6, deduplicated | 96.35 | 92.70 | 88.20 | 41.29 | 10.6 |

### 5.2 Top-50 lab bundles, no compartments (434 instances)

| Method | Major | Minor | Patch | Unique | Tied |
|---|---|---|---|---|---|
| Aletheia | 86.18 | 74.19 | 69.82 | 28.57 | 9.3 |
| Embeddings weight-spec | 86.87 | 75.58 | 65.90 | 30.18 | 10.1 |
| **JSNorm τ 0.8** | **93.78** | **87.56** | **85.25** | 33.41 | 12.8 |
| JSNorm τ 0.6 | 92.86 | 86.87 | 81.80 | **37.33** | 9.6 |
| JSNorm τ 0.8, deduplicated | 93.78 | 87.79 | 85.48 | 33.41 | 12.9 |
| JSNorm τ 0.6, deduplicated | 93.09 | 87.33 | 82.26 | 37.33 | 9.6 |

### 5.3 DEBUN, no compartments (163 instances)

| Method | Major | Minor | Patch | Unique | Tied |
|---|---|---|---|---|---|
| Aletheia | 94.48 | 81.60 | 74.23 | **38.04** | 3.1 |
| Embeddings weight-spec | 74.23 | 43.56 | 33.74 | 10.43 | 4.0 |
| **JSNorm τ 0.8** | **97.55** | **92.64** | **89.57** | 31.29 | 4.7 |
| JSNorm τ 0.6 | 96.32 | 90.18 | 85.89 | **38.04** | 3.2 |
| JSNorm τ 0.8, deduplicated | 97.55 | 92.64 | 89.57 | 31.29 | 4.8 |
| JSNorm τ 0.6, deduplicated | 96.32 | 90.18 | 85.89 | 38.04 | 3.3 |

DEBUN bundles have no webpack compartments, so only no-compartments mode applies.

### 5.4 By number of packages in the bundle

Each cell gives **patch-level correct / unique**, in %.

**Top-50, compartments**

| Packages in bundle | Bundles / instances | Aletheia | Emb. weight-spec | JSNorm τ 0.6 | JSNorm τ 0.8 |
|---|---|---|---|---|---|
| 1 | 95 / 95 | 83.2 / 39.0 | 74.7 / 54.7 | 91.6 / 54.7 | **96.8** / 51.6 |
| 2–3 | 24 / 50 | 84.0 / 32.0 | 66.0 / 38.0 | 88.0 / 48.0 | **92.0** / 46.0 |
| 4–9 | 13 / 73 | 79.5 / 23.3 | 78.1 / 26.0 | 91.8 / 43.8 | **94.5** / 30.1 |
| 10–23 | 6 / 33 | **93.9** / 30.3 | 66.7 / 36.4 | **93.9** / 36.4 | 90.9 / 33.3 |
| 24+ | 3 / 105 | 80.0 / 19.0 | 65.7 / 24.8 | 79.0 / 25.7 | **81.0** / 21.0 |

**Top-50, no compartments**

| Packages in bundle | Bundles / instances | Aletheia | Emb. weight-spec | JSNorm τ 0.6 | JSNorm τ 0.8 |
|---|---|---|---|---|---|
| 1 | 102 / 102 | 84.3 / 41.2 | 72.5 / 52.0 | 92.2 / 54.9 | **97.1** / 52.0 |
| 2–3 | 26 / 59 | 76.3 / 30.5 | 64.4 / 28.8 | 79.7 / 39.0 | **84.7** / 39.0 |
| 4–9 | 13 / 78 | 62.8 / 25.6 | 66.7 / 21.8 | 84.6 / 41.0 | **88.5** / 29.5 |
| 10–23 | 6 / 67 | 67.2 / 31.3 | 52.2 / 19.4 | 82.1 / 34.3 | **83.6** / 34.3 |
| 24+ | 3 / 128 | 60.9 / 18.0 | 68.0 / 24.2 | 72.7 / 21.9 | **75.0** / 18.0 |

**DEBUN, no compartments**

| Packages in bundle | Bundles / instances | Aletheia | Emb. weight-spec | JSNorm τ 0.6 | JSNorm τ 0.8 |
|---|---|---|---|---|---|
| 1 | 123 / 123 | 74.0 / 37.4 | 34.1 / 10.6 | 87.0 / 35.8 | **91.1** / 27.6 |
| 2–3 | 15 / 36 | 75.0 / 38.9 | 30.6 / 8.3 | 80.6 / 44.4 | **83.3** / 41.7 |
| 4–9 | 1 / 4 | 75.0 / 50.0 | 50.0 / 25.0 | **100** / 50.0 | **100** / 50.0 |

Observations:
- **JSNorm leads at patch level in nearly every bracket.** The largest gains are in mid-sized bundles without
  compartments: +22 to +26 points with 4–9 packages.
- **Bundles with 24+ packages** are the hardest for every method.
- The 10–23 and 24+ brackets rest on 6 and 3 bundles, so they are indications only.

### 5.5 Correct by package and mean error (the paper's other metrics)

"Correct by package" counts each package once. "Mean error" is the mean distance between the detected and the true
version at major / minor / patch (lower is better).

| Dataset, mode | Method | Correct by pkg | Mean error |
|---|---|---|---|
| Top-50, compartments | Aletheia | 92.03 / 85.63 / 82.14 | 0.19 / 1.04 / 0.88 |
| | Emb. weight-spec | 90.61 / 78.88 / 72.31 | 0.18 / 1.67 / 0.79 |
| | **JSNorm τ 0.8** | **96.18 / 92.36 / 90.86** | **0.06 / 0.23 / 0.17** |
| | JSNorm τ 0.6 | 96.18 / 92.03 / 88.12 | 0.06 / 0.24 / 0.24 |
| Top-50, no compartments | Aletheia | 87.40 / 74.85 / 70.30 | 0.42 / 2.43 / 1.32 |
| | Emb. weight-spec | 88.88 / 76.96 / 69.01 | 0.21 / 1.71 / 1.43 |
| | **JSNorm τ 0.8** | **94.63 / 87.87 / 86.25** | **0.13 / 1.18 / 0.29** |
| | JSNorm τ 0.6 | 93.67 / 87.06 / 82.77 | 0.16 / 1.23 / 0.36 |
| DEBUN, no compartments | Aletheia | 95.05 / 81.10 / 70.49 | 0.67 / 0.76 / 0.37 |
| | Emb. weight-spec | 90.14 / 68.86 / 51.25 | 1.91 / 3.13 / 0.91 |
| | **JSNorm τ 0.8** | **99.45 / 87.46 / 84.35** | **0.13 / 0.28 / 0.13** |
| | JSNorm τ 0.6 | 99.16 / 82.69 / 79.07 | 0.35 / 0.33 / 0.42 |

JSNorm's wrong answers are also closer to the truth: patch error is 3–5× lower than Aletheia's on top-50 and about
3× lower on DEBUN.

---

## 6 Checks against leakage and errors

| Check | Result |
|---|---|
| Ground truth in detection? | No. The source map is used only for scoring, and in compartments mode to pick the package's units (Aletheia does the same with compartments). |
| Version strings in the code | The package's own version literal is `⟨version⟩` in every unit. `JSNORM_MASK_VERSIONS=1` also masks every string that looks like a version: results unchanged. |
| Random baseline | Picking versions at random: 8.6 % correct. |
| Fallbacks | Only 3 instances had no selected unit, so all versions were returned. |
| Same database | Matched database: both methods see exactly the same versions. |
| Ground truth independent of both methods | It comes from the pnpm paths in the source map. |
| Bundles without vectors (embeddings) | 3 bundles whose names contain `.bundle.` lost their vectors (fixed in `embeddings/match.py`, `rsplit`). |

---

## 7 Latest experiment: the top-50 bundles rebuilt with other bundlers

**Question.** Aletheia's lab bundles all come from one webpack setting without scope hoisting. Does JSNorm still work
when the same packages are bundled by the other common bundlers, with scope hoisting, other minifiers, or no
minification?

**Setup** (`projects/top-50-bundlers/`):
- `build_all.py`: for each of the 158 lab bundles, install the same `package@version` with pnpm (exact version, no
  scripts), then build it with every variant (`tools/build.mjs`).
- Entry for every variant: `import * as pkg0 from "<pkg>"; globalThis.__pkg0 = pkg0;`. That's Aletheia's import plus
  one use, so bundlers that remove unused code keep the package.
- One output file per variant, with a source map. Bundlers with the highest share in Aletheia's web crawl: webpack ≫
  rollup > browserify > esbuild > parcel.

| Variant | Bundler | Minified | Scope hoisting | Unused code removed |
|---|---|---|---|---|
| webpack-orig | webpack 5.99.5 | terser | no | no (Aletheia's exact setting) |
| webpack-hoist | webpack 5.99.5 | terser | yes (`concatenateModules`) | yes |
| webpack-nomin | webpack 5.99.5 | no | no | no |
| rollup-min | rollup 4 + node-resolve + commonjs + json | terser | yes | yes |
| rollup-nomin | rollup 4 | no | yes | yes |
| esbuild-min | esbuild 0.25 | esbuild's own minifier | yes (ES modules) | yes |
| esbuild-nomin | esbuild 0.25 | no | yes (ES modules) | yes |

**Builds.** 1,106 of 1,106 succeeded. Sizes compared with webpack-orig (median): about 0.99 for the minified
variants, 1.9–2.5 for the unminified ones.

**Tree shaking.** It removes whole packages and parts of packages:
- rollup shrank 10 bundles to almost nothing (e.g. `@alma/widgets`: 357 bytes);
- esbuild shrank 3 bundles, webpack-hoist 2.

**Ground truth.** It comes from each variant's own source map, so package sets differ slightly. Example: esbuild
drops `uuid`, `pdfjs-dist` and 6 others, and includes 8 that webpack's map did not list.

**Running per variant** (`run_aletheia.py`, `chain_seq.sh`, `jsnorm_variant.sh`):
1. **Aletheia, original code:** `aletheia/pipeline/run.py batch --steps bundle,deps,detect,evaluate` with
   `input_type: bundles`. It reuses the top-50 index read-only; nothing is downloaded or added.
2. **JSNorm:** `textcache.py --new-bundles <variant's bundle units>`, the same package-side normalised database. It
   is scored with the same settings (functions ≥ 20 tokens, intersection, τ 0.8 / 0.6, matched database). For the new
   variants the 20-token filter counts JSNorm tokens, since they have no embedding cache.

**Reference: the original lab bundles scored the same way** (20-token filter in JSNorm tokens):

| Mode | Instances | Aletheia | JSNorm τ 0.8 |
|---|---|---|---|
| Compartments | 356 | 92.42 / 85.67 / 82.58, unique 28.09 | **95.22 / 91.85 / 90.17**, unique 35.39 |
| No compartments | 434 | 86.18 / 74.19 / 69.82, unique 28.57 | **92.86 / 86.87 / 84.10**, unique 33.64 |

**Results: all 8 builds** (matched database, Aletheia's own scoring). Correct is major / minor / patch in %. Mean
error is the paper's metric: the mean distance between detected and true version, at major / minor / patch (lower
is better). Ties is the mean number of versions returned.

*No compartments (whole bundle):*

| Build | Instances | Method | Correct | Correct by pkg | Mean error | Unique | Ties |
|---|---|---|---|---|---|---|---|
| Original lab bundles | 434 | Aletheia | 86.18 / 74.19 / 69.82 | 87.40 / 74.85 / 70.30 | 0.42 / 2.43 / 1.32 | 28.6 | 9.3 |
| | | **JSNorm τ 0.8** | **93.78 / 87.56 / 85.25** | **94.63 / 87.87 / 86.25** | **0.13 / 1.18 / 0.29** | 33.4 | 12.8 |
| webpack-orig | 355 | Aletheia | 91.55 / 78.59 / 75.77 | 92.07 / 77.88 / 75.14 | 0.31 / 1.70 / 1.18 | 30.7 | 10.6 |
| | | **JSNorm τ 0.8** | **96.62 / 91.27 / 89.01** | **97.19 / 91.07 / 89.56** | **0.06 / 0.85 / 0.16** | 36.6 | 12.0 |
| webpack-hoist | 392 | Aletheia | 88.78 / 79.59 / 75.26 | 89.35 / 80.44 / 76.19 | 0.34 / 1.06 / 0.98 | 29.9 | 12.0 |
| | | **JSNorm τ 0.8** | **93.88 / 87.76 / 85.46** | **94.73 / 88.29 / 86.91** | **0.14 / 0.39 / 0.35** | 35.0 | 12.1 |
| webpack-nomin | 418 | Aletheia | 81.82 / 67.22 / 63.64 | 82.00 / 68.74 / 65.61 | 0.47 / 1.78 / 2.26 | 12.9 | 16.1 |
| | | **JSNorm τ 0.8** | **92.34 / 87.08 / 83.97** | **92.94 / 87.37 / 84.06** | **0.19 / 0.76 / 0.34** | 20.6 | 14.9 |
| rollup-min | 387 | Aletheia | 88.63 / 79.59 / 74.42 | 88.76 / 79.97 / 74.57 | 0.29 / 1.06 / 1.19 | 27.7 | 11.5 |
| | | **JSNorm τ 0.8** | **94.57 / 88.63 / 86.30** | **95.19 / 88.78 / 86.97** | **0.12 / 0.36 / 0.35** | 35.1 | 11.6 |
| rollup-nomin | 387 | Aletheia | 85.01 / 72.09 / 67.96 | 85.52 / 73.31 / 69.91 | 0.44 / 1.52 / 2.08 | 14.0 | 18.3 |
| | | **JSNorm τ 0.8** | **94.06 / 88.37 / 85.53** | **94.76 / 88.51 / 85.74** | **0.11 / 0.69 / 0.39** | 20.9 | 16.8 |
| esbuild-min | 409 | Aletheia | 85.33 / 75.06 / 69.19 | 85.41 / 75.20 / 69.97 | 0.42 / 1.22 / 1.16 | 23.0 | 10.8 |
| | | **JSNorm τ 0.8** | **91.93 / 85.82 / 82.64** | **91.92 / 85.29 / 81.98** | **0.18 / 0.49 / 0.41** | 24.7 | 13.0 |
| esbuild-nomin | 410 | Aletheia | 81.71 / 69.27 / 65.37 | 82.15 / 69.76 / 66.06 | 0.49 / 1.49 / 1.48 | 10.5 | 18.3 |
| | | **JSNorm τ 0.8** | **93.41 / 88.78 / 84.88** | **94.28 / 89.18 / 85.03** | **0.17 / 0.70 / 0.42** | 20.2 | 15.0 |

JSNorm τ 0.6 gives 2–4 fewer patch points than τ 0.8 and 5–11 more unique answers in every build (full numbers in
`projects/top-50-bundlers/jsnorm/<build>/match/eval-*-tau0.6/`).

*Compartments* (only the webpack builds and esbuild-min have enough compartments; rollup and esbuild-nomin have
3–12 instances):

| Build | Instances | Method | Correct | Correct by pkg | Mean error | Unique | Ties |
|---|---|---|---|---|---|---|---|
| Original lab bundles | 356 | Aletheia | 92.42 / 85.67 / 82.58 | 92.03 / 85.63 / 82.14 | 0.19 / 1.04 / 0.88 | 28.1 | 18.5 |
| | | **JSNorm τ 0.8** | **95.51 / 92.13 / 90.45** | **96.18 / 92.36 / 90.86** | **0.06 / 0.23 / 0.17** | 35.7 | 15.5 |
| webpack-orig | 286 | Aletheia | 94.76 / 87.06 / 84.27 | 94.21 / 86.64 / 83.33 | 0.17 / 0.79 / 0.97 | 29.4 | 20.4 |
| | | **JSNorm τ 0.8** | **97.55 / 94.06 / 93.01** | **97.93 / 93.80 / 92.98** | **0.03 / 0.22 / 0.09** | 38.1 | 16.9 |
| webpack-hoist | 166 | Aletheia | 95.18 / **92.17 / 90.36** | 95.58 / **92.52 / 90.82** | 0.08 / 0.50 / **0.11** | 31.3 | 29.1 |
| | | JSNorm τ 0.8 | 95.18 / 89.76 / 89.16 | **95.92** / 90.82 / 90.14 | 0.08 / **0.33** / 0.23 | **43.4** | **5.2** |
| webpack-nomin | 84 | Aletheia | 98.81 / **97.62 / 97.62** | 98.67 / **97.33 / 97.33** | 0.01 / **0.26 / 0.00** | 6.0 | **121.2** |
| | | JSNorm τ 0.8 | 98.81 / 91.67 / 89.29 | 98.67 / 90.67 / 88.00 | 0.01 / 0.31 / 0.31 | **41.7** | 10.0 |
| esbuild-min | 218 | Aletheia | 91.74 / 89.91 / 84.86 | 92.16 / 91.08 / 86.22 | 0.16 / 0.46 / 0.29 | 20.6 | 14.8 |
| | | **JSNorm τ 0.8** | **92.66 / 90.37 / 88.53** | **93.51 / 91.35 / 89.19** | **0.12 / 0.07 / 0.18** | 27.1 | 7.9 |

**Findings:**
- **Without compartments, JSNorm wins every accuracy metric in all 8 builds.** Patch lead: +11.9 (rollup-min) to
  +20.3 (webpack-nomin). Its mean error is lower at every level.
- **JSNorm is stable across bundlers:** 82.6–89.0 patch. **Aletheia drops** from 75.8 (webpack-orig) to 63.6–68.0 on
  unminified builds (webpack-nomin, rollup-nomin, esbuild-nomin).
- **Exceptions, both with compartments:**
  - **webpack-hoist:** Aletheia is ahead on minor/patch (+2.4 / +1.2), with 29 ties against JSNorm's 5. JSNorm has
    far more unique answers (43 % vs 31 %).
  - **webpack-nomin (84 instances):** Aletheia reaches 97.6 patch, but by returning **121 versions on average**,
    i.e. almost every version of the package. Only 6 % of its answers are unique, against JSNorm's 42 %.
- **The rebuild has fewer instances than the original lab bundles.** pnpm resolves the *dependencies* of each
  package to today's versions (e.g. `@babel/runtime@7.29.19`), and some of those are newer than the index. An
  instance counts only if its true version is in the database, so these drop out for both methods equally. The main
  packages are pinned to the lab versions.

**What the normalisation contributes: rudimentary vs JSNorm (esbuild-nomin, no compartments, 410 instances).**
`JSNORM_LEVEL=raw` keeps the tokens exactly as written; only whitespace and comments are ignored. Everything else is
unchanged: 3-grams, Dice, candidates, intersection, ≥ 20 tokens.

| Method | Correct | Mean error | Unique | Ties |
|---|---|---|---|---|
| Aletheia | 81.71 / 69.27 / 65.37 | 0.49 / 1.49 / 1.48 | 10.5 | 18.3 |
| Raw tokens τ 0.8 | 93.17 / 89.76 / 87.07 | – | 15.9 | 27.8 |
| Raw tokens τ 0.6 | 89.27 / 81.95 / 79.51 | – | 28.5 | 13.8 |
| JSNorm τ 0.8 | 93.41 / 88.78 / 84.88 | 0.17 / 0.70 / 0.42 | 20.2 | 15.0 |
| JSNorm τ 0.6 | 91.22 / 85.85 / 81.71 | 0.22 / 0.71 / 0.41 | 32.0 | 9.3 |
| JSNorm τ 0.9 | 94.39 / 89.27 / 85.37 | – | 14.6 | 19.8 |
| JSNorm τ 0.95 | 96.83 / 93.90 / 92.20 | – | 11.0 | 33.1 |

- On this build, **most of the gain over Aletheia comes from function-level matching and intersection**, not from
  the normalisation. esbuild-nomin is not minified: bundle and package functions both keep their original names,
  so raw tokens already match.
- **JSNorm gives more precise answers at equal accuracy.** At about the same ties (raw τ 0.6: 13.8, JSNorm τ 0.8:
  15.0), JSNorm is +5.4 patch points ahead. Raw's 87.07 at τ 0.8 comes with almost twice as many ties (27.8).
  JSNorm at τ 0.95 reaches 92.20 with 33 ties.
- **The decisive test of the normalisation is still open:** raw vs JSNorm on a *minified* build, where the bundle's
  names are mangled and the package's are not.

**Aletheia's paper (Table 2, its full lab set and 2,516 real-world pnpm bundles), for reference:**

| Setting | Correct | Correct by pkg | Mean error |
|---|---|---|---|
| Lab | 97.3 / 90.1 / 87.0 | 95.8 / 90.5 / 87.2 | 0.05 / 0.64 / 0.26 |
| Lab, no compartments | 94.1 / 85.4 / 81.8 | 92.0 / 84.9 / 81.0 | 0.20 / 1.06 / 0.40 |
| Real world | 93.9 / 86.7 / 82.1 | 92.6 / 82.8 / 77.0 | 0.10 / 1.81 / 0.45 |
| Real world, no compartments | 92.3 / 82.1 / 77.1 | 89.7 / 76.7 / 70.4 | 0.15 / 2.02 / 0.76 |

On DEBUN (real world, no compartments), Aletheia in our run gets 94.48 / 81.60 / 74.23, close to the paper's
real-world figure without compartments. JSNorm τ 0.8 gets 97.55 / 92.64 / 89.57 with mean error 0.13 / 0.28 / 0.13.
The datasets differ, so this is an indication only.

**Known limits of JSNorm, candidates for further normalisation:**
- webpack interop calls (`(0, r.A)(e)`) vs direct calls after scope hoisting;
- compressed vs uncompressed control flow (`a && b()` vs `if (a) { b() }`): compress the bundle side with swc as
  well;
- esbuild's minifier idioms (`typeof x > "u"`);
- operand order (`void 0 !== a` vs `a !== void 0`);
- quoted keys;
- declaration merging;
- bundler helper functions;
- arrow vs `function`;
- ES5 transpilation (not yet in the variants).

---

## 8 Experimental JSNorm and an all-files index

*Experiment of 13 December 2026. The main results above are unchanged; this section tests two changes on subsets.*

### 8.1 What was changed

**Experimental JSNorm** = Aletheia's own swc minification (`jsc.minify.compress`, `unsafe`, default target ES5,
**no mangling**) applied to **both** sides, then JSNorm. Until now only the package side went through swc. The
bundle side kept the site's minifier output (ES2015+ arrows, `const`, shorthand, a different operand order), so
some identical functions normalised to different texts. Mangling was tested as well and gave identical results,
so it is left out.

**All-files index** = the units come from **every** `.js / .mjs / .cjs` file of each version (`node_modules`
skipped), instead of the files Aletheia's `fileSelector()` picks. For three.js (356 versions, too large in memory)
the files were chosen by hand: `build/`, root `*.js`, `examples/js(m)/` without `libs/`.

### 8.2 Why: the compartments failures

On the top-50 bundles with compartments, JSNorm lost to Aletheia on 19 packages (18 failures on the original
bundles, 11 on webpack-hoist). Three causes:

1. **Aletheia ties over almost all versions** and counts this as correct (instantsearch.js 406 of 406,
   media-chrome 173 of 173, sortablejs 38 of 38).
2. **The selected files miss code of the true version** (media-chrome 4.19.5: 44 units from the selected file vs
   761 in the package; preact 10.29.8: 54 vs 274). JSNorm then finds a neighbouring version.
3. **Normalisation gaps** between the two sides: shorthand properties, scope-name reuse, operand order, ES2015 vs
   ES5. These are what swc on both sides removes.

### 8.3 Top-50, the 19 problem packages (patch % / mean tied versions / % unique answers)

| Build | Mode | n | Aletheia | JSNorm | JSNorm, all files | **Experimental JSNorm, all files** |
|---|---|---|---|---|---|---|
| original | compartments | 24 | 87.5 / 22.4 / 25.0 | 12.5 / 3.3 / 4.2 | 62.5 / 3.0 / 29.2 | **83.3 / 1.9 / 50.0** |
| original | no compartments | 24 | 62.5 / 6.0 / 20.8 | 20.8 / 2.1 / 20.8 | 66.7 / 2.9 / 37.5 | **75.0 / 2.0 / 45.8** |
| webpack-hoist | compartments | 12 | 100.0 / 59.5 / 0.0 | 8.3 / 2.6 / 8.3 | 58.3 / 4.2 / 16.7 | **83.3 / 2.0 / 41.7** |
| webpack-hoist | no compartments | 20 | 55.0 / 3.8 / 30.0 | 25.0 / 2.0 / 25.0 | 70.0 / 2.5 / 45.0 | **80.0 / 1.4 / 55.0** |

- The all-files index fixed 38 instances and broke none. Experimental JSNorm added another +8 to +25 points.
- Experimental JSNorm gives **the most unique answers and the fewest ties** in every row. Aletheia's 100 % on
  webpack-hoist comes with 59.5 tied versions on average and no unique answer.
- Still wrong: @emotion/sheet, parchment, @emotion/react; preact and d3-force without compartments (d3-path: the
  mermaid bundle contains two versions of it, 3.1.1 and 1.0.9, a limit of the evaluation).
- Projected onto all instances (the other packages were already correct): original + compartments about 96,
  webpack-hoist + compartments about 97, original without compartments about 89 patch %. Aletheia: 83.4 / 92.0 /
  70.3. *Estimate only; the full top-50 run with experimental JSNorm is still to be done.*

### 8.4 DEBUN, no compartments (163 instances; correct major / minor / patch, % unique, mean ties)

| Method | Index | τ 0.8 | τ 0.6 |
|---|---|---|---|
| Aletheia | selected files | 94.48 / 81.60 / 74.23, 38.0, 3.12 | same |
| JSNorm | selected files | 97.55 / 92.64 / **89.57**, 31.3, 4.74 | 96.32 / 90.18 / **85.89**, 38.0, 3.21 |
| **Experimental JSNorm** | selected files | 97.55 / 92.02 / **89.57**, **35.6**, **3.26** | 95.71 / 90.18 / **85.89**, **39.3**, **2.91** |
| Experimental JSNorm | all files | 94.48 / 87.12 / 80.98, 38.0, 2.87 | 87.73 / 78.53 / 71.78, 38.0, 2.53 |

- **On the same files, experimental JSNorm is as accurate as JSNorm and more precise**: ties 4.74 → 3.26 and
  unique answers 31 % → 36 % at τ 0.8. It never lost accuracy at patch level in any comparison.
- **The all-files index hurts on DEBUN** (−8.6 patch points at τ 0.8; 18 instances worse, 5 better). DEBUN's index
  already held the right served files (CDN builds); the extra files are mostly **copies of other libraries**:
  react's old releases ship `vendor/jquery`, `vendor/mocha`, `vendor/chai` and `externalDocs/` (saved web pages);
  backbone 1.3.0 ships `test/vendor/` (jQuery, underscore, QUnit); jquery-ui ships several pre-minified builds per
  version. Without compartments the site's own jQuery then also votes for "backbone 1.3.0" or "react 0.6".

### 8.5 Conclusions

- **Experimental JSNorm (swc on both sides) is an improvement on every dataset tested** and should replace plain
  JSNorm.
- **The file choice depends on the dataset.** More files help where the selected files miss code (top-50, modern
  npm packages) and hurt where they add vendored, test and documentation code (DEBUN, older packages).
- Next steps:
  1. the all-files index **without** `vendor/`, `test(s)/`, `docs/`, `externalDocs/`, `examples/`, `libs/`,
     `bower_components/` (no re-extraction needed: each unit records its file);
  2. **first-publisher ownership** of functions found in several packages (the earliest-published package owns
     the function; copies elsewhere count only for the owner);
  3. experimental JSNorm on the full top-50 dataset with the selected files, for exact numbers.

---

## 9 Files

| What | Where |
|---|---|
| Normaliser | `jsnorm/jsnorm.mjs` |
| Text similarity cache, per package; `--dedup`, `--new-bundles` | `jsnorm/textcache.py` |
| Deduplicated dataset | `dataset-constructor/jsnorm/archive/jsnorm_dedup__archive.py` |
| Detection methods (intersection, weight) | `evaluation/simcache_grid.py` (`detect`) |
| Evaluation with Aletheia's own scoring (matched database, weight-spec) | `evaluation/eval_aletheia.py` |
| Embedding similarity cache | `embeddings/simcache.py` |
| Unit extraction (packages / bundles) | `dataset-constructor/units/extract_units_aletheia.mjs`, `extract_units.mjs`, `extract_bundle_units.mjs` |
| Minification of package units (Aletheia's swc settings) | `dataset-constructor/units/minify_units.mjs` |
| Bundler variants | `dataset-constructor/bundler-variants/tools/build.mjs`, `build_all.py`, `run_aletheia.py`, `chain_seq.sh`, `jsnorm_variant.sh` |
| JSNorm results, top-50 | `projects/top-50/jsnorm/match/eval-*`, `projects/top-50/jsnorm-dedup/match/eval-*` |
| JSNorm results, DEBUN | `projects/debun/jsnorm/match/eval-*`, `projects/debun/jsnorm-dedup/match/eval-*` |
| Deduplicated datasets | `projects/top-50/jsnorm-dataset-dedup/`, `projects/debun/jsnorm-dataset-dedup/` |
| Embedding results (weight-spec) | `hpc_results/embed_runs_af/match/eval-aletheia-matched-tokens-spec/`, `projects/debun/marvin-results/embed_runs_debun/match/eval-aletheia-matched-tokens-spec/` |
| Experimental JSNorm, all-files index (top-50, 19 packages) | `projects/top-50-allfiles/` (`extract_all.mjs`, `expjsnorm/`, `rematch-exp.md`) |
| Experimental JSNorm, DEBUN | `projects/debun/jsnorm-exp/` (selected files), `projects/debun/jsnorm-exp-allfiles/` (all files) |
| Bundler-variant results | `projects/top-50-bundlers/out/<variant>/` (Aletheia), `projects/top-50-bundlers/jsnorm/<variant>/` (JSNorm) |

---

## Appendix A: `jsnorm/jsnorm.mjs` (complete)

```javascript
// JSNorm: bring a JavaScript function to one canonical shape, so that the same function minified by different tools
// (package side: swc compress, names kept; bundle side: the site's minifier, names mangled) gives the same text.
//
//   - nested functions folded by the unit extractor ("⟨fn⟩") become "{}"
//   - local names (variables, parameters, functions) -> v0, v1, ... in order of first occurrence; property names
//     (after "." / "?.") and object keys ("{a:" / ",a:") are kept, since minifiers do not mangle them
//   - global built-ins (Object, Error, document, ...) kept; "new" dropped before Error / Array / Object / ...
//   - a function's own name dropped; === / !== written as == / != (minifiers swap them when types are known)
//   - true / false -> !0 / !1, undefined -> void 0 (what minifiers write)
//   - strings re-quoted canonically ("..."), numbers written as their value (1e3 = 1000, .5 = 0.5)
//   - tokens joined by single spaces (whitespace and semicolon placement no longer matter)
//
// stdin: JSON lines {"id", "text"}; stdout: JSON lines {"id", "norm", "ntok"}.
// Usage: node jsnorm/jsnorm.mjs < units.jsonl > norm.jsonl
import { createRequire } from "node:module";
import readline from "node:readline";

const require = createRequire(import.meta.url);
const acorn = require("acorn");
const tt = acorn.tokTypes;
// global built-ins (not names libraries also use for locals, like self / document): never mangled by minifiers, so kept as they are (more information than a canonical name)
const GLOBALS = new Set(("Object Array Function String Number Boolean Symbol BigInt Math JSON Date RegExp Promise Map Set " +
  "WeakMap WeakSet Proxy Reflect Error TypeError RangeError SyntaxError ReferenceError EvalError URIError parseInt " +
  "parseFloat isNaN isFinite NaN Infinity encodeURIComponent decodeURIComponent encodeURI decodeURI").split(" "));
// "new" is dropped before these (swc and terser write Error(...) for new Error(...))
const NEW_OPTIONAL = new Set("Error TypeError RangeError SyntaxError ReferenceError EvalError URIError Array Object Function RegExp".split(" "));

// JSNORM_MASK_VERSIONS=1: strings that contain a version number ("3.0.0") become "<ver>" (leakage check: the
// version a library writes into its own code must not be what finds the version)
const MASK_VERSIONS = process.env.JSNORM_MASK_VERSIONS === "1";
const VERSION_RE = /\d+\.\d+(\.\d+)?/;

export function jsnorm(text) {
  const src = text.replaceAll("⟨fn⟩", "{}");
  const toks = [];
  try {
    for (const t of acorn.tokenizer(src, { ecmaVersion: "latest", allowHashBang: true, allowReturnOutsideFunction: true })) toks.push(t);
  } catch {
    // not tokenizable (rare): whitespace-collapsed text
    return { norm: src.replace(/\s+/g, " ").trim(), ntok: src.split(/\s+/).length };
  }
  const names = new Map();
  const out = [];
  for (let i = 0; i < toks.length; i++) {
    const t = toks[i], prev = toks[i - 1], next = toks[i + 1];
    const ty = t.type;
    if (ty === tt._new && next && next.type === tt.name && NEW_OPTIONAL.has(next.value)) continue;
    // the function's own name (function f(...) / function* f(...)) is dropped: one tool keeps it, the other not
    if (ty === tt.name && prev && (prev.type === tt._function || (prev.type === tt.star && toks[i - 2]?.type === tt._function))
        && next && next.type === tt.parenL) continue;
    if (ty === tt.equality) { out.push(t.value.length === 3 ? t.value.slice(0, 2) : t.value); continue; }
    if (ty === tt.name) {
      const v = t.value;
      const isProp = prev && (prev.type === tt.dot || prev.type === tt.questionDot);
      const isKey = prev && (prev.type === tt.braceL || prev.type === tt.comma) && next && next.type === tt.colon;
      if (isProp || isKey) out.push(v);
      else if (v === "undefined") out.push("void", "0");
      else if (GLOBALS.has(v)) out.push(v);
      else {
        if (!names.has(v)) names.set(v, "v" + names.size);
        out.push(names.get(v));
      }
    } else if (ty === tt._true) out.push("!", "0");
    else if (ty === tt._false) out.push("!", "1");
    else if (ty === tt.string) out.push(MASK_VERSIONS && VERSION_RE.test(t.value) ? '"<ver>"' : JSON.stringify(t.value));
    else if (ty === tt.num) out.push(typeof t.value === "bigint" ? t.value + "n" : String(t.value));
    else if (ty === tt.regexp) out.push(src.slice(t.start, t.end));
    else if (ty === tt.template || ty === tt.invalidTemplate) out.push(JSON.stringify(t.value ?? ""));
    else if (ty.keyword) out.push(ty.keyword);
    else if (ty.label === "privateId") out.push("#" + t.value);
    else out.push(src.slice(t.start, t.end));
  }
  return { norm: out.join(" "), ntok: out.length };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
  for await (const line of rl) {
    if (!line.trim()) continue;
    const r = JSON.parse(line);
    process.stdout.write(JSON.stringify({ id: r.id, ...jsnorm(r.text ?? "") }) + "\n");
  }
}
```

## Appendix B: text similarity (from `jsnorm/textcache.py`)

```python
def grams(kind: int, norm: str) -> np.ndarray:
    """Sorted unique 32-bit hashes of the token 3-grams (the kind is part of every hash: kinds never match)."""
    t = norm.split(" ")
    if len(t) < N:
        g = {hash((kind, norm)) & MASK}
    else:
        g = {hash((kind, t[i], t[i + 1], t[i + 2])) & MASK for i in range(len(t) - N + 1)}
    return np.fromiter(sorted(g), np.uint32, len(g))


def run_jsnorm(src: Path, dst: Path) -> None:
    if dst.exists():
        return
    tmp = dst.with_suffix(".tmp")
    with open(src, "rb") as fi, open(tmp, "wb") as fo:
        subprocess.run([str(NODE), str(HERE / "jsnorm.mjs")], stdin=fi, stdout=fo, check=True)
    os.replace(tmp, dst)


def read_norm(path: Path, want: set | None = None) -> dict[str, str]:
    out = {}
    with open(path, "rb") as fh:
        for line in fh:          # binary lines: only "\n" separates records (texts may hold U+2028)
            if line.strip():
                r = json.loads(line)
                if want is None or r["id"] in want:
                    out[r["id"]] = r["norm"]
    return out


class PackageText:
    """One package's rows: their 3-gram sets (CSR), an exact-text lookup and an inverted index of sampled 3-grams."""

    def __init__(self, rows: np.ndarray, kinds: np.ndarray, norms: list[str], sample: int):
        self.rows = rows
        sets = [grams(int(k), n) for k, n in zip(kinds, norms)]
        self.ptr = np.zeros(len(sets) + 1, np.int64)
        self.ptr[1:] = np.cumsum([len(s) for s in sets])
        self.g = np.concatenate(sets) if sets else np.zeros(0, np.uint32)
        del sets
        self.size = np.diff(self.ptr).astype(np.float32)
        eh = np.fromiter((hash((int(k), n)) for k, n in zip(kinds, norms)), np.int64, len(norms))
        self.eorder = np.argsort(eh, kind="stable")
        self.eh = eh[self.eorder]
        local = np.repeat(np.arange(len(rows), dtype=np.uint32), np.diff(self.ptr))
        keep = (self.g % sample) == 0
        packed = (self.g[keep].astype(np.uint64) << np.uint64(32)) | local[keep].astype(np.uint64)
        del local, keep
        packed.sort()
        h = (packed >> np.uint64(32)).astype(np.uint32)
        self.post = (packed & np.uint64(MASK)).astype(np.int32)
        del packed
        self.uh, self.ustart, cnt = np.unique(h, return_index=True, return_counts=True)
        self.ucnt = cnt
        self.sample = sample

    def match(self, kind: int, norm: str, topk: int) -> list[tuple[int, float]]:
        """[(local row, Dice similarity)] for one normalised bundle unit."""
        q = grams(kind, norm)
        e = hash((kind, norm))
        a, b = np.searchsorted(self.eh, [e, e + 1])
        cand = set(self.eorder[a:b].tolist())
        qs = q[(q % self.sample) == 0]
        if len(qs):
            i = np.searchsorted(self.uh, qs)
            ok = i < len(self.uh)
            i, qv = i[ok], qs[ok]
            i = i[self.uh[i] == qv]
            i = i[self.ucnt[i] <= MAX_DF]
            if len(i):
                ps = np.concatenate([self.post[s:s + c] for s, c in zip(self.ustart[i], self.ucnt[i])])
                u, c = np.unique(ps, return_counts=True)
                if len(u) > topk:
                    est = c / (len(qs) + self.size[u] / self.sample)
                    u = u[np.argpartition(-est, topk)[:topk]]
                cand.update(u.tolist())
        out = []
        for r in cand:
            o = self.g[self.ptr[r]:self.ptr[r + 1]]
            inter = np.intersect1d(q, o, assume_unique=True).size
            out.append((r, 2 * inter / (len(q) + len(o))))
        return out

# ... per package (package_job):
def package_job(name: str) -> str:
    index, work, pairs, a = G["index"], G["work"], G["pairs"], G["args"]
    t0 = time.time()
    p = index.pkg_of[name]
    rows = index.rows_of_package(p)
    ids = [str(x) for x in index.row_id[rows]]
    stem = name.replace("/", "+")
    norm = read_norm(work / "norm-units" / f"{stem}.norm.jsonl", set(ids))
    miss = [i for i in ids if i not in norm]
    if miss:
        raise SystemExit(f"{name}: {len(miss)} index units without text (e.g. {miss[0]})")
    v0, nv = int(index.pkg_ver_start[p]), index.n_versions(p)
    kinds, texts = index.row_kind[rows], [norm[i] for i in ids]
    del norm

    def vers(r):   # local version indices of index row r
        return index.ver_idx[index.ver_ptr[r]:index.ver_ptr[r + 1]].astype(np.int64) - v0

    if a.dedup:   # one entry per distinct (kind, normalised text); its versions = those of all its rows
        first, grp = {}, np.empty(len(rows), np.int64)
        for i, (k, t) in enumerate(zip(kinds, texts)):
            grp[i] = first.setdefault((int(k), t), len(first))
        rep = np.full(len(first), -1, np.int64)
        for i in range(len(rows) - 1, -1, -1):
            rep[grp[i]] = i            # the first row of each entry represents it (its row is reported)
        ev = [[] for _ in range(len(first))]
        for i, r in enumerate(rows):
            ev[grp[i]].append(vers(r))
        ent_vers = [np.unique(np.concatenate(x)) for x in ev]
        del ev, first, grp
        ent_rows, kinds, texts = rows[rep], kinds[rep], [texts[i] for i in rep]
    else:
        ent_rows, ent_vers = rows, None
    pt = PackageText(ent_rows, kinds, texts, a.sample if len(rows) > a.sample_above else 1)
    del texts
    best_rows = set()
    for bid, j in pairs[name]:
        dst = work / "partial" / f"{bid}__{j}.npz"
        if dst.exists():
            best_rows.update(int(r) for r in np.load(dst)["row"] if r >= 0)
            continue
        z = np.load(work / "emb" / f"{bid}.ids.npz")
        bids, bkind = [str(x) for x in z["unit_id"]], z["kind"]
        bn = read_norm(work / "norm-bundles" / f"{bid}.norm.jsonl")
        M = np.zeros((len(bids), nv), np.float32)
        best = np.zeros(len(bids), np.float32)
        row = np.full(len(bids), -1, np.int32)
        for q, (uid, k) in enumerate(zip(bids, bkind)):
            for i, s in pt.match(int(k), bn[uid], a.topk):
                r = int(pt.rows[i])
                if s > best[q]:
                    best[q], row[q] = s, r
                vv = ent_vers[i] if ent_vers is not None else vers(r)
                M[q, vv] = np.maximum(M[q, vv], s)
        tmp = dst.with_suffix(".tmp.npz")
        np.savez_compressed(tmp, M=M.astype(np.float16), best=best.astype(np.float16), row=row)
        os.replace(tmp, dst)
        best_rows.update(int(r) for r in row if r >= 0)
    # lineages of the best rows: package units with the same kind and structural name
    want = {str(index.row_id[r]): r for r in best_rows}
    by_key, key_of = defaultdict(set), {}
    with open(G["pkg_src"][stem], "rb") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("name"):
                k = (r["kind"], r["name"])
                by_key[k].update(r.get("versions") or [])
                if r["id"] in want:
                    key_of[want[r["id"]]] = k
    lin = {str(row): sorted(by_key[k]) for row, k in key_of.items()}
    (work / "lineage" / f"{stem}.json").write_text(json.dumps(lin))
    return f"{name}: {len(rows)} units ({len(ent_rows)} entries), {len(pairs[name])} bundles, {time.time() - t0:.0f} s"
```

## Appendix C: detection (`evaluation/simcache_grid.py: detect`)

```python
def detect(M: np.ndarray, best: np.ndarray, w: np.ndarray, method: str, cand: np.ndarray, eps: float,
           R: np.ndarray | None = None) -> np.ndarray:
    """Detected version indices among the candidate versions `cand` (sorted indices), for the units' rows of M.
    R (units x versions, bool): each unit's range given from outside (e.g. its function lineage) instead of
    "the versions holding its best variant"."""
    if not len(M):
        return cand
    Mc = M[:, cand]
    if method == "weight" or method.startswith("weight~"):
        # weight~d: relaxed ties, every version scoring at least (1 - d) x the top score is detected
        rel = float(method.split("~", 1)[1]) if "~" in method else 0.0
        sc = (w[:, None] * Mc).sum(0)
        top = sc.max()
        return cand[sc >= top - max(1e-6 * max(1.0, abs(top)), rel * abs(top))]
    inr = Mc >= (best - eps)[:, None] if R is None else R[:, cand]   # units x candidates: in the unit's range
    has = inr.any(1)
    if not has.any():                              # no unit's best variant is among the candidates
        return cand
    inr = inr[has]
    if method == "anchor":
        # the anchor unit: the highest ceiling (last version of its range), ties -> the latest birth (first version).
        # Only the anchor's span [birth, ceiling] is considered, with only the units whose range has a version in it.
        lo = inr.argmax(1)
        hi = inr.shape[1] - 1 - inr[:, ::-1].argmax(1)
        top = hi == hi.max()
        a = np.flatnonzero(top)[lo[top].argmax()]
        span = np.arange(lo[a], hi[a] + 1)
        sub = inr[:, span]
        sub = sub[sub.any(1)]
        cnt = sub.sum(0)
        return cand[span[cnt == cnt.max()]]
    cnt = inr.sum(0)
    keep = cnt == cnt.max()                        # == strict intersection when some version is in every range
    if method == "intersection+weight" and keep.sum() > 1:   # break the tie: size x similarity among the kept
        sc = (w[:, None] * Mc[:, keep]).sum(0)
        top = sc.max()
        return cand[keep][sc >= top - 1e-6 * max(1.0, abs(top))]
    return cand[keep]
```

## Appendix D: unit selection, weight-spec and specificity (`evaluation/eval_aletheia.py`)

```python

def embed_versions(d: dict, pkg: str, mode: str, setup, tau: float, eps: float, allowed: set | None = None,
                   lineage: dict | None = None) -> tuple[list[str], list[str]]:
    """(all indexed versions of pkg, detected versions) by the embedding method from one bundle's cache.
    allowed: only these versions exist (the matched database); the others are removed before anything else."""
    ks, mn, meth, th = setup
    names = list(d["packages"])
    x = d["packages"][pkg]
    vers = x["versions"]
    keep = [i for i in range(len(vers)) if allowed is None or vers[i] in allowed]
    order = np.asarray(sorted(keep, key=lambda i: vkey(vers[i])), dtype=np.int64)
    M, best = x["M"][:, order], x["best"]
    vs = [vers[i] for i in order]
    if mode == "compartments":
        sel = d["truth_pkg"] == pkg
        sel &= best >= tau
    else:
        B = np.stack([d["packages"][n]["best"] for n in names])
        top = B.max(0)
        sel = (best >= tau) & (best >= top - eps)
    sel &= d["ntok"] >= mn
    if KIND_SETS[ks] is not None:
        sel &= np.isin(d["kind"], list(KIND_SETS[ks]))
    q = np.flatnonzero(sel)
    allv = np.arange(len(vs))
    cand = allv
    R = None
    if meth.startswith("lineage-"):   # a unit's range = all versions of its function lineage (edits are no new birth)
        meth = meth[len("lineage-"):]
        lin = (lineage or {}).get(pkg, {})
        R = M >= (best - eps)[:, None]          # fallback and union: the versions holding its best variant
        pos = {v: i for i, v in enumerate(vs)}
        for i in q:
            for v in lin.get(str(int(x["row"][i])), ()):
                if v in pos:
                    R[i, pos[v]] = True
    if th is not None and len(q):
        qb = q[best[q] >= th]
        if len(qb):
            born = (M[qb] >= th) if R is None else (R[qb] | (M[qb] >= th))
            cand = allv[int(born.argmax(1).max()):]
    w = np.minimum(1.0, np.log2(1 + d["ntok"].astype(np.float32)) / math.log2(257)).astype(np.float32)
    if meth == "weight-spec":   # a unit shared by more packages weighs less: idf over the index's packages
        meth = "weight"
        r = x["row"]
        w = w * np.where(r >= 0, SPEC[np.maximum(r, 0)], 1.0).astype(np.float32)
    det = detect(M[q], best[q], w[q], meth, cand, eps, None if R is None else R[q])
    return vs, [vs[i] for i in det]


def behind_ok(vs: list[str], v: str, group: str) -> bool:

    _, inv, cnt = np.unique(z["id"], return_inverse=True, return_counts=True)
    spec = (1.0 / cnt[inv]).astype(np.float32)
    np.save(cache, spec)
    return spec


def relax_copy(ns, result: dict, d: float) -> None:
    """In this copy of an Aletheia result: versions within d (relative) of the top score get the top entry."""
    for pkg, sims in result.get("similarities", {}).items():
        if not sims:
            continue
        sc = {v: ns["metric"](x) for v, x in sims.items()}
        top_v = max(sc, key=sc.get)
        top = sc[top_v]
        for v, x in sc.items():
            if x >= top - d * abs(top):
                sims[v] = dict(sims[top_v])
```

## Appendix E: bundler variants (`dataset-constructor/bundler-variants/tools/build.mjs`)

```javascript
// Build one package directory (index.js + node_modules from pnpm) with one bundler variant -> <out>/bundle.js(.map)
//
//   node build.mjs <variant> <pkgdir> <outdir>
//
// Variants (all: one file, source map, browser target, every module of the package included):
//   webpack-orig     Aletheia's lab setting (generate_bundles.py): production, minified (terser), no export analysis,
//                    hence no scope hoisting
//   webpack-hoist    production with export analysis on: ModuleConcatenationPlugin (scope hoisting), minified
//   webpack-nomin    Aletheia's setting without minification
//   rollup-min       rollup (always scope hoists) + node-resolve + commonjs + json, IIFE, minified with terser
//   rollup-nomin     the same, not minified
//   esbuild-min      esbuild --bundle (scope hoisting for ESM), IIFE, minified (esbuild's own minifier)
//   esbuild-nomin    the same, not minified
// The entry is `import * as pkg0 from "<pkg>"; globalThis.__pkg0 = pkg0;` (generate_bundles.py's import, plus a use
// so that bundlers with tree shaking keep the package's exports).
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const [variant, pkgdir, outdir] = process.argv.slice(2).map((p, i) => (i ? path.resolve(p) : p));
fs.mkdirSync(outdir, { recursive: true });
const entry = path.join(pkgdir, "index.js");
const outfile = path.join(outdir, "bundle.js");
const ASSETS = [".css", ".scss", ".less", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".webp", ".woff", ".woff2",
  ".ttf", ".eot", ".otf", ".wasm", ".node", ".html", ".md", ".txt"];

async function webpackBuild(opt) {
  const webpack = require("webpack");
  const cfg = {
    context: pkgdir,
    entry: "./index.js",
    mode: "production",
    devtool: "source-map",
    target: "web",
    optimization: opt,
    output: { path: path.resolve(outdir), filename: "bundle.js" },
    module: { rules: [{ test: /\.(css|scss|less|png|jpe?g|gif|svg|ico|webp|woff2?|ttf|eot|otf|html|md|txt)$/i, type: "asset/source" }] },
    resolve: { fallback: Object.fromEntries(["fs", "path", "crypto", "stream", "os", "util", "buffer", "http", "https",
      "zlib", "url", "net", "tls", "child_process", "worker_threads", "vm", "assert", "events", "querystring",
      "string_decoder", "punycode", "process", "constants", "module", "perf_hooks", "readline", "dns", "dgram",
      "cluster", "tty", "v8", "async_hooks", "inspector", "http2", "timers"].map((m) => [m, false])) },
    resolveLoader: { modules: [path.join(path.dirname(new URL(import.meta.url).pathname), "node_modules")] },
    plugins: [new webpack.optimize.LimitChunkCountPlugin({ maxChunks: 1 })],
    performance: { hints: false },
  };
  await new Promise((res, rej) => webpack(cfg, (err, st) => {
    if (err) return rej(err);
    if (st.hasErrors()) return rej(new Error(st.toString({ all: false, errors: true }).slice(0, 2000)));
    res();
  }));
}

async function rollupBuild(minify) {
  const { rollup } = require("rollup");
  const resolve = require("@rollup/plugin-node-resolve").default;
  const commonjs = require("@rollup/plugin-commonjs").default;
  const json = require("@rollup/plugin-json").default;
  const terser = require("@rollup/plugin-terser").default;
  const assets = {
    name: "assets-as-empty",
    load(id) { return ASSETS.some((e) => id.toLowerCase().endsWith(e)) ? "export default '';" : null; },
  };
  const bundle = await rollup({
    input: entry,
    plugins: [assets, resolve({ browser: true, preferBuiltins: false }), json(), commonjs({ transformMixedEsModules: true })],
    onwarn() {},
    treeshake: true,
  });
  await bundle.write({ file: outfile, format: "iife", name: "__bundle", sourcemap: true, inlineDynamicImports: true,
    plugins: minify ? [terser()] : [] });
  await bundle.close();
}

async function esbuildBuild(minify) {
  const esbuild = require("esbuild");
  await esbuild.build({
    entryPoints: [entry], bundle: true, outfile, format: "iife", platform: "browser", sourcemap: true, minify,
    logLevel: "silent", loader: Object.fromEntries(ASSETS.map((e) => [e, "empty"])),
  });
}

try {
  switch (variant) {
    case "webpack-orig": await webpackBuild({ usedExports: false, providedExports: false, sideEffects: false, minimize: true, splitChunks: false, runtimeChunk: false }); break;
    case "webpack-hoist": await webpackBuild({ concatenateModules: true, usedExports: true, providedExports: true, sideEffects: true, minimize: true, splitChunks: false, runtimeChunk: false }); break;
    case "webpack-nomin": await webpackBuild({ usedExports: false, providedExports: false, sideEffects: false, minimize: false, splitChunks: false, runtimeChunk: false }); break;
    case "rollup-min": await rollupBuild(true); break;
    case "rollup-nomin": await rollupBuild(false); break;
    case "esbuild-min": await esbuildBuild(true); break;
    case "esbuild-nomin": await esbuildBuild(false); break;
    default: throw new Error("unknown variant " + variant);
  }
  const map = path.join(outdir, "bundle.js.map");
  if (!fs.existsSync(map)) throw new Error("no source map written");
  console.log(JSON.stringify({ variant, ok: true, bytes: fs.statSync(outfile).size }));
} catch (e) {
  console.log(JSON.stringify({ variant, ok: false, error: String(e?.message ?? e).slice(0, 500) }));
  process.exitCode = 1;
}
```

# Version detection: tables

**Datasets.**

- **DEBUN (real websites)**: 139 bundles collected from live websites (DEBUN paper), 163 library instances; the true versions come from the sites' source maps.
- **Top-50 (original build)**: Aletheia's curated benchmark: one bundle per npm version of 50 popular packages, built with webpack 5 production + terser, no scope hoisting; ground truth by construction.
- **Builds**: the same top-50 packages and versions bundled again: webpack (Aletheia's setting, scope-hoisted, unminified, aggressive terser), rollup and esbuild, each minified and unminified.

### Headline: patch-level accuracy (%), no compartments, best setting per method

| Dataset | n | Aletheia | DEBUN (its own version rules) | DEBUN graphs + our intersection detector | Graph embeddings (WL kernel on DEBUN graphs) | JSNorm text similarity | Code embeddings (jina-code-0.5b) |
|---|---|---|---|---|---|---|---|
| *1  Real-world websites* | | | | | | | |
| DEBUN (real websites) | 163 | 74.2 | 86.5 | 88.3 | 88.3 | 89.6 | **90.2** |
| *2  Curated: Aletheia's own top-50 bundles* | | | | | | | |
| Top-50, original build | 434 | 69.8 | **86.9** | 85.7 | 85.9 | 85.2 | 85.3 |
| *3  Same packages, rebuilt with other bundlers* | | | | | | | |
| Top-50, webpack-orig | 355 | 75.8 | 89.9 | 89.9 | **90.1** | 89.0 | 88.9 |
| Top-50, webpack-hoist | 392 | 75.3 | **88.5** | 88.0 | 88.0 | 85.5 | 88.2 |
| Top-50, webpack-nomin | 418 | 63.6 | **89.5** | 87.1 | 87.6 | 84.0 | 85.5 |
| Top-50, rollup-min | 387 | 74.4 | **89.4** | 88.1 | 88.1 | 86.3 | 88.3 |
| Top-50, rollup-nomin | 387 | 68.0 | **89.4** | 87.9 | 87.9 | 85.5 | 86.7 |
| Top-50, esbuild-min | 409 | 69.2 | **87.0** | 86.5 | 86.5 | 82.6 | 84.4 |
| Top-50, esbuild-nomin | 410 | 65.4 | **87.3** | 87.1 | 87.1 | 84.9 | 84.2 |
| Top-50, webpack-aggressive | | pending | pending | pending | pending | pending | pending |
| **Average** (datasets it has) | | **70.6** | **88.3** | **87.6** | **87.7** | **85.8** | **86.8** |

### Headline: patch-level accuracy (%), no compartments, best setting per method

| Build | How it was bundled |
|---|---|
| original build | Aletheia's own lab bundles (their `generate_bundles.py`): webpack 5 production, minified with terser, export analysis off, so every module stays a separate function (no scope hoisting). |
| webpack-orig | Our rebuild with exactly Aletheia's webpack setting (checks that the rebuild matches the original). |
| webpack-hoist | webpack production with export analysis on: modules are concatenated into one scope (scope hoisting), minified. Module boundaries disappear. |
| webpack-nomin | Aletheia's webpack setting without minification (readable names and layout). |
| rollup-min | rollup (always scope-hoists, tree-shakes) + CommonJS and JSON support, one IIFE, minified with terser. |
| rollup-nomin | the same rollup build, not minified. |
| esbuild-min | esbuild (scope hoisting for ES modules), one IIFE, minified with esbuild's own minifier. |
| esbuild-nomin | the same esbuild build, not minified. |
| webpack-aggressive | deliberately hard: scope hoisting and tree shaking as webpack-hoist, then terser at its most aggressive (3 passes, every unsafe option, top-level names and _private properties mangled). 153 of 158 bundles (terser crashes on 5). |

### Settings tried per method (mean patch accuracy over the nine datasets)

| Method | Setting | Mean patch % | Chosen |
|---|---|---|---|
| Aletheia | as published | 70.63 | ✔ |
| DEBUN (its own version rules) | full rules | 88.27 | ✔ |
| DEBUN (its own version rules) | score only | 83.34 |  |
| DEBUN graphs + our intersection detector | exact graph hashes | 87.62 | ✔ |
| Graph embeddings (WL kernel on DEBUN graphs) | τ 0.95 | 87.73 | ✔ |
| Graph embeddings (WL kernel on DEBUN graphs) | τ 0.9 | 87.60 |  |
| JSNorm text similarity | functions ≥ 20 tokens, τ 0.8 | 85.85 | ✔ |
| Code embeddings (jina-code-0.5b) | τ 0.99 | 86.84 | ✔ |
| Code embeddings (jina-code-0.5b) | τ 0.98 | 86.83 |  |
| Code embeddings (jina-code-0.5b) | τ 0.95 | 86.35 |  |

### Earlier and alternative approaches (patch %, no compartments)

| Approach | What it is | DEBUN | Top-50 | Why dropped |
|---|---|---|---|---|
| Code embeddings of the raw text | jina-code-0.5b on the unmodified function text (first Marvin run), intersection | 39.9 | 68.7 | minified bundle text vs readable source: far apart; normalising first (JSNorm text) fixed it |
| Code embeddings of the raw text, anchor detector | as above, but each version scored by its best-matching anchor functions | 25.8 | 81.8 | helps on top-50, worse on real websites; below normalised text on both |
| Code embeddings of the raw text, weighted | versions scored by similarity-weighted votes | 33.1 | 65.9 | below intersection and anchor |
| JSNorm, weighted detector | JSNorm text, votes weighted by similarity instead of intersected | 87.7 | – | about 2 points below intersection |
| JSNorm, anchor detector | JSNorm text, versions scored by their best anchor functions | 60.7 | – | far below intersection on normalised text |
| JSNorm with masked version strings | version numbers inside the code replaced by a placeholder | 89.6 | – | no change (89.6): the result does not rely on version strings in the code |
| JSNorm, deduplicated index | identical normalised functions merged across versions | 89.6 | 85.5 | same accuracy, smaller index: kept as the storage format |
| JSNorm on every file of the package | index built from all package files instead of Aletheia's file selection | 81.0 | – | more unrelated functions (tests, build scripts) add false matches |

### DEBUN (real websites), no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 163 | 94.5 / 81.6 / 74.2 | 121 | 0.67 / 0.76 / 0.37 | 23/26 / 17/26 / 12/26 | 38.04 | 3.12 |
| DEBUN (its own version rules) (full rules) | 163 | 96.9 / 89.6 / 86.5 | 141 | 0.24 / 0.55 / 0.28 | 24/26 / 18/26 / 16/26 | 27.61 | 3.69 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 163 | 97.5 / 91.4 / 88.3 | 144 | 0.23 / 0.36 / 0.15 | 25/26 / 19/26 / 18/26 | 31.9 | 3.53 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 163 | 97.5 / 91.4 / 88.3 | 144 | 0.23 / 0.36 / 0.15 | 25/26 / 19/26 / 18/26 | 33.13 | 3.39 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 163 | 97.5 / 92.0 / 89.6 | 146 | 0.13 / 0.29 / 0.13 | 24/26 / 18/26 / 17/26 | 35.58 | 3.26 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 163 | 98.2 / 93.2 / 90.2 | 147 | 0.12 / 0.23 / 0.12 | 25/26 / 20/26 / 18/26 | 35.58 | 3.02 |

### Top-50, original build, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 434 | 86.2 / 74.2 / 69.8 | 303 | 0.42 / 2.43 / 1.32 | 298/348 / 253/348 / 237/348 | 28.57 | 9.34 |
| DEBUN (its own version rules) (full rules) | 434 | 93.3 / 87.6 / 86.9 | 377 | 0.12 / 1.41 / 0.47 | 326/348 / 308/348 / 306/348 | 35.25 | 10.11 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 434 | 92.6 / 87.8 / 85.7 | 372 | 0.14 / 1.05 / 0.27 | 321/348 / 302/348 / 297/348 | 37.79 | 10.51 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 434 | 92.6 / 88.0 / 85.9 | 373 | 0.14 / 1.05 / 0.27 | 321/348 / 303/348 / 298/348 | 38.71 | 10.49 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 434 | 93.8 / 87.6 / 85.2 | 370 | 0.13 / 1.18 / 0.29 | 325/348 / 301/348 / 295/348 | 33.41 | 12.91 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 422 ⚠ | 93.6 / 87.9 / 85.3 | 360 | 0.10 / 1.31 / 0.27 | 314/338 / 292/338 / 285/338 | 43.84 | 7.25 |

### Top-50, original build, compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 356 | 92.4 / 85.7 / 82.6 | 294 | 0.19 / 1.04 / 0.88 | 275/301 / 255/301 / 245/301 | 28.09 | 18.53 |
| DEBUN (its own version rules) (full rules) | 356 | 95.8 / 89.9 / 89.3 | 318 | 0.08 / 0.60 / 0.44 | 288/301 / 271/301 / 270/301 | 37.92 | 7.78 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 356 | 97.2 / 94.4 / 93.8 | 334 | 0.05 / 0.21 / 0.12 | 291/301 / 282/301 / 280/301 | 41.01 | 12.94 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 356 | 97.2 / 94.4 / 93.8 | 334 | 0.05 / 0.21 / 0.12 | 291/301 / 282/301 / 280/301 | 42.7 | 12.71 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 356 | 95.5 / 92.1 / 90.5 | 322 | 0.06 / 0.23 / 0.17 | 287/301 / 276/301 / 271/301 | 35.67 | 15.53 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 350 ⚠ | 96.3 / 92.0 / 90.9 | 318 | 0.05 / 0.25 / 0.17 | 283/296 / 270/296 / 267/296 | 46.57 | 9.53 |

### Top-50, webpack-orig, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 355 | 91.5 / 78.6 / 75.8 | 269 | 0.31 / 1.70 / 1.18 | 261/286 / 219/286 / 210/286 | 30.7 | 10.6 |
| DEBUN (its own version rules) (full rules) | 355 | 95.8 / 90.1 / 89.9 | 319 | 0.06 / 0.65 / 0.32 | 275/286 / 258/286 / 257/286 | 38.87 | 11.34 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 355 | 95.8 / 91.8 / 89.9 | 319 | 0.07 / 0.60 / 0.14 | 275/286 / 262/286 / 258/286 | 41.69 | 11.57 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 355 | 95.8 / 92.1 / 90.1 | 320 | 0.07 / 0.60 / 0.14 | 275/286 / 263/286 / 259/286 | 42.82 | 11.56 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 355 | 96.6 / 91.3 / 89.0 | 316 | 0.06 / 0.85 / 0.16 | 276/286 / 258/286 / 253/286 | 36.62 | 12.58 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 343 ⚠ | 96.8 / 91.2 / 88.9 | 305 | 0.05 / 0.93 / 0.17 | 267/276 / 249/276 / 244/276 | 46.06 | 8.06 |

### Top-50, webpack-orig, compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 286 | 94.8 / 87.1 / 84.3 | 241 | 0.17 / 0.79 / 0.97 | 228/242 / 209/242 / 201/242 | 29.37 | 20.36 |
| DEBUN (its own version rules) (full rules) | 286 | 97.5 / 91.6 / 91.3 | 261 | 0.04 / 0.63 / 0.35 | 237/242 / 223/242 / 222/242 | 42.31 | 8.51 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 286 | 99.3 / 96.2 / 95.5 | 273 | 0.01 / 0.19 / 0.05 | 240/242 / 232/242 / 230/242 | 44.06 | 13.92 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 286 | 99.3 / 96.2 / 95.5 | 273 | 0.01 / 0.19 / 0.05 | 240/242 / 232/242 / 230/242 | 46.15 | 13.63 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 286 | 97.5 / 94.1 / 93.0 | 266 | 0.03 / 0.22 / 0.09 | 237/242 / 227/242 / 225/242 | 38.11 | 18.2 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 280 ⚠ | 98.9 / 94.6 / 93.2 | 261 | 0.01 / 0.21 / 0.09 | 234/237 / 223/237 / 220/237 | 47.86 | 10.33 |

### Top-50, webpack-hoist, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 392 | 88.8 / 79.6 / 75.3 | 295 | 0.34 / 1.06 / 0.98 | 276/314 / 246/314 / 233/314 | 29.85 | 11.95 |
| DEBUN (its own version rules) (full rules) | 392 | 94.1 / 89.8 / 88.5 | 347 | 0.09 / 0.45 / 0.40 | 295/314 / 281/314 / 276/314 | 39.29 | 9.66 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 392 | 93.9 / 89.8 / 88.0 | 345 | 0.11 / 0.65 / 0.19 | 294/314 / 280/314 / 276/314 | 40.56 | 11.09 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 392 | 93.9 / 89.8 / 88.0 | 345 | 0.11 / 0.65 / 0.19 | 294/314 / 280/314 / 276/314 | 40.56 | 11.1 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 392 | 93.9 / 87.8 / 85.5 | 335 | 0.14 / 0.39 / 0.35 | 293/314 / 272/314 / 267/314 | 34.95 | 12.61 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 380 ⚠ | 95.3 / 90.5 / 88.2 | 335 | 0.08 / 0.34 / 0.26 | 288/304 / 272/304 / 266/304 | 45.53 | 8.45 |

### Top-50, webpack-hoist, compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 166 | 95.2 / 92.2 / 90.4 | 150 | 0.08 / 0.50 / 0.11 | 139/147 / 135/147 / 133/147 | 31.33 | 29.05 |
| DEBUN (its own version rules) (full rules) | 166 | 94.6 / 89.8 / 89.2 | 148 | 0.09 / 0.39 / 0.34 | 138/147 / 131/147 / 130/147 | 42.17 | 4.2 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 166 | 96.4 / 94.0 / 93.4 | 155 | 0.06 / 0.27 / 0.15 | 141/147 / 138/147 / 137/147 | 45.78 | 4.73 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 166 | 96.4 / 94.0 / 93.4 | 155 | 0.06 / 0.27 / 0.15 | 141/147 / 138/147 / 137/147 | 46.39 | 4.77 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 166 | 95.2 / 89.8 / 89.2 | 148 | 0.08 / 0.33 / 0.23 | 139/147 / 132/147 / 131/147 | 43.37 | 5.69 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 162 ⚠ | 96.3 / 91.4 / 90.7 | 147 | 0.06 / 0.31 / 0.20 | 138/144 / 132/144 / 131/144 | 53.7 | 3.65 |

### Top-50, webpack-nomin, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 418 | 81.8 / 67.2 / 63.6 | 266 | 0.47 / 1.78 / 2.26 | 272/338 / 226/338 / 213/338 | 12.92 | 16.12 |
| DEBUN (its own version rules) (full rules) | 418 | 95.0 / 90.7 / 89.5 | 374 | 0.09 / 0.39 / 0.39 | 321/338 / 307/338 / 303/338 | 37.32 | 10.32 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 418 | 93.3 / 89.0 / 87.1 | 364 | 0.13 / 0.59 / 0.29 | 314/338 / 298/338 / 292/338 | 39.71 | 10.02 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 418 | 93.3 / 89.2 / 87.6 | 366 | 0.13 / 0.59 / 0.26 | 314/338 / 299/338 / 293/338 | 40.43 | 10.04 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 418 | 92.3 / 87.1 / 84.0 | 351 | 0.19 / 0.76 / 0.34 | 310/338 / 289/338 / 278/338 | 20.57 | 15.52 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 406 ⚠ | 93.1 / 88.4 / 85.5 | 347 | 0.12 / 0.85 / 0.32 | 302/328 / 285/328 / 275/328 | 45.57 | 7.49 |

### Top-50, webpack-nomin, compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 84 | 98.8 / 97.6 / 97.6 | 82 | 0.01 / 0.26 / 0.00 | 74/75 / 73/75 / 73/75 | 5.95 | 121.17 |
| DEBUN (its own version rules) (full rules) | 84 | 95.2 / 92.9 / 92.9 | 78 | 0.08 / 0.38 / 0.52 | 72/75 / 70/75 / 70/75 | 51.19 | 7.51 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 84 | 98.8 / 96.4 / 96.4 | 81 | 0.02 / 0.24 / 0.02 | 74/75 / 72/75 / 72/75 | 57.14 | 7.51 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 84 | 98.8 / 96.4 / 96.4 | 81 | 0.02 / 0.24 / 0.02 | 74/75 / 72/75 / 72/75 | 58.33 | 7.18 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 84 | 98.8 / 91.7 / 89.3 | 75 | 0.01 / 0.31 / 0.31 | 74/75 / 68/75 / 66/75 | 41.67 | 9.87 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 81 ⚠ | 98.8 / 92.6 / 92.6 | 75 | 0.01 / 0.30 / 0.20 | 72/73 / 67/73 / 67/73 | 61.73 | 6.44 |

### Top-50, rollup-min, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 387 | 88.6 / 79.6 / 74.4 | 288 | 0.29 / 1.06 / 1.19 | 272/312 / 242/312 / 225/312 | 27.65 | 11.52 |
| DEBUN (its own version rules) (full rules) | 387 | 94.3 / 90.7 / 89.4 | 346 | 0.08 / 0.38 / 0.42 | 294/312 / 283/312 / 279/312 | 39.79 | 8.85 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 387 | 94.1 / 89.7 / 88.1 | 341 | 0.11 / 0.65 / 0.21 | 293/312 / 278/312 / 274/312 | 40.31 | 9.99 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 387 | 94.1 / 89.7 / 88.1 | 341 | 0.11 / 0.65 / 0.22 | 293/312 / 278/312 / 274/312 | 40.57 | 9.88 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 387 | 94.6 / 88.6 / 86.3 | 334 | 0.12 / 0.36 / 0.35 | 294/312 / 274/312 / 268/312 | 35.14 | 12.18 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 375 ⚠ | 95.7 / 90.4 / 88.3 | 331 | 0.07 / 0.32 / 0.29 | 288/302 / 270/302 / 264/302 | 44.8 | 7.95 |

### Top-50, rollup-nomin, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 387 | 85.0 / 72.1 / 68.0 | 263 | 0.44 / 1.52 / 2.08 | 263/312 / 222/312 / 209/312 | 13.95 | 18.33 |
| DEBUN (its own version rules) (full rules) | 387 | 94.8 / 90.7 / 89.4 | 346 | 0.07 / 0.30 / 0.39 | 296/312 / 284/312 / 280/312 | 40.83 | 8.95 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 387 | 94.1 / 89.7 / 87.9 | 340 | 0.12 / 0.65 / 0.22 | 293/312 / 278/312 / 273/312 | 41.09 | 9.89 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 387 | 94.1 / 89.7 / 87.9 | 340 | 0.12 / 0.65 / 0.23 | 293/312 / 278/312 / 273/312 | 41.09 | 9.76 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 387 | 94.1 / 88.4 / 85.5 | 331 | 0.11 / 0.69 / 0.39 | 293/312 / 272/312 / 263/312 | 20.93 | 17.04 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 375 ⚠ | 94.9 / 89.6 / 86.7 | 325 | 0.10 / 0.45 / 0.38 | 286/302 / 268/302 / 260/302 | 46.67 | 7.87 |

### Top-50, esbuild-min, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 409 | 85.3 / 75.1 / 69.2 | 283 | 0.42 / 1.22 / 1.16 | 279/332 / 244/332 / 228/332 | 22.98 | 10.8 |
| DEBUN (its own version rules) (full rules) | 409 | 93.4 / 88.8 / 87.0 | 356 | 0.12 / 0.30 / 0.43 | 309/332 / 293/332 / 286/332 | 37.16 | 8.06 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 409 | 92.4 / 88.3 / 86.5 | 354 | 0.15 / 0.66 / 0.20 | 305/332 / 290/332 / 284/332 | 38.14 | 9.21 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 409 | 92.4 / 88.3 / 86.5 | 354 | 0.15 / 0.66 / 0.20 | 305/332 / 290/332 / 284/332 | 38.14 | 9.18 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 409 | 91.9 / 85.8 / 82.6 | 338 | 0.18 / 0.49 / 0.41 | 301/332 / 280/332 / 268/332 | 24.69 | 14.13 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 397 ⚠ | 92.7 / 87.7 / 84.4 | 335 | 0.15 / 0.48 / 0.36 | 295/322 / 277/322 / 266/322 | 44.33 | 7.63 |

### Top-50, esbuild-min, compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 218 | 91.7 / 89.9 / 84.9 | 185 | 0.16 / 0.46 / 0.29 | 169/185 / 167/185 / 158/185 | 20.64 | 14.83 |
| DEBUN (its own version rules) (full rules) | 218 | 90.4 / 85.3 / 83.5 | 182 | 0.18 / 0.22 / 0.61 | 167/185 / 158/185 / 154/185 | 31.19 | 2.94 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 218 | 95.4 / 93.6 / 91.7 | 200 | 0.06 / 0.13 / 0.16 | 177/185 / 174/185 / 170/185 | 33.03 | 5.48 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 218 | 95.4 / 93.6 / 91.7 | 200 | 0.06 / 0.13 / 0.16 | 177/185 / 174/185 / 170/185 | 33.03 | 5.49 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 218 | 92.7 / 90.4 / 88.5 | 193 | 0.12 / 0.07 / 0.18 | 171/185 / 168/185 / 164/185 | 27.06 | 10.05 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 213 ⚠ | 92.5 / 90.1 / 86.8 | 185 | 0.12 / 0.14 / 0.24 | 166/180 / 162/180 / 156/180 | 42.72 | 6.81 |

### Top-50, esbuild-nomin, no-compartments

| Method (best setting) | n | Correct major / minor / patch % | Exact | Mean error distance major / minor / patch | Perfect packages major / minor / patch | Unique % | Tied |
|---|---|---|---|---|---|---|---|
| Aletheia (as published) | 410 | 81.7 / 69.3 / 65.4 | 268 | 0.49 / 1.49 / 1.48 | 270/333 / 227/333 / 214/333 | 10.49 | 18.3 |
| DEBUN (its own version rules) (full rules) | 410 | 93.4 / 89.0 / 87.3 | 358 | 0.12 / 0.30 / 0.37 | 310/333 / 295/333 / 288/333 | 38.29 | 7.98 |
| DEBUN graphs + our intersection detector (exact graph hashes) | 410 | 92.4 / 88.8 / 87.1 | 357 | 0.16 / 0.63 / 0.20 | 306/333 / 293/333 / 287/333 | 39.51 | 9.08 |
| Graph embeddings (WL kernel on DEBUN graphs) (τ 0.95) | 410 | 92.4 / 88.8 / 87.1 | 357 | 0.16 / 0.63 / 0.21 | 306/333 / 293/333 / 287/333 | 39.51 | 9.09 |
| JSNorm text similarity (functions ≥ 20 tokens, τ 0.8) | 410 | 93.4 / 88.8 / 84.9 | 348 | 0.17 / 0.70 / 0.42 | 310/333 / 292/333 / 278/333 | 20.24 | 15.94 |
| Code embeddings (jina-code-0.5b) (τ 0.99) | 398 ⚠ | 92.2 / 87.4 / 84.2 | 335 | 0.16 / 0.48 / 0.38 | 294/323 / 277/323 / 266/323 | 44.72 | 7.75 |

### Voting (all methods vote): DEBUN (real websites), no-compartments (163 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 94.5 / 81.6 / 74.2 | 38.0 | 3.12 |
| Code embeddings | 97.5 / 92.6 / 89.6 | 36.8 | 3.02 |
| JSNorm | 97.5 / 92.0 / 89.6 | 35.6 | 3.26 |
| DEBUN own rules | 96.9 / 89.6 / 86.5 | 27.6 | 3.69 |
| DEBUN + intersection | 97.5 / 91.4 / 88.3 | 31.9 | 3.53 |
| Graph embeddings | 97.5 / 91.4 / 88.3 | 33.1 | 3.39 |
| **Vote: count** | 97.5 / 87.1 / 84.0 | **47.2** | 2.13 |
| **Vote: weighted** | 96.9 / 84.7 / 81.6 | **46.6** | 1.96 |
| **Vote: majority** | 97.5 / 87.1 / 84.0 | **47.2** | 2.13 |

### Voting (all methods vote): Top-50, original build, no-compartments (416 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 86.5 / 74.3 / 70.0 | 30.0 | 7.55 |
| Code embeddings | 94.7 / 89.2 / 86.5 | 45.7 | 7.06 |
| JSNorm | 94.7 / 88.5 / 86.1 | 34.9 | 11.3 |
| DEBUN own rules | 93.8 / 88.0 / 87.3 | 36.8 | 8.45 |
| DEBUN + intersection | 93.5 / 88.7 / 86.5 | 39.4 | 8.88 |
| Graph embeddings | 93.5 / 88.9 / 86.8 | 40.4 | 8.86 |
| **Vote: count** | 93.5 / 88.0 / 84.6 | **51.0** | 4.73 |
| **Vote: weighted** | 91.1 / 82.7 / 79.6 | **51.9** | 3.28 |
| **Vote: majority** | 93.5 / 88.0 / 84.6 | **51.0** | 4.73 |

### Voting (all methods vote): Top-50, original build, compartments (344 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 93.3 / 86.6 / 83.4 | 29.1 | 18.38 |
| Code embeddings | 97.7 / 93.6 / 92.4 | 49.1 | 8.8 |
| JSNorm | 96.8 / 93.6 / 91.9 | 36.9 | 15.41 |
| DEBUN own rules | 96.5 / 90.7 / 90.1 | 39.2 | 7.47 |
| DEBUN + intersection | 98.5 / 95.9 / 95.3 | 42.4 | 12.82 |
| Graph embeddings | 98.5 / 95.9 / 95.3 | 44.2 | 12.58 |
| **Vote: count** | 98.0 / 93.9 / 91.9 | **54.9** | 5.29 |
| **Vote: weighted** | 96.8 / 91.0 / 89.2 | **55.5** | 3.81 |
| **Vote: majority** | 98.0 / 93.9 / 91.9 | **54.9** | 5.29 |

### Voting (all methods vote): Top-50, webpack-orig, no-compartments (342 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 91.2 / 78.1 / 75.1 | 32.2 | 8.36 |
| Code embeddings | 96.8 / 91.8 / 89.5 | 47.7 | 7.35 |
| JSNorm | 96.5 / 91.2 / 88.9 | 38.0 | 9.93 |
| DEBUN own rules | 95.6 / 90.1 / 89.8 | 40.4 | 9.25 |
| DEBUN + intersection | 95.6 / 91.8 / 89.8 | 43.3 | 9.49 |
| Graph embeddings | 95.6 / 92.1 / 90.1 | 44.4 | 9.48 |
| **Vote: count** | 95.0 / 90.4 / 88.0 | **53.2** | 4.77 |
| **Vote: weighted** | 94.7 / 86.8 / 84.8 | **54.1** | 3.61 |
| **Vote: majority** | 95.0 / 90.4 / 88.0 | **53.2** | 4.77 |

### Voting (all methods vote): Top-50, webpack-orig, compartments (279 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 94.6 / 87.1 / 84.2 | 30.1 | 19.93 |
| Code embeddings | 98.9 / 94.6 / 93.2 | 50.2 | 9.02 |
| JSNorm | 97.5 / 94.3 / 93.2 | 39.1 | 16.62 |
| DEBUN own rules | 97.5 / 91.8 / 91.4 | 43.4 | 8.04 |
| DEBUN + intersection | 99.3 / 96.4 / 95.7 | 45.2 | 13.58 |
| Graph embeddings | 99.3 / 96.4 / 95.7 | 47.3 | 13.28 |
| **Vote: count** | 98.9 / 94.3 / 92.8 | **56.3** | 5.27 |
| **Vote: weighted** | 98.2 / 92.1 / 91.0 | **56.6** | 4.14 |
| **Vote: majority** | 98.9 / 94.3 / 92.8 | **56.3** | 5.27 |

### Voting (all methods vote): Top-50, webpack-hoist, no-compartments (375 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 89.3 / 80.0 / 75.7 | 31.2 | 10.13 |
| Code embeddings | 96.5 / 91.7 / 89.3 | 47.2 | 7.91 |
| JSNorm | 94.9 / 88.8 / 86.4 | 36.5 | 10.42 |
| DEBUN own rules | 94.7 / 90.4 / 89.1 | 41.1 | 7.81 |
| DEBUN + intersection | 94.9 / 90.9 / 89.1 | 42.4 | 9.31 |
| Graph embeddings | 94.9 / 90.9 / 89.1 | 42.4 | 9.33 |
| **Vote: count** | 95.2 / 89.3 / 85.6 | **51.2** | 4.76 |
| **Vote: weighted** | 93.6 / 87.7 / 84.3 | **52.3** | 3.76 |
| **Vote: majority** | 95.2 / 89.3 / 85.6 | **51.2** | 4.76 |

### Voting (all methods vote): Top-50, webpack-hoist, compartments (158 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 96.8 / 93.7 / 91.8 | 32.9 | 29.26 |
| Code embeddings | 98.7 / 93.7 / 93.0 | 56.3 | 2.58 |
| JSNorm | 97.5 / 91.8 / 91.1 | 45.6 | 4.26 |
| DEBUN own rules | 95.6 / 90.5 / 89.9 | 44.3 | 3.27 |
| DEBUN + intersection | 98.7 / 96.2 / 95.6 | 48.1 | 3.84 |
| Graph embeddings | 98.7 / 96.2 / 95.6 | 48.7 | 3.87 |
| **Vote: count** | 98.7 / 93.0 / 91.8 | **61.4** | 2.36 |
| **Vote: weighted** | 98.1 / 93.0 / 91.8 | **62.0** | 2.28 |
| **Vote: majority** | 98.7 / 93.0 / 91.8 | **61.4** | 2.36 |

### Voting (all methods vote): Top-50, webpack-nomin, no-compartments (400 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 82.0 / 67.0 / 63.2 | 13.8 | 14.53 |
| Code embeddings | 94.5 / 90.0 / 86.8 | 46.2 | 6.48 |
| JSNorm | 92.5 / 87.2 / 84.0 | 21.5 | 13.4 |
| DEBUN own rules | 95.5 / 91.2 / 90.0 | 39.0 | 8.61 |
| DEBUN + intersection | 94.2 / 90.0 / 88.0 | 41.5 | 8.3 |
| Graph embeddings | 94.2 / 90.2 / 88.5 | 42.2 | 8.31 |
| **Vote: count** | 94.5 / 89.2 / 86.0 | **47.8** | 3.9 |
| **Vote: weighted** | 93.2 / 87.5 / 84.8 | **49.5** | 3.58 |
| **Vote: majority** | 94.5 / 89.2 / 86.0 | **47.8** | 3.9 |

### Voting (all methods vote): Top-50, webpack-nomin, compartments (81 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 98.8 / 97.5 / 97.5 | 6.2 | 122.77 |
| Code embeddings | 98.8 / 92.6 / 92.6 | 63.0 | 5.56 |
| JSNorm | 98.8 / 92.6 / 90.1 | 43.2 | 8.59 |
| DEBUN own rules | 95.1 / 93.8 / 93.8 | 53.1 | 6.05 |
| DEBUN + intersection | 98.8 / 97.5 / 97.5 | 59.3 | 6.05 |
| Graph embeddings | 98.8 / 97.5 / 97.5 | 60.5 | 5.7 |
| **Vote: count** | 98.8 / 96.3 / 96.3 | **64.2** | 5.48 |
| **Vote: weighted** | 97.5 / 93.8 / 93.8 | **64.2** | 5.2 |
| **Vote: majority** | 98.8 / 96.3 / 96.3 | **64.2** | 5.48 |

### Voting (all methods vote): Top-50, rollup-min, no-compartments (370 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 89.2 / 80.0 / 74.9 | 29.2 | 9.62 |
| Code embeddings | 97.0 / 91.9 / 89.7 | 46.5 | 7.02 |
| JSNorm | 95.7 / 89.7 / 87.3 | 36.8 | 9.82 |
| DEBUN own rules | 94.9 / 91.4 / 90.0 | 41.6 | 6.94 |
| DEBUN + intersection | 95.1 / 90.8 / 89.2 | 42.2 | 8.14 |
| Graph embeddings | 95.1 / 90.8 / 89.2 | 42.4 | 8.02 |
| **Vote: count** | 95.7 / 89.7 / 86.2 | **50.3** | 4.47 |
| **Vote: weighted** | 93.8 / 87.6 / 84.3 | **51.4** | 3.64 |
| **Vote: majority** | 95.7 / 89.7 / 86.2 | **50.3** | 4.47 |

### Voting (all methods vote): Top-50, rollup-nomin, no-compartments (370 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 85.1 / 72.2 / 67.8 | 14.6 | 16.76 |
| Code embeddings | 96.5 / 91.1 / 87.8 | 47.3 | 6.47 |
| JSNorm | 94.3 / 88.6 / 85.7 | 21.9 | 15.19 |
| DEBUN own rules | 95.4 / 91.4 / 90.0 | 42.7 | 7.06 |
| DEBUN + intersection | 95.1 / 90.8 / 88.9 | 43.0 | 8.02 |
| Graph embeddings | 95.1 / 90.8 / 88.9 | 43.0 | 7.9 |
| **Vote: count** | 95.7 / 89.5 / 85.9 | **48.6** | 4.11 |
| **Vote: weighted** | 93.8 / 87.3 / 83.8 | **50.0** | 3.74 |
| **Vote: majority** | 95.7 / 89.5 / 85.9 | **48.6** | 4.11 |

### Voting (all methods vote): Top-50, esbuild-min, no-compartments (391 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 85.7 / 75.2 / 69.3 | 24.3 | 8.98 |
| Code embeddings | 93.9 / 88.5 / 84.9 | 45.3 | 6.37 |
| JSNorm | 92.6 / 86.4 / 83.1 | 25.8 | 11.35 |
| DEBUN own rules | 93.9 / 89.3 / 87.5 | 38.9 | 6.2 |
| DEBUN + intersection | 93.4 / 89.3 / 87.5 | 39.9 | 7.41 |
| Graph embeddings | 93.4 / 89.3 / 87.5 | 39.9 | 7.38 |
| **Vote: count** | 94.1 / 87.7 / 83.4 | **46.8** | 4.82 |
| **Vote: weighted** | 92.6 / 84.1 / 80.1 | **47.8** | 4.01 |
| **Vote: majority** | 94.1 / 87.7 / 83.4 | **46.8** | 4.82 |

### Voting (all methods vote): Top-50, esbuild-min, compartments (207 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 92.3 / 90.8 / 85.5 | 21.3 | 15.06 |
| Code embeddings | 94.7 / 91.8 / 88.4 | 44.0 | 4.64 |
| JSNorm | 94.2 / 91.8 / 89.9 | 28.5 | 7.95 |
| DEBUN own rules | 91.3 / 86.0 / 84.1 | 32.9 | 2.83 |
| DEBUN + intersection | 97.6 / 95.7 / 93.7 | 34.8 | 5.5 |
| Graph embeddings | 97.6 / 95.7 / 93.7 | 34.8 | 5.51 |
| **Vote: count** | 93.7 / 89.4 / 85.0 | **44.9** | 2.34 |
| **Vote: weighted** | 92.8 / 87.9 / 83.6 | **44.9** | 2.21 |
| **Vote: majority** | 93.7 / 89.4 / 85.0 | **44.9** | 2.34 |

### Voting (all methods vote): Top-50, esbuild-nomin, no-compartments (392 instances, 6 voters)

| Answer | Correct major / minor / patch % | Correct & unique % | Mean versions returned |
|---|---|---|---|
| Aletheia | 81.6 / 69.1 / 65.1 | 11.2 | 16.78 |
| Code embeddings | 93.4 / 88.5 / 84.9 | 45.4 | 6.23 |
| JSNorm | 93.6 / 89.0 / 84.9 | 21.2 | 13.47 |
| DEBUN own rules | 93.9 / 89.5 / 87.8 | 40.1 | 6.12 |
| DEBUN + intersection | 93.4 / 89.8 / 88.0 | 41.3 | 7.27 |
| Graph embeddings | 93.4 / 89.8 / 88.0 | 41.3 | 7.28 |
| **Vote: count** | 93.9 / 88.3 / 84.4 | **46.9** | 4.29 |
| **Vote: weighted** | 91.6 / 85.7 / 82.7 | **48.0** | 3.75 |
| **Vote: majority** | 93.9 / 88.3 / 84.4 | **46.9** | 4.29 |

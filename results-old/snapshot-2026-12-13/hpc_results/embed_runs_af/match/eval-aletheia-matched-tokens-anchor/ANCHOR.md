# Anchor rule vs plain intersection (matched database, Aletheia's own evaluation)

**Anchor rule.** For each package, every kept unit (functions, minimum token size) has a range: the versions that hold its
best variant (similarity >= its best - 0.001). The **anchor** is the unit whose range has the highest ceiling (last
version); ties go to the latest birth (first version). Only the anchor's span [birth, ceiling] is considered, and only the
units whose range has a version inside that span. Inside the span, the versions held by the most of those units are
detected (= the strict intersection when one exists). Units outside the span are excluded from the analysis.

Code: `detect(..., method="anchor")` in `embeddings/simcache_grid.py`; run with
`embeddings/eval_aletheia.py --matched --sweep-tokens 0,10,15,20 --sweep-methods intersection,anchor --sweep-births off,0.9 --out-suffix=-anchor`.

Database: per package only the versions with fingerprints in Aletheia AND units in the embedding index; both methods
choose among exactly those versions and score the same instances.

## Compartments (356 instances)

| Setup | Correct major / minor / patch | Unique | Median tied | Mean tied |
|---|---|---|---|---|
| **Aletheia** | 92.4 / 85.7 / 82.6 % | 28.1 % | 3 | 18.5 |
| intersection, birth 0.9, >=20 (previous best) | 95.8 / 88.8 / 83.2 % | 34.8 % | 2 | 10.3 |
| anchor, no birth, >=0 | 94.1 / 86.5 / 82.0 % | 41.0 % | 1 | 7.8 |
| anchor, no birth, >=15 | 95.2 / 87.6 / 83.7 % | 40.2 % | 1 | 9.7 |
| anchor, no birth, >=20 | 95.2 / 88.2 / **84.3 %** | 39.9 % | 1.5 | 10.0 |
| anchor, birth 0.9, >=0 | 94.4 / 86.5 / 82.3 % | **41.6 %** | 1 | **7.8** |
| anchor, birth 0.9, >=15 | 94.9 / 87.1 / 83.7 % | 40.5 % | 1 | 9.7 |
| anchor, birth 0.9, >=20 | 94.9 / 87.6 / **84.3 %** | 40.2 % | 1 | 10.0 |

## No compartments / scope hoisting (434 instances)

| Setup | Correct major / minor / patch | Unique | Median tied | Mean tied |
|---|---|---|---|---|
| **Aletheia** | 86.2 / 74.2 / 69.8 % | 28.6 % | 2 | 9.3 |
| intersection, birth 0.9, >=20 (previous best) | 93.6 / 86.6 / 79.0 % | 29.7 % | 2 | 10.7 |
| anchor, no birth, >=0 | 92.9 / 86.2 / 80.4 % | 37.1 % | 2 | 9.1 |
| anchor, no birth, >=15 | 93.6 / 86.2 / 80.9 % | 36.2 % | 2 | 9.8 |
| anchor, no birth, >=20 | 93.8 / 87.1 / **81.8 %** | 35.5 % | 2 | 11.1 |
| anchor, birth 0.9, >=0 | 93.3 / 86.4 / 80.9 % | **37.3 %** | 2 | 9.1 |
| anchor, birth 0.9, >=20 | 93.6 / 86.6 / **81.8 %** | 35.5 % | 2 | 11.1 |

## Findings

- The anchor rule beats plain intersection on patch-level correct (+1.1 / +2.8 points at >=20) AND on unique
  (+5 / +6 points), in both modes. With compartments the median number of tied versions drops to 1.
- The birth bound barely matters with the anchor (within 0.5 points): the anchor already sets the lower bound from the
  latest-born top unit. Without the anchor, the birth bound was worth +9 to +12 points.
- Against Aletheia (best anchor, >=20): compartments 84.3 vs 82.6 % correct, 40.2 vs 28.1 % unique; no compartments
  81.8 vs 69.8 % correct, 35.5 vs 28.6 % unique.
- Caveats: the settings were chosen on these same bundles (no cross-validation yet) and no significance test was run.

## All of Aletheia's metrics (output of its real_version_detection())

| Mode | Method | Instances | Packages | Correct per instance (maj / min / patch) | Correct per package (maj / min / patch) | Correct and unique | Mean tied | Median tied |
|---|---|---|---|---|---|---|---|---|
| compartments | Aletheia | 356 | 301 | 92.42 / 85.67 / 82.58 | 92.03 / 85.63 / 82.14 | 28.09 | 18.53 | 3 |
| compartments | anchor >=20, birth 0.9 | 356 | 301 | 94.94 / 87.64 / 84.27 | 95.96 / 88.21 / 85.27 | 40.17 | 9.97 | 1 |
| compartments | anchor >=0, birth 0.9 | 356 | 301 | 94.38 / 86.52 / 82.30 | 95.46 / 87.71 / 84.11 | 41.57 | 7.80 | 1 |
| no compartments | Aletheia | 434 | 348 | 86.18 / 74.19 / 69.82 | 87.40 / 74.85 / 70.30 | 28.57 | 9.34 | 2 |
| no compartments | anchor >=20, birth 0.9 | 434 | 348 | 93.55 / 86.64 / 81.80 | 94.88 / 87.69 / 84.41 | 35.48 | 11.09 | 2 |
| no compartments | anchor >=0, birth 0.9 | 434 | 348 | 93.32 / 86.41 / 80.88 | 94.63 / 87.44 / 83.59 | 37.33 | 9.10 | 2 |

## Bias toward the latest version (split by how far the true version is behind the latest in the database)

Correct at patch level / unique (%), Aletheia's evaluation, matched database, birth 0.9, functions >=20.
Run with `--behind 0|1-5|6+`; folders `eval-aletheia-matched-tokens-anchor-behind*`.

| Group | Mode | n | Aletheia | Intersection | Anchor |
|---|---|---|---|---|---|
| latest | compartments | 277 | 83.8 / 30.0 | 86.6 / 39.7 | **92.4 / 49.5** |
| latest | no compartments | 337 | 70.9 / 30.0 | 84.3 / 33.8 | **91.4 / 43.9** |
| 1-5 behind | compartments | 66 | **77.3 / 16.7** | 69.7 / 13.6 | 59.1 / 9.1 |
| 1-5 behind | no compartments | 74 | **68.9 / 23.0** | 59.5 / 13.5 | 50.0 / 8.1 |
| 6+ behind | compartments | 13 | **84.6 / 46.2** | 76.9 / 38.5 | 38.5 / 0.0 |
| 6+ behind | no compartments | 23 | 56.5 / **26.1** | **65.2** / 21.7 | 43.5 / 0.0 |

The anchor rule is biased toward the latest version: its whole gain comes from the 78 % of instances whose true version is
the latest; on older versions it is the worst of the three and never gives a unique correct answer 6+ versions back.
Plain intersection is also weaker than Aletheia on older versions, but much less so.

## Lineage ranges: an edit is not a new birth

A unit's range = every version of its function **lineage**: all units of the package with the same kind, file and
structural path (from "where" in dataset/before-min/packages), i.e. the function with all its edits
(`embeddings/lineage.py` -> `match/lineage-units-complete.json`; methods `lineage-intersection`, `lineage-anchor`).
Folders `eval-aletheia-matched-tokens-lineage*`. Correct at patch level / unique (%), functions >=20, birth 0.9:

| Group | Mode | n | Aletheia | Intersection | Anchor | Lineage intersection | Lineage anchor |
|---|---|---|---|---|---|---|---|
| all | compartments | 356 | 82.6 / 28.1 | 83.2 / 34.8 | 84.3 / 40.2 | 78.7 / 17.7 | 83.2 / 20.8 |
| all | no compartments | 434 | 69.8 / 28.6 | 79.0 / 29.7 | 81.8 / 35.5 | 78.1 / 13.8 | 80.9 / 16.4 |
| latest | compartments | 277 | 83.8 / 30.0 | 86.6 / 39.7 | 92.4 / 49.5 | 79.8 / 19.9 | 87.7 / 25.6 |
| latest | no compartments | 337 | 70.9 / 30.0 | 84.3 / 33.8 | 91.4 / 43.9 | 80.1 / 15.4 | 85.5 / 20.5 |
| 1-5 behind | compartments | 66 | 77.3 / 16.7 | 69.7 / 13.6 | 59.1 / 9.1 | 77.3 / 12.1 | 68.2 / 4.5 |
| 1-5 behind | no compartments | 74 | 68.9 / 23.0 | 59.5 / 13.5 | 50.0 / 8.1 | 75.7 / 10.8 | 67.6 / 2.7 |
| 6+ behind | compartments | 13 | 84.6 / 46.2 | 76.9 / 38.5 | 38.5 / 0.0 | 61.5 / 0.0 | 61.5 / 0.0 |
| 6+ behind | no compartments | 23 | 56.5 / 26.1 | 65.2 / 21.7 | 43.5 / 0.0 | 56.5 / 0.0 | 56.5 / 0.0 |

Lineage ranges remove most of the bias on correctness (1-5 behind: intersection 69.7 -> 77.3 and 59.5 -> 75.7, equal to or
above Aletheia), but they are wide: only births and removals narrow them, so many versions tie (median 3-6) and unique
answers halve. The exact variant is what tells neighbouring versions apart.

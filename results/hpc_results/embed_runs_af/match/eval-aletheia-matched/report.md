# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: best correct: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.26 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 48.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 81.82 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 76.19 | 19.05 | 21.9 |

## compartments: best unique: all >=10, intersection+weight, birth 0.95

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 93.82 / 80.9 / 72.47 | 40.45 | 7.61 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.82 / 80.9 / 72.47 | 40.45 | 7.73 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 78.95 | 38.95 | 60.0 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 82.19 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 26.67 |

## no-compartments: best correct: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.74 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 86.27 | 41.18 | 49.02 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 71.64 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 20.31 |

## no-compartments: best unique: all >=10, intersection+weight, birth 0.95

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 90.32 / 79.03 / 68.89 | 34.56 | 7.06 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 90.32 / 79.03 / 68.89 | 34.56 | 7.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 78.43 | 41.18 | 58.82 |
| 2-3 | 26 | 59 | 76.27 | 67.8 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 30.77 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 64.06 | 17.97 | 23.44 |


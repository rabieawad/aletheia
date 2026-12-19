# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 7.92 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 92.31 / 76.92 / 76.92 | 38.46 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 100.0 | 50.0 | 50.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 30.77 / 30.77 | 0.0 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.92 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 38.46 / 38.46 | 0.0 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 10.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 56.52 / 56.52 | 13.04 | 25.87 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 82.61 / 65.22 / 65.22 | 21.74 | 27.04 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 33.33 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 39.13 / 39.13 | 0.0 | 25.78 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 43.48 / 43.48 | 0.0 | 27.22 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.18 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |


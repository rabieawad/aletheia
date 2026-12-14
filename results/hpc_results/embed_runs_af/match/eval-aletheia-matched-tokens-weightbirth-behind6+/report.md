# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 75.56 | 41.01 | 6.43 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 61.54 / 61.54 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 76.12 | 41.01 | 7.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.43 / 75.56 | 41.01 | 8.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 8 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.88 | 37.64 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 75.56 | 41.57 | 5.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 61.54 / 61.54 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 76.12 | 41.29 | 7.07 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 83.15 / 75.56 | 41.01 | 7.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 8 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.31 | 37.08 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 61.54 / 61.54 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.99 / 77.25 | 39.89 | 9.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 8 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 83.15 / 75.84 | 37.36 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 83.43 / 76.12 | 40.17 | 6.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 61.54 / 61.54 | 30.77 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.71 / 76.97 | 39.89 | 8.59 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 69.23 / 69.23 | 30.77 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 84.27 / 77.53 | 39.89 | 9.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 8 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.26 / 82.87 / 75.0 | 36.8 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## no-compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 60.87 / 47.83 / 47.83 | 13.04 | 18.26 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 90.55 / 78.8 / 69.59 | 34.33 | 7.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 43.48 / 43.48 | 13.04 | 18.35 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 71.43 | 34.1 | 7.12 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 14.29 | 14.29 | 0.0 |

## no-compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 47.83 / 47.83 | 13.04 | 19.48 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.01 / 79.95 / 70.51 | 33.41 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 82.61 / 78.26 / 65.22 | 13.04 | 38.22 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 79.95 / 69.59 | 31.57 | 10.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 60.87 / 47.83 / 47.83 | 13.04 | 18.17 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.47 / 80.18 / 71.43 | 35.48 | 7.01 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 47.83 / 47.83 | 13.04 | 18.22 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 81.11 / 72.35 | 34.79 | 7.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 47.83 / 47.83 | 13.04 | 19.48 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 70.97 | 33.87 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 82.61 / 73.91 / 65.22 | 13.04 | 37.57 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.18 / 70.05 | 32.03 | 10.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 52.17 / 52.17 | 13.04 | 24.04 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.26 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 73.91 / 52.17 / 52.17 | 17.39 | 24.52 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.34 / 72.12 | 33.41 | 8.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 14.29 | 14.29 | 0.0 |

## no-compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 78.26 / 56.52 / 56.52 | 17.39 | 25.65 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 86.96 / 82.61 / 69.57 | 17.39 | 38.22 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.8 / 71.66 | 31.57 | 13.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 52.17 / 52.17 | 13.04 | 23.96 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.65 / 71.66 | 34.56 | 8.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 78.26 / 56.52 / 56.52 | 17.39 | 24.39 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 82.03 / 72.81 | 33.87 | 8.48 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 78.26 / 56.52 / 56.52 | 17.39 | 25.65 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.35 | 32.95 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 86.96 / 78.26 / 69.57 | 17.39 | 37.57 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.57 / 71.66 | 31.57 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |


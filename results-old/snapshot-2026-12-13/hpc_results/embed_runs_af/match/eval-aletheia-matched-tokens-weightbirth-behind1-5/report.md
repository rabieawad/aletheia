# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 72.73 / 63.64 | 18.18 | 15.23 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 75.56 | 41.01 | 6.43 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 90.91 / 75.76 / 68.18 | 21.21 | 22 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 76.12 | 41.01 | 7.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 74.24 / 66.67 | 22.73 | 22.02 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.43 / 75.56 | 41.01 | 8.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 74.24 / 63.64 | 19.7 | 19.58 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.88 | 37.64 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 50.0 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 26.32 |

## compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 71.21 / 63.64 | 21.21 | 11.76 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 75.56 | 41.57 | 5.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 50.0 | 16.67 | 5.56 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 26.32 |

## compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 74.24 / 68.18 | 22.73 | 18.55 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 76.12 | 41.29 | 7.07 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 26.32 |

## compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 72.73 / 66.67 | 24.24 | 18.56 / 1.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 83.15 / 75.56 | 41.01 | 7.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 26.09 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 26.32 |

## compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 74.24 / 63.64 | 19.7 | 19.56 / 1.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.31 | 37.08 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 50.0 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 26.32 |

## compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 71.21 / 63.64 | 15.15 | 16.15 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 74.24 / 68.18 | 18.18 | 28.44 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.99 / 77.25 | 39.89 | 9.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 74.24 / 68.18 | 19.7 | 29.45 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 74.24 / 65.15 | 16.67 | 39.45 / 2.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 83.15 / 75.84 | 37.36 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 68.18 / 60.61 | 16.67 | 12.7 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 83.43 / 76.12 | 40.17 | 6.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 50.0 | 16.67 | 5.56 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 72.73 / 66.67 | 18.18 | 25.02 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.71 / 76.97 | 39.89 | 8.59 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 72.73 / 66.67 | 19.7 | 26.03 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 84.27 / 77.53 | 39.89 | 9.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 17.39 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 72.73 / 63.64 | 16.67 | 39.42 / 2.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.26 / 82.87 / 75.0 | 36.8 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## no-compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 66.22 / 51.35 | 17.57 | 8.26 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 90.55 / 78.8 / 69.59 | 34.33 | 7.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 20.83 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 25.0 |

## no-compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 71.62 / 58.11 | 22.97 | 8.04 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 71.43 | 34.1 | 7.12 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 25.0 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 30.0 |

## no-compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 74.32 / 58.11 | 24.32 | 10.12 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.01 / 79.95 / 70.51 | 33.41 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 25.0 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 30.0 |

## no-compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 74.32 / 55.41 | 18.92 | 11.05 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 79.95 / 69.59 | 31.57 | 10.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 25.0 |

## no-compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 66.22 / 51.35 | 18.92 | 8.24 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.47 / 80.18 / 71.43 | 35.48 | 7.01 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 20.83 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 25.0 |

## no-compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 71.62 / 56.76 | 21.62 | 8.04 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 81.11 / 72.35 | 34.79 | 7.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 20.83 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 30.0 |

## no-compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 74.32 / 58.11 | 24.32 | 10.12 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 70.97 | 33.87 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 25.0 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 30.0 |

## no-compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 74.32 / 55.41 | 18.92 | 11.05 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.18 / 70.05 | 32.03 | 10.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 25.0 |

## no-compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 66.22 / 50.0 | 12.16 | 9.68 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.26 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 35.0 | 20.0 | 10.0 |

## no-compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 68.92 / 54.05 | 16.22 | 8.73 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.34 / 72.12 | 33.41 | 8.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 71.62 / 55.41 | 18.92 | 11.72 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 20.0 |

## no-compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 74.32 / 56.76 | 17.57 | 24.28 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.8 / 71.66 | 31.57 | 13.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 25.0 |

## no-compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 64.86 / 48.65 | 12.16 | 9.66 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.65 / 71.66 | 34.56 | 8.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 35.0 | 20.0 | 10.0 |

## no-compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 68.92 / 52.7 | 14.86 | 8.73 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 82.03 / 72.81 | 33.87 | 8.48 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 71.62 / 55.41 | 18.92 | 11.72 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.35 | 32.95 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 20.0 |

## no-compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 74.32 / 56.76 | 17.57 | 24.28 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.57 / 71.66 | 31.57 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 25.0 |


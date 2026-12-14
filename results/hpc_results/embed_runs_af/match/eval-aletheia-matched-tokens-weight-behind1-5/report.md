# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 81.82 / 72.73 / 65.15 | 19.7 | 16.11 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 47.37 | 15.79 | 15.79 |

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 75.76 / 69.7 | 22.73 | 29.42 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 47.37 | 15.79 | 15.79 |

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

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 78.38 / 67.57 / 52.7 | 18.92 | 9.59 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 35.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 71.62 / 55.41 | 20.27 | 11.69 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 15.0 |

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


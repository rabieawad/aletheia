# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.73 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 72.6 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 26.67 |

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.57 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 26.03 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 24.76 |

## compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.8 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 81.05 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 29.52 |

## compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.6 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 80.0 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 76.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 34.25 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 28.57 |

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.08 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 76.47 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 59.32 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 61.54 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 49.25 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 57.81 | 17.97 | 19.53 |

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.08 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 66.67 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 67.19 | 17.97 | 23.44 |

## no-compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.14 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.26 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 79.41 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 67.97 | 17.97 | 26.56 |

## no-compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.09 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 77.45 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 72.88 | 30.51 | 33.9 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 25.0 |


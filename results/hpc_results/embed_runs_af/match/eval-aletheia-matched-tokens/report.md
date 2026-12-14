# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.13 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 83.16 | 38.95 | 48.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 31.51 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 42.42 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 22.86 |

## compartments: functions >=5, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 87.36 / 81.46 | 35.39 | 8.5 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 87.36 / 81.46 | 35.39 | 8.61 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 83.16 | 38.95 | 48.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 31.51 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 42.42 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 22.86 |

## compartments: functions >=10, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.2 / 82.3 | 35.39 | 9.86 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.2 / 82.3 | 35.39 | 9.96 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 85.26 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 93.15 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 22.86 |

## compartments: functions >=15, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.2 / 82.58 | 35.39 | 9.99 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.2 / 82.58 | 35.39 | 10.11 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 91.78 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 75.24 | 19.05 | 22.86 |

## compartments: functions >=20, intersection, birth 0.9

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

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.75 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 83.33 | 41.18 | 49.02 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 62.69 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 24.22 |

## no-compartments: functions >=5, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.94 / 84.56 / 76.5 | 30.88 | 9.05 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 84.56 / 76.5 | 30.88 | 9.16 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 83.33 | 41.18 | 49.02 |
| 2-3 | 26 | 59 | 76.27 | 77.97 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 25.64 |
| 10-23 | 6 | 67 | 67.16 | 64.18 | 31.34 | 23.88 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 24.22 |

## no-compartments: functions >=10, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.09 / 85.48 / 77.65 | 29.72 | 9.03 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 85.48 / 77.65 | 29.72 | 9.14 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 85.29 | 41.18 | 50.0 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 68.66 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 20.31 |

## no-compartments: functions >=15, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.63 / 84.79 / 77.42 | 30.18 | 9.53 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 84.79 / 77.42 | 30.18 | 9.63 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 86.27 | 41.18 | 50.0 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 68.66 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 21.88 |

## no-compartments: functions >=20, intersection, birth 0.9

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


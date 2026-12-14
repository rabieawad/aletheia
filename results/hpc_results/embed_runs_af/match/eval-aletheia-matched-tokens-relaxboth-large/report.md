# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 93.54 / 88.76 / 88.48 | 9.27 | 21.78 / 6.0 |
| **Embeddings** (common instances) | 356 | 96.63 / 95.22 / 94.94 | 0.84 | 41.46 / 20.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.63 / 95.22 / 94.94 | 0.84 | 41.35 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 93.68 | 95.79 | 9.47 | 0.0 |
| 2-3 | 24 | 50 | 90.0 | 86.0 | 6.0 | 0.0 |
| 4-9 | 13 | 73 | 82.19 | 94.52 | 12.33 | 2.74 |
| 10-23 | 6 | 33 | 93.94 | 96.97 | 15.15 | 3.03 |
| 24+ | 3 | 105 | 85.71 | 98.1 | 6.67 | 0.0 |

## compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 94.66 / 90.73 / 90.45 | 5.9 | 25.9 / 8.5 |
| **Embeddings** (common instances) | 356 | 98.6 / 97.47 / 97.47 | 0.56 | 59.57 / 32.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.6 / 97.47 / 97.47 | 0.56 | 59.35 / 32 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 95.79 | 97.89 | 4.21 | 0.0 |
| 2-3 | 24 | 50 | 90.0 | 94.0 | 2.0 | 0.0 |
| 4-9 | 13 | 73 | 83.56 | 98.63 | 9.59 | 1.37 |
| 10-23 | 6 | 33 | 96.97 | 96.97 | 15.15 | 3.03 |
| 24+ | 3 | 105 | 88.57 | 98.1 | 3.81 | 0.0 |

## compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 94.94 / 91.29 / 91.01 | 3.93 | 30.27 / 11.0 |
| **Embeddings** (common instances) | 356 | 98.88 / 98.03 / 98.03 | 0.28 | 74.21 / 42.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.88 / 98.03 / 98.03 | 0.28 | 73.92 / 42 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 96.84 | 97.89 | 1.05 | 0.0 |
| 2-3 | 24 | 50 | 90.0 | 96.0 | 2.0 | 0.0 |
| 4-9 | 13 | 73 | 84.93 | 98.63 | 6.85 | 0.0 |
| 10-23 | 6 | 33 | 96.97 | 96.97 | 15.15 | 3.03 |
| 24+ | 3 | 105 | 88.57 | 99.05 | 1.9 | 0.0 |

## compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 97.19 / 94.1 / 93.82 | 1.69 | 41.44 / 18.0 |
| **Embeddings** (common instances) | 356 | 99.44 / 98.88 / 98.88 | 0.28 | 91.91 / 48.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 99.44 / 98.88 / 98.88 | 0.28 | 91.72 / 48 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 98.95 | 97.89 | 0.0 | 0.0 |
| 2-3 | 24 | 50 | 96.0 | 98.0 | 2.0 | 0.0 |
| 4-9 | 13 | 73 | 86.3 | 100.0 | 2.74 | 0.0 |
| 10-23 | 6 | 33 | 96.97 | 96.97 | 6.06 | 3.03 |
| 24+ | 3 | 105 | 92.38 | 100.0 | 0.95 | 0.0 |

## no-compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 88.02 / 79.49 / 78.8 | 7.83 | 14.85 / 6.0 |
| **Embeddings** (common instances) | 434 | 94.93 / 92.63 / 91.71 | 0.46 | 39.71 / 20.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 94.93 / 92.63 / 91.71 | 0.46 | 39.64 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 94.12 | 96.08 | 9.8 | 0.0 |
| 2-3 | 26 | 59 | 84.75 | 84.75 | 5.08 | 0.0 |
| 4-9 | 13 | 78 | 67.95 | 87.18 | 10.26 | 1.28 |
| 10-23 | 6 | 67 | 79.1 | 94.03 | 7.46 | 1.49 |
| 24+ | 3 | 128 | 70.31 | 92.97 | 6.25 | 0.0 |

## no-compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 89.17 / 82.26 / 81.57 | 5.07 | 19.85 / 8.0 |
| **Embeddings** (common instances) | 434 | 97.47 / 96.08 / 95.62 | 0.46 | 58.99 / 31.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 97.47 / 96.08 / 95.62 | 0.46 | 58.84 / 31 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 96.08 | 98.04 | 4.9 | 0.0 |
| 2-3 | 26 | 59 | 84.75 | 94.92 | 1.69 | 0.0 |
| 4-9 | 13 | 78 | 69.23 | 93.59 | 7.69 | 1.28 |
| 10-23 | 6 | 67 | 85.07 | 97.01 | 7.46 | 1.49 |
| 24+ | 3 | 128 | 74.22 | 94.53 | 3.91 | 0.0 |

## no-compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 90.09 / 84.33 / 83.41 | 2.76 | 24.72 / 10.0 |
| **Embeddings** (common instances) | 434 | 98.39 / 97.24 / 96.77 | 0.23 | 72.74 / 39.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 98.39 / 97.24 / 96.77 | 0.23 | 72.6 / 40 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 97.06 | 98.04 | 0.98 | 0.0 |
| 2-3 | 26 | 59 | 86.44 | 96.61 | 0.0 | 0.0 |
| 4-9 | 13 | 78 | 74.36 | 94.87 | 3.85 | 0.0 |
| 10-23 | 6 | 67 | 85.07 | 97.01 | 5.97 | 1.49 |
| 24+ | 3 | 128 | 75.78 | 96.88 | 3.12 | 0.0 |

## no-compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 94.24 / 89.86 / 89.4 | 0.92 | 36.09 / 16.0 |
| **Embeddings** (common instances) | 434 | 99.31 / 98.85 / 98.39 | 0.23 | 88.53 / 46.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 99.31 / 98.85 / 98.39 | 0.23 | 88.39 / 46 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 99.02 | 98.04 | 0.0 | 0.0 |
| 2-3 | 26 | 59 | 93.22 | 98.31 | 0.0 | 0.0 |
| 4-9 | 13 | 78 | 83.33 | 97.44 | 1.28 | 0.0 |
| 10-23 | 6 | 67 | 91.04 | 98.51 | 1.49 | 1.49 |
| 24+ | 3 | 128 | 82.81 | 99.22 | 1.56 | 0.0 |


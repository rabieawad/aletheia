# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 93.86 / 90.61 / 90.61 | 10.11 | 18.42 / 5 |
| **Embeddings** (common instances) | 277 | 96.75 / 95.31 / 95.31 | 1.08 | 32.78 / 18 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.63 / 95.22 / 94.94 | 0.84 | 41.35 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 94.81 | 97.4 | 10.39 | 0.0 |
| 2-3 | 22 | 43 | 88.37 | 86.05 | 6.98 | 0.0 |
| 4-9 | 12 | 48 | 83.33 | 95.83 | 16.67 | 4.17 |
| 10-23 | 3 | 29 | 93.1 | 96.55 | 6.9 | 3.45 |
| 24+ | 3 | 80 | 91.25 | 97.5 | 8.75 | 0.0 |

## compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 94.95 / 92.42 / 92.42 | 6.14 | 21.64 / 8 |
| **Embeddings** (common instances) | 277 | 98.92 / 97.47 / 97.47 | 0.72 | 48.55 / 31 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.6 / 97.47 / 97.47 | 0.56 | 59.35 / 32 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 97.4 | 98.7 | 3.9 | 0.0 |
| 2-3 | 22 | 43 | 88.37 | 95.35 | 2.33 | 0.0 |
| 4-9 | 12 | 48 | 85.42 | 97.92 | 14.58 | 2.08 |
| 10-23 | 3 | 29 | 96.55 | 96.55 | 6.9 | 3.45 |
| 24+ | 3 | 80 | 92.5 | 97.5 | 5.0 | 0.0 |

## compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 95.31 / 93.14 / 93.14 | 3.97 | 24.73 / 9 |
| **Embeddings** (common instances) | 277 | 99.28 / 98.19 / 98.19 | 0.36 | 61.19 / 40 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.88 / 98.03 / 98.03 | 0.28 | 73.92 / 42 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 98.7 | 98.7 | 1.3 | 0.0 |
| 2-3 | 22 | 43 | 88.37 | 97.67 | 2.33 | 0.0 |
| 4-9 | 12 | 48 | 87.5 | 97.92 | 10.42 | 0.0 |
| 10-23 | 3 | 29 | 96.55 | 96.55 | 6.9 | 3.45 |
| 24+ | 3 | 80 | 92.5 | 98.75 | 2.5 | 0.0 |

## compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 96.39 / 94.95 / 94.95 | 2.17 | 33.11 / 17 |
| **Embeddings** (common instances) | 277 | 100.0 / 99.28 / 99.28 | 0.36 | 78.16 / 48 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 99.44 / 98.88 / 98.88 | 0.28 | 91.72 / 48 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 98.7 | 98.7 | 0.0 | 0.0 |
| 2-3 | 22 | 43 | 95.35 | 100.0 | 2.33 | 0.0 |
| 4-9 | 12 | 48 | 89.58 | 100.0 | 4.17 | 0.0 |
| 10-23 | 3 | 29 | 96.55 | 96.55 | 6.9 | 3.45 |
| 24+ | 3 | 80 | 93.75 | 100.0 | 1.25 | 0.0 |

## no-compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 88.13 / 81.01 / 80.71 | 9.5 | 13.36 / 5 |
| **Embeddings** (common instances) | 337 | 95.55 / 93.47 / 93.18 | 0.59 | 32.9 / 19 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 94.93 / 92.63 / 91.71 | 0.46 | 39.64 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 95.12 | 97.56 | 10.98 | 0.0 |
| 2-3 | 25 | 49 | 85.71 | 85.71 | 6.12 | 0.0 |
| 4-9 | 12 | 51 | 66.67 | 88.24 | 13.73 | 1.96 |
| 10-23 | 6 | 54 | 79.63 | 92.59 | 9.26 | 1.85 |
| 24+ | 3 | 101 | 74.26 | 96.04 | 7.92 | 0.0 |

## no-compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 89.61 / 84.27 / 83.98 | 6.23 | 17.34 / 7 |
| **Embeddings** (common instances) | 337 | 97.92 / 96.44 / 96.44 | 0.59 | 47.34 / 27 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 97.47 / 96.08 / 95.62 | 0.46 | 58.84 / 31 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 97.56 | 98.78 | 4.88 | 0.0 |
| 2-3 | 25 | 49 | 85.71 | 95.92 | 2.04 | 0.0 |
| 4-9 | 12 | 51 | 68.63 | 94.12 | 11.76 | 1.96 |
| 10-23 | 6 | 54 | 87.04 | 96.3 | 9.26 | 1.85 |
| 24+ | 3 | 101 | 78.22 | 96.04 | 4.95 | 0.0 |

## no-compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 90.21 / 86.35 / 86.05 | 3.56 | 20.69 / 9 |
| **Embeddings** (common instances) | 337 | 99.11 / 97.63 / 97.63 | 0.3 | 57.77 / 35 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 98.39 / 97.24 / 96.77 | 0.23 | 72.6 / 40 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 98.78 | 98.78 | 1.22 | 0.0 |
| 2-3 | 25 | 49 | 87.76 | 97.96 | 0.0 | 0.0 |
| 4-9 | 12 | 51 | 74.51 | 96.08 | 5.88 | 0.0 |
| 10-23 | 6 | 54 | 87.04 | 96.3 | 7.41 | 1.85 |
| 24+ | 3 | 101 | 80.2 | 98.02 | 3.96 | 0.0 |

## no-compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 93.77 / 91.1 / 91.1 | 1.19 | 28.78 / 15 |
| **Embeddings** (common instances) | 337 | 100.0 / 99.41 / 99.41 | 0.3 | 72.07 / 43 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 99.31 / 98.85 / 98.39 | 0.23 | 88.39 / 46 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 98.78 | 98.78 | 0.0 | 0.0 |
| 2-3 | 25 | 49 | 93.88 | 100.0 | 0.0 | 0.0 |
| 4-9 | 12 | 51 | 84.31 | 100.0 | 1.96 | 0.0 |
| 10-23 | 6 | 54 | 94.44 | 98.15 | 1.85 | 1.85 |
| 24+ | 3 | 101 | 85.15 | 100.0 | 1.98 | 0.0 |


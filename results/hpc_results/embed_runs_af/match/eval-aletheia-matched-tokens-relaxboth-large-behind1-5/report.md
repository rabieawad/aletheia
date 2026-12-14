# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 81.82 / 80.3 | 3.03 | 36.26 / 11.0 |
| **Embeddings** (common instances) | 66 | 95.45 / 93.94 / 93.94 | 0.0 | 77.65 / 25.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.63 / 95.22 / 94.94 | 0.84 | 41.35 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 88.89 | 88.89 | 5.56 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 0.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 95.65 | 4.35 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 93.94 / 83.33 / 81.82 | 1.52 | 44.26 / 14.5 |
| **Embeddings** (common instances) | 66 | 96.97 / 96.97 / 96.97 | 0.0 | 104.98 / 43.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.6 / 97.47 / 97.47 | 0.56 | 59.35 / 32 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 88.89 | 94.44 | 5.56 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 0.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 100.0 | 0.0 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 73.68 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 93.94 / 83.33 / 81.82 | 0.0 | 54.62 / 18.0 |
| **Embeddings** (common instances) | 66 | 96.97 / 96.97 / 96.97 | 0.0 | 129.09 / 47.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.88 / 98.03 / 98.03 | 0.28 | 73.92 / 42 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 88.89 | 94.44 | 0.0 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 0.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 100.0 | 0.0 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 73.68 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 100.0 / 89.39 / 87.88 | 0.0 | 76.91 / 34.5 |
| **Embeddings** (common instances) | 66 | 96.97 / 96.97 / 96.97 | 0.0 | 149.41 / 66.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 99.44 / 98.88 / 98.88 | 0.28 | 91.72 / 48 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 100.0 | 94.44 | 0.0 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 0.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 100.0 | 0.0 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 84.21 | 100.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 91.89 / 79.73 / 77.03 | 2.7 | 23.35 / 9.0 |
| **Embeddings** (common instances) | 74 | 90.54 / 89.19 / 86.49 | 0.0 | 59.09 / 22.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 94.93 / 92.63 / 91.71 | 0.46 | 39.64 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 90.0 | 5.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 0.0 | 0.0 |
| 4-9 | 7 | 24 | 70.83 | 87.5 | 4.17 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 60.0 | 85.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 91.89 / 81.08 / 78.38 | 1.35 | 31.99 / 12.0 |
| **Embeddings** (common instances) | 74 | 94.59 / 94.59 / 91.89 | 0.0 | 96.88 / 44.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 97.47 / 96.08 / 95.62 | 0.46 | 58.84 / 31 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 95.0 | 5.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 85.71 | 0.0 | 0.0 |
| 4-9 | 7 | 24 | 70.83 | 91.67 | 0.0 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 65.0 | 90.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 94.59 / 83.78 / 79.73 | 0.0 | 41.92 / 17.0 |
| **Embeddings** (common instances) | 74 | 94.59 / 94.59 / 91.89 | 0.0 | 119.41 / 47.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 98.39 / 97.24 / 96.77 | 0.23 | 72.6 / 40 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 95.0 | 0.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 85.71 | 0.0 | 0.0 |
| 4-9 | 7 | 24 | 75.0 | 91.67 | 0.0 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 65.0 | 90.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 98.65 / 89.19 / 87.84 | 0.0 | 64.85 / 34.5 |
| **Embeddings** (common instances) | 74 | 95.95 / 95.95 / 93.24 | 0.0 | 140.28 / 53.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 99.31 / 98.85 / 98.39 | 0.23 | 88.39 / 46 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 100.0 | 95.0 | 0.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 85.71 | 0.0 | 0.0 |
| 4-9 | 7 | 24 | 79.17 | 91.67 | 0.0 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 80.0 | 95.0 | 0.0 | 0.0 |


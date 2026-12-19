# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 23.08 | 19.85 / 5 |
| **Embeddings** (common instances) | 13 | 100.0 / 100.0 / 92.31 | 0.0 | 42.54 / 40 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.63 / 95.22 / 94.94 | 0.84 | 41.35 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 0.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 75.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 92.31 / 92.31 | 23.08 | 23.54 / 10 |
| **Embeddings** (common instances) | 13 | 100.0 / 100.0 / 100.0 | 0.0 | 63.85 / 43 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.6 / 97.47 / 97.47 | 0.56 | 59.35 / 32 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 75.0 | 0.0 |
| 24+ | 2 | 6 | 83.33 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 92.31 / 92.31 | 23.08 | 24.77 / 10 |
| **Embeddings** (common instances) | 13 | 100.0 / 100.0 / 100.0 | 0.0 | 72.92 / 43 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 98.88 / 98.03 / 98.03 | 0.28 | 73.92 / 42 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 75.0 | 0.0 |
| 24+ | 2 | 6 | 83.33 | 100.0 | 0.0 | 0.0 |

## compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 100.0 / 100.0 / 100.0 | 0.0 | 38.77 / 24 |
| **Embeddings** (common instances) | 13 | 100.0 / 100.0 / 100.0 | 0.0 | 93.08 / 46 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 99.44 / 98.88 / 98.88 | 0.28 | 91.72 / 48 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 2 | 6 | 100.0 | 100.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.1, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 0.0 | 9.22 / 6 |
| **Embeddings** (common instances) | 23 | 100.0 / 91.3 / 86.96 | 0.0 | 77.09 / 54 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 94.93 / 92.63 / 91.71 | 0.46 | 39.64 / 20 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 0.0 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 71.43 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.2, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 0.0 | 17.48 / 10 |
| **Embeddings** (common instances) | 23 | 100.0 / 95.65 / 95.65 | 0.0 | 107.65 / 54 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 97.47 / 96.08 / 95.62 | 0.46 | 58.84 / 31 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 85.71 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.3, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 0.0 | 28.35 / 12 |
| **Embeddings** (common instances) | 23 | 100.0 / 100.0 / 100.0 | 0.0 | 142 / 104 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 98.39 / 97.24 / 96.77 | 0.23 | 72.6 / 40 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 100.0 | 0.0 | 0.0 |

## no-compartments: functions >=10, weight~0.5, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 86.96 / 73.91 / 69.57 | 0.0 | 50.61 / 40 |
| **Embeddings** (common instances) | 23 | 100.0 / 100.0 / 100.0 | 0.0 | 163.22 / 104 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 99.31 / 98.85 / 98.39 | 0.23 | 88.39 / 46 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 7 | 57.14 | 100.0 | 0.0 | 0.0 |


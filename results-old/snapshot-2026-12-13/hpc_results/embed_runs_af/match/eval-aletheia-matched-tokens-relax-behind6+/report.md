# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 76.92 / 69.23 | 38.46 | 7.08 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 16.67 |

## compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 76.92 / 69.23 | 30.77 | 7.54 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.17 / 81.74 / 77.81 | 24.72 | 10.56 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 7.69 | 10.15 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.73 / 83.71 / 81.18 | 19.38 | 11.56 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 25.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 7.69 | 11.62 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 91.85 / 87.36 / 84.83 | 14.89 | 12.86 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 25.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 92.31 / 84.62 | 0.0 | 12.46 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 92.98 / 89.04 / 87.92 | 8.71 | 15.12 / 6 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 83.33 | 16.67 | 0.0 |

## compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 92.31 / 84.62 | 0.0 | 19.77 / 19 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 90.17 / 89.04 | 4.21 | 18.74 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 83.33 | 16.67 | 0.0 |

## compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 100.0 / 92.31 | 0.0 | 32.85 / 38 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 91.85 / 91.29 | 2.25 | 28.55 / 12 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 100.0 | 16.67 | 0.0 |

## no-compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 60.87 / 56.52 | 21.74 | 25.65 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.49 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 14.29 |

## no-compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 65.22 / 56.52 | 17.39 | 29.13 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.88 / 72.12 | 21.43 | 9.76 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 78.26 / 65.22 | 4.35 | 32.78 / 13 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 81.11 / 76.5 | 15.9 | 10.93 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 80.0 | 40.0 | 10.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 86.96 / 82.61 | 0.0 | 35.04 / 17 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.48 / 83.87 / 81.11 | 11.75 | 12.15 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 86.96 / 82.61 | 0.0 | 37.61 / 23 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.25 / 83.18 | 6.91 | 14.21 / 5 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 86.96 / 82.61 | 0.0 | 42.78 / 27 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.94 / 84.33 | 3.0 | 17.84 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 91.3 / 86.96 | 0.0 | 64.26 / 43 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 89.4 / 88.02 | 1.38 | 27.75 / 13 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 100.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 71.43 | 14.29 | 0.0 |


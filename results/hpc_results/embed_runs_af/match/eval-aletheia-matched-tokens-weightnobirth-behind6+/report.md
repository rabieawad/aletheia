# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 38.46 | 7.08 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.64 | 6.36 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 83.33 | 16.67 | 16.67 |

## compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 76.92 / 69.23 | 38.46 | 7.08 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.08 | 7.69 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 16.67 |

## compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 38.46 | 7.92 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.25 / 69.1 | 37.08 | 8.06 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 16.67 |

## compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 30.77 | 8.08 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.54 | 34.27 | 8.05 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 92.31 / 84.62 | 38.46 | 13.23 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.08 / 74.72 / 64.89 | 30.62 | 8.84 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 83.33 | 16.67 | 16.67 |

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 38.46 | 7.08 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 83.33 | 16.67 | 16.67 |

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

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 38.46 | 7.92 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 16.67 |

## compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 30.77 | 8.08 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.37 / 71.35 | 34.55 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 92.31 / 76.92 | 30.77 | 13.23 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## no-compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 86.96 / 52.17 / 47.83 | 13.04 | 19.48 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 68.89 / 59.91 | 29.26 | 6.98 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 86.96 / 52.17 / 47.83 | 17.39 | 19.48 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.48 / 73.27 / 63.82 | 29.95 | 7.16 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 14.29 |

## no-compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 91.3 / 56.52 / 52.17 | 17.39 | 20.61 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.71 / 73.96 / 64.06 | 29.95 | 8.47 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 66.67 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 14.29 |

## no-compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 91.3 / 78.26 / 65.22 | 13.04 | 37.61 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.12 / 64.75 | 28.57 | 10.23 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 82.61 / 73.91 / 69.57 | 17.39 | 51.91 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.18 / 74.65 / 64.06 | 27.42 | 11.8 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 71.43 | 14.29 | 14.29 |

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 91.3 / 56.52 / 52.17 | 13.04 | 25.26 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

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

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 100.0 / 65.22 / 60.87 | 21.74 | 26.78 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 14.29 |

## no-compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 82.61 / 69.57 | 17.39 | 37.61 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 77.42 / 67.28 | 29.26 | 13.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |

## no-compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 86.96 / 78.26 / 69.57 | 17.39 | 51.91 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.19 / 66.82 | 27.88 | 16.85 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 57.14 | 14.29 | 0.0 |


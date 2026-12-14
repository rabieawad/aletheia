# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 77.27 / 71.21 | 22.73 | 28.41 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 13.64 | 30.95 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 80.3 / 75.76 | 12.12 | 31.45 / 4.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.17 / 81.74 / 77.81 | 24.72 | 10.56 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 83.33 | 11.11 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 10.53 | 0.0 |

## compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 13.64 | 31.05 / 7.5 |
| **Embeddings** (common instances) | 66 | 87.88 / 83.33 / 80.3 | 12.12 | 32.67 / 4.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.73 / 83.71 / 81.18 | 19.38 | 11.56 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 83.33 | 11.11 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 86.96 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 68.42 | 10.53 | 0.0 |

## compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 81.82 / 78.79 | 13.64 | 31.26 / 8.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 84.85 / 83.33 | 6.06 | 34.56 / 5.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 91.85 / 87.36 / 84.83 | 14.89 | 12.86 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 83.33 | 83.33 | 11.11 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 91.3 | 8.7 | 4.35 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 73.68 | 10.53 | 0.0 |

## compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 81.82 / 78.79 | 13.64 | 31.41 / 8.5 |
| **Embeddings** (common instances) | 66 | 92.42 / 87.88 / 87.88 | 3.03 | 38.15 / 7.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 92.98 / 89.04 / 87.92 | 8.71 | 15.12 / 6 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 83.33 | 83.33 | 11.11 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 95.65 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 84.21 | 10.53 | 0.0 |

## compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 81.82 / 80.3 | 12.12 | 31.98 / 9.0 |
| **Embeddings** (common instances) | 66 | 93.94 / 90.91 / 89.39 | 1.52 | 44.35 / 11.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 90.17 / 89.04 | 4.21 | 18.74 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 88.89 | 83.33 | 11.11 | 5.56 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 33.33 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 95.65 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 89.47 | 10.53 | 0.0 |

## compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 81.82 / 80.3 | 4.55 | 34.38 / 9.0 |
| **Embeddings** (common instances) | 66 | 95.45 / 92.42 / 92.42 | 0.0 | 60.41 / 18.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 91.85 / 91.29 | 2.25 | 28.55 / 12 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 88.89 | 88.89 | 5.56 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 83.33 | 0.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 95.65 | 4.35 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 94.74 | 5.26 | 0.0 |

## no-compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 79.73 / 70.27 / 56.76 | 20.27 | 8.69 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.49 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.53 / 4.0 |
| **Embeddings** (common instances) | 74 | 79.73 / 74.32 / 64.86 | 10.81 | 11.93 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.88 / 72.12 | 21.43 | 9.76 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 75.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 79.17 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 0.0 |

## no-compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 21.62 | 17.65 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 75.68 / 68.92 | 10.81 | 13.88 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 81.11 / 76.5 | 15.9 | 10.93 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 75.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 83.33 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 15.0 | 0.0 |

## no-compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 78.38 / 70.27 | 18.92 | 17.88 / 5.0 |
| **Embeddings** (common instances) | 74 | 82.43 / 78.38 / 71.62 | 8.11 | 15.88 / 4.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.48 / 83.87 / 81.11 | 11.75 | 12.15 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 75.0 | 10.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 83.33 | 25.0 | 4.17 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 65.0 | 15.0 | 0.0 |

## no-compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 78.38 / 71.62 | 13.51 | 18.22 / 5.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 81.08 / 78.38 | 2.7 | 19.19 / 6.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.25 / 83.18 | 6.91 | 14.21 / 5 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 75.0 | 10.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 87.5 | 8.33 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 70.0 | 15.0 | 0.0 |

## no-compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 90.54 / 78.38 / 72.97 | 12.16 | 19.51 / 6.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 82.43 / 79.73 | 1.35 | 25.93 / 11.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.94 / 84.33 | 3.0 | 17.84 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 75.0 | 10.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 28.57 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 87.5 | 8.33 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 50.0 | 75.0 | 15.0 | 0.0 |

## no-compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 90.54 / 78.38 / 74.32 | 6.76 | 20.76 / 8.0 |
| **Embeddings** (common instances) | 74 | 89.19 / 86.49 / 83.78 | 0.0 | 46.73 / 18.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 89.4 / 88.02 | 1.38 | 27.75 / 13 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 90.0 | 85.0 | 5.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 28.57 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 87.5 | 4.17 | 0.0 |
| 10-23 | 3 | 3 | 100.0 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 55.0 | 80.0 | 5.0 | 0.0 |


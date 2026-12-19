# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.08 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 57.89 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 24.76 |

## compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.87 | 27.25 | 18.57 / 3.0 |
| **Embeddings** (common instances) | 356 | 90.17 / 81.74 / 77.81 | 24.72 | 10.46 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.17 / 81.74 / 77.81 | 24.72 | 10.56 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 37.89 | 37.89 |
| 2-3 | 24 | 50 | 84.0 | 74.0 | 32.0 | 22.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 21.92 |
| 10-23 | 6 | 33 | 93.94 | 72.73 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.95 | 72.38 | 17.14 | 13.33 |

## compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.87 | 26.12 | 18.62 / 3.0 |
| **Embeddings** (common instances) | 356 | 90.73 / 83.71 / 81.18 | 19.38 | 11.47 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.73 / 83.71 / 81.18 | 19.38 | 11.56 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 34.74 | 30.53 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 18.0 |
| 4-9 | 13 | 73 | 79.45 | 84.93 | 21.92 | 16.44 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 21.21 |
| 24+ | 3 | 105 | 80.95 | 75.24 | 17.14 | 11.43 |

## compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.96 / 83.43 | 25.28 | 18.69 / 3.0 |
| **Embeddings** (common instances) | 356 | 91.85 / 87.36 / 84.83 | 14.89 | 12.78 / 4.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 91.85 / 87.36 / 84.83 | 14.89 | 12.86 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 84.21 | 87.37 | 31.58 | 25.26 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 10.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 21.92 | 15.07 |
| 10-23 | 6 | 33 | 93.94 | 87.88 | 30.3 | 21.21 |
| 24+ | 3 | 105 | 81.9 | 80.0 | 17.14 | 5.71 |

## compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.96 / 83.99 | 23.6 | 18.81 / 3.0 |
| **Embeddings** (common instances) | 356 | 92.98 / 89.04 / 87.92 | 8.71 | 15.05 / 6.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 92.98 / 89.04 / 87.92 | 8.71 | 15.12 / 6 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 86.32 | 88.42 | 28.42 | 14.74 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 4.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 21.92 | 10.96 |
| 10-23 | 6 | 33 | 93.94 | 93.94 | 27.27 | 9.09 |
| 24+ | 3 | 105 | 81.9 | 86.67 | 15.24 | 3.81 |

## compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.7 / 86.24 / 84.55 | 21.91 | 19.12 / 4.0 |
| **Embeddings** (common instances) | 356 | 93.54 / 90.17 / 89.04 | 4.21 | 18.69 / 8.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 90.17 / 89.04 | 4.21 | 18.74 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 87.37 | 89.47 | 25.26 | 8.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 28.0 | 0.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 21.92 | 5.48 |
| 10-23 | 6 | 33 | 93.94 | 96.97 | 27.27 | 3.03 |
| 24+ | 3 | 105 | 82.86 | 88.57 | 14.29 | 1.9 |

## compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.7 / 87.08 / 86.52 | 15.73 | 20.21 / 5.0 |
| **Embeddings** (common instances) | 356 | 94.38 / 91.85 / 91.29 | 2.25 | 28.57 / 12.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 91.85 / 91.29 | 2.25 | 28.55 / 12 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 90.53 | 91.58 | 17.89 | 3.16 |
| 2-3 | 24 | 50 | 88.0 | 82.0 | 18.0 | 0.0 |
| 4-9 | 13 | 73 | 79.45 | 91.78 | 16.44 | 4.11 |
| 10-23 | 6 | 33 | 93.94 | 96.97 | 27.27 | 3.03 |
| 24+ | 3 | 105 | 84.76 | 93.33 | 8.57 | 0.95 |

## no-compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.37 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.49 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 62.71 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 64.1 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 58.21 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 63.28 | 17.97 | 21.09 |

## no-compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 70.05 | 28.11 | 9.36 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 77.88 / 72.12 | 21.43 | 9.66 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.88 / 72.12 | 21.43 | 9.76 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 85.29 | 85.29 | 41.18 | 37.25 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 16.95 |
| 4-9 | 13 | 78 | 62.82 | 70.51 | 24.36 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 67.16 | 31.34 | 14.93 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.19 | 15.62 |

## no-compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.65 / 70.97 | 26.27 | 9.49 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.56 / 81.11 / 76.5 | 15.9 | 10.83 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 81.11 / 76.5 | 15.9 | 10.93 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 86.27 | 85.29 | 38.24 | 29.41 |
| 2-3 | 26 | 59 | 76.27 | 72.88 | 30.51 | 11.86 |
| 4-9 | 13 | 78 | 62.82 | 74.36 | 24.36 | 12.82 |
| 10-23 | 6 | 67 | 67.16 | 77.61 | 26.87 | 8.96 |
| 24+ | 3 | 128 | 63.28 | 71.88 | 15.62 | 12.5 |

## no-compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 75.58 / 72.12 | 24.88 | 9.71 / 2.0 |
| **Embeddings** (common instances) | 434 | 88.48 / 83.87 / 81.11 | 11.75 | 12.06 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.48 / 83.87 / 81.11 | 11.75 | 12.15 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 87.25 | 86.27 | 33.33 | 24.51 |
| 2-3 | 26 | 59 | 77.97 | 79.66 | 30.51 | 10.17 |
| 4-9 | 13 | 78 | 62.82 | 76.92 | 24.36 | 11.54 |
| 10-23 | 6 | 67 | 71.64 | 86.57 | 25.37 | 5.97 |
| 24+ | 3 | 128 | 63.28 | 77.34 | 15.62 | 5.47 |

## no-compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.41 / 76.5 / 73.73 | 22.58 | 9.96 / 2.0 |
| **Embeddings** (common instances) | 434 | 89.4 / 85.25 / 83.18 | 6.91 | 14.13 / 5.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.25 / 83.18 | 6.91 | 14.21 / 5 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 89.22 | 87.25 | 29.41 | 13.73 |
| 2-3 | 26 | 59 | 77.97 | 79.66 | 30.51 | 3.39 |
| 4-9 | 13 | 78 | 64.1 | 78.21 | 19.23 | 7.69 |
| 10-23 | 6 | 67 | 76.12 | 92.54 | 25.37 | 2.99 |
| 24+ | 3 | 128 | 64.06 | 79.69 | 14.06 | 4.69 |

## no-compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.64 / 76.5 / 74.88 | 20.05 | 11 / 3.0 |
| **Embeddings** (common instances) | 434 | 89.4 / 85.94 / 84.33 | 3.0 | 17.79 / 8.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.94 / 84.33 | 3.0 | 17.84 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 89.22 | 88.24 | 24.51 | 7.84 |
| 2-3 | 26 | 59 | 79.66 | 81.36 | 25.42 | 0.0 |
| 4-9 | 13 | 78 | 64.1 | 79.49 | 17.95 | 2.56 |
| 10-23 | 6 | 67 | 76.12 | 92.54 | 23.88 | 1.49 |
| 24+ | 3 | 128 | 67.19 | 81.25 | 13.28 | 1.56 |

## no-compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.87 / 77.42 / 76.5 | 13.82 | 12.89 / 4.0 |
| **Embeddings** (common instances) | 434 | 92.4 / 89.4 / 88.02 | 1.38 | 27.76 / 13.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 89.4 / 88.02 | 1.38 | 27.75 / 13 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 92.16 | 91.18 | 17.65 | 2.94 |
| 2-3 | 26 | 59 | 81.36 | 81.36 | 16.95 | 0.0 |
| 4-9 | 13 | 78 | 64.1 | 84.62 | 14.1 | 1.28 |
| 10-23 | 6 | 67 | 79.1 | 94.03 | 16.42 | 1.49 |
| 24+ | 3 | 128 | 67.97 | 87.5 | 7.81 | 0.78 |


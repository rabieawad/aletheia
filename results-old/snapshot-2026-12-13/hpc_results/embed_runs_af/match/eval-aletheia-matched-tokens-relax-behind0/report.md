# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.89 / 77.98 / 70.76 | 39.71 | 4.57 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 27.5 |

## compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 90.61 / 82.31 / 78.7 | 27.44 | 5.6 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.17 / 81.74 / 77.81 | 24.72 | 10.56 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 87.01 | 44.16 | 41.56 |
| 2-3 | 22 | 43 | 81.4 | 76.74 | 30.23 | 20.93 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 68.97 | 20.69 | 24.14 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 17.5 |

## compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 90.97 / 83.75 / 81.59 | 21.66 | 6.48 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 90.73 / 83.71 / 81.18 | 19.38 | 11.56 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 87.01 | 44.16 | 32.47 |
| 2-3 | 22 | 43 | 81.4 | 79.07 | 30.23 | 16.28 |
| 4-9 | 12 | 48 | 79.17 | 85.42 | 29.17 | 20.83 |
| 10-23 | 3 | 29 | 93.1 | 75.86 | 20.69 | 20.69 |
| 24+ | 3 | 80 | 83.75 | 77.5 | 20.0 | 15.0 |

## compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 92.06 / 88.09 / 85.56 | 17.33 | 7.64 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 91.85 / 87.36 / 84.83 | 14.89 | 12.86 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 88.31 | 44.16 | 27.27 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 11.63 |
| 4-9 | 12 | 48 | 79.17 | 89.58 | 29.17 | 20.83 |
| 10-23 | 3 | 29 | 93.1 | 86.21 | 20.69 | 20.69 |
| 24+ | 3 | 80 | 83.75 | 82.5 | 20.0 | 7.5 |

## compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 92.78 / 89.17 / 88.09 | 10.47 | 9.67 / 5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 92.98 / 89.04 / 87.92 | 8.71 | 15.12 / 6 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 89.61 | 44.16 | 15.58 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 4.65 |
| 4-9 | 12 | 48 | 79.17 | 89.58 | 29.17 | 16.67 |
| 10-23 | 3 | 29 | 93.1 | 93.1 | 20.69 | 10.34 |
| 24+ | 3 | 80 | 83.75 | 87.5 | 20.0 | 5.0 |

## compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 93.14 / 89.89 / 89.17 | 5.05 | 12.52 / 7 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 90.17 / 89.04 | 4.21 | 18.74 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 90.91 | 44.16 | 9.09 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 0.0 |
| 4-9 | 12 | 48 | 79.17 | 89.58 | 29.17 | 8.33 |
| 10-23 | 3 | 29 | 93.1 | 96.55 | 20.69 | 3.45 |
| 24+ | 3 | 80 | 83.75 | 88.75 | 20.0 | 2.5 |

## compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 93.86 / 91.34 / 90.97 | 2.89 | 20.78 / 11 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 91.85 / 91.29 | 2.25 | 28.55 / 12 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 92.21 | 44.16 | 3.9 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 0.0 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 6.25 |
| 10-23 | 3 | 29 | 93.1 | 96.55 | 20.69 | 3.45 |
| 24+ | 3 | 80 | 83.75 | 92.5 | 20.0 | 1.25 |

## no-compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 77.15 / 67.95 | 32.94 | 7.12 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.49 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 64.71 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 59.26 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 69.31 | 17.82 | 22.77 |

## no-compartments: functions >=10, weight~0.001, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.13 / 79.53 / 74.78 | 24.04 | 7.83 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.88 / 72.12 | 21.43 | 9.76 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 87.8 | 46.34 | 41.46 |
| 2-3 | 25 | 49 | 75.51 | 69.39 | 30.61 | 16.33 |
| 4-9 | 12 | 51 | 60.78 | 68.63 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 70.37 | 31.48 | 11.11 |
| 24+ | 3 | 101 | 65.35 | 72.28 | 17.82 | 19.8 |

## no-compartments: functions >=10, weight~0.0025, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.43 / 82.49 / 78.93 | 17.8 | 8.66 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 81.11 / 76.5 | 15.9 | 10.93 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 87.8 | 46.34 | 31.71 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 10.2 |
| 4-9 | 12 | 51 | 60.78 | 72.55 | 25.49 | 15.69 |
| 10-23 | 6 | 54 | 66.67 | 81.48 | 31.48 | 9.26 |
| 24+ | 3 | 101 | 65.35 | 76.24 | 17.82 | 15.84 |

## no-compartments: functions >=10, weight~0.005, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 89.32 / 84.87 / 83.09 | 13.35 | 9.65 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.48 / 83.87 / 81.11 | 11.75 | 12.15 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 89.02 | 46.34 | 26.83 |
| 2-3 | 25 | 49 | 75.51 | 79.59 | 30.61 | 8.16 |
| 4-9 | 12 | 51 | 60.78 | 74.51 | 25.49 | 15.69 |
| 10-23 | 6 | 54 | 66.67 | 88.89 | 31.48 | 7.41 |
| 24+ | 3 | 101 | 65.35 | 81.19 | 17.82 | 6.93 |

## no-compartments: functions >=10, weight~0.01, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 89.91 / 86.05 / 84.27 | 8.31 | 11.42 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.25 / 83.18 | 6.91 | 14.21 / 5 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 90.24 | 46.34 | 14.63 |
| 2-3 | 25 | 49 | 75.51 | 79.59 | 30.61 | 4.08 |
| 4-9 | 12 | 51 | 60.78 | 74.51 | 25.49 | 11.76 |
| 10-23 | 6 | 54 | 66.67 | 90.74 | 31.48 | 3.7 |
| 24+ | 3 | 101 | 65.35 | 83.17 | 17.82 | 5.94 |

## no-compartments: functions >=10, weight~0.02, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 89.91 / 86.65 / 85.46 | 3.56 | 14.29 / 7 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 89.4 / 85.94 / 84.33 | 3.0 | 17.84 / 8 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 91.46 | 46.34 | 8.54 |
| 2-3 | 25 | 49 | 75.51 | 81.63 | 30.61 | 0.0 |
| 4-9 | 12 | 51 | 60.78 | 76.47 | 25.49 | 3.92 |
| 10-23 | 6 | 54 | 66.67 | 90.74 | 31.48 | 1.85 |
| 24+ | 3 | 101 | 65.35 | 84.16 | 17.82 | 1.98 |

## no-compartments: functions >=10, weight~0.05, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 92.88 / 89.91 / 89.02 | 1.78 | 21.1 / 11 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 89.4 / 88.02 | 1.38 | 27.75 / 13 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 92.68 | 46.34 | 3.66 |
| 2-3 | 25 | 49 | 75.51 | 81.63 | 30.61 | 0.0 |
| 4-9 | 12 | 51 | 60.78 | 84.31 | 25.49 | 1.96 |
| 10-23 | 6 | 54 | 66.67 | 92.59 | 31.48 | 1.85 |
| 24+ | 3 | 101 | 65.35 | 90.1 | 17.82 | 0.99 |


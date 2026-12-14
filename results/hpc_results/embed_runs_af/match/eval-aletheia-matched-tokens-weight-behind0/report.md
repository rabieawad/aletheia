# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 77.98 / 70.76 | 41.16 | 4.48 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 79.22 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 72.92 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 30.0 |

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 78.34 / 70.76 | 39.35 | 4.92 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 77.08 | 29.17 | 33.33 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 70.0 | 20.0 | 27.5 |

## compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 87.73 / 80.51 | 46.57 | 4.57 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 85.71 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 83.72 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 33.75 |

## compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 87.73 / 80.51 | 45.49 | 4.95 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 79.07 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 77.5 | 20.0 | 32.5 |

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 83.68 / 72.4 / 64.39 | 32.94 | 6.57 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 57.14 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 62.75 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 64.36 | 17.82 | 21.78 |

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 77.45 / 68.55 | 32.64 | 8.58 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 74.39 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 70.59 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 25.74 |

## no-compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.36 / 84.57 / 75.96 | 40.06 | 6.72 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.26 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 85.37 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 71.43 | 30.61 | 40.82 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 77.23 | 17.82 | 31.68 |

## no-compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.36 / 85.46 / 76.85 | 36.8 | 8.67 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 81.71 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 36.73 |
| 4-9 | 12 | 51 | 60.78 | 94.12 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 78.22 | 17.82 | 27.72 |


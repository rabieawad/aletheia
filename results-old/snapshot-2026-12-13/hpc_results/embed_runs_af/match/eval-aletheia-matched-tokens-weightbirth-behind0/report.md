# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.47 / 87.36 / 78.7 | 46.93 | 4.14 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 75.56 | 41.01 | 6.43 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 64.94 |
| 2-3 | 22 | 43 | 81.4 | 79.07 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 73.75 | 20.0 | 35.0 |

## compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 87.0 / 78.7 | 46.21 | 4.18 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 76.12 | 41.01 | 7.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 76.74 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 33.75 |

## compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 86.28 / 77.98 | 45.85 | 4.62 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.43 / 75.56 | 41.01 | 8.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 80.52 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 74.42 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 45.83 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 32.5 |

## compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 95.31 / 84.48 / 76.17 | 42.24 | 5.1 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.88 | 37.64 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 80.52 | 44.16 | 62.34 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 44.19 |
| 4-9 | 12 | 48 | 79.17 | 89.58 | 29.17 | 37.5 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 72.5 | 20.0 | 28.75 |

## compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.47 / 87.36 / 78.7 | 46.93 | 4.14 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 75.56 | 41.57 | 5.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 64.94 |
| 2-3 | 22 | 43 | 81.4 | 79.07 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 73.75 | 20.0 | 35.0 |

## compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 87.0 / 78.7 | 46.21 | 4.18 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 76.12 | 41.29 | 7.07 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 76.74 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 33.75 |

## compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 86.28 / 77.98 | 45.49 | 4.61 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 83.15 / 75.56 | 41.01 | 7.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 80.52 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 74.42 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 45.83 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 32.5 |

## compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 95.31 / 84.48 / 75.45 | 41.52 | 5.1 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.31 | 37.08 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 80.52 | 44.16 | 62.34 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 44.19 |
| 4-9 | 12 | 48 | 79.17 | 89.58 | 29.17 | 37.5 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 71.25 | 20.0 | 27.5 |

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

## compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.75 / 87.36 / 80.14 | 45.49 | 4.61 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.99 / 77.25 | 39.89 | 9.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 84.42 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 76.25 | 20.0 | 32.5 |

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

## compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 94.95 / 85.56 / 78.34 | 42.6 | 5.33 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 83.15 / 75.84 | 37.36 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 74.42 | 30.23 | 44.19 |
| 4-9 | 12 | 48 | 79.17 | 87.5 | 29.17 | 37.5 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 75.0 | 20.0 | 28.75 |

## compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 87.73 / 80.14 | 46.21 | 4.57 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 83.43 / 76.12 | 40.17 | 6.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 85.71 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 83.72 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 73.75 | 20.0 | 32.5 |

## compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.75 / 87.36 / 80.14 | 45.49 | 4.61 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.71 / 76.97 | 39.89 | 8.59 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 84.42 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 81.4 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 76.25 | 20.0 | 32.5 |

## compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 87.73 / 80.51 | 45.13 | 4.94 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 84.27 / 77.53 | 39.89 | 9.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 79.07 | 30.23 | 48.84 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 77.5 | 20.0 | 32.5 |

## compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 94.95 / 85.56 / 77.62 | 41.88 | 5.33 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.26 / 82.87 / 75.0 | 36.8 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 74.42 | 30.23 | 44.19 |
| 4-9 | 12 | 48 | 79.17 | 87.5 | 29.17 | 37.5 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 73.75 | 20.0 | 27.5 |

## no-compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 83.68 / 75.07 | 39.47 | 5.83 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 90.55 / 78.8 / 69.59 | 34.33 | 7.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 82.93 | 46.34 | 63.41 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 40.82 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 55.56 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 30.69 |

## no-compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.07 / 84.57 / 76.26 | 37.98 | 5.99 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 71.43 | 34.1 | 7.12 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 82.93 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 88.24 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 62.96 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 73.27 | 17.82 | 26.73 |

## no-compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.47 / 83.38 / 74.78 | 36.8 | 7.22 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.01 / 79.95 / 70.51 | 33.41 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 94.12 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 73.27 | 17.82 | 26.73 |

## no-compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.18 / 81.31 / 73.0 | 35.61 | 8.1 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 79.95 / 69.59 | 31.57 | 10.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 59.76 |
| 2-3 | 25 | 49 | 75.51 | 69.39 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 48.15 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 27.72 |

## no-compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.96 / 85.46 / 77.45 | 40.65 | 5.82 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.47 / 80.18 / 71.43 | 35.48 | 7.01 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 82.93 | 46.34 | 63.41 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 40.82 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 64.81 | 31.48 | 22.22 |
| 24+ | 3 | 101 | 65.35 | 77.23 | 17.82 | 33.66 |

## no-compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.66 / 85.46 / 77.45 | 39.17 | 6.02 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 81.11 / 72.35 | 34.79 | 7.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 82.93 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 88.24 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 62.96 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 77.23 | 17.82 | 30.69 |

## no-compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 83.68 / 75.37 | 37.39 | 7.22 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 70.97 | 33.87 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 94.12 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 28.71 |

## no-compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.47 / 81.9 / 73.59 | 36.2 | 8.1 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.18 / 70.05 | 32.03 | 10.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 59.76 |
| 2-3 | 25 | 49 | 75.51 | 71.43 | 30.61 | 34.69 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 48.15 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 76.24 | 17.82 | 28.71 |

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

## no-compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.96 / 86.05 / 77.45 | 38.28 | 7.16 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.34 / 72.12 | 33.41 | 8.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 84.15 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 62.96 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 77.23 | 17.82 | 27.72 |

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

## no-compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 83.38 / 75.07 | 35.61 | 9.73 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.8 / 71.66 | 31.57 | 13.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 80.49 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 71.43 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 88.24 | 25.49 | 33.33 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 79.21 | 17.82 | 27.72 |

## no-compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 95.25 / 86.05 / 78.04 | 40.95 | 6.71 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.65 / 71.66 | 34.56 | 8.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 85.37 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 71.43 | 30.61 | 40.82 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 62.96 | 31.48 | 22.22 |
| 24+ | 3 | 101 | 65.35 | 79.21 | 17.82 | 33.66 |

## no-compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 95.25 / 86.65 / 78.34 | 39.17 | 7.19 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 82.03 / 72.81 | 33.87 | 8.48 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 84.15 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 38.78 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 62.96 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 80.2 | 17.82 | 30.69 |

## no-compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.36 / 85.46 / 77.15 | 37.09 | 8.67 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.35 | 32.95 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 81.71 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 36.73 |
| 4-9 | 12 | 51 | 60.78 | 94.12 | 25.49 | 37.25 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 79.21 | 17.82 | 28.71 |

## no-compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 83.38 / 75.07 | 35.61 | 9.73 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.57 / 71.66 | 31.57 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 80.49 | 46.34 | 60.98 |
| 2-3 | 25 | 49 | 75.51 | 71.43 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 88.24 | 25.49 | 33.33 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 79.21 | 17.82 | 27.72 |


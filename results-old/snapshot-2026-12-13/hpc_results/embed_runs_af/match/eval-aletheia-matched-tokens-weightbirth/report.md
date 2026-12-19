# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 83.99 / 75.56 | 41.01 | 6.3 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 75.56 | 41.01 | 6.43 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 52.63 |
| 2-3 | 24 | 50 | 84.0 | 74.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 36.99 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 30.48 |

## compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 83.99 / 76.12 | 41.01 | 7.58 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 83.99 / 76.12 | 41.01 | 7.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 78.95 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 36.99 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 29.52 |

## compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 83.43 / 75.56 | 41.01 | 7.96 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.43 / 75.56 | 41.01 | 8.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 38.36 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 69.52 | 19.05 | 28.57 |

## compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 93.54 / 82.3 / 73.88 | 37.64 | 7.89 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.88 | 37.64 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 52.63 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 42.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 30.14 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 69.52 | 19.05 | 26.67 |

## compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 83.71 / 75.56 | 41.57 | 5.66 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 75.56 | 41.57 | 5.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 74.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 36.99 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 31.43 |

## compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 83.71 / 76.12 | 41.29 | 6.94 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.71 / 76.12 | 41.29 | 7.07 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 36.99 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 30.48 |

## compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.1 / 83.15 / 75.56 | 41.01 | 7.31 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 83.15 / 75.56 | 41.01 | 7.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 38.36 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 29.52 |

## compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 93.54 / 82.3 / 73.31 | 37.08 | 7.89 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 82.3 / 73.31 | 37.08 | 8.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 52.63 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 42.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 30.14 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 68.57 | 19.05 | 25.71 |

## compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.8 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.99 / 76.97 | 40.17 | 6.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 81.05 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 29.52 |

## compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 83.99 / 77.25 | 39.89 | 9.11 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 83.99 / 77.25 | 39.89 | 9.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 80.0 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 76.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 28.57 |

## compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.6 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 84.55 / 77.81 | 40.17 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 80.0 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 76.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 34.25 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 28.57 |

## compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 93.54 / 83.15 / 75.84 | 37.36 | 11.75 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.54 / 83.15 / 75.84 | 37.36 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 42.0 |
| 4-9 | 13 | 73 | 79.45 | 84.93 | 23.29 | 28.77 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 25.71 |

## compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.38 / 83.43 / 76.12 | 40.17 | 6.17 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 83.43 / 76.12 | 40.17 | 6.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 78.95 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 69.52 | 19.05 | 28.57 |

## compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.66 / 83.71 / 76.97 | 39.89 | 8.48 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.66 / 83.71 / 76.97 | 39.89 | 8.59 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 78.95 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 76.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 28.57 |

## compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.38 / 84.27 / 77.53 | 39.89 | 8.96 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 84.27 / 77.53 | 39.89 | 9.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 78.95 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 76.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 34.25 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 71.43 | 19.05 | 28.57 |

## compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 93.26 / 82.87 / 75.0 | 36.8 | 11.75 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 93.26 / 82.87 / 75.0 | 36.8 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 72.0 | 32.0 | 42.0 |
| 4-9 | 13 | 73 | 79.45 | 84.93 | 23.29 | 28.77 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 69.52 | 19.05 | 24.76 |

## no-compartments: all >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 90.55 / 78.8 / 69.59 | 34.33 | 6.9 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 90.55 / 78.8 / 69.59 | 34.33 | 7.03 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 76.47 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 30.77 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 67.19 | 17.97 | 28.12 |

## no-compartments: all >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.24 / 80.18 / 71.43 | 34.1 | 7.0 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 71.43 | 34.1 | 7.12 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 77.45 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 30.77 |
| 10-23 | 6 | 67 | 67.16 | 59.7 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 67.97 | 17.97 | 25.78 |

## no-compartments: all >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.01 / 79.95 / 70.51 | 33.41 | 8.37 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.01 / 79.95 / 70.51 | 33.41 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 74.51 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 32.05 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 67.97 | 17.97 | 25.78 |

## no-compartments: all >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.71 / 79.95 / 69.59 | 31.57 | 10.2 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 79.95 / 69.59 | 31.57 | 10.3 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 47.76 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 25.78 |

## no-compartments: all >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.47 / 80.18 / 71.43 | 35.48 | 6.89 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.47 / 80.18 / 71.43 | 35.48 | 7.01 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 76.47 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 30.77 |
| 10-23 | 6 | 67 | 67.16 | 61.19 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 69.53 | 17.97 | 30.47 |

## no-compartments: all >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.94 / 81.11 / 72.35 | 34.79 | 7.01 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 81.11 / 72.35 | 34.79 | 7.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 77.45 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 59.7 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 71.88 | 17.97 | 28.91 |

## no-compartments: all >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.24 / 80.18 / 70.97 | 33.87 | 8.37 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 80.18 / 70.97 | 33.87 | 8.48 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 74.51 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 32.05 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 69.53 | 17.97 | 27.34 |

## no-compartments: all >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.94 / 80.18 / 70.05 | 32.03 | 10.17 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.18 / 70.05 | 32.03 | 10.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 47.76 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 71.88 | 17.97 | 26.56 |

## no-compartments: functions >=0, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.14 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.24 / 79.72 / 70.28 | 33.87 | 8.26 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 79.41 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 67.97 | 17.97 | 26.56 |

## no-compartments: functions >=10, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.17 / 81.34 / 72.12 | 33.41 | 8.35 / 1.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.34 / 72.12 | 33.41 | 8.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 78.43 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 61.19 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 68.75 | 17.97 | 24.22 |

## no-compartments: functions >=20, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.09 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.12 | 32.72 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 77.45 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 72.88 | 30.51 | 33.9 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 25.0 |

## no-compartments: functions >=35, weight, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.4 / 81.8 / 71.66 | 31.57 | 13.72 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.8 / 71.66 | 31.57 | 13.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 25.64 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 74.22 | 17.97 | 25.78 |

## no-compartments: functions >=0, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.94 / 80.65 / 71.66 | 34.56 | 8.13 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 80.65 / 71.66 | 34.56 | 8.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 78.43 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 59.7 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 69.53 | 17.97 | 28.12 |

## no-compartments: functions >=10, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.63 / 82.03 / 72.81 | 33.87 | 8.37 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 82.03 / 72.81 | 33.87 | 8.48 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 78.43 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 61.19 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 71.88 | 17.97 | 26.56 |

## no-compartments: functions >=20, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.17 / 81.57 / 72.35 | 32.95 | 10.09 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.17 / 81.57 / 72.35 | 32.95 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 77.45 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 72.88 | 30.51 | 33.9 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 25.78 |

## no-compartments: functions >=35, weight-spec, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.4 / 81.57 / 71.66 | 31.57 | 13.68 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.4 / 81.57 / 71.66 | 31.57 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 71.19 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 25.64 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 74.22 | 17.97 | 25.78 |


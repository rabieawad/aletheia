# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 76.69 / 69.1 | 30.9 | 8.15 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.69 / 69.1 | 30.9 | 8.26 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 61.9 | 19.05 | 16.19 |

## compartments: functions >=10, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.76 / 76.69 / 69.94 | 30.06 | 9.97 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 76.69 / 69.94 | 30.06 | 10.07 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 62.86 | 19.05 | 15.24 |

## compartments: functions >=15, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.61 / 76.97 / 70.51 | 29.49 | 10.07 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.61 / 76.97 / 70.51 | 29.49 | 10.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 46.32 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 14.29 |

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.89 / 78.09 / 71.91 | 30.06 | 10.35 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.89 / 78.09 / 71.91 | 30.06 | 10.47 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 68.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 67.62 | 19.05 | 15.24 |

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.13 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 83.16 | 38.95 | 48.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 31.51 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 42.42 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 22.86 |

## compartments: functions >=10, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.2 / 82.3 | 35.39 | 9.86 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.2 / 82.3 | 35.39 | 9.96 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 85.26 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 93.15 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 22.86 |

## compartments: functions >=15, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.2 / 82.58 | 35.39 | 9.99 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.2 / 82.58 | 35.39 | 10.11 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 91.78 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 75.24 | 19.05 | 22.86 |

## compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.26 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 48.42 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 81.82 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 76.19 | 19.05 | 21.9 |

## compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.1 / 86.52 / 82.02 | 41.01 | 7.83 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 86.52 / 82.02 | 41.01 | 7.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 84.93 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 79.05 | 19.05 | 34.29 |

## compartments: functions >=10, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 87.36 / 82.87 | 40.17 | 9.63 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.36 / 82.87 | 40.17 | 9.73 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 86.32 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 80.95 | 19.05 | 33.33 |

## compartments: functions >=15, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 87.64 / 83.71 | 40.17 | 9.68 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 87.64 / 83.71 | 40.17 | 9.81 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 81.9 | 19.05 | 33.33 |

## compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 88.2 / 84.27 | 39.89 | 9.97 / 1.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 88.2 / 84.27 | 39.89 | 10.1 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 81.9 | 19.05 | 33.33 |

## compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.8 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.92 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 84.93 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 79.05 | 19.05 | 35.24 |

## compartments: functions >=10, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 87.08 / 83.15 | 40.73 | 9.62 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.08 / 83.15 | 40.73 | 9.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 80.95 | 19.05 | 34.29 |

## compartments: functions >=15, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 87.08 / 83.71 | 40.45 | 9.68 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.08 / 83.71 | 40.45 | 9.8 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 78.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 89.04 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 75.76 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 81.9 | 19.05 | 34.29 |

## compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 9.97 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 10.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 87.37 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 44.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 32.88 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 30.3 |
| 24+ | 3 | 105 | 80.0 | 81.9 | 19.05 | 34.29 |

## no-compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 82.49 / 69.82 / 61.75 | 25.12 | 8.71 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.49 / 69.82 / 61.75 | 25.12 | 8.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 73.53 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 64.1 | 25.64 | 16.67 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 54.69 | 17.97 | 13.28 |

## no-compartments: functions >=10, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.33 / 74.65 / 66.36 | 25.58 | 8.93 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 74.65 / 66.36 | 25.58 | 9.04 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 70.51 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 64.06 | 17.97 | 14.84 |

## no-compartments: functions >=15, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.33 / 74.42 / 66.13 | 26.04 | 9.47 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 74.42 / 66.13 | 26.04 | 9.58 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 74.51 | 41.18 | 45.1 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 69.23 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 55.22 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 64.06 | 17.97 | 17.19 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 88.71 / 76.96 / 68.66 | 26.27 | 10.72 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.71 / 76.96 / 68.66 | 26.27 | 10.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 69.49 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 74.36 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 56.72 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 65.62 | 17.97 | 17.19 |

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.75 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 83.33 | 41.18 | 49.02 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 62.69 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 24.22 |

## no-compartments: functions >=10, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.09 / 85.48 / 77.65 | 29.72 | 9.03 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 85.48 / 77.65 | 29.72 | 9.14 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 85.29 | 41.18 | 50.0 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 68.66 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 20.31 |

## no-compartments: functions >=15, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.63 / 84.79 / 77.42 | 30.18 | 9.53 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 84.79 / 77.42 | 30.18 | 9.63 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 86.27 | 41.18 | 50.0 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 26.92 |
| 10-23 | 6 | 67 | 67.16 | 68.66 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 21.88 |

## no-compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.74 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 86.27 | 41.18 | 49.02 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 71.64 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 20.31 |

## no-compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.86 / 86.18 / 80.41 | 37.1 | 9.08 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.18 / 80.41 | 37.1 | 9.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 87.25 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 38.98 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 23.88 |
| 24+ | 3 | 128 | 60.94 | 82.03 | 17.97 | 34.38 |

## no-compartments: functions >=10, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.09 / 85.94 / 79.95 | 36.18 | 9.26 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 85.94 / 79.95 | 36.18 | 9.37 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 87.25 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 79.69 | 17.97 | 32.03 |

## no-compartments: functions >=15, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.55 / 86.18 / 80.88 | 36.18 | 9.76 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.18 / 80.88 | 36.18 | 9.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 80.47 | 17.97 | 32.03 |

## no-compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.78 / 87.1 / 81.8 | 35.48 | 11.08 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.78 / 87.1 / 81.8 | 35.48 | 11.17 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 81.36 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 73.13 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 80.47 | 17.97 | 31.25 |

## no-compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.1 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 38.98 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 28.21 |
| 10-23 | 6 | 67 | 67.16 | 71.64 | 31.34 | 23.88 |
| 24+ | 3 | 128 | 60.94 | 82.03 | 17.97 | 34.38 |

## no-compartments: functions >=10, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.09 / 85.71 / 80.18 | 36.41 | 9.26 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 85.71 / 80.18 | 36.41 | 9.37 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 79.69 | 17.97 | 32.03 |

## no-compartments: functions >=15, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.32 / 85.71 / 80.88 | 36.18 | 9.76 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 85.71 / 80.88 | 36.18 | 9.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 82.05 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 80.47 | 17.97 | 32.03 |

## no-compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.09 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.18 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 88.24 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 81.36 | 30.51 | 35.59 |
| 4-9 | 13 | 78 | 62.82 | 83.33 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 73.13 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 80.47 | 17.97 | 31.25 |


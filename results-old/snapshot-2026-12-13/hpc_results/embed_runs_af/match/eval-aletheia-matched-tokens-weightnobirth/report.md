# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.33 / 76.97 / 68.54 | 37.64 | 6.23 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.64 | 6.36 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 72.63 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 62.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 75.34 | 23.29 | 28.77 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 27.62 |

## compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.33 / 76.97 / 68.54 | 37.08 | 7.57 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.08 | 7.69 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 73.68 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 62.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 28.77 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 25.71 |

## compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.33 / 77.25 / 69.1 | 37.08 | 7.92 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.25 / 69.1 | 37.08 | 8.06 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 71.58 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 62.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 80.82 | 23.29 | 30.14 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 25.71 |

## compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 76.4 / 68.54 | 34.27 | 7.91 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.54 | 34.27 | 8.05 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 72.63 | 38.95 | 52.63 |
| 2-3 | 24 | 50 | 84.0 | 58.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 62.86 | 19.05 | 22.86 |

## compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.08 / 74.72 / 64.89 | 30.62 | 8.71 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.08 / 74.72 / 64.89 | 30.62 | 8.84 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 66.32 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 56.0 | 32.0 | 32.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 21.92 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 59.05 | 19.05 | 19.05 |

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.73 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 72.6 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 26.67 |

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

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.57 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 26.03 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 24.76 |

## compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.04 / 78.37 / 71.35 | 34.55 | 11.76 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.37 / 71.35 | 34.55 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 22.86 |

## compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.01 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 68.42 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 20.55 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 60.95 | 19.05 | 18.1 |

## no-compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 82.95 / 68.89 / 59.91 | 29.26 | 6.86 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 68.89 / 59.91 | 29.26 | 6.98 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 71.57 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 57.63 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 61.54 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 49.25 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 56.25 | 17.97 | 20.31 |

## no-compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 85.48 / 73.27 / 63.82 | 29.95 | 7.04 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.48 / 73.27 / 63.82 | 29.95 | 7.16 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 71.57 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 61.02 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 66.67 | 25.64 | 23.08 |
| 10-23 | 6 | 67 | 67.16 | 56.72 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 60.94 | 17.97 | 21.09 |

## no-compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 85.71 / 73.96 / 64.06 | 29.95 | 8.36 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.71 / 73.96 / 64.06 | 29.95 | 8.47 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 68.63 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 62.71 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 24.36 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 62.5 | 17.97 | 22.66 |

## no-compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 75.12 / 64.75 | 28.57 | 10.13 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.12 / 64.75 | 28.57 | 10.23 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 69.61 | 41.18 | 50.0 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 73.08 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 47.76 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 64.84 | 17.97 | 22.66 |

## no-compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.18 / 74.65 / 64.06 | 27.42 | 11.71 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.18 / 74.65 / 64.06 | 27.42 | 11.8 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 63.73 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.97 | 23.44 |

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.08 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 76.47 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 59.32 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 61.54 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 49.25 | 31.34 | 17.91 |
| 24+ | 3 | 128 | 60.94 | 57.81 | 17.97 | 19.53 |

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

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.08 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 66.67 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 67.19 | 17.97 | 23.44 |

## no-compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.79 / 77.42 / 67.28 | 29.26 | 13.65 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 77.42 / 67.28 | 29.26 | 13.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 73.53 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 68.75 | 17.97 | 23.44 |

## no-compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 77.19 / 66.82 | 27.88 | 16.8 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.19 / 66.82 | 27.88 | 16.85 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 65.69 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 67.8 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 17.95 |
| 10-23 | 6 | 67 | 67.16 | 55.22 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 23.44 |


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

## compartments: functions >=5, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 78.34 / 71.12 | 41.16 | 4.5 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.51 | 37.36 | 7.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 79.22 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 30.0 |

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

## compartments: functions >=15, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 77.26 / 69.68 | 38.99 | 4.63 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 76.97 / 69.66 | 35.96 | 9.25 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 61.04 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 26.25 |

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

## compartments: functions >=25, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 79.06 / 71.84 | 37.91 | 5.21 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.09 / 71.07 | 34.55 | 10.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 76.62 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 34.88 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 25.0 |

## compartments: functions >=30, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 79.42 / 72.2 | 37.91 | 5.19 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 34.27 | 10.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 26.25 |

## compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 78.7 / 71.84 | 37.91 | 5.34 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.37 / 71.35 | 34.55 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 26.25 |

## compartments: functions >=40, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 77.26 / 70.4 | 37.91 | 5.34 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 77.53 / 69.94 | 34.55 | 12.29 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 58.44 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 27.5 |

## compartments: functions >=45, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.09 / 76.53 / 68.23 | 34.3 | 5.92 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.92 / 76.69 / 67.98 | 31.18 | 12.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 72.73 | 44.16 | 54.55 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 61.25 | 20.0 | 21.25 |

## compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 87.73 / 76.17 / 67.87 | 33.94 | 6.12 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 70.13 | 44.16 | 53.25 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 61.25 | 20.0 | 20.0 |

## compartments: functions >=0, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 78.34 / 70.76 | 40.79 | 4.5 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.92 / 76.97 / 69.38 | 36.8 | 6.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 79.22 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 72.92 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 28.75 |

## compartments: functions >=5, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.89 / 78.7 / 71.12 | 40.79 | 4.52 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.22 | 37.08 | 6.6 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 79.22 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 28.75 |

## compartments: functions >=10, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.89 / 78.7 / 71.12 | 39.71 | 4.59 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 77.81 / 70.51 | 36.24 | 8.57 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 63.64 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 27.5 |

## compartments: functions >=15, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 77.62 / 70.04 | 38.63 | 4.65 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 76.97 / 69.66 | 35.67 | 8.63 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 61.04 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 26.25 |

## compartments: functions >=20, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 78.7 / 71.12 | 38.99 | 4.93 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 78.09 / 70.79 | 35.96 | 9.08 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 77.08 | 29.17 | 33.33 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 70.0 | 20.0 | 27.5 |

## compartments: functions >=25, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 78.7 / 71.48 | 37.55 | 5.18 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.51 | 34.27 | 9.45 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 76.62 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 34.88 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 25.0 |

## compartments: functions >=30, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.81 / 78.7 / 71.48 | 37.55 | 5.17 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.53 / 70.22 | 33.99 | 10.91 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 77.08 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 68.75 | 20.0 | 26.25 |

## compartments: functions >=35, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 78.7 / 71.12 | 37.18 | 5.33 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 78.09 / 70.51 | 33.99 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 25.0 |

## compartments: functions >=40, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.17 / 77.26 / 70.04 | 37.55 | 5.33 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.25 / 69.38 | 34.27 | 12.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 58.44 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 27.5 |

## compartments: functions >=45, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.09 / 76.53 / 67.87 | 33.94 | 5.92 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.4 / 67.42 | 30.9 | 12.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 72.73 | 44.16 | 54.55 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 24.14 |
| 24+ | 3 | 80 | 83.75 | 61.25 | 20.0 | 21.25 |

## compartments: functions >=50, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 87.73 / 76.17 / 67.87 | 33.94 | 6.12 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 70.13 | 44.16 | 53.25 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 61.25 | 20.0 | 20.0 |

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

## no-compartments: functions >=5, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 85.16 / 73.59 / 64.99 | 32.94 | 6.9 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 84.33 / 72.12 / 62.44 | 29.72 | 8.41 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 59.18 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 60.78 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 65.35 | 17.82 | 20.79 |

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

## no-compartments: functions >=15, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 76.85 / 67.06 | 32.34 | 7.73 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 75.12 / 64.75 | 29.95 | 9.0 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 74.39 | 46.34 | 58.54 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 64.71 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 55.56 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 71.29 | 17.82 | 23.76 |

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

## no-compartments: functions >=25, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.43 / 78.34 / 69.44 | 32.64 | 9.09 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 76.27 / 66.36 | 29.49 | 10.78 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 65.31 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 72.55 | 25.49 | 29.41 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 24.75 |

## no-compartments: functions >=30, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 89.02 / 78.64 / 70.03 | 32.34 | 9.56 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.96 / 66.59 | 29.03 | 12.41 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 65.31 | 30.61 | 26.53 |
| 4-9 | 12 | 51 | 60.78 | 76.47 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 25.74 |

## no-compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.72 / 78.04 / 69.44 | 32.05 | 9.67 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 77.42 / 67.28 | 29.26 | 13.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 76.47 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 25.74 |

## no-compartments: functions >=40, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.13 / 78.04 / 69.44 | 32.05 | 9.83 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 77.65 / 67.51 | 29.49 | 14.6 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 73.17 | 46.34 | 56.1 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 25.74 |

## no-compartments: functions >=45, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.43 / 78.34 / 69.14 | 31.16 | 11.03 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 76.96 / 66.59 | 28.11 | 15.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 70.73 | 46.34 | 53.66 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 26.73 |

## no-compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.43 / 78.64 / 69.44 | 31.16 | 11.12 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.19 / 66.82 | 27.88 | 16.85 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 68.29 | 46.34 | 52.44 |
| 2-3 | 25 | 49 | 75.51 | 65.31 | 30.61 | 26.53 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 55.56 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 25.74 |

## no-compartments: functions >=0, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 85.16 / 73.89 / 66.17 | 33.83 | 6.57 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 84.33 / 71.2 / 62.44 | 29.72 | 8.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 57.14 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 62.75 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 57.41 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 66.34 | 17.82 | 23.76 |

## no-compartments: functions >=5, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 75.96 / 67.66 | 34.72 | 6.89 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.41 / 73.73 / 64.29 | 30.88 | 8.38 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 79.27 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 59.18 | 30.61 | 32.65 |
| 4-9 | 12 | 51 | 60.78 | 60.78 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 59.26 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 70.3 | 17.82 | 25.74 |

## no-compartments: functions >=10, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.13 / 77.45 / 68.84 | 34.12 | 7.16 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 75.35 / 65.9 | 30.65 | 8.51 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 62.2 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 64.71 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 59.26 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 72.28 | 17.82 | 25.74 |

## no-compartments: functions >=15, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.83 / 76.56 / 67.06 | 32.64 | 7.72 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 74.88 / 64.75 | 29.95 | 8.99 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 74.39 | 46.34 | 58.54 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 64.71 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 72.28 | 17.82 | 24.75 |

## no-compartments: functions >=20, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.24 / 77.15 / 68.55 | 32.94 | 8.61 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 75.58 / 65.9 | 30.18 | 10.2 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 74.39 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 70.59 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 26.73 |

## no-compartments: functions >=25, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.13 / 78.04 / 69.14 | 32.64 | 9.11 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 76.04 / 66.13 | 29.49 | 10.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 74.51 | 25.49 | 29.41 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 73.27 | 17.82 | 24.75 |

## no-compartments: functions >=30, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.72 / 78.64 / 70.03 | 32.34 | 9.62 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 76.96 / 66.59 | 29.03 | 12.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 26.53 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 25.74 |

## no-compartments: functions >=35, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.43 / 78.04 / 69.44 | 32.05 | 9.73 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 77.42 / 67.28 | 29.26 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 25.74 |

## no-compartments: functions >=40, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 78.04 / 69.14 | 31.75 | 9.88 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 77.65 / 67.28 | 29.26 | 14.64 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 73.17 | 46.34 | 56.1 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 80.39 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 74.26 | 17.82 | 25.74 |

## no-compartments: functions >=45, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.72 / 79.23 / 70.03 | 31.16 | 11.07 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.65 / 67.28 | 28.11 | 15.49 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 71.95 | 46.34 | 53.66 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 80.39 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 76.24 | 17.82 | 26.73 |

## no-compartments: functions >=50, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 88.72 / 79.23 / 70.03 | 31.16 | 11.17 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 77.65 / 67.28 | 27.88 | 16.89 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 68.29 | 46.34 | 52.44 |
| 2-3 | 25 | 49 | 75.51 | 65.31 | 30.61 | 26.53 |
| 4-9 | 12 | 51 | 60.78 | 80.39 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 55.56 | 31.48 | 18.52 |
| 24+ | 3 | 101 | 65.35 | 76.24 | 17.82 | 25.74 |


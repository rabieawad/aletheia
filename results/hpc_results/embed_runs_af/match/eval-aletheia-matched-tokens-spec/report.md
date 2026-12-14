# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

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

## compartments: functions >=5, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 77.53 / 70.51 | 37.36 | 7.09 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.51 | 37.36 | 7.22 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 56.84 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 75.34 | 23.29 | 24.66 |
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

## compartments: functions >=15, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.04 / 76.97 / 69.66 | 35.96 | 9.12 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 76.97 / 69.66 | 35.96 | 9.25 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 23.81 |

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

## compartments: functions >=25, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.04 / 78.09 / 71.07 | 34.55 | 9.98 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.09 / 71.07 | 34.55 | 10.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 68.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 21.9 |

## compartments: functions >=30, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.76 / 78.09 / 70.79 | 34.27 | 10.81 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 34.27 | 10.93 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 68.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 22.86 |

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

## compartments: functions >=40, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.04 / 77.53 / 69.94 | 34.55 | 12.19 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 77.53 / 69.94 | 34.55 | 12.29 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 23.81 |

## compartments: functions >=45, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.92 / 76.69 / 67.98 | 31.18 | 12.85 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.92 / 76.69 / 67.98 | 31.18 | 12.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 71.58 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 20.55 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 60.95 | 19.05 | 19.05 |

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

## compartments: functions >=0, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.92 / 76.97 / 69.38 | 36.8 | 6.11 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.92 / 76.97 / 69.38 | 36.8 | 6.24 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 72.6 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 25.71 |

## compartments: functions >=5, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 77.53 / 70.22 | 37.08 | 6.47 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.22 | 37.08 | 6.6 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 56.84 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 40.0 |
| 4-9 | 13 | 73 | 79.45 | 75.34 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 25.71 |

## compartments: functions >=10, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.04 / 77.81 / 70.51 | 36.24 | 8.46 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 77.81 / 70.51 | 36.24 | 8.57 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 56.84 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 24.76 |

## compartments: functions >=15, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.76 / 76.97 / 69.66 | 35.67 | 8.5 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 76.97 / 69.66 | 35.67 | 8.63 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 55.79 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 64.76 | 19.05 | 23.81 |

## compartments: functions >=20, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 78.09 / 70.79 | 35.96 | 8.94 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 78.09 / 70.79 | 35.96 | 9.08 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 38.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 26.03 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 24.76 |

## compartments: functions >=25, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 77.53 / 70.51 | 34.27 | 9.33 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.53 / 70.51 | 34.27 | 9.45 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 24.66 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 21.9 |

## compartments: functions >=30, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 77.53 / 70.22 | 33.99 | 10.79 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.53 / 70.22 | 33.99 | 10.91 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 75.79 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 22.86 |

## compartments: functions >=35, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 78.09 / 70.51 | 33.99 | 11.75 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 78.09 / 70.51 | 33.99 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 78.08 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 66.67 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 21.9 |

## compartments: functions >=40, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.48 / 77.25 / 69.38 | 34.27 | 12.17 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.48 / 77.25 / 69.38 | 34.27 | 12.27 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 74.74 | 38.95 | 53.68 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 23.29 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 23.81 |

## compartments: functions >=45, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.64 / 76.4 / 67.42 | 30.9 | 12.84 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.4 / 67.42 | 30.9 | 12.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 71.58 | 38.95 | 49.47 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 20.55 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 60.0 | 19.05 | 19.05 |

## compartments: functions >=50, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.01 / 1.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.1 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 68.42 | 38.95 | 47.37 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 34.0 |
| 4-9 | 13 | 73 | 79.45 | 76.71 | 23.29 | 20.55 |
| 10-23 | 6 | 33 | 93.94 | 69.7 | 30.3 | 39.39 |
| 24+ | 3 | 105 | 80.0 | 60.95 | 19.05 | 18.1 |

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

## no-compartments: functions >=5, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 84.33 / 72.12 / 62.44 | 29.72 | 8.3 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 84.33 / 72.12 / 62.44 | 29.72 | 8.41 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 76.47 | 41.18 | 55.88 |
| 2-3 | 26 | 59 | 76.27 | 61.02 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 60.26 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 58.59 | 17.97 | 18.75 |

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

## no-compartments: functions >=15, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.87 / 75.12 / 64.75 | 29.95 | 8.89 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 75.12 / 64.75 | 29.95 | 9.0 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 62.71 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 64.1 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 55.22 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 64.84 | 17.97 | 21.88 |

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

## no-compartments: functions >=25, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.79 / 76.27 / 66.36 | 29.49 | 10.68 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 76.27 / 66.36 | 29.49 | 10.78 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 67.8 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 69.23 | 25.64 | 23.08 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.97 | 21.88 |

## no-compartments: functions >=30, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 88.02 / 76.96 / 66.59 | 29.03 | 12.33 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.96 / 66.59 | 29.03 | 12.41 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 67.8 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.97 | 22.66 |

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

## no-compartments: functions >=40, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.33 / 77.65 / 67.51 | 29.49 | 14.53 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 77.65 / 67.51 | 29.49 | 14.6 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 71.57 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 24.22 |

## no-compartments: functions >=45, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.87 / 76.96 / 66.59 | 28.11 | 15.4 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 76.96 / 66.59 | 28.11 | 15.46 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 68.63 | 41.18 | 48.04 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 70.51 | 25.64 | 17.95 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 24.22 |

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

## no-compartments: functions >=0, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 84.33 / 71.2 / 62.44 | 29.72 | 8.01 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 84.33 / 71.2 / 62.44 | 29.72 | 8.13 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 74.51 | 41.18 | 53.92 |
| 2-3 | 26 | 59 | 76.27 | 59.32 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 60.26 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 55.22 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 59.38 | 17.97 | 21.09 |

## no-compartments: functions >=5, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.41 / 73.73 / 64.29 | 30.88 | 8.27 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.41 / 73.73 / 64.29 | 30.88 | 8.38 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 75.49 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 61.02 | 30.51 | 32.2 |
| 4-9 | 13 | 78 | 62.82 | 58.97 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 58.21 | 31.34 | 22.39 |
| 24+ | 3 | 128 | 60.94 | 63.28 | 17.97 | 22.66 |

## no-compartments: functions >=10, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.33 / 75.35 / 65.9 | 30.65 | 8.4 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 75.35 / 65.9 | 30.65 | 8.51 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 74.51 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 62.71 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 62.82 | 25.64 | 19.23 |
| 10-23 | 6 | 67 | 67.16 | 58.21 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.97 | 23.44 |

## no-compartments: functions >=15, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 74.88 / 64.75 | 29.95 | 8.88 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 74.88 / 64.75 | 29.95 | 8.99 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 52.94 |
| 2-3 | 26 | 59 | 76.27 | 62.71 | 30.51 | 30.51 |
| 4-9 | 13 | 78 | 62.82 | 64.1 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 53.73 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 65.62 | 17.97 | 22.66 |

## no-compartments: functions >=20, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.87 / 75.58 / 65.9 | 30.18 | 10.1 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 75.58 / 65.9 | 30.18 | 10.2 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 66.67 | 25.64 | 21.79 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 67.97 | 17.97 | 24.22 |

## no-compartments: functions >=25, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.56 / 76.04 / 66.13 | 29.49 | 10.69 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 76.04 / 66.13 | 29.49 | 10.79 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 28.81 |
| 4-9 | 13 | 78 | 62.82 | 70.51 | 25.64 | 23.08 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 65.62 | 17.97 | 21.88 |

## no-compartments: functions >=30, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.79 / 76.96 / 66.59 | 29.03 | 12.37 / 1.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 76.96 / 66.59 | 29.03 | 12.46 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 72.55 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 73.08 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 66.41 | 17.97 | 22.66 |

## no-compartments: functions >=35, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.56 / 77.42 / 67.28 | 29.26 | 13.69 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.56 / 77.42 / 67.28 | 29.26 | 13.76 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 73.53 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 73.08 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 68.75 | 17.97 | 23.44 |

## no-compartments: functions >=40, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 86.87 / 77.65 / 67.28 | 29.26 | 14.57 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.87 / 77.65 / 67.28 | 29.26 | 14.64 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 71.57 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 64.41 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 73.08 | 25.64 | 20.51 |
| 10-23 | 6 | 67 | 67.16 | 50.75 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 70.31 | 17.97 | 24.22 |

## no-compartments: functions >=45, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.1 / 77.65 / 67.28 | 28.11 | 15.43 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.65 / 67.28 | 28.11 | 15.49 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 69.61 | 41.18 | 48.04 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 25.42 |
| 4-9 | 13 | 78 | 62.82 | 71.79 | 25.64 | 17.95 |
| 10-23 | 6 | 67 | 67.16 | 52.24 | 31.34 | 19.4 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 24.22 |

## no-compartments: functions >=50, weight-spec, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 87.33 / 77.65 / 67.28 | 27.88 | 16.84 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.33 / 77.65 / 67.28 | 27.88 | 16.89 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 65.69 | 41.18 | 46.08 |
| 2-3 | 26 | 59 | 76.27 | 67.8 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 73.08 | 25.64 | 17.95 |
| 10-23 | 6 | 67 | 67.16 | 55.22 | 31.34 | 20.9 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 23.44 |


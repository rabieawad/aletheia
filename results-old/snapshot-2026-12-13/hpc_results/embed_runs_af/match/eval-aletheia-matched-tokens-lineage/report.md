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

## compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 88.2 / 76.4 / 68.26 | 16.85 | 10.69 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.26 | 16.85 | 10.78 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 68.42 | 38.95 | 31.58 |
| 2-3 | 24 | 50 | 84.0 | 70.0 | 32.0 | 16.0 |
| 4-9 | 13 | 73 | 79.45 | 75.34 | 23.29 | 10.96 |
| 10-23 | 6 | 33 | 93.94 | 63.64 | 30.3 | 12.12 |
| 24+ | 3 | 105 | 80.0 | 63.81 | 19.05 | 9.52 |

## compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 89.61 / 77.25 / 69.1 | 14.61 | 14.23 / 4.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.61 / 77.25 / 69.1 | 14.61 | 14.32 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 65.26 | 38.95 | 29.47 |
| 2-3 | 24 | 50 | 84.0 | 66.0 | 32.0 | 14.0 |
| 4-9 | 13 | 73 | 79.45 | 79.45 | 23.29 | 8.22 |
| 10-23 | 6 | 33 | 93.94 | 60.61 | 30.3 | 9.09 |
| 24+ | 3 | 105 | 80.0 | 69.52 | 19.05 | 7.62 |

## compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 86.8 / 78.65 | 20.79 | 10.82 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 86.8 / 78.65 | 20.79 | 10.91 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 77.89 | 38.95 | 34.74 |
| 2-3 | 24 | 50 | 84.0 | 86.0 | 32.0 | 20.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 17.81 |
| 10-23 | 6 | 33 | 93.94 | 78.79 | 30.3 | 15.15 |
| 24+ | 3 | 105 | 80.0 | 70.48 | 19.05 | 12.38 |

## compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 96.07 / 86.8 / 78.65 | 17.7 | 14.29 / 4.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.07 / 86.8 / 78.65 | 17.7 | 14.38 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 76.84 | 38.95 | 32.63 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 20.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 12.33 |
| 10-23 | 6 | 33 | 93.94 | 72.73 | 30.3 | 9.09 |
| 24+ | 3 | 105 | 80.0 | 74.29 | 19.05 | 9.52 |

## compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 94.94 / 89.04 / 82.87 | 23.6 | 10.65 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 89.04 / 82.87 | 23.6 | 10.75 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 84.21 | 38.95 | 36.84 |
| 2-3 | 24 | 50 | 84.0 | 86.0 | 32.0 | 24.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 17.81 |
| 10-23 | 6 | 33 | 93.94 | 84.85 | 30.3 | 15.15 |
| 24+ | 3 | 105 | 80.0 | 77.14 | 19.05 | 18.1 |

## compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 89.61 / 83.15 | 21.07 | 14.15 / 4.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 89.61 / 83.15 | 21.07 | 14.24 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 81.05 | 38.95 | 33.68 |
| 2-3 | 24 | 50 | 84.0 | 84.0 | 32.0 | 24.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 13.7 |
| 10-23 | 6 | 33 | 93.94 | 81.82 | 30.3 | 12.12 |
| 24+ | 3 | 105 | 80.0 | 81.9 | 19.05 | 16.19 |

## compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 89.04 / 82.87 | 23.03 | 10.61 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.04 / 82.87 | 23.03 | 10.71 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 84.21 | 38.95 | 36.84 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 18.0 |
| 4-9 | 13 | 73 | 79.45 | 86.3 | 23.29 | 17.81 |
| 10-23 | 6 | 33 | 93.94 | 87.88 | 30.3 | 15.15 |
| 24+ | 3 | 105 | 80.0 | 79.05 | 19.05 | 19.05 |

## compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 89.61 / 83.15 | 20.79 | 14.11 / 3.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.61 / 83.15 | 20.79 | 14.2 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 80.0 | 38.95 | 32.63 |
| 2-3 | 24 | 50 | 84.0 | 80.0 | 32.0 | 20.0 |
| 4-9 | 13 | 73 | 79.45 | 87.67 | 23.29 | 13.7 |
| 10-23 | 6 | 33 | 93.94 | 87.88 | 30.3 | 12.12 |
| 24+ | 3 | 105 | 80.0 | 82.86 | 19.05 | 18.1 |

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

## no-compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 82.95 / 70.51 / 64.29 | 14.29 | 11.33 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 70.51 / 64.29 | 14.29 | 11.43 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 69.61 | 41.18 | 30.39 |
| 2-3 | 26 | 59 | 76.27 | 72.88 | 30.51 | 18.64 |
| 4-9 | 13 | 78 | 62.82 | 62.82 | 25.64 | 8.97 |
| 10-23 | 6 | 67 | 67.16 | 67.16 | 31.34 | 7.46 |
| 24+ | 3 | 128 | 60.94 | 55.47 | 17.97 | 6.25 |

## no-compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 88.02 / 76.04 / 69.35 | 11.98 | 14.79 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.04 / 69.35 | 11.98 | 14.85 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 66.67 | 41.18 | 27.45 |
| 2-3 | 26 | 59 | 76.27 | 76.27 | 30.51 | 16.95 |
| 4-9 | 13 | 78 | 62.82 | 75.64 | 25.64 | 6.41 |
| 10-23 | 6 | 67 | 67.16 | 68.66 | 31.34 | 4.48 |
| 24+ | 3 | 128 | 60.94 | 64.84 | 17.97 | 4.69 |

## no-compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 91.94 / 82.72 / 75.81 | 17.51 | 11.67 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 82.72 / 75.81 | 17.51 | 11.76 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 79.41 | 41.18 | 33.33 |
| 2-3 | 26 | 59 | 76.27 | 83.05 | 30.51 | 18.64 |
| 4-9 | 13 | 78 | 62.82 | 78.21 | 25.64 | 16.67 |
| 10-23 | 6 | 67 | 67.16 | 70.15 | 31.34 | 7.46 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 10.16 |

## no-compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.55 / 85.25 / 78.11 | 13.82 | 15.08 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 85.25 / 78.11 | 13.82 | 15.14 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 78.43 | 41.18 | 30.39 |
| 2-3 | 26 | 59 | 76.27 | 84.75 | 30.51 | 16.95 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 8.97 |
| 10-23 | 6 | 67 | 67.16 | 77.61 | 31.34 | 5.97 |
| 24+ | 3 | 128 | 60.94 | 71.09 | 17.97 | 6.25 |

## no-compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.09 / 86.41 / 81.11 | 19.59 | 11.45 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 86.41 / 81.11 | 19.59 | 11.54 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 85.29 | 41.18 | 35.29 |
| 2-3 | 26 | 59 | 76.27 | 84.75 | 30.51 | 20.34 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 16.67 |
| 10-23 | 6 | 67 | 67.16 | 77.61 | 31.34 | 8.96 |
| 24+ | 3 | 128 | 60.94 | 78.12 | 17.97 | 14.06 |

## no-compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.63 / 87.1 / 81.11 | 16.59 | 14.75 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.1 / 81.11 | 16.59 | 14.82 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 82.35 | 41.18 | 31.37 |
| 2-3 | 26 | 59 | 76.27 | 84.75 | 30.51 | 20.34 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 12.82 |
| 10-23 | 6 | 67 | 67.16 | 79.1 | 31.34 | 5.97 |
| 24+ | 3 | 128 | 60.94 | 77.34 | 17.97 | 10.94 |

## no-compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.32 / 86.87 / 81.11 | 19.12 | 11.46 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.87 / 81.11 | 19.12 | 11.55 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 85.29 | 41.18 | 35.29 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 15.25 |
| 4-9 | 13 | 78 | 62.82 | 80.77 | 25.64 | 16.67 |
| 10-23 | 6 | 67 | 67.16 | 80.6 | 31.34 | 8.96 |
| 24+ | 3 | 128 | 60.94 | 78.91 | 17.97 | 14.84 |

## no-compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.63 / 87.33 / 80.88 | 16.36 | 14.72 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.33 / 80.88 | 16.36 | 14.79 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 81.37 | 41.18 | 31.37 |
| 2-3 | 26 | 59 | 76.27 | 81.36 | 30.51 | 16.95 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 12.82 |
| 10-23 | 6 | 67 | 67.16 | 80.6 | 31.34 | 7.46 |
| 24+ | 3 | 128 | 60.94 | 78.12 | 17.97 | 10.94 |


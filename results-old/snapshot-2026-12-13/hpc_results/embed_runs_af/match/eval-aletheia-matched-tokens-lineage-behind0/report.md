# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.45 / 76.9 / 68.95 | 34.3 | 5.31 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.69 / 69.1 | 30.9 | 8.26 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 75.32 | 44.16 | 51.95 |
| 2-3 | 22 | 43 | 81.4 | 65.12 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 63.75 | 20.0 | 20.0 |

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 90.25 / 78.7 / 72.2 | 33.21 | 5.68 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.89 / 78.09 / 71.91 | 30.06 | 10.47 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 77.92 | 44.16 | 51.95 |
| 2-3 | 22 | 43 | 81.4 | 67.44 | 30.23 | 34.88 |
| 4-9 | 12 | 48 | 79.17 | 77.08 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 24.14 |
| 24+ | 3 | 80 | 83.75 | 70.0 | 20.0 | 18.75 |

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.47 / 91.7 / 85.56 | 41.52 | 5.27 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 89.61 | 44.16 | 59.74 |
| 2-3 | 22 | 43 | 81.4 | 86.05 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 95.83 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 75.86 | 20.69 | 34.48 |
| 24+ | 3 | 80 | 83.75 | 78.75 | 20.0 | 27.5 |

## compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.47 / 92.42 / 86.64 | 39.71 | 5.55 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 90.91 | 44.16 | 57.14 |
| 2-3 | 22 | 43 | 81.4 | 86.05 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 41.67 |
| 10-23 | 3 | 29 | 93.1 | 79.31 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 81.25 | 20.0 | 26.25 |

## compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.47 / 93.5 / 91.34 | 50.54 | 5.23 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 86.52 / 82.02 | 41.01 | 7.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 93.51 | 44.16 | 67.53 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 53.49 |
| 4-9 | 12 | 48 | 79.17 | 97.92 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 86.21 | 20.69 | 37.93 |
| 24+ | 3 | 80 | 83.75 | 87.5 | 20.0 | 41.25 |

## compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.83 / 94.22 / 92.06 | 48.74 | 5.4 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 88.2 / 84.27 | 39.89 | 10.1 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 93.51 | 44.16 | 64.94 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 95.83 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 89.66 | 20.69 | 34.48 |
| 24+ | 3 | 80 | 83.75 | 90.0 | 20.0 | 40.0 |

## compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.83 / 93.86 / 91.7 | 51.26 | 5.2 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.92 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 94.81 | 44.16 | 68.83 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 53.49 |
| 4-9 | 12 | 48 | 79.17 | 97.92 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 86.21 | 20.69 | 37.93 |
| 24+ | 3 | 80 | 83.75 | 87.5 | 20.0 | 42.5 |

## compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.83 / 94.22 / 92.42 | 49.46 | 5.4 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 10.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 94.81 | 44.16 | 66.23 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 51.16 |
| 4-9 | 12 | 48 | 79.17 | 95.83 | 29.17 | 43.75 |
| 10-23 | 3 | 29 | 93.1 | 89.66 | 20.69 | 34.48 |
| 24+ | 3 | 80 | 83.75 | 90.0 | 20.0 | 41.25 |

## compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.09 / 77.98 / 69.68 | 19.49 | 7.26 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.26 | 16.85 | 10.78 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 68.83 | 44.16 | 33.77 |
| 2-3 | 22 | 43 | 81.4 | 74.42 | 30.23 | 13.95 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 16.67 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 13.79 |
| 24+ | 3 | 80 | 83.75 | 65.0 | 20.0 | 12.5 |

## compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.81 / 76.9 / 68.59 | 16.61 | 8.36 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.61 / 77.25 / 69.1 | 14.61 | 14.32 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 64.94 | 44.16 | 31.17 |
| 2-3 | 22 | 43 | 81.4 | 69.77 | 30.23 | 13.95 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 12.5 |
| 10-23 | 3 | 29 | 93.1 | 58.62 | 20.69 | 10.34 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 8.75 |

## compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 89.89 / 81.95 | 24.19 | 7.52 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 86.8 / 78.65 | 20.79 | 10.91 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 79.22 | 44.16 | 38.96 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 16.28 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 25.0 |
| 10-23 | 3 | 29 | 93.1 | 79.31 | 20.69 | 17.24 |
| 24+ | 3 | 80 | 83.75 | 73.75 | 20.0 | 16.25 |

## compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 96.39 / 88.45 / 79.78 | 19.86 | 8.53 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.07 / 86.8 / 78.65 | 17.7 | 14.38 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 76.62 | 44.16 | 35.06 |
| 2-3 | 22 | 43 | 81.4 | 83.72 | 30.23 | 16.28 |
| 4-9 | 12 | 48 | 79.17 | 91.67 | 29.17 | 18.75 |
| 10-23 | 3 | 29 | 93.1 | 72.41 | 20.69 | 10.34 |
| 24+ | 3 | 80 | 83.75 | 76.25 | 20.0 | 11.25 |

## compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 93.14 / 87.73 | 28.16 | 7.38 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 89.04 / 82.87 | 23.6 | 10.75 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 87.01 | 44.16 | 42.86 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 20.93 |
| 4-9 | 12 | 48 | 79.17 | 95.83 | 29.17 | 27.08 |
| 10-23 | 3 | 29 | 93.1 | 86.21 | 20.69 | 17.24 |
| 24+ | 3 | 80 | 83.75 | 82.5 | 20.0 | 22.5 |

## compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 92.78 / 86.28 | 24.55 | 8.32 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 89.61 / 83.15 | 21.07 | 14.24 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 83.12 | 44.16 | 38.96 |
| 2-3 | 22 | 43 | 81.4 | 86.05 | 30.23 | 20.93 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 20.83 |
| 10-23 | 3 | 29 | 93.1 | 82.76 | 20.69 | 13.79 |
| 24+ | 3 | 80 | 83.75 | 86.25 | 20.0 | 18.75 |

## compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.83 / 93.86 / 89.53 | 29.24 | 7.32 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.04 / 82.87 | 23.03 | 10.71 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 89.61 | 44.16 | 45.45 |
| 2-3 | 22 | 43 | 81.4 | 90.7 | 30.23 | 20.93 |
| 4-9 | 12 | 48 | 79.17 | 95.83 | 29.17 | 27.08 |
| 10-23 | 3 | 29 | 93.1 | 89.66 | 20.69 | 17.24 |
| 24+ | 3 | 80 | 83.75 | 85.0 | 20.0 | 23.75 |

## compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 97.11 / 93.14 / 87.73 | 25.63 | 8.27 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.61 / 83.15 | 20.79 | 14.2 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 84.42 | 44.16 | 40.26 |
| 2-3 | 22 | 43 | 81.4 | 86.05 | 30.23 | 20.93 |
| 4-9 | 12 | 48 | 79.17 | 93.75 | 29.17 | 20.83 |
| 10-23 | 3 | 29 | 93.1 | 89.66 | 20.69 | 13.79 |
| 24+ | 3 | 80 | 83.75 | 87.5 | 20.0 | 21.25 |

## no-compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 82.49 / 71.81 / 64.09 | 28.49 | 7.1 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.49 / 69.82 / 61.75 | 25.12 | 8.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 75.61 | 46.34 | 51.22 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 62.75 | 25.49 | 21.57 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 61.39 | 17.82 | 16.83 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 89.32 / 78.93 / 71.51 | 29.38 | 9.16 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.71 / 76.96 / 68.66 | 26.27 | 10.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 51.22 |
| 2-3 | 25 | 49 | 75.51 | 67.35 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 80.39 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 57.41 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 71.29 | 17.82 | 20.79 |

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.66 / 89.02 / 81.31 | 36.5 | 7.13 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 90.24 | 46.34 | 59.76 |
| 2-3 | 25 | 49 | 75.51 | 79.59 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 86.27 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 66.67 | 31.48 | 22.22 |
| 24+ | 3 | 101 | 65.35 | 80.2 | 17.82 | 28.71 |

## no-compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 95.85 / 91.1 / 84.27 | 33.83 | 9.15 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 91.46 | 46.34 | 57.32 |
| 2-3 | 25 | 49 | 75.51 | 81.63 | 30.61 | 28.57 |
| 4-9 | 12 | 51 | 60.78 | 92.16 | 25.49 | 35.29 |
| 10-23 | 6 | 54 | 66.67 | 75.93 | 31.48 | 20.37 |
| 24+ | 3 | 101 | 65.35 | 80.2 | 17.82 | 23.76 |

## no-compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 96.74 / 93.18 / 90.5 | 45.99 | 7.0 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.18 / 80.41 | 37.1 | 9.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 93.9 | 46.34 | 67.07 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 46.94 |
| 4-9 | 12 | 51 | 60.78 | 92.16 | 25.49 | 39.22 |
| 10-23 | 6 | 54 | 66.67 | 81.48 | 31.48 | 29.63 |
| 24+ | 3 | 101 | 65.35 | 93.07 | 17.82 | 40.59 |

## no-compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 97.03 / 93.47 / 91.1 | 43.62 | 9.02 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.78 / 87.1 / 81.8 | 35.48 | 11.17 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 93.9 | 46.34 | 64.63 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 42.86 |
| 4-9 | 12 | 51 | 60.78 | 96.08 | 25.49 | 39.22 |
| 10-23 | 6 | 54 | 66.67 | 85.19 | 31.48 | 27.78 |
| 24+ | 3 | 101 | 65.35 | 91.09 | 17.82 | 37.62 |

## no-compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 97.33 / 93.77 / 91.1 | 46.29 | 7.03 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 95.12 | 46.34 | 68.29 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 46.94 |
| 4-9 | 12 | 51 | 60.78 | 92.16 | 25.49 | 39.22 |
| 10-23 | 6 | 54 | 66.67 | 83.33 | 31.48 | 29.63 |
| 24+ | 3 | 101 | 65.35 | 93.07 | 17.82 | 40.59 |

## no-compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 97.03 / 93.47 / 91.39 | 43.92 | 9.02 / 2 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.18 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 95.12 | 46.34 | 65.85 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 42.86 |
| 4-9 | 12 | 51 | 60.78 | 96.08 | 25.49 | 39.22 |
| 10-23 | 6 | 54 | 66.67 | 85.19 | 31.48 | 27.78 |
| 24+ | 3 | 101 | 65.35 | 91.09 | 17.82 | 37.62 |

## no-compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 82.49 / 72.7 / 66.47 | 16.02 | 8.6 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 70.51 / 64.29 | 14.29 | 11.43 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 70.73 | 46.34 | 32.93 |
| 2-3 | 25 | 49 | 75.51 | 73.47 | 30.61 | 16.33 |
| 4-9 | 12 | 51 | 60.78 | 62.75 | 25.49 | 13.73 |
| 10-23 | 6 | 54 | 66.67 | 66.67 | 31.48 | 9.26 |
| 24+ | 3 | 101 | 65.35 | 61.39 | 17.82 | 6.93 |

## no-compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.24 / 77.15 / 70.03 | 13.06 | 11.61 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.04 / 69.35 | 11.98 | 14.85 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 67.07 | 46.34 | 29.27 |
| 2-3 | 25 | 49 | 75.51 | 75.51 | 30.61 | 14.29 |
| 4-9 | 12 | 51 | 60.78 | 76.47 | 25.49 | 9.8 |
| 10-23 | 6 | 54 | 66.67 | 68.52 | 31.48 | 5.56 |
| 24+ | 3 | 101 | 65.35 | 67.33 | 17.82 | 4.95 |

## no-compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 86.35 / 79.82 | 20.18 | 8.85 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 82.72 / 75.81 | 17.51 | 11.76 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 80.49 | 46.34 | 37.8 |
| 2-3 | 25 | 49 | 75.51 | 85.71 | 30.61 | 16.33 |
| 4-9 | 12 | 51 | 60.78 | 84.31 | 25.49 | 23.53 |
| 10-23 | 6 | 54 | 66.67 | 70.37 | 31.48 | 9.26 |
| 24+ | 3 | 101 | 65.35 | 79.21 | 17.82 | 11.88 |

## no-compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 93.77 / 87.83 / 80.12 | 15.43 | 11.8 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 85.25 / 78.11 | 13.82 | 15.14 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 78.05 | 46.34 | 32.93 |
| 2-3 | 25 | 49 | 75.51 | 85.71 | 30.61 | 14.29 |
| 4-9 | 12 | 51 | 60.78 | 88.24 | 25.49 | 13.73 |
| 10-23 | 6 | 54 | 66.67 | 79.63 | 31.48 | 7.41 |
| 24+ | 3 | 101 | 65.35 | 75.25 | 17.82 | 6.93 |

## no-compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 95.85 / 90.8 / 86.35 | 23.44 | 8.7 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 86.41 / 81.11 | 19.59 | 11.54 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 87.8 | 46.34 | 41.46 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 18.37 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 79.63 | 31.48 | 11.11 |
| 24+ | 3 | 101 | 65.35 | 86.14 | 17.82 | 16.83 |

## no-compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.66 / 90.8 / 84.57 | 19.58 | 11.6 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.1 / 81.11 | 16.59 | 14.82 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 84.15 | 46.34 | 36.59 |
| 2-3 | 25 | 49 | 75.51 | 85.71 | 30.61 | 18.37 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 19.61 |
| 10-23 | 6 | 54 | 66.67 | 81.48 | 31.48 | 7.41 |
| 24+ | 3 | 101 | 65.35 | 83.17 | 17.82 | 12.87 |

## no-compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 96.44 / 91.99 / 87.83 | 24.33 | 8.7 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.87 / 81.11 | 19.12 | 11.55 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 90.24 | 46.34 | 43.9 |
| 2-3 | 25 | 49 | 75.51 | 87.76 | 30.61 | 18.37 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 83.33 | 31.48 | 11.11 |
| 24+ | 3 | 101 | 65.35 | 87.13 | 17.82 | 17.82 |

## no-compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 94.96 / 91.39 / 85.46 | 20.47 | 11.56 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.33 / 80.88 | 16.36 | 14.79 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 85.37 | 46.34 | 39.02 |
| 2-3 | 25 | 49 | 75.51 | 85.71 | 30.61 | 18.37 |
| 4-9 | 12 | 51 | 60.78 | 90.2 | 25.49 | 19.61 |
| 10-23 | 6 | 54 | 66.67 | 83.33 | 31.48 | 9.26 |
| 24+ | 3 | 101 | 65.35 | 84.16 | 17.82 | 12.87 |


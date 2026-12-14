# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 74.24 / 68.18 | 16.67 | 20.06 / 2.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.69 / 69.1 | 30.9 | 8.26 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 27.78 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 5.26 |

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 75.76 / 71.21 | 16.67 | 30.41 / 3.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.89 / 78.09 / 71.91 | 30.06 | 10.47 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 27.78 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 5.26 |

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 72.73 / 65.15 | 10.61 | 20.18 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 10.53 |

## compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 75.76 / 69.7 | 13.64 | 30.5 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 10.53 |

## compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 83.33 / 68.18 / 53.03 | 9.09 | 18.88 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 86.52 / 82.02 | 41.01 | 7.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 16.67 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 60.87 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 72.73 / 60.61 | 10.61 | 29.59 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 88.2 / 84.27 | 39.89 | 10.1 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 5.56 |
| 2-3 | 5 | 6 | 100.0 | 16.67 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 15.79 |

## compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 83.33 / 66.67 / 53.03 | 9.09 | 18.86 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.92 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 16.67 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 60.87 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 69.7 / 59.09 | 9.09 | 29.59 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 10.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 16.67 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 15.79 |

## compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 71.21 / 63.64 | 9.09 | 23.56 / 5.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.26 | 16.85 | 10.78 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 69.57 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 0.0 |

## compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 90.91 / 77.27 / 71.21 | 9.09 | 37.74 / 6.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.61 / 77.25 / 69.1 | 14.61 | 14.32 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 33.33 | 50.0 | 16.67 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 78.95 | 15.79 | 5.26 |

## compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 92.42 / 78.79 / 69.7 | 10.61 | 23.67 / 5.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 86.8 / 78.65 | 20.79 | 10.91 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 16.67 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 4.35 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 0.0 |

## compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 95.45 / 83.33 / 77.27 | 12.12 | 37.79 / 6.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.07 / 86.8 / 78.65 | 17.7 | 14.38 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 73.68 | 15.79 | 5.26 |

## compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 89.39 / 78.79 / 68.18 | 9.09 | 23.33 / 5.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 89.04 / 82.87 | 23.6 | 10.75 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 69.57 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 5.26 |

## compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 92.42 / 81.82 / 74.24 | 10.61 | 37.8 / 5.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 89.61 / 83.15 | 21.07 | 14.24 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 11.11 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 73.68 | 15.79 | 10.53 |

## compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 87.88 / 75.76 / 60.61 | 1.52 | 23.35 / 5.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.04 / 82.87 | 23.03 | 10.71 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 16.67 | 50.0 | 0.0 |
| 4-9 | 6 | 23 | 78.26 | 69.57 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 63.16 | 15.79 | 5.26 |

## compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 90.91 / 80.3 / 68.18 | 4.55 | 37.82 / 5.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.61 / 83.15 | 20.79 | 14.2 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 0.0 |
| 2-3 | 5 | 6 | 100.0 | 33.33 | 50.0 | 16.67 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 0.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 73.68 | 15.79 | 10.53 |

## no-compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 79.73 / 64.86 / 54.05 | 13.51 | 10.61 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.49 / 69.82 / 61.75 | 25.12 | 8.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 25.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 30.0 | 20.0 | 0.0 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 82.43 / 72.97 / 59.46 | 14.86 | 12.86 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.71 / 76.96 / 68.66 | 26.27 | 10.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 25.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 5.0 |

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 70.27 / 58.11 | 10.81 | 10.82 / 2.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 79.17 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 10.0 |

## no-compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 72.97 / 59.46 | 13.51 | 12.92 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 10.0 |

## no-compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 83.78 / 68.92 / 47.3 | 8.11 | 13.38 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.18 / 80.41 | 37.1 | 9.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 14.29 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 54.17 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 71.62 / 51.35 | 9.46 | 15.46 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.78 / 87.1 / 81.8 | 35.48 | 11.17 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 28.57 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 10.0 |

## no-compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 83.78 / 67.57 / 47.3 | 8.11 | 13.36 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 14.29 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 54.17 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 85.14 / 68.92 / 50.0 | 8.11 | 15.46 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.18 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 5.0 |
| 2-3 | 6 | 7 | 100.0 | 28.57 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 10.0 |

## no-compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 82.43 / 67.57 / 59.46 | 10.81 | 18.91 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 70.51 / 64.29 | 14.29 | 11.43 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 5.0 |

## no-compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 75.68 / 70.27 | 10.81 | 24.07 / 6.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.04 / 69.35 | 11.98 | 14.85 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 79.17 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 5.0 |

## no-compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 89.19 / 74.32 / 64.86 | 10.81 | 19.09 / 5.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 82.72 / 75.81 | 17.51 | 11.76 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 75.0 | 20.0 | 15.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 70.83 | 25.0 | 4.17 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 5.0 |

## no-compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 91.89 / 81.08 / 75.68 | 10.81 | 24.57 / 6.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 85.25 / 78.11 | 13.82 | 15.14 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 80.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 83.33 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 5.0 |

## no-compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 87.84 / 77.03 / 66.22 | 8.11 | 18.54 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 86.41 / 81.11 | 19.59 | 11.54 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 75.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 5.0 |

## no-compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 90.54 / 79.73 / 72.97 | 8.11 | 23.78 / 5.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.1 / 81.11 | 16.59 | 14.82 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 75.0 | 20.0 | 10.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 79.17 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 5.0 |

## no-compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 86.49 / 74.32 / 59.46 | 1.35 | 18.55 / 4.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.87 / 81.11 | 19.12 | 11.55 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 14.29 | 42.86 | 0.0 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 5.0 |

## no-compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 89.19 / 78.38 / 67.57 | 2.7 | 23.8 / 5.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.33 / 80.88 | 16.36 | 14.79 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 0.0 |
| 2-3 | 6 | 7 | 100.0 | 42.86 | 42.86 | 14.29 |
| 4-9 | 7 | 24 | 66.67 | 79.17 | 25.0 | 0.0 |
| 10-23 | 3 | 3 | 66.67 | 100.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 60.0 | 20.0 | 5.0 |


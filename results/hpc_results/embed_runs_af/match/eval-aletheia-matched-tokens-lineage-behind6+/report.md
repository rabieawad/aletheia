# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 76.92 | 30.77 | 8.08 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.69 / 69.1 | 30.9 | 8.26 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 76.92 / 69.23 | 30.77 | 8 / 3 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.89 / 78.09 / 71.91 | 30.06 | 10.47 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 84.62 / 76.92 / 76.92 | 30.77 | 7.92 / 4 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 87.64 / 81.46 | 35.39 | 8.25 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 92.31 / 76.92 / 76.92 | 38.46 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.79 / 88.76 / 83.15 | 34.83 | 10.38 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 100.0 | 50.0 | 50.0 |
| 10-23 | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 30.77 / 30.77 | 0.0 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.1 / 86.52 / 82.02 | 41.01 | 7.94 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 38.46 / 38.46 | 0.0 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 88.2 / 84.27 | 39.89 | 10.1 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 30.77 / 30.77 | 0.0 | 7 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.38 / 86.52 / 82.3 | 41.57 | 7.92 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 38.46 / 38.46 | 0.0 | 7.85 / 2 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 87.64 / 84.27 | 40.17 | 10.09 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 0.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 69.23 / 61.54 | 0.0 | 18.31 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.26 | 16.85 | 10.78 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 100.0 / 84.62 / 69.23 | 0.0 | 20.08 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.61 / 77.25 / 69.1 | 14.61 | 14.32 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 66.67 | 16.67 | 0.0 |

## compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 92.31 / 61.54 / 53.85 | 0.0 | 15.92 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 86.8 / 78.65 | 20.79 | 10.91 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 92.31 / 69.23 / 61.54 | 0.0 | 17.77 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.07 / 86.8 / 78.65 | 17.7 | 14.38 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 53.85 / 53.85 | 0.0 | 16 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 94.94 / 89.04 / 82.87 | 23.6 | 10.75 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 61.54 / 61.54 | 0.0 | 18.23 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 89.61 / 83.15 | 21.07 | 14.24 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 53.85 / 53.85 | 0.0 | 16 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.04 / 82.87 | 23.03 | 10.71 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 0.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 13 | 92.31 / 84.62 / 84.62 | 46.15 | 16.31 / 2 |
| **Embeddings** (common instances) | 13 | 76.92 / 61.54 / 61.54 | 0.0 | 18.23 / 6 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 89.61 / 83.15 | 20.79 | 14.2 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 0.0 |
| 4-9 | 2 | 2 | 100.0 | 50.0 | 50.0 | 0.0 |
| 10-23 | 4 | 4 | 100.0 | 75.0 | 100.0 | 0.0 |
| 24+ | 2 | 6 | 66.67 | 50.0 | 16.67 | 0.0 |

## no-compartments: functions >=0, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 91.3 / 56.52 / 52.17 | 13.04 | 26.04 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.49 / 69.82 / 61.75 | 25.12 | 8.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 100.0 / 60.87 / 56.52 | 17.39 | 26.7 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.71 / 76.96 / 68.66 | 26.27 | 10.81 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=0, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 56.52 / 56.52 | 13.04 | 25.87 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.71 / 84.1 / 76.04 | 30.88 | 8.86 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 30.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 82.61 / 65.22 / 65.22 | 21.74 | 27.04 / 3 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 79.03 | 29.72 | 10.84 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 66.67 | 33.33 | 33.33 |
| 10-23 | 4 | 10 | 70.0 | 70.0 | 40.0 | 40.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 39.13 / 39.13 | 0.0 | 25.78 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.18 / 80.41 | 37.1 | 9.19 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 43.48 / 43.48 | 0.0 | 27.22 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.78 / 87.1 / 81.8 | 35.48 | 11.17 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 65.22 / 39.13 / 39.13 | 0.0 | 25.78 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.41 / 80.88 | 37.33 | 9.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 43.48 / 43.48 | 0.0 | 27.22 / 4 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 86.64 / 81.8 | 35.48 | 11.18 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 30.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 91.3 / 47.83 / 47.83 | 0.0 | 27 / 5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 70.51 / 64.29 | 14.29 | 11.43 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 14.29 | 14.29 | 0.0 |

## no-compartments: functions >=20, lineage-intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 100.0 / 60.87 / 56.52 | 0.0 | 31.52 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 88.02 / 76.04 / 69.35 | 11.98 | 14.85 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 73.91 / 56.52 / 52.17 | 0.0 | 29.09 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 91.94 / 82.72 / 75.81 | 17.51 | 11.76 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, lineage-intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 95.65 / 60.87 / 56.52 | 0.0 | 32.52 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.55 / 85.25 / 78.11 | 13.82 | 15.14 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 52.17 / 52.17 | 0.0 | 29.04 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.09 / 86.41 / 81.11 | 19.59 | 11.54 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, lineage-anchor, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 56.52 / 56.52 | 0.0 | 31.78 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.1 / 81.11 | 16.59 | 14.82 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |

## no-compartments: functions >=0, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 52.17 / 52.17 | 0.0 | 29.04 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.32 / 86.87 / 81.11 | 19.12 | 11.55 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 28.57 | 14.29 | 0.0 |

## no-compartments: functions >=20, lineage-anchor, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 23 | 73.91 / 56.52 / 56.52 | 26.09 | 3.04 / 2 |
| **Embeddings** (common instances) | 23 | 69.57 / 56.52 / 56.52 | 0.0 | 31.78 / 6 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.63 / 87.33 / 80.88 | 16.36 | 14.79 / 4 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 3 | 3 | 33.33 | 100.0 | 0.0 | 0.0 |
| 4-9 | 3 | 3 | 66.67 | 33.33 | 33.33 | 0.0 |
| 10-23 | 4 | 10 | 70.0 | 60.0 | 40.0 | 0.0 |
| 24+ | 3 | 7 | 42.86 | 42.86 | 14.29 | 0.0 |


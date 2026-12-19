# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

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


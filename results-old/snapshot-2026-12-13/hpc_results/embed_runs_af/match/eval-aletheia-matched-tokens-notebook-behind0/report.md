# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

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


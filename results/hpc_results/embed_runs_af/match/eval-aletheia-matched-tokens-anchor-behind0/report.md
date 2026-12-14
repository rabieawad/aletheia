# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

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


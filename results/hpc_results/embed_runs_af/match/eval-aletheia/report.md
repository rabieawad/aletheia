# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

## compartments: best correct: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 358 | 92.46 / 85.47 / 82.4 | 27.93 | 18.96 / 3.0 |
| **Embeddings** (common instances) | 358 | 95.81 / 88.83 / 83.24 | 34.64 | 10.41 / 2.0 |
| Aletheia (all it scores) | 361 | 92.52 / 85.6 / 82.55 | 27.98 | 20.63 / 3 |
| Embeddings (all it scores) | 358 | 95.81 / 88.83 / 83.24 | 34.64 | 10.36 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 96 | 96 | 83.33 | 86.46 | 38.54 | 47.92 |
| 2-3 | 24 | 50 | 84.0 | 82.0 | 32.0 | 36.0 |
| 4-9 | 13 | 73 | 79.45 | 90.41 | 23.29 | 32.88 |
| 10-23 | 6 | 34 | 91.18 | 82.35 | 29.41 | 38.24 |
| 24+ | 3 | 105 | 80.0 | 76.19 | 19.05 | 21.9 |

## compartments: best unique: all >=10, intersection+weight, birth 0.95

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 358 | 92.46 / 85.47 / 82.4 | 27.93 | 18.96 / 3.0 |
| **Embeddings** (common instances) | 358 | 93.58 / 80.73 / 72.35 | 40.5 | 7.59 / 1.0 |
| Aletheia (all it scores) | 361 | 92.52 / 85.6 / 82.55 | 27.98 | 20.63 / 3 |
| Embeddings (all it scores) | 358 | 93.58 / 80.73 / 72.35 | 40.5 | 7.56 / 1.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 96 | 96 | 83.33 | 79.17 | 38.54 | 60.42 |
| 2-3 | 24 | 50 | 84.0 | 64.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 82.19 | 23.29 | 32.88 |
| 10-23 | 6 | 34 | 91.18 | 64.71 | 29.41 | 35.29 |
| 24+ | 3 | 105 | 80.0 | 65.71 | 19.05 | 26.67 |

## no-compartments: best correct: functions >=20, intersection, birth 0.9

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 436 | 86.24 / 74.08 / 69.72 | 28.44 | 9.72 / 2.0 |
| **Embeddings** (common instances) | 436 | 93.58 / 86.7 / 79.13 | 29.59 | 10.87 / 2.0 |
| Aletheia (all it scores) | 443 | 86.46 / 73.81 / 69.53 | 28.44 | 11.16 / 2 |
| Embeddings (all it scores) | 436 | 93.58 / 86.7 / 79.13 | 29.59 | 10.83 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 103 | 103 | 84.47 | 86.41 | 40.78 | 48.54 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 27.12 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 28.21 |
| 10-23 | 6 | 68 | 66.18 | 72.06 | 30.88 | 22.06 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 20.31 |

## no-compartments: best unique: all >=10, intersection+weight, birth 0.95

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 436 | 86.24 / 74.08 / 69.72 | 28.44 | 9.72 / 2.0 |
| **Embeddings** (common instances) | 436 | 90.14 / 78.9 / 68.81 | 34.63 | 7.05 / 1.0 |
| Aletheia (all it scores) | 443 | 86.46 / 73.81 / 69.53 | 28.44 | 11.16 / 2 |
| Embeddings (all it scores) | 436 | 90.14 / 78.9 / 68.81 | 34.63 | 7.02 / 1.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 103 | 103 | 84.47 | 78.64 | 40.78 | 59.22 |
| 2-3 | 26 | 59 | 76.27 | 66.1 | 30.51 | 37.29 |
| 4-9 | 13 | 78 | 62.82 | 79.49 | 25.64 | 30.77 |
| 10-23 | 6 | 68 | 66.18 | 52.94 | 30.88 | 20.59 |
| 24+ | 3 | 128 | 60.94 | 64.06 | 17.97 | 23.44 |


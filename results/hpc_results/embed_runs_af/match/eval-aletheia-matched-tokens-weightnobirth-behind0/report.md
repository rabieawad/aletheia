# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.89 / 77.26 / 68.95 | 41.16 | 4.06 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.64 | 6.36 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 74.03 | 44.16 | 61.04 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 39.53 |
| 4-9 | 12 | 48 | 79.17 | 77.08 | 29.17 | 33.33 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 31.25 |

## compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 76.53 / 67.87 | 39.71 | 4.17 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.08 | 7.69 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 72.73 | 44.16 | 61.04 |
| 2-3 | 22 | 43 | 81.4 | 62.79 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 75.0 | 29.17 | 33.33 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 66.25 | 20.0 | 28.75 |

## compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 89.53 / 76.9 / 68.59 | 39.35 | 4.6 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.25 / 69.1 | 37.08 | 8.06 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 71.43 | 44.16 | 58.44 |
| 2-3 | 22 | 43 | 81.4 | 60.47 | 30.23 | 37.21 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 35.42 |
| 10-23 | 3 | 29 | 93.1 | 55.17 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 67.5 | 20.0 | 27.5 |

## compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 88.81 / 76.17 / 68.59 | 36.82 | 5.13 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.54 | 34.27 | 8.05 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 74.03 | 44.16 | 57.14 |
| 2-3 | 22 | 43 | 81.4 | 55.81 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 79.17 | 29.17 | 31.25 |
| 10-23 | 3 | 29 | 93.1 | 65.52 | 20.69 | 31.03 |
| 24+ | 3 | 80 | 83.75 | 65.0 | 20.0 | 25.0 |

## compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 277 | 92.42 / 87.0 / 83.75 | 29.96 | 15.71 / 2 |
| **Embeddings** (common instances) | 277 | 87.36 / 74.37 / 64.98 | 33.21 | 5.9 / 1 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.08 / 74.72 / 64.89 | 30.62 | 8.84 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 77 | 77 | 84.42 | 68.83 | 44.16 | 53.25 |
| 2-3 | 22 | 43 | 81.4 | 55.81 | 30.23 | 32.56 |
| 4-9 | 12 | 48 | 79.17 | 81.25 | 29.17 | 29.17 |
| 10-23 | 3 | 29 | 93.1 | 62.07 | 20.69 | 27.59 |
| 24+ | 3 | 80 | 83.75 | 57.5 | 20.0 | 18.75 |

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

## no-compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 83.38 / 70.33 / 62.31 | 31.75 | 5.71 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 68.89 / 59.91 | 29.26 | 6.98 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 74.39 | 46.34 | 59.76 |
| 2-3 | 25 | 49 | 75.51 | 57.14 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 62.75 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 50.0 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 61.39 | 17.82 | 20.79 |

## no-compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 86.35 / 74.78 / 65.88 | 31.45 | 5.99 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.48 / 73.27 / 63.82 | 29.95 | 7.16 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 73.17 | 46.34 | 59.76 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 68.63 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 59.26 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 64.36 | 17.82 | 19.8 |

## no-compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 86.35 / 75.07 / 66.17 | 31.45 | 7.16 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.71 / 73.96 / 64.06 | 29.95 | 8.47 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 70.73 | 46.34 | 56.1 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 30.61 |
| 4-9 | 12 | 51 | 60.78 | 76.47 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 53.7 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 66.34 | 17.82 | 21.78 |

## no-compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.83 / 75.07 / 66.47 | 30.86 | 8.07 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.12 / 64.75 | 28.57 | 10.23 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 71.95 | 46.34 | 54.88 |
| 2-3 | 25 | 49 | 75.51 | 61.22 | 30.61 | 24.49 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 27.45 |
| 10-23 | 6 | 54 | 66.67 | 48.15 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 68.32 | 17.82 | 23.76 |

## no-compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 337 | 86.35 / 74.78 / 70.92 | 29.97 | 7.98 / 2 |
| **Embeddings** (common instances) | 337 | 87.54 / 75.67 / 66.47 | 30.27 | 9.11 / 1 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.18 / 74.65 / 64.06 | 27.42 | 11.8 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 82 | 82 | 84.15 | 67.07 | 46.34 | 52.44 |
| 2-3 | 25 | 49 | 75.51 | 63.27 | 30.61 | 26.53 |
| 4-9 | 12 | 51 | 60.78 | 78.43 | 25.49 | 25.49 |
| 10-23 | 6 | 54 | 66.67 | 51.85 | 31.48 | 16.67 |
| 24+ | 3 | 101 | 65.35 | 69.31 | 17.82 | 23.76 |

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


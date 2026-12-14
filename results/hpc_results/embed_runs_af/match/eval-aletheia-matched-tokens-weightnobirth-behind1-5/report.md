# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 74.24 / 65.15 | 22.73 | 15.18 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.64 | 6.36 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 21.74 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 78.79 / 71.21 | 25.76 | 21.97 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 76.97 / 68.54 | 37.08 | 7.69 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 21.74 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 86.36 / 77.27 / 69.7 | 27.27 | 21.89 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.25 / 69.1 | 37.08 | 8.06 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 21.74 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 83.33 / 75.76 / 66.67 | 24.24 | 19.55 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 76.4 / 68.54 | 34.27 | 8.05 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 66.67 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 21.05 |

## compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 83.33 / 72.73 / 60.61 | 18.18 | 19.62 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.08 / 74.72 / 64.89 | 30.62 | 8.84 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 55.56 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 50.0 | 50.0 | 33.33 |
| 4-9 | 6 | 23 | 78.26 | 69.57 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 21.05 |

## compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 81.82 / 72.73 / 65.15 | 19.7 | 16.11 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.2 / 77.25 / 69.94 | 37.08 | 6.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 73.91 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 47.37 | 15.79 | 15.79 |

## compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 77.27 / 71.21 | 22.73 | 28.41 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.33 / 77.81 / 70.79 | 36.52 | 9.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 75.76 / 69.7 | 22.73 | 29.42 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 88.76 / 78.09 / 70.79 | 36.24 | 9.7 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 77.78 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 82.61 | 8.7 | 13.04 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 47.37 | 15.79 | 15.79 |

## compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 75.76 / 68.18 | 21.21 | 39.42 / 2.5 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 89.04 / 78.37 / 71.35 | 34.55 | 11.86 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 72.22 | 16.67 | 33.33 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 78.26 | 8.7 | 8.7 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 52.63 | 15.79 | 15.79 |

## compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 66 | 92.42 / 80.3 / 77.27 | 16.67 | 30.8 / 7.0 |
| **Embeddings** (common instances) | 66 | 84.85 / 72.73 / 63.64 | 16.67 | 41.89 / 3.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 87.64 / 76.12 / 67.42 | 30.62 | 13.11 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 18 | 18 | 77.78 | 61.11 | 16.67 | 22.22 |
| 2-3 | 5 | 6 | 100.0 | 66.67 | 50.0 | 50.0 |
| 4-9 | 6 | 23 | 78.26 | 69.57 | 8.7 | 4.35 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 2 | 19 | 68.42 | 57.89 | 15.79 | 15.79 |

## no-compartments: all >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 79.73 / 67.57 / 52.7 | 22.97 | 8.18 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 82.95 / 68.89 / 59.91 | 29.26 | 6.98 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 25.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 16.67 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 25.0 |

## no-compartments: all >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 72.97 / 59.46 | 27.03 | 7.96 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.48 / 73.27 / 63.82 | 29.95 | 7.16 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 20.83 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 55.0 | 20.0 | 30.0 |

## no-compartments: all >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 74.32 / 58.11 | 27.03 | 10 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 85.71 / 73.96 / 64.06 | 29.95 | 8.47 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 20.83 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 30.0 |

## no-compartments: all >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 82.43 / 74.32 / 56.76 | 22.97 | 10.97 / 1.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.12 / 64.75 | 28.57 | 10.23 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 60.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 25.0 |

## no-compartments: all >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 70.27 / 51.35 | 17.57 | 11.05 / 1.5 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.18 / 74.65 / 64.06 | 27.42 | 11.8 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 50.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 28.57 |
| 4-9 | 7 | 24 | 66.67 | 58.33 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 25.0 |

## no-compartments: functions >=0, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 78.38 / 67.57 / 52.7 | 18.92 | 9.59 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 83.18 / 70.74 / 61.75 | 29.49 | 8.19 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 35.0 | 20.0 | 15.0 |

## no-compartments: functions >=10, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 79.73 / 70.27 / 56.76 | 20.27 | 8.69 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 86.64 / 75.12 / 65.44 | 30.18 | 8.49 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 57.14 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 66.67 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 15.0 |

## no-compartments: functions >=20, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 71.62 / 55.41 | 20.27 | 11.69 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 75.81 / 65.9 | 29.95 | 10.18 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 12.5 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 40.0 | 20.0 | 15.0 |

## no-compartments: functions >=35, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 72.97 / 56.76 | 20.27 | 24.28 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.79 / 77.42 / 67.28 | 29.26 | 13.72 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 65.0 | 20.0 | 30.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 62.5 | 25.0 | 8.33 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 45.0 | 20.0 | 20.0 |

## no-compartments: functions >=50, weight, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 74 | 89.19 / 77.03 / 68.92 | 22.97 | 17.47 / 4.0 |
| **Embeddings** (common instances) | 74 | 81.08 / 70.27 / 54.05 | 16.22 | 31.72 / 3.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 87.1 / 77.19 / 66.82 | 27.88 | 16.85 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 20 | 20 | 85.0 | 55.0 | 20.0 | 20.0 |
| 2-3 | 6 | 7 | 100.0 | 71.43 | 42.86 | 42.86 |
| 4-9 | 7 | 24 | 66.67 | 58.33 | 25.0 | 4.17 |
| 10-23 | 3 | 3 | 66.67 | 0.0 | 0.0 | 0.0 |
| 24+ | 3 | 20 | 45.0 | 50.0 | 20.0 | 20.0 |


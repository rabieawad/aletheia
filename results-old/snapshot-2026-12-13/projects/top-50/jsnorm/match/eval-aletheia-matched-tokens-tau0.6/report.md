# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 96.07 / 92.13 / 87.64 | 41.29 | 10.35 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 96.07 / 92.13 / 87.64 | 41.29 | 10.47 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 91.58 | 38.95 | 54.74 |
| 2-3 | 24 | 50 | 84.0 | 88.0 | 32.0 | 48.0 |
| 4-9 | 13 | 73 | 79.45 | 91.78 | 23.29 | 43.84 |
| 10-23 | 6 | 33 | 93.94 | 93.94 | 30.3 | 36.36 |
| 24+ | 3 | 105 | 80.0 | 79.05 | 19.05 | 25.71 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.86 / 86.87 / 81.8 | 37.33 | 9.59 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.87 / 81.8 | 37.33 | 9.69 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 92.16 | 41.18 | 54.9 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 38.98 |
| 4-9 | 13 | 78 | 62.82 | 84.62 | 25.64 | 41.03 |
| 10-23 | 6 | 67 | 67.16 | 82.09 | 31.34 | 34.33 |
| 24+ | 3 | 128 | 60.94 | 72.66 | 17.97 | 21.88 |


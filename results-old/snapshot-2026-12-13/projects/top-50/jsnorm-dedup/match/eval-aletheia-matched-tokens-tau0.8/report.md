# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.51 / 92.13 / 90.45 | 35.67 | 15.47 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.51 / 92.13 / 90.45 | 35.67 | 15.55 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 96.84 | 38.95 | 51.58 |
| 2-3 | 24 | 50 | 84.0 | 92.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 94.52 | 23.29 | 30.14 |
| 10-23 | 6 | 33 | 93.94 | 90.91 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 80.95 | 19.05 | 20.95 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 93.78 / 87.79 / 85.48 | 33.41 | 12.86 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 93.78 / 87.79 / 85.48 | 33.41 | 12.94 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 97.06 | 41.18 | 51.96 |
| 2-3 | 26 | 59 | 76.27 | 84.75 | 30.51 | 38.98 |
| 4-9 | 13 | 78 | 62.82 | 88.46 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 83.58 | 31.34 | 34.33 |
| 24+ | 3 | 128 | 60.94 | 75.78 | 17.97 | 17.97 |


# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50/work-complete/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.53 / 3.0 |
| **Embeddings** (common instances) | 356 | 95.22 / 91.85 / 90.17 | 35.39 | 16.14 / 2.0 |
| Aletheia (all it scores) | 356 | 92.42 / 85.67 / 82.58 | 28.09 | 18.58 / 3 |
| Embeddings (all it scores) | 356 | 95.22 / 91.85 / 90.17 | 35.39 | 16.21 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 96.84 | 38.95 | 50.53 |
| 2-3 | 24 | 50 | 84.0 | 92.0 | 32.0 | 46.0 |
| 4-9 | 13 | 73 | 79.45 | 94.52 | 23.29 | 30.14 |
| 10-23 | 6 | 33 | 93.94 | 90.91 | 30.3 | 33.33 |
| 24+ | 3 | 105 | 80.0 | 80.0 | 19.05 | 20.95 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.34 / 2.0 |
| **Embeddings** (common instances) | 434 | 92.86 / 86.87 / 84.1 | 33.64 | 12.52 / 2.0 |
| Aletheia (all it scores) | 434 | 86.18 / 74.19 / 69.82 | 28.57 | 9.44 / 2 |
| Embeddings (all it scores) | 434 | 92.86 / 86.87 / 84.1 | 33.64 | 12.6 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 97.06 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 83.05 | 30.51 | 38.98 |
| 4-9 | 13 | 78 | 62.82 | 85.9 | 25.64 | 29.49 |
| 10-23 | 6 | 67 | 67.16 | 83.58 | 31.34 | 34.33 |
| 24+ | 3 | 128 | 60.94 | 73.44 | 17.97 | 19.53 |


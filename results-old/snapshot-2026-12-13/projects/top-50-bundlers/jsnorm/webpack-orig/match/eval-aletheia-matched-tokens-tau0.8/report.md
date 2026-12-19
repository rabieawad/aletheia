# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/webpack-orig/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 286 | 94.76 / 87.06 / 84.27 | 29.37 | 20.36 / 3.0 |
| **Embeddings** (common instances) | 286 | 97.55 / 94.06 / 93.01 | 38.11 | 16.88 / 2.0 |
| Aletheia (all it scores) | 286 | 94.76 / 87.06 / 84.27 | 29.37 | 20.41 / 3.0 |
| Embeddings (all it scores) | 286 | 97.55 / 94.06 / 93.01 | 38.11 | 18.2 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 96.84 | 38.95 | 50.53 |
| 2-3 | 24 | 50 | 84.0 | 92.0 | 32.0 | 46.0 |
| 4-9 | 13 | 72 | 79.17 | 94.44 | 22.22 | 30.56 |
| 10-23 | 6 | 33 | 93.94 | 90.91 | 30.3 | 33.33 |
| 24+ | 2 | 36 | 88.89 | 83.33 | 13.89 | 13.89 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 355 | 91.55 / 78.59 / 75.77 | 30.7 | 10.6 / 2 |
| **Embeddings** (common instances) | 355 | 96.62 / 91.27 / 89.01 | 36.62 | 11.99 / 2 |
| Aletheia (all it scores) | 355 | 91.55 / 78.59 / 75.77 | 30.7 | 10.57 / 2 |
| Embeddings (all it scores) | 355 | 96.62 / 91.27 / 89.01 | 36.62 | 12.58 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 97.06 | 41.18 | 50.98 |
| 2-3 | 26 | 59 | 76.27 | 81.36 | 30.51 | 37.29 |
| 4-9 | 13 | 75 | 64.0 | 86.67 | 25.33 | 32.0 |
| 10-23 | 6 | 62 | 72.58 | 85.48 | 33.87 | 37.1 |
| 24+ | 2 | 57 | 78.95 | 89.47 | 15.79 | 15.79 |


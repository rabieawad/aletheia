# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/webpack-orig/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 286 | 94.76 / 87.06 / 84.27 | 29.37 | 20.36 / 3.0 |
| **Embeddings** (common instances) | 286 | 98.25 / 94.06 / 90.21 | 44.41 | 10.76 / 2.0 |
| Aletheia (all it scores) | 286 | 94.76 / 87.06 / 84.27 | 29.37 | 20.41 / 3.0 |
| Embeddings (all it scores) | 286 | 98.25 / 94.06 / 90.21 | 44.41 | 12.16 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 95 | 95 | 83.16 | 91.58 | 38.95 | 56.84 |
| 2-3 | 24 | 50 | 84.0 | 88.0 | 32.0 | 48.0 |
| 4-9 | 13 | 72 | 79.17 | 91.67 | 22.22 | 43.06 |
| 10-23 | 6 | 33 | 93.94 | 93.94 | 30.3 | 36.36 |
| 24+ | 2 | 36 | 88.89 | 83.33 | 13.89 | 16.67 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 355 | 91.55 / 78.59 / 75.77 | 30.7 | 10.6 / 2 |
| **Embeddings** (common instances) | 355 | 96.06 / 90.42 / 85.92 | 40.85 | 10.32 / 2 |
| Aletheia (all it scores) | 355 | 91.55 / 78.59 / 75.77 | 30.7 | 10.57 / 2 |
| Embeddings (all it scores) | 355 | 96.06 / 90.42 / 85.92 | 40.85 | 10.92 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 84.31 | 92.16 | 41.18 | 56.86 |
| 2-3 | 26 | 59 | 76.27 | 79.66 | 30.51 | 38.98 |
| 4-9 | 13 | 75 | 64.0 | 85.33 | 25.33 | 41.33 |
| 10-23 | 6 | 62 | 72.58 | 82.26 | 33.87 | 37.1 |
| 24+ | 2 | 57 | 78.95 | 85.96 | 15.79 | 17.54 |


# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/webpack-hoist/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 166 | 95.18 / 92.17 / 90.36 | 31.33 | 29.05 / 2.0 |
| **Embeddings** (common instances) | 166 | 95.18 / 89.76 / 89.16 | 43.37 | 5.22 / 2.0 |
| Aletheia (all it scores) | 166 | 95.18 / 92.17 / 90.36 | 31.33 | 28.89 / 3 |
| Embeddings (all it scores) | 166 | 95.18 / 89.76 / 89.16 | 43.37 | 5.69 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 56 | 56 | 89.29 | 96.43 | 28.57 | 53.57 |
| 2-3 | 17 | 25 | 100.0 | 92.0 | 36.0 | 44.0 |
| 4-9 | 11 | 23 | 91.3 | 91.3 | 39.13 | 47.83 |
| 10-23 | 5 | 5 | 100.0 | 100.0 | 100.0 | 100.0 |
| 24+ | 3 | 57 | 85.96 | 78.95 | 22.81 | 26.32 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 392 | 88.78 / 79.59 / 75.26 | 29.85 | 11.95 / 2.0 |
| **Embeddings** (common instances) | 392 | 93.88 / 87.76 / 85.46 | 34.95 | 12.14 / 2.0 |
| Aletheia (all it scores) | 392 | 88.78 / 79.59 / 75.26 | 29.85 | 11.95 / 2.0 |
| Embeddings (all it scores) | 392 | 93.88 / 87.76 / 85.46 | 34.95 | 12.61 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 82.35 | 97.06 | 40.2 | 50.98 |
| 2-3 | 27 | 62 | 79.03 | 82.26 | 33.87 | 33.87 |
| 4-9 | 12 | 70 | 71.43 | 85.71 | 25.71 | 32.86 |
| 10-23 | 6 | 62 | 87.1 | 87.1 | 33.87 | 37.1 |
| 24+ | 3 | 96 | 60.42 | 73.96 | 16.67 | 18.75 |


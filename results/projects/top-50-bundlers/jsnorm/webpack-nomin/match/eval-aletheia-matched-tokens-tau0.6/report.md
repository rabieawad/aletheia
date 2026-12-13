# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/webpack-nomin/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 84 | 98.81 / 97.62 / 97.62 | 5.95 | 121.17 / 55.5 |
| **Embeddings** (common instances) | 84 | 97.62 / 90.48 / 85.71 | 52.38 | 8.71 / 1.0 |
| Aletheia (all it scores) | 84 | 98.81 / 97.62 / 97.62 | 5.95 | 121.25 / 58 |
| Embeddings (all it scores) | 84 | 97.62 / 90.48 / 85.71 | 52.38 | 8.62 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 49 | 49 | 95.92 | 79.59 | 8.16 | 51.02 |
| 2-3 | 15 | 15 | 100.0 | 86.67 | 0.0 | 53.33 |
| 4-9 | 12 | 12 | 100.0 | 100.0 | 0.0 | 41.67 |
| 10-23 | 5 | 5 | 100.0 | 100.0 | 20.0 | 100.0 |
| 24+ | 3 | 3 | 100.0 | 100.0 | 0.0 | 33.33 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 418 | 81.82 / 67.22 / 63.64 | 12.92 | 16.12 / 4.0 |
| **Embeddings** (common instances) | 418 | 90.19 / 84.21 / 79.67 | 31.58 | 9.57 / 2.0 |
| Aletheia (all it scores) | 418 | 81.82 / 67.22 / 63.64 | 12.92 | 16.07 / 4.0 |
| Embeddings (all it scores) | 418 | 90.19 / 84.21 / 79.67 | 31.58 | 9.98 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 102 | 102 | 73.53 | 87.25 | 24.51 | 50.98 |
| 2-3 | 25 | 56 | 64.29 | 82.14 | 21.43 | 35.71 |
| 4-9 | 14 | 78 | 61.54 | 82.05 | 7.69 | 30.77 |
| 10-23 | 6 | 62 | 70.97 | 87.1 | 6.45 | 30.65 |
| 24+ | 3 | 120 | 52.5 | 66.67 | 5.83 | 14.17 |


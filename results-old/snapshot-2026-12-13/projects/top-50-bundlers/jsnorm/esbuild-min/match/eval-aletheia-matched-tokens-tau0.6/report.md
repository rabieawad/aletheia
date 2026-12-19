# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/esbuild-min/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 218 | 91.74 / 89.91 / 84.86 | 20.64 | 14.83 / 4.0 |
| **Embeddings** (common instances) | 218 | 91.74 / 87.61 / 84.86 | 33.94 | 5.56 / 2.0 |
| Aletheia (all it scores) | 218 | 91.74 / 89.91 / 84.86 | 20.64 | 17.04 / 4.0 |
| Embeddings (all it scores) | 218 | 91.74 / 87.61 / 84.86 | 33.94 | 7.71 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 38 | 38 | 89.47 | 94.74 | 44.74 | 60.53 |
| 2-3 | 7 | 15 | 93.33 | 93.33 | 20.0 | 46.67 |
| 4-9 | 5 | 20 | 90.0 | 95.0 | 35.0 | 55.0 |
| 10-23 | 3 | 27 | 77.78 | 88.89 | 25.93 | 51.85 |
| 24+ | 3 | 118 | 83.05 | 77.97 | 9.32 | 16.1 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 409 | 85.33 / 75.06 / 69.19 | 22.98 | 10.8 / 2 |
| **Embeddings** (common instances) | 409 | 91.2 / 84.6 / 80.2 | 34.23 | 8.99 / 2 |
| Aletheia (all it scores) | 409 | 85.33 / 75.06 / 69.19 | 22.98 | 10.94 / 2 |
| Embeddings (all it scores) | 409 | 91.2 / 84.6 / 80.2 | 34.23 | 10.3 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 100 | 100 | 87.0 | 91.0 | 40.0 | 53.0 |
| 2-3 | 24 | 55 | 70.91 | 80.0 | 25.45 | 40.0 |
| 4-9 | 13 | 73 | 76.71 | 87.67 | 17.81 | 34.25 |
| 10-23 | 6 | 62 | 64.52 | 82.26 | 24.19 | 35.48 |
| 24+ | 3 | 119 | 51.26 | 65.55 | 10.08 | 15.13 |


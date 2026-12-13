# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/esbuild-min/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.8. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 218 | 91.74 / 89.91 / 84.86 | 20.64 | 14.83 / 4.0 |
| **Embeddings** (common instances) | 218 | 92.66 / 90.37 / 88.53 | 27.06 | 7.9 / 3.0 |
| Aletheia (all it scores) | 218 | 91.74 / 89.91 / 84.86 | 20.64 | 17.04 / 4.0 |
| Embeddings (all it scores) | 218 | 92.66 / 90.37 / 88.53 | 27.06 | 10.05 / 3.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 38 | 38 | 89.47 | 97.37 | 44.74 | 52.63 |
| 2-3 | 7 | 15 | 93.33 | 100.0 | 20.0 | 46.67 |
| 4-9 | 5 | 20 | 90.0 | 95.0 | 35.0 | 50.0 |
| 10-23 | 3 | 27 | 77.78 | 88.89 | 25.93 | 29.63 |
| 24+ | 3 | 118 | 83.05 | 83.05 | 9.32 | 11.86 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 409 | 85.33 / 75.06 / 69.19 | 22.98 | 10.8 / 2 |
| **Embeddings** (common instances) | 409 | 91.93 / 85.82 / 82.64 | 24.69 | 12.99 / 3 |
| Aletheia (all it scores) | 409 | 85.33 / 75.06 / 69.19 | 22.98 | 10.94 / 2 |
| Embeddings (all it scores) | 409 | 91.93 / 85.82 / 82.64 | 24.69 | 14.13 / 3 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 100 | 100 | 87.0 | 92.0 | 40.0 | 45.0 |
| 2-3 | 24 | 55 | 70.91 | 81.82 | 25.45 | 25.45 |
| 4-9 | 13 | 73 | 76.71 | 84.93 | 17.81 | 27.4 |
| 10-23 | 6 | 62 | 64.52 | 83.87 | 24.19 | 16.13 |
| 24+ | 3 | 119 | 51.26 | 73.11 | 10.08 | 10.08 |


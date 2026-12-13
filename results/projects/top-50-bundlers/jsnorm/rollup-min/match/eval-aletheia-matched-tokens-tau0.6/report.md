# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/rollup-min/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 12 | 83.33 / 83.33 / 83.33 | 41.67 | 26.58 / 1.5 |
| **Embeddings** (common instances) | 12 | 91.67 / 83.33 / 83.33 | 75.0 | 1.17 / 1.0 |
| Aletheia (all it scores) | 12 | 83.33 / 83.33 / 83.33 | 41.67 | 26.58 / 1.5 |
| Embeddings (all it scores) | 12 | 91.67 / 83.33 / 83.33 | 75.0 | 1.17 / 1.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 9 | 9 | 88.89 | 88.89 | 44.44 | 77.78 |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 100.0 |
| 4-9 | 0 | 0 | None | None | None | None |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 1 | 2 | 50.0 | 50.0 | 50.0 | 50.0 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 387 | 88.63 / 79.59 / 74.42 | 27.65 | 11.52 / 2 |
| **Embeddings** (common instances) | 387 | 94.32 / 88.11 / 84.75 | 40.57 | 9.45 / 2 |
| Aletheia (all it scores) | 387 | 88.63 / 79.59 / 74.42 | 27.65 | 11.55 / 2 |
| Embeddings (all it scores) | 387 | 94.32 / 88.11 / 84.75 | 40.57 | 10.06 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 103 | 103 | 80.58 | 93.2 | 38.83 | 58.25 |
| 2-3 | 24 | 56 | 80.36 | 80.36 | 32.14 | 37.5 |
| 4-9 | 12 | 70 | 68.57 | 85.71 | 22.86 | 40.0 |
| 10-23 | 6 | 62 | 87.1 | 88.71 | 33.87 | 40.32 |
| 24+ | 3 | 96 | 60.42 | 75.0 | 12.5 | 23.96 |


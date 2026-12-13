# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/rollup-nomin/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 5 | 100.0 / 100.0 / 100.0 | 20.0 | 19.2 / 2 |
| **Embeddings** (common instances) | 5 | 100.0 / 100.0 / 100.0 | 80.0 | 1.2 / 1 |
| Aletheia (all it scores) | 5 | 100.0 / 100.0 / 100.0 | 20.0 | 19.2 / 2 |
| Embeddings (all it scores) | 5 | 100.0 / 100.0 / 100.0 | 80.0 | 1.2 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 3 | 3 | 100.0 | 100.0 | 0.0 | 66.67 |
| 2-3 | 1 | 1 | 100.0 | 100.0 | 0.0 | 100.0 |
| 4-9 | 0 | 0 | None | None | None | None |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 387 | 85.01 / 72.09 / 67.96 | 13.95 | 18.33 / 4 |
| **Embeddings** (common instances) | 387 | 93.54 / 87.08 / 83.72 | 33.33 | 9.85 / 2 |
| Aletheia (all it scores) | 387 | 85.01 / 72.09 / 67.96 | 13.95 | 18.29 / 4 |
| Embeddings (all it scores) | 387 | 93.54 / 87.08 / 83.72 | 33.33 | 10.44 / 2 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 103 | 103 | 80.58 | 89.32 | 25.24 | 50.49 |
| 2-3 | 24 | 56 | 73.21 | 82.14 | 17.86 | 33.93 |
| 4-9 | 12 | 70 | 58.57 | 82.86 | 5.71 | 31.43 |
| 10-23 | 6 | 62 | 75.81 | 90.32 | 8.06 | 30.65 |
| 24+ | 3 | 96 | 53.12 | 75.0 | 9.38 | 17.71 |


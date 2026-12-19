# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/top-50-bundlers/out/esbuild-nomin/work/bundles (completed index). Embeddings: similarity cache simcache-units-complete, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 3 | 100.0 / 100.0 / 100.0 | 33.33 | 3 / 2 |
| **Embeddings** (common instances) | 3 | 100.0 / 100.0 / 100.0 | 66.67 | 1.33 / 1 |
| Aletheia (all it scores) | 3 | 100.0 / 100.0 / 100.0 | 33.33 | 3 / 2 |
| Embeddings (all it scores) | 3 | 100.0 / 100.0 / 100.0 | 66.67 | 1.33 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 3 | 3 | 100.0 | 100.0 | 33.33 | 66.67 |
| 2-3 | 0 | 0 | None | None | None | None |
| 4-9 | 0 | 0 | None | None | None | None |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 0 | 0 | None | None | None | None |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 410 | 81.71 / 69.27 / 65.37 | 10.49 | 18.3 / 4.0 |
| **Embeddings** (common instances) | 410 | 89.27 / 81.95 / 79.51 | 28.54 | 13.76 / 2.5 |
| Aletheia (all it scores) | 410 | 81.71 / 69.27 / 65.37 | 10.49 | 17.95 / 4.0 |
| Embeddings (all it scores) | 410 | 89.27 / 81.95 / 79.51 | 28.54 | 15.52 / 3.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 101 | 101 | 82.18 | 85.15 | 22.77 | 49.5 |
| 2-3 | 24 | 55 | 67.27 | 87.27 | 14.55 | 29.09 |
| 4-9 | 13 | 73 | 58.9 | 86.3 | 5.48 | 28.77 |
| 10-23 | 6 | 62 | 70.97 | 75.81 | 4.84 | 27.42 |
| 24+ | 3 | 119 | 51.26 | 68.91 | 4.2 | 10.92 |


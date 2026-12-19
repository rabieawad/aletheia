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
| **Embeddings** (common instances) | 410 | 91.22 / 85.85 / 81.71 | 31.95 | 9.34 / 2.0 |
| Aletheia (all it scores) | 410 | 81.71 / 69.27 / 65.37 | 10.49 | 17.95 / 4.0 |
| Embeddings (all it scores) | 410 | 91.22 / 85.85 / 81.71 | 31.95 | 10.61 / 2.0 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 101 | 101 | 82.18 | 89.11 | 22.77 | 53.47 |
| 2-3 | 24 | 55 | 67.27 | 81.82 | 14.55 | 34.55 |
| 4-9 | 13 | 73 | 58.9 | 84.93 | 5.48 | 30.14 |
| 10-23 | 6 | 62 | 70.97 | 85.48 | 4.84 | 30.65 |
| 24+ | 3 | 119 | 51.26 | 71.43 | 4.2 | 14.29 |


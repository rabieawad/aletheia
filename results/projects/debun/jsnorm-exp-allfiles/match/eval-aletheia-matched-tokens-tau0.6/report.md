# Embeddings vs Aletheia, scored by Aletheia's own real_version_detection()

Aletheia: projects/debun/work-original/detect/bundles (completed index). Embeddings: similarity cache simcache-units, tau 0.6. Correct = true version among the top-scoring (tied) versions, at major / minor / patch level; unique = only the true version.

**Matched database:** for every package, both methods choose only among the versions that have fingerprints in Aletheia's index AND units in the embedding index; an instance counts only if its true version is one of them. Aletheia's results are restricted to those versions (its top-scoring versions among them).

## compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 0 | None / None / None | None | None / None |
| **Embeddings** (common instances) | 0 | None / None / None | None | None / None |
| Aletheia (all it scores) | 0 | None / None / None | None | None / None |
| Embeddings (all it scores) | 0 | None / None / None | None | None / None |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | None | None | None | None |
| 2-3 | 0 | 0 | None | None | None | None |
| 4-9 | 0 | 0 | None | None | None | None |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 0 | 0 | None | None | None | None |

## no-compartments: functions >=20, intersection, birth off

| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |
|---|---|---|---|---|
| **Aletheia** (common instances) | 163 | 94.48 / 81.6 / 74.23 | 38.04 | 3.12 / 1 |
| **Embeddings** (common instances) | 163 | 87.73 / 78.53 / 71.78 | 38.04 | 2.53 / 1 |
| Aletheia (all it scores) | 163 | 94.48 / 81.6 / 74.23 | 38.04 | 3.12 / 1 |
| Embeddings (all it scores) | 163 | 87.73 / 78.53 / 71.78 | 38.04 | 2.53 / 1 |

| packages in bundle | bundles | instances | Aletheia patch % | Embeddings patch % | Aletheia unique % | Embeddings unique % |
|---|---|---|---|---|---|---|
| 1 | 123 | 123 | 73.98 | 76.42 | 37.4 | 38.21 |
| 2-3 | 15 | 36 | 75.0 | 58.33 | 38.89 | 36.11 |
| 4-9 | 1 | 4 | 75.0 | 50.0 | 50.0 | 50.0 |
| 10-23 | 0 | 0 | None | None | None | None |
| 24+ | 0 | 0 | None | None | None | None |


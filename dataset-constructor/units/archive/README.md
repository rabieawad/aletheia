# units/archive

Earlier versions of the unit scripts, kept for reference. The scripts in `../` replace them: shorter, the same
behaviour. These still run (paths adjusted for this folder; they call each other, not the new ones).

| Archived | Replaced by | Lines (old -> new) |
|---|---|---|
| `units__archive.py` | `../units.py` | 294 -> 262 |
| `extract_units__archive.mjs` | `../extract_units.mjs` | 353 -> 333 |
| `extract_units_aletheia__archive.mjs` | `../extract_units_aletheia.mjs` | 122 -> 73 |
| `extract_bundle_units__archive.mjs` | `../extract_bundle_units.mjs` | 311 -> 272 |
| `minify_units__archive.mjs` | `../minify_units.mjs` | 251 -> 189 |
| `extract_all_files__archive.mjs` | nothing (side study, not used by the results) | |

## How "same behaviour" was checked (22 December 2026)

Old and new ran on the same inputs and every output was compared:

- **Package units:** 7 top-50 packages (jquery, moment, a scoped one, one that does not exist, ...), readable files,
  Aletheia's file selection, `--kinds`, a wrong kind; 3 DEBUN versions each of backbone and underscore from the
  recorded selection, and again with a missing and an altered record (warnings and mismatch list).
- **Bundle units:** 8 top-50 lab bundles, with the package units (originals, in-package flags) and with `--kinds`.
- **Minified copies:** package and bundle folders, `--only`, a rerun that skips finished files, a single file, and
  `MINIFY_MODE=mangle`.

All 152 output files are byte-identical (the summaries' `extractedAt` time aside), and the printed lines are the
same apart from run times.

- **`units.py`:** 32 scenarios (each mode of `backfill`: mirror, download, stream, original with and without a version
  list, forced, parallel; `extract`, `minify`, `extract_bundles` with failing and crashing commands) with the node
  commands and the downloader faked. Every command, its arguments and input files, every log line and every file
  written are the same (the parallel run's calls in a different order).
- **Tests:** `node --test dataset-constructor/units/test/extract_units_aletheia.test.mjs`: 17 of 17 pass on the new code.

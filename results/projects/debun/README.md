# debun: Aletheia project on the DEBUN dataset

> **Status (2026-12-12):** npm versions in `work/` (standard pipeline); cdnjs-only, GitHub-only and repaired versions in `work-cdn/`, `work-github/`, `work-repair/` (file selection bridged, see [BRIDGE-REPORT.md](BRIDGE-REPORT.md)). Per-version provenance: [provenance.csv](provenance.csv). Open items: [OPEN-ISSUES.md](OPEN-ISSUES.md).

Assembled 2026-12-12 from `projects/debun-dataset` (Zenodo 16992345, CC-BY-4.0; DEBUN, ASE 2025). Nothing has been
processed yet: no fingerprinting, no units, no evaluation. The raw archives stay in `projects/debun-dataset/download`.

| What | Where | From |
|---|---|---|
| Real-world bundles: JavaScript crawled from 205 websites on 2025-02-27 (9,826 `.js`, 137 `.mjs`, 1.1 GB) | `input/bundles/<site>/...` | `website-crawled-code.tar.gz` |
| Libraries ("downloads"): 79 libraries, 9,287 versions, the files the CDN serves (30 GB) | `work/download/mirror/<library>@<version>/` | `cdn-libs.tar.gz` |
| **Ground truth used: `ground-truth/ground-truth-evidence.csv`**: every library table of the evidence notes (65 sites, 239 rows, 168 usable versions on 62 sites), see below | `ground-truth/ground-truth-evidence.csv` | `scripts/extract_ground_truth.py` from the evidence notes |
| DEBUN's own ground truth: libraries per website (68 sites, 62 with libraries, 223 entries, 105 with a version), kept unchanged | `ground-truth/ground-truth.csv` | github.com/ku-plrg/debun-ase25 `src/ground/ground-truth.csv` |
| Evidence for the ground truth, one note per site | `ground-truth/*.md` | `ground-truth-evidence.tar.gz` |

`config.yaml`: `input_type: bundles`, `input_path: input/bundles`; the mirror is the default download folder
(`work/download`), `redownload: none`.

## To settle before running

- **Library names are cdnjs names** (`lodash.js`, `moment.js`, `jqueryui`), not npm names, and the versions hold
  the built files the CDN serves. Only 121 `package.json` files exist in the whole mirror, so Aletheia's original
  file selector (which reads `package.json`) will not work on most versions as is.
- **Ground truth is per website, not per file**: a site is a folder of many scripts, while the pipeline treats every
  `*.js` file as its own bundle (`<site>__<path>`). Sites have to be scored as a whole.
- **No source maps** are included, so the pipeline cannot derive ground truth or compartments from them
  (no-compartments mode only).
- Files whose names carry a query string (e.g. `app.js%3Fv%3D...`, about 100) and `.mjs` files are not matched by
  the pipeline's `*.js` input pattern.
- `ebay.com.zip` was dropped: it holds exactly the files of `input/bundles/ebay.com/` (checked with diff).

## Ground truth from the evidence notes (2026-12-12)

DEBUN's `ground-truth.csv` gives a version for 105 of its 223 entries, but its evidence notes (one per site, from
`ground-truth-evidence.tar.gz` on Zenodo) give one for many more. `scripts/extract_ground_truth.py` reads every
`Library | Version | File Name | Comment` table of the notes (one table per library, followed by its evidence code)
into `ground-truth/ground-truth-evidence.csv`; rerun it to regenerate the file.

- 239 rows from 65 notes. Every one of the CSV's 223 entries and 105 versions is in the notes with the same version.
- 64 more usable versions than the CSV: 61 where the CSV lists the library without a version, plus 3 sites that have a
  note and crawled code but no line in the CSV (aldi.us, github.com, nps.gov).
- Checked by hand: for every versioned row the evidence code was searched for the version; it is there for 165 of 170
  (e.g. `m.VERSION = "4.17.5"`, `version: "3.10.2"`, `/*! jQuery v1.12.4`). Column `check` notes the exceptions:
  - rejected (`use_version` false): Zepto 2.3.0 (mlb.com) and 2.10.0 (chase.com): these are the versions of Adobe
    Target's `at.js` that bundles Zepto (mlb's file is `.../target/2.3.0/at.js`); Zepto never had a 2.x. And jQuery
    3.6.0 on mcdonalds.com: its evidence code says `jQuery JavaScript Library v3.6.1`.
  - kept, but not confirmable from the note: amazon.com jquery 1.6.4, aldi.us Modernizr 3.6.0, rottentomatoes.com
    core-js 3.6.4, weather.com react 18.3.1 (the version string is not in the code shown).
  - three.js `r148` (github.com) is kept as npm `0.148.0` (`version_npm`).
- Result: **168 usable versions on 62 sites** (104 of the CSV's 105, without Zepto 2.3.0, plus 64 from the notes).
  For comparison with DEBUN's published numbers use their CSV; for our evaluation use `use_version = true`.

**Clean ground truth for Aletheia: `ground-truth/ground-truth-clean.csv`** (written by the same script; `--check-npm`
fills `on_npm`). Only rows whose version is known AND confirmed by the version string in the evidence code: 164 rows on
61 sites, 26 libraries, 85 distinct library@version (102 also in DEBUN's CSV, 62 only in the notes). Columns: site,
library_cdnjs, npm_package, version, file, note_line, source, on_npm. Not on npm (5): modernizr 2.6.2 (cbssports.com)
and 2.8.3 (espn.com), jquery-ui 1.10.2 (ebay.com), flexslider 2.2.2 and swfobject 2.1 (nih.gov). The 4 kept-but-
unconfirmable rows of `ground-truth-evidence.csv` are left out here.

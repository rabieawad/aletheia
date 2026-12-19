# Package detection

Which libraries are in a bundle: JSNorm units of at least N tokens, matched exactly (or Dice >= 0.8) against every version of every
library, verified by count >= K, with a rule for units shared by several libraries.

| File | Data |
|---|---|
| `pkgdetect.py` | DEBUN real websites (26 libraries); output `projects/pkg-detect/out` |
| `pkgdetect_lab.py` | top-50 lab bundles (352 packages); output `projects/pkg-detect/out-lab` |

`--min-tok N` sets the unit size, `--out` the output folder. Reports: `projects/pkg-detect/REPORT.md`, token sweep `projects/pkg-detect/sweep-tok/README.md`.

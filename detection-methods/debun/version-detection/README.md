# DEBUN adapted for version detection

Units are turned into DEBUN's graphs (POG) with DEBUN's own fingerprint collector, then compared.

| File | Role |
|---|---|
| `pog_units.mjs`, `pogcache.py` | Exact POG hashes per unit -> similarity cache (0/1) |
| `pog_wl.mjs`, `graphcache.py` | Weisfeiler-Lehman subtree kernel (3 rounds) -> similarity cache |
| `pog_eval.py` | Scores a cache: DEBUN's own version choice and our intersection, against Aletheia |
| `pog_lib.py`, `pog_cache.py`, `eval_debun.py` | Earlier per-dataset variant (`debun` / `top-50`) |

DEBUN's code is `../upstream/debun` (built `dist/`), its node packages `../tool/node_modules`. All outputs go to `projects/debun-pog/`. Example: `projects/debun-pog/run_bundlers_wl.sh`.
Results: `projects/debun-pog/ALL_METHODS.md`.

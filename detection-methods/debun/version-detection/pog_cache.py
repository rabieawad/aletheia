"""POG match caches in simcache's file format, so detection-methods/debun/version-detection/shared/eval_aletheia.py (our intersection detector, scored by
Aletheia's real_version_detection) runs on DEBUN's fingerprints unchanged.

Per bundle (the truth cache's bundle, units, packages and versions, copied): M[q, v] = 1 if bundle unit q's POG hash
(nodes > 6) is a hash of version v of the package, else 0; best = max over versions; row = -1.
Also writes the package databases (db/<pkg>.json) and timing (build.json).

  .venv/bin/python detection-methods/debun/version-detection/pog_cache.py debun|top-50
"""
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pog_lib import DATASETS, HERE, MIN_NODES, bundle_pogs, package_db, simcache  # noqa: E402

ds = sys.argv[1]
cfg = DATASETS[ds]
out = HERE / ds / "match" / f"simcache-{cfg['pkg_prefix']}"
out.mkdir(parents=True, exist_ok=True)
files = sorted(cfg["truth"].glob("*.npz"))
by_pkg = defaultdict(list)
vers_of = {}
for f in files:
    d = simcache.load(f)
    for p, x in d["packages"].items():
        by_pkg[p].append(f.stem)
        vers_of.setdefault(p, x["versions"])
        assert vers_of[p] == x["versions"], p

t0 = time.time()
dbs, db_s = {}, {}
for p in sorted(by_pkg):
    t = time.time()
    dbs[p] = package_db(ds, p, vers_of[p])
    db_s[p] = round(time.time() - t, 1)
    print(f"db {p}: {len(dbs[p]['hv']):,} hashes, {len(vers_of[p])} versions ({db_s[p]} s)", flush=True)
t_db = time.time() - t0

t1 = time.time()
stats = {"units": 0, "with_hash": 0, "matched": 0}
for f in files:
    d = simcache.load(f)
    pogs = bundle_pogs(ds, f.stem)
    arrays = {k: d[k] for k in ("unit_id", "kind", "ntok", "truth_pkg", "truth_ver")}
    names = list(d["packages"])
    arrays["packages"] = np.asarray(names)
    hq = [pogs.get(str(u), (None, 0)) for u in d["unit_id"]]
    ok = np.array([h is not None and n > MIN_NODES for h, n in hq])
    stats["units"] += len(hq)
    stats["with_hash"] += int(ok.sum())
    anym = np.zeros(len(hq), bool)
    for j, p in enumerate(names):
        db, nv = dbs[p], len(d["packages"][p]["versions"])
        M = np.zeros((len(hq), nv), np.float16)
        for q, (h, n) in enumerate(hq):
            if ok[q] and h in db["hv"]:
                M[q, db["hv"][h]] = 1
        anym |= M.max(1) > 0 if nv else False
        arrays |= {f"M_{j}": M, f"best_{j}": (M.max(1) if nv else np.zeros(len(hq))).astype(np.float16),
                   f"row_{j}": np.full(len(hq), -1, np.int32), f"versions_{j}": np.asarray(d["packages"][p]["versions"])}
    stats["matched"] += int(anym.sum())
    meta = dict(d["meta"], index="debun-pog")
    arrays["meta"] = np.asarray(json.dumps(meta))
    np.savez(out / f"{f.stem}.npz", **arrays)
t_cache = time.time() - t1
db_bytes = sum(f.stat().st_size for f in (HERE / ds / "db").glob("*.json"))
info = {"bundles": len(files), "packages": len(dbs), "db_hashes": sum(len(x["hv"]) for x in dbs.values()),
        "db_bytes": db_bytes, "db_build_s": round(t_db, 1), "cache_build_s": round(t_cache, 1), **stats}
(HERE / ds / "build.json").write_text(json.dumps(info, indent=1))
print(json.dumps(info))

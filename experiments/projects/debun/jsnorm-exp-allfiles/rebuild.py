"""Experimental JSNorm with ALL-FILES units on DEBUN: a new similarity cache (simcache format) for every bundle.
Bundle side: projects/debun/jsnorm-exp (bundle units through Aletheia's swc settings, then jsnorm). Index side:
units-min/ here (every .js/.mjs/.cjs file of each indexed version, swc with Aletheia's settings) -> jsnorm. Matching as
textcache.py: one entry per distinct (kind, normalised text) with merged versions, exact match + top-30 3-gram
candidates, Dice similarity; M[q, v] = best similarity of bundle unit q to a unit of version v. The bundles, their
units, ground truth and version lists are those of the existing cache; only M / best / row are recomputed.
  python projects/debun/jsnorm-exp-allfiles/rebuild.py [pkg,pkg,...]
Without a list: every package that has units-min (a package without them keeps its current similarities). With a list:
only those packages are (re)matched, on top of the cache already written here (to add a package later)."""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; R = H.parents[2]
sys.path.insert(0, str(R / "embed-detect"))
sys.path.insert(0, str(R / "jsnorm"))
import textcache as T
from match import KIND_ID
BASE = H.parent / "jsnorm-exp"
src_cache = BASE / "match" / "simcache-units"; dst_cache = H / "match" / "simcache-units"
dst_cache.mkdir(parents=True, exist_ok=True); (H / "norm").mkdir(exist_ok=True)
for name in ("_index", "lineage-units.json"):          # what eval_aletheia may read besides the cache
    link = H / "match" / name
    if not link.exists() and (BASE / "match" / name).exists(): link.symlink_to((BASE / "match" / name).resolve())
for f in (BASE / "match").glob("spec-inv-df-*.npy"):
    if not (H / "match" / f.name).exists(): (H / "match" / f.name).symlink_to(f.resolve())

bundles = {f.stem: dict(np.load(dst_cache / f.name if (dst_cache / f.name).exists() else f)) for f in sorted(src_cache.glob("*.npz"))}
done_f = dst_cache / "rebuilt.json"; done = set(json.loads(done_f.read_text())) if done_f.exists() else set()
only = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
norms = {b: T.read_norm(BASE / "_work" / "norm-bundles" / f"{b}.norm.jsonl") for b in bundles}
pairs = {}
for b, z in bundles.items():
    for j, p in enumerate(str(x) for x in z["packages"]):
        pairs.setdefault(p, []).append((b, j))
t0 = time.time()
for pkg in sorted(pairs, key=lambda p: -len(pairs[p])):
    stem = pkg.replace("/", "+"); src = H / "units-min" / f"{stem}.units.jsonl"; nf = H / "norm" / f"{stem}.norm.jsonl"
    if (only is not None and pkg not in only) or not src.exists():
        print(f"{pkg}: skipped ({'not asked' if only is not None and pkg not in only else 'no units-min yet: keeps its current similarities'})", flush=True); continue
    if not nf.exists():
        with open(src, "rb") as fi, open(nf.with_suffix(".tmp"), "wb") as fo:
            subprocess.run([str(T.NODE), str(R / "jsnorm/jsnorm.mjs")], stdin=fi, stdout=fo, check=True)
        os.replace(nf.with_suffix(".tmp"), nf)
    norm = T.read_norm(nf); ent = {}
    for line in open(src, "rb"):
        if line.strip():
            r = json.loads(line); ent.setdefault((KIND_ID[r["kind"]], norm[r["id"]]), set()).update(r["versions"])
    keys = list(ent); vl = [ent[k] for k in keys]; del norm
    pt = T.PackageText(np.arange(len(keys)), np.array([k for k, _ in keys], np.int8), [n for _, n in keys], 1)
    for b, j in pairs[pkg]:
        z = bundles[b]; vpos = {str(v): i for i, v in enumerate(z[f"versions_{j}"])}
        M = np.zeros((len(z["unit_id"]), len(vpos)), np.float32); best = np.zeros(len(z["unit_id"]), np.float32)
        row = np.full(len(z["unit_id"]), -1, np.int32)
        for q, (uid, k) in enumerate(zip(z["unit_id"], z["kind"])):
            t = norms[b].get(str(uid))
            if t is None: continue
            for i, s in pt.match(int(k), t, 30):
                if s > best[q]: best[q], row[q] = s, i
                cols = [vpos[v] for v in vl[i] if v in vpos]
                if cols: M[q, cols] = np.maximum(M[q, cols], s)
        z[f"M_{j}"], z[f"best_{j}"], z[f"row_{j}"] = M.astype(np.float16), best.astype(np.float16), row
    done.add(pkg)
    print(f"{pkg}: {len(keys)} entries, {len(pairs[pkg])} bundles ({(time.time() - t0) / 60:.1f} min)", flush=True)
for b, z in bundles.items():
    np.savez_compressed(dst_cache / f"{b}.npz", **z)
done_f.write_text(json.dumps(sorted(done)))
(dst_cache / "cache.json").write_text(json.dumps({"similarity": "Dice of token 3-gram sets of jsnorm-normalised texts "
    "(same kind); index units from ALL files, both sides through Aletheia's swc settings", "topk": 30, "bundles": sorted(bundles), "rebuilt_packages": sorted(done)}, indent=1))
print("done", len(bundles), "bundles")

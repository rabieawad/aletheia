"""DEBUN adapted to version detection: property-order-graph (POG) fingerprints of our function units, matched
exactly between bundle and package, written in the similarity-cache format so the same evaluation (Aletheia's own
scoring, matched database) runs on it.

Per dataset:
  1 POG fingerprint (pog_units.mjs: DEBUN's own code) of every package unit and bundle unit (kind function)
  2 per package: fingerprint -> versions that contain it; DEBUN keeps only graphs with more than 6 nodes
  3 per bundle and given package (the bundle's ground-truth packages, as Aletheia's no-compartments setting):
      M[q, v]  = 1 if bundle unit q's fingerprint occurs in version v (0 otherwise; DEBUN's web blacklist and
                 graphs of <= 6 nodes never match), best[q] = max over versions, row = -1
      hashcnt  = per version, its number of distinct fingerprints (> 6 nodes)          (DEBUN's denominator)
      matched  = per version, the number of distinct bundle fingerprints it contains    (DEBUN's numerator)
     The units, kinds, token counts and ground truth are those of the instance definition (--truth: debun/indexes/<ds>/instances/, a copy of JSNorm's cache), and so are
     the versions of each package, so every method is scored on the same instances.

  python detection-methods/debun-graphs/debun-exact-graphs/detect.py --name debun-exp --truth detection-methods/debun-graphs/indexes/debun/instances/exp \
     --pkg-units dataset/debun/units-exp/packages --bundle-units dataset/debun/units-exp/bundles
Output: detection-methods/debun-graphs/runs/<name>/match/simcache-units/<bundle>.npz, pog/ (fingerprints), README.md
"""
import argparse
import ast
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parent   # our code (detection-methods/debun-graphs/debun-exact-graphs/)
METHOD = CODE.parent   # the method folder (detection-methods/debun-graphs/): debun-original-code/, indexes/, runs/
R = CODE.parents[2]
HERE = METHOD / "runs"   # one folder per run (detection-methods/debun-graphs/runs/<name>/)
sys.path.insert(0, str(CODE / "match-and-score"))
import simcache  # noqa: E402
from versions import vkey  # noqa: E402

NODE = R / ".deps/node/bin/node"
MIN_NODES = 6           # DEBUN: only graphs with more than 6 nodes are fingerprints
BLACKLIST = METHOD / "debun-original-code/debun/src/data/blacklist.json"


def pog_file(src: Path, dst: Path):
    if dst.exists():
        return
    env = dict(os.environ, NODE_PATH=str(CODE / "install/node_modules"), NODE_NO_WARNINGS="1")
    with open(src, "rb") as fi, open(str(dst) + ".tmp", "wb") as fo:
        subprocess.run(["nice", str(NODE), str(CODE / "helpers/pog_units.mjs")], stdin=fi, stdout=fo, env=env, check=True)
    os.replace(str(dst) + ".tmp", dst)


def read_pog(path: Path) -> dict:
    out = {}
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        if r["hash"] and r["nodes"] > MIN_NODES:
            out[r["id"]] = r["hash"]
    return out


def as_list(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--truth", type=Path, required=True, help="the dataset's JSNorm cache folder (simcache format)")
    ap.add_argument("--pkg-units", type=Path, required=True)
    ap.add_argument("--bundle-units", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--no-blacklist", action="store_true")
    a = ap.parse_args()
    out = HERE / a.name
    cache = out / "match" / "simcache-units"
    pogd = out / "pog"
    for d in (cache, pogd / "packages", pogd / "bundles"):
        d.mkdir(parents=True, exist_ok=True)
    black = set()
    if not a.no_blacklist:
        for hs in json.loads(BLACKLIST.read_text()).values():
            black.update(hs)
    t0 = time.time()

    truths = sorted(a.truth.glob("*.npz"))
    pkgs = sorted({p for f in truths for p in simcache.load(f)["packages"]})
    stems = {p: p.replace("/", "+") for p in pkgs}
    jobs = [(a.pkg_units / f"{s}.units.jsonl", pogd / "packages" / f"{s}.pog.jsonl") for s in stems.values()
            if (a.pkg_units / f"{s}.units.jsonl").exists()]
    jobs += [(a.bundle_units / f"{f.stem}.bundle.jsonl", pogd / "bundles" / f"{f.stem}.pog.jsonl") for f in truths
             if (a.bundle_units / f"{f.stem}.bundle.jsonl").exists()]
    t1 = time.time()
    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(lambda j: pog_file(*j), jobs))
    t_pog = time.time() - t1
    print(f"fingerprints: {len(jobs)} files ({t_pog:.0f} s)", flush=True)

    # per package: fingerprint -> set of versions; per version: number of distinct fingerprints
    db, hashcnt = {}, {}
    t1 = time.time()
    for p, s in stems.items():
        pf = pogd / "packages" / f"{s}.pog.jsonl"
        if not pf.exists():
            continue
        h = read_pog(pf)
        m, cnt = {}, {}
        for line in open(a.pkg_units / f"{s}.units.jsonl", encoding="utf-8"):
            r = json.loads(line)
            fp = h.get(r["id"])
            if fp is None:
                continue
            vs = m.setdefault(fp, set())
            for v in as_list(r["versions"]):
                if v not in vs:
                    vs.add(v)
                    cnt[v] = cnt.get(v, 0) + 1
        db[p], hashcnt[p] = m, cnt
    t_db = time.time() - t1
    print(f"database: {len(db)} packages, {sum(len(m) for m in db.values()):,} distinct fingerprints ({t_db:.0f} s)", flush=True)

    # DEBUN's unique fingerprints (lib-scorer.ts determineType): in ONE package only; type 3 (version-unique) = one
    # version, type 2 (library-unique) = one contiguous range of the package's sorted versions
    owners = {}
    for p, m in db.items():
        for fp in m:
            owners[fp] = owners.get(fp, 0) + 1
    vorder = {p: {v: i for i, v in enumerate(sorted({v for vs in m.values() for v in vs}, key=vkey))} for p, m in db.items()}

    def utype(p, fp):
        if owners.get(fp, 0) != 1:
            return 1
        ix = sorted(vorder[p][v] for v in db[p][fp])
        if ix[-1] - ix[0] + 1 != len(ix):
            return 1
        return 3 if len(ix) == 1 else 2

    t1 = time.time()
    n_b = 0
    for f in truths:
        d = simcache.load(f)
        bf = pogd / "bundles" / f"{f.stem}.pog.jsonl"
        bh = read_pog(bf) if bf.exists() else {}
        hq = [bh.get(str(u)) for u in d["unit_id"]]
        hq = [None if (x is None or x in black) else x for x in hq]
        given = [p for p in d["packages"] if p in db]
        arrays = {k: d[k] for k in ("unit_id", "kind", "ntok", "truth_pkg", "truth_ver")}
        arrays["packages"] = np.asarray(given)
        bset = {x for x in hq if x}
        for j, p in enumerate(given):
            vers = d["packages"][p]["versions"]
            vpos = {v: i for i, v in enumerate(vers)}
            M = np.zeros((len(hq), len(vers)), np.float16)
            for q, x in enumerate(hq):
                if x and x in db[p]:
                    cols = [vpos[v] for v in db[p][x] if v in vpos]
                    M[q, cols] = 1
            matched = np.zeros(len(vers), np.int32)
            t3, t2 = np.zeros(len(vers), np.int32), np.zeros(len(vers), np.int32)
            for x in bset & db[p].keys():
                ty = utype(p, x)
                for v in db[p][x]:
                    if v in vpos:
                        matched[vpos[v]] += 1
                        if ty == 3:
                            t3[vpos[v]] += 1
                        elif ty == 2:
                            t2[vpos[v]] += 1
            arrays |= {f"M_{j}": M, f"best_{j}": M.max(1) if len(vers) else np.zeros(len(hq), np.float16),
                       f"row_{j}": np.full(len(hq), -1, np.int32), f"versions_{j}": np.asarray(vers),
                       f"hashcnt_{j}": np.asarray([hashcnt[p].get(v, 0) for v in vers], np.int32),
                       f"matched_{j}": matched, f"type3_{j}": t3, f"type2_{j}": t2}
        meta = dict(d["meta"], method="debun-pog", fingerprinted=int(sum(1 for x in hq if x)),
                    blacklist=not a.no_blacklist)
        arrays["meta"] = np.asarray(json.dumps(meta))
        np.savez(cache / f"{f.stem}.npz", **arrays)
        n_b += 1
    t_match = time.time() - t1
    timing = {"fingerprint_s": round(t_pog), "database_s": round(t_db), "match_s": round(t_match), "bundles": n_b}
    (out / "timing.json").write_text(json.dumps(timing))
    (out / "README.md").write_text(f"""# DEBUN (property-order graphs) adapted to version detection: {a.name}

Built {time.strftime('%Y-%m-%d')} by `detection-methods/debun-graphs/debun-exact-graphs/detect.py`.
Package units `{a.pkg_units}`, bundle units `{a.bundle_units}`, units / truth / versions from `{a.truth}`.
Fingerprints: DEBUN's own code (ku-plrg/debun, dist/), graphs with more than {MIN_NODES} nodes; web blacklist
{'off' if a.no_blacklist else 'on (DEBUN blacklist.json)'}. Timing: {json.dumps(timing)}.
""")
    print(f"done: {n_b} bundles; {json.dumps(timing)}")


if __name__ == "__main__":
    main()

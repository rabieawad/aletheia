"""Graph similarity cache: JSNorm's pipeline (detection-methods/jsnorm/run-jsnorm/detect.py) with GRAPH similarity instead of text similarity.

  1 graphs      DEBUN's property-order graph of every package and bundle function unit (pog_wl.mjs: DEBUN's own code),
                and its Weisfeiler-Lehman (WL) subtree features (3 rounds; label counts)
  2 similarity  the normalised WL subtree kernel (Shervashidze et al. 2011): cosine of the two WL count vectors
                (1 = same graph). Only graphs with more than 6 nodes (DEBUN). Candidates per bundle unit, as JSNorm:
                the package entry with the identical graph, plus the --topk entries sharing the most WL labels
                (labels held by more than MAX_DF entries are not used to FIND candidates)
  3 cache       per bundle and given package: M[q, v] = best similarity of unit q to a graph of version v, best[q],
                row = -1; units, kinds, token counts, truth and versions from the instance definition (--truth: a copy of JSNorm's cache),
                so every method is scored on the same instances (evaluate.py --detectors intersection --tau ...)

Package entries = distinct graphs; an entry's versions = all versions with a unit of that graph.

  python detection-methods/debun-graphs/debun-graph-similarity/detect.py --name debun-wl --truth detection-methods/debun-graphs/indexes/debun/instances/exp \
     --pkg-units dataset/debun/units-exp/packages --bundle-units dataset/debun/units-exp/bundles
"""
import argparse
import ast
import json
import os
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parent   # our code (detection-methods/debun-graphs/debun-graph-similarity/)
METHOD = CODE.parent   # the method folder (detection-methods/debun-graphs/): debun-original-code/, indexes/, runs/
R = CODE.parents[2]
HERE = METHOD / "runs"   # one folder per run (detection-methods/debun-graphs/runs/<name>/)
sys.path.insert(0, str(CODE / "match-and-score"))
import simcache  # noqa: E402

NODE = R / ".deps/node/bin/node"
MIN_NODES = 6
MAX_DF = 2000
BLACKLIST = METHOD / "debun-original-code/debun/src/data/blacklist.json"
G = {}


def wl_file(src: Path, dst: Path):
    if dst.exists():
        return
    env = dict(os.environ, NODE_PATH=str(CODE / "install/node_modules"), NODE_NO_WARNINGS="1")
    with open(src, "rb") as fi, open(str(dst) + ".tmp", "wb") as fo:
        subprocess.run(["nice", str(NODE), str(CODE / "helpers/pog_wl.mjs")], stdin=fi, stdout=fo, env=env, check=True)
    os.replace(str(dst) + ".tmp", dst)


def read_wl(path: Path):
    """({unit id: graph hash} for graphs > 6 nodes, {graph hash: (labels, counts)})"""
    hid, feats = {}, {}
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        if r["hash"] and r["nodes"] > MIN_NODES:
            hid[r["id"]] = r["hash"]
            if "wl" in r and r["hash"] not in feats:
                feats[r["hash"]] = np.unique(np.asarray(r["wl"], np.uint32), return_counts=True)
    return hid, feats


def as_list(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


class PackageGraphs:
    """One package's distinct graphs: WL count vectors (CSR, L2-normalised), an exact-hash lookup, an inverted index."""

    def __init__(self, hashes: list, feats: dict):
        self.pos = {h: i for i, h in enumerate(hashes)}
        lab = [feats[h][0] for h in hashes]
        cnt = [feats[h][1].astype(np.float32) for h in hashes]
        self.ptr = np.zeros(len(hashes) + 1, np.int64)
        self.ptr[1:] = np.cumsum([len(x) for x in lab])
        self.lab = np.concatenate(lab) if lab else np.zeros(0, np.uint32)
        w = np.concatenate(cnt) if cnt else np.zeros(0, np.float32)
        norm = np.sqrt(np.add.reduceat(w * w, self.ptr[:-1])) if len(w) else np.zeros(0)
        self.w = w / np.repeat(norm, np.diff(self.ptr)) if len(w) else w
        local = np.repeat(np.arange(len(hashes), dtype=np.uint32), np.diff(self.ptr))
        packed = (self.lab.astype(np.uint64) << np.uint64(32)) | local.astype(np.uint64)
        packed.sort()
        self.post = (packed & np.uint64((1 << 32) - 1)).astype(np.int32)
        self.uh, self.ustart, self.ucnt = np.unique((packed >> np.uint64(32)).astype(np.uint32),
                                                    return_index=True, return_counts=True)

    def match(self, h, labels, counts, topk):
        """[(entry, cosine)] for one bundle graph."""
        cand = set()
        if h in self.pos:
            cand.add(self.pos[h])
        i = np.searchsorted(self.uh, labels)
        ok = i < len(self.uh)
        i = i[ok][self.uh[i[ok]] == labels[ok]]
        i = i[self.ucnt[i] <= MAX_DF]
        if len(i):
            u, c = np.unique(np.concatenate([self.post[s:s + n] for s, n in zip(self.ustart[i], self.ucnt[i])]),
                             return_counts=True)
            if len(u) > topk:
                u = u[np.argpartition(-c, topk)[:topk]]
            cand.update(u.tolist())
        qw = counts.astype(np.float32)
        qw /= np.sqrt((qw * qw).sum())
        out = []
        for e in cand:
            a, b = self.ptr[e], self.ptr[e + 1]
            _, ia, ib = np.intersect1d(labels, self.lab[a:b], assume_unique=True, return_indices=True)
            out.append((e, float(min(1.0, (qw[ia] * self.w[a:b][ib]).sum()))))
        return out


def package_job(p: str):
    a, out = G["args"], G["out"]
    t0 = time.time()
    s = p.replace("/", "+")
    hid, feats = read_wl(out / "wl" / "packages" / f"{s}.wl.jsonl")
    vers_of = defaultdict(set)
    for line in open(a.pkg_units / f"{s}.units.jsonl", encoding="utf-8"):
        r = json.loads(line)
        h = hid.get(r["id"])
        if h is not None:
            vers_of[h].update(as_list(r["versions"]))
    hashes = [h for h in vers_of if h in feats and h not in G["black"]]
    pg = PackageGraphs(hashes, feats)
    del feats
    n = 0
    for stem, vers in G["pairs"][p]:
        dst = out / "partial" / f"{stem}__{s}.npz"
        if dst.exists():
            continue
        vpos = {v: i for i, v in enumerate(vers)}
        ecol = [np.asarray([vpos[v] for v in vers_of[h] if v in vpos], np.int64) for h in hashes]
        units, bh, bf = G["bundles"][stem]
        M = np.zeros((len(units), len(vers)), np.float32)
        for q, u in enumerate(units):
            h = bh.get(u)
            if h is None or h in G["black"] or h not in bf:
                continue
            for e, sim in pg.match(h, *bf[h], a.topk):
                c = ecol[e]
                M[q, c] = np.maximum(M[q, c], sim)
        tmp = dst.with_suffix(".tmp.npz")
        np.savez_compressed(tmp, M=M.astype(np.float16))
        os.replace(tmp, dst)
        n += 1
    return f"{p}: {len(hashes)} graphs, {n} bundles, {time.time() - t0:.0f} s"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--truth", type=Path, required=True)
    ap.add_argument("--pkg-units", type=Path, required=True)
    ap.add_argument("--bundle-units", type=Path, required=True)
    ap.add_argument("--wl-packages", type=Path, help="reuse the package WL files of another run (same packages)")
    ap.add_argument("--topk", type=int, default=30)
    ap.add_argument("--jobs", type=int, default=3)
    a = ap.parse_args()
    out = HERE / a.name
    cache = out / "match" / "simcache-units"
    for d in (cache, out / "wl" / "bundles", out / "partial"):
        d.mkdir(parents=True, exist_ok=True)
    if a.wl_packages and not (out / "wl" / "packages").exists():
        (out / "wl" / "packages").symlink_to(a.wl_packages.resolve())
    (out / "wl" / "packages").mkdir(exist_ok=True)
    black = set()
    for hs in json.loads(BLACKLIST.read_text()).values():
        black.update(hs)
    truths = sorted(a.truth.glob("*.npz"))
    tl = {f.stem: simcache.load(f) for f in truths}
    pkgs = sorted({p for d in tl.values() for p in d["packages"]
                   if (a.pkg_units / f"{p.replace('/', '+')}.units.jsonl").exists()})

    t0 = time.time()
    jobs = [(a.pkg_units / f"{p.replace('/', '+')}.units.jsonl", out / "wl" / "packages" / f"{p.replace('/', '+')}.wl.jsonl")
            for p in pkgs]
    jobs += [(a.bundle_units / f"{s}.bundle.jsonl", out / "wl" / "bundles" / f"{s}.wl.jsonl") for s in tl
             if (a.bundle_units / f"{s}.bundle.jsonl").exists()]
    with ThreadPoolExecutor(a.jobs) as ex:
        list(ex.map(lambda j: wl_file(*j), jobs))
    t_wl = time.time() - t0
    print(f"graphs + WL: {len(jobs)} files ({t_wl:.0f} s)", flush=True)

    t1 = time.time()
    bundles, pairs = {}, defaultdict(list)
    for s, d in tl.items():
        bf = out / "wl" / "bundles" / f"{s}.wl.jsonl"
        bh, feats = read_wl(bf) if bf.exists() else ({}, {})
        bundles[s] = ([str(u) for u in d["unit_id"]], bh, feats)
        for p in d["packages"]:
            if p in pkgs:
                pairs[p].append((s, d["packages"][p]["versions"]))
    G.update(args=a, out=out, black=black, bundles=bundles, pairs=pairs)
    order = sorted(pairs, key=lambda p: -(a.pkg_units / f"{p.replace('/', '+')}.units.jsonl").stat().st_size)
    with ProcessPoolExecutor(a.jobs) as ex:
        for i, msg in enumerate(ex.map(package_job, order), 1):
            print(f"{i}/{len(order)} {msg} ({(time.time() - t1) / 60:.1f} min)", flush=True)
    t_sim = time.time() - t1

    for s, d in tl.items():
        given = [p for p in d["packages"] if p in pkgs]
        arrays = {k: d[k] for k in ("unit_id", "kind", "ntok", "truth_pkg", "truth_ver")}
        arrays["packages"] = np.asarray(given)
        for j, p in enumerate(given):
            M = np.load(out / "partial" / f"{s}__{p.replace('/', '+')}.npz")["M"]
            vers = d["packages"][p]["versions"]
            arrays |= {f"M_{j}": M, f"best_{j}": M.max(1) if len(vers) else np.zeros(len(M), np.float16),
                       f"row_{j}": np.full(len(M), -1, np.int32), f"versions_{j}": np.asarray(vers)}
        arrays["meta"] = np.asarray(json.dumps(dict(d["meta"], method="debun-pog-wl")))
        np.savez(cache / f"{s}.npz", **arrays)
    timing = {"graphs_wl_s": round(t_wl), "similarity_s": round(t_sim), "bundles": len(tl)}
    (out / "timing.json").write_text(json.dumps(timing))
    (out / "README.md").write_text(f"""# DEBUN graphs + Weisfeiler-Lehman similarity: {a.name}

Built {time.strftime('%Y-%m-%d')} by `detection-methods/debun-graphs/debun-graph-similarity/detect.py` (normalised WL subtree kernel, 3 rounds,
graphs > {MIN_NODES} nodes, DEBUN web blacklist, top-{a.topk} candidates). Package units `{a.pkg_units}`, bundle units
`{a.bundle_units}`, truth / versions `{a.truth}`. Timing: {json.dumps(timing)}.
""")
    print(f"done: {len(tl)} bundles; {json.dumps(timing)}")


if __name__ == "__main__":
    main()

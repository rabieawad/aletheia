"""JSNorm text matching: the similarity cache of simcache.py, but with TEXT similarity of normalised units instead of
embedding similarity. Everything downstream (versions.py chooses the versions, eval_aletheia.py scores them with
Aletheia's own evaluation) runs on it unchanged.

  1 normalise   every package unit and bundle unit with jsnorm.mjs (both sides to the same shape: canonical local
                names, literals, operators; see jsnorm.mjs)
  2 similarity  Dice coefficient of the token 3-gram sets of the two normalised texts (1 = same normalised text),
                only between units of the same kind. Candidates per bundle unit: the package units with the identical
                normalised text, plus the --topk package units sharing the most 3-grams (found through every
                --sample-th 3-gram; the similarity itself always uses all 3-grams)
  3 cache       per bundle and given package: M[q, v] = best similarity of unit q to a unit of version v, best[q],
                row[q] (the index row of the best unit), in simcache's file format, same units and versions
  4 lineage     match/lineage-<prefix>.json: for each best-matching row, the versions of its function lineage
                (package units with the same kind and structural name, e.g. "jQuery.fn.load")

The embedding run gives the index (rows = package units, their versions) and the bundle list / ground truth (its
simcache); nothing of it is changed. Unit texts: the run's input archives, or (when those hold only text ids,
"textCached") the local unit folders given with --pkg-units / --bundle-units. Work is done package by package, so a
package with millions of units fits in memory. Output goes to a new root (--out); its match/_index links to the
embedding index.

  python detection-methods/jsnorm/run-jsnorm/detect.py --emb-root <embedding run with the unit list> --out detection-methods/jsnorm/runs/debun-plain
  python detection-methods/jsnorm/run-jsnorm/detect.py --emb-root hpc_results/embed_runs_af --out detection-methods/jsnorm/runs/top-50 \
      --pkg-prefix units-complete --bundle-prefix bundle-units-complete \
      --pkg-units dataset/top-50/units/after-min/packages \
      --bundle-units dataset/top-50/units-bundles-aletheia
  python detection-methods/jsnorm/run-jsnorm/match-and-score/eval_aletheia.py --root <out> --aletheia <Aletheia bundles> --pkg-prefix <prefix> --matched ...
"""
from __future__ import annotations

import argparse
import json
import logging
import multiprocessing as mp
import os
import subprocess
import sys
import tarfile
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / ".deps").is_dir())   # repository root (the project's node)
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "match-and-score" if (HERE / "match-and-score").is_dir() else HERE))   # simcache.py, unit_index.py (own copy)
import simcache  # noqa: E402
from unit_index import KIND_ID  # noqa: E402

log = logging.getLogger("textcache")
NODE = REPO / ".deps/node/bin/node"
N = 3            # n-gram length (tokens)
MAX_DF = 2000    # sampled 3-grams held by more package units are not used to FIND candidates
MASK = (1 << 32) - 1


def grams(kind: int, norm: str) -> np.ndarray:
    """Sorted unique 32-bit hashes of the token 3-grams (the kind is part of every hash: kinds never match)."""
    t = norm.split(" ")
    if len(t) < N:
        g = {hash((kind, norm)) & MASK}
    else:
        g = {hash((kind, t[i], t[i + 1], t[i + 2])) & MASK for i in range(len(t) - N + 1)}
    return np.fromiter(sorted(g), np.uint32, len(g))


def run_jsnorm(src: Path, dst: Path) -> None:
    if dst.exists():
        return
    tmp = dst.with_suffix(".tmp")
    with open(src, "rb") as fi, open(tmp, "wb") as fo:
        subprocess.run([str(NODE), str(HERE / "jsnorm.mjs")], stdin=fi, stdout=fo, check=True)
    os.replace(tmp, dst)


def read_norm(path: Path, want: set | None = None) -> dict[str, str]:
    out = {}
    with open(path, "rb") as fh:
        for line in fh:          # binary lines: only "\n" separates records (texts may hold U+2028)
            if line.strip():
                r = json.loads(line)
                if want is None or r["id"] in want:
                    out[r["id"]] = r["norm"]
    return out


class PackageText:
    """One package's rows: their 3-gram sets (CSR), an exact-text lookup and an inverted index of sampled 3-grams."""

    def __init__(self, rows: np.ndarray, kinds: np.ndarray, norms: list[str], sample: int):
        self.rows = rows
        sets = [grams(int(k), n) for k, n in zip(kinds, norms)]
        self.ptr = np.zeros(len(sets) + 1, np.int64)
        self.ptr[1:] = np.cumsum([len(s) for s in sets])
        self.g = np.concatenate(sets) if sets else np.zeros(0, np.uint32)
        del sets
        self.size = np.diff(self.ptr).astype(np.float32)
        eh = np.fromiter((hash((int(k), n)) for k, n in zip(kinds, norms)), np.int64, len(norms))
        self.eorder = np.argsort(eh, kind="stable")
        self.eh = eh[self.eorder]
        local = np.repeat(np.arange(len(rows), dtype=np.uint32), np.diff(self.ptr))
        keep = (self.g % sample) == 0
        packed = (self.g[keep].astype(np.uint64) << np.uint64(32)) | local[keep].astype(np.uint64)
        del local, keep
        packed.sort()
        h = (packed >> np.uint64(32)).astype(np.uint32)
        self.post = (packed & np.uint64(MASK)).astype(np.int32)
        del packed
        self.uh, self.ustart, cnt = np.unique(h, return_index=True, return_counts=True)
        self.ucnt = cnt
        self.sample = sample

    def match(self, kind: int, norm: str, topk: int) -> list[tuple[int, float]]:
        """[(local row, Dice similarity)] for one normalised bundle unit."""
        q = grams(kind, norm)
        e = hash((kind, norm))
        a, b = np.searchsorted(self.eh, [e, e + 1])
        cand = set(self.eorder[a:b].tolist())
        qs = q[(q % self.sample) == 0]
        if len(qs):
            i = np.searchsorted(self.uh, qs)
            ok = i < len(self.uh)
            i, qv = i[ok], qs[ok]
            i = i[self.uh[i] == qv]
            i = i[self.ucnt[i] <= MAX_DF]
            if len(i):
                ps = np.concatenate([self.post[s:s + c] for s, c in zip(self.ustart[i], self.ucnt[i])])
                u, c = np.unique(ps, return_counts=True)
                if len(u) > topk:
                    est = c / (len(qs) + self.size[u] / self.sample)
                    u = u[np.argpartition(-est, topk)[:topk]]
                cand.update(u.tolist())
        out = []
        for r in cand:
            o = self.g[self.ptr[r]:self.ptr[r + 1]]
            inter = np.intersect1d(q, o, assume_unique=True).size
            out.append((r, 2 * inter / (len(q) + len(o))))
        return out


def build_base(bid: str, jsonl: Path, normf: Path, index, dst: Path) -> None:
    """For bundles without an embedding cache: the cache's per-unit arrays from the bundle's units file and summary
    (ntok = number of jsnorm tokens; the embedding cache has the model's token count instead)."""
    ntok = {}
    with open(normf, "rb") as fh:
        for line in fh:
            if line.strip():
                r = json.loads(line)
                ntok[r["id"]] = r["ntok"]
    ids, kind, nt, tp, tv = [], [], [], [], []
    with open(jsonl, "rb") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            if r["kind"] not in KIND_ID:
                continue
            src = r.get("source") or {}
            ids.append(r["id"]); kind.append(KIND_ID[r["kind"]]); nt.append(ntok[r["id"]])
            tp.append(src.get("package") or ""); tv.append(src.get("version") or "")
    summ = jsonl.with_name(jsonl.name[:-len(".bundle.jsonl")] + ".summary.json")
    truth = {}
    for gt in (json.loads(summ.read_text()).get("groundTruth", []) if summ.exists() else []):
        i = gt.rfind("@")
        if i > 0:
            truth[gt[:i]] = gt[i + 1:]
    given = sorted(p for p in truth if p in index.pkg_of)
    arrays = {"unit_id": np.asarray(ids), "kind": np.asarray(kind, np.int8), "ntok": np.asarray(nt, np.int32),
              "truth_pkg": np.asarray(tp), "truth_ver": np.asarray(tv), "packages": np.asarray(given)}
    for j, name in enumerate(given):
        p = index.pkg_of[name]
        v0 = int(index.pkg_ver_start[p])
        arrays[f"versions_{j}"] = np.asarray(index.versions[v0:v0 + index.n_versions(p)])
    arrays["meta"] = np.asarray(json.dumps({"bundle": bid, "truth": truth, "index": str(index.dir),
                                            "not_indexed": sorted(p for p in truth if p not in index.pkg_of)}))
    np.savez_compressed(dst, **arrays)


G = {}   # per worker (forked): index, folders, pairs


def package_job(name: str) -> str:
    index, work, pairs, a = G["index"], G["work"], G["pairs"], G["args"]
    t0 = time.time()
    p = index.pkg_of[name]
    rows = index.rows_of_package(p)
    ids = [str(x) for x in index.row_id[rows]]
    stem = name.replace("/", "+")
    norm = read_norm(work / "norm-units" / f"{stem}.norm.jsonl", set(ids))
    miss = [i for i in ids if i not in norm]
    if miss:
        raise SystemExit(f"{name}: {len(miss)} index units without text (e.g. {miss[0]})")
    v0, nv = int(index.pkg_ver_start[p]), index.n_versions(p)
    kinds, texts = index.row_kind[rows], [norm[i] for i in ids]
    del norm

    def vers(r):   # local version indices of index row r
        return index.ver_idx[index.ver_ptr[r]:index.ver_ptr[r + 1]].astype(np.int64) - v0

    if a.dedup:   # one entry per distinct (kind, normalised text); its versions = those of all its rows
        first, grp = {}, np.empty(len(rows), np.int64)
        for i, (k, t) in enumerate(zip(kinds, texts)):
            grp[i] = first.setdefault((int(k), t), len(first))
        rep = np.full(len(first), -1, np.int64)
        for i in range(len(rows) - 1, -1, -1):
            rep[grp[i]] = i            # the first row of each entry represents it (its row is reported)
        ev = [[] for _ in range(len(first))]
        for i, r in enumerate(rows):
            ev[grp[i]].append(vers(r))
        ent_vers = [np.unique(np.concatenate(x)) for x in ev]
        del ev, first, grp
        ent_rows, kinds, texts = rows[rep], kinds[rep], [texts[i] for i in rep]
    else:
        ent_rows, ent_vers = rows, None
    pt = PackageText(ent_rows, kinds, texts, a.sample if len(rows) > a.sample_above else 1)
    del texts
    best_rows = set()
    for bid, j in pairs[name]:
        dst = work / "partial" / f"{bid}__{j}.npz"
        if dst.exists():
            best_rows.update(int(r) for r in np.load(dst)["row"] if r >= 0)
            continue
        z = np.load(work / "emb" / f"{bid}.ids.npz")
        bids, bkind = [str(x) for x in z["unit_id"]], z["kind"]
        bn = read_norm(work / "norm-bundles" / f"{bid}.norm.jsonl")
        M = np.zeros((len(bids), nv), np.float32)
        best = np.zeros(len(bids), np.float32)
        row = np.full(len(bids), -1, np.int32)
        for q, (uid, k) in enumerate(zip(bids, bkind)):
            for i, s in pt.match(int(k), bn[uid], a.topk):
                r = int(pt.rows[i])
                if s > best[q]:
                    best[q], row[q] = s, r
                vv = ent_vers[i] if ent_vers is not None else vers(r)
                M[q, vv] = np.maximum(M[q, vv], s)
        tmp = dst.with_suffix(".tmp.npz")
        np.savez_compressed(tmp, M=M.astype(np.float16), best=best.astype(np.float16), row=row)
        os.replace(tmp, dst)
        best_rows.update(int(r) for r in row if r >= 0)
    # lineages of the best rows: package units with the same kind and structural name
    want = {str(index.row_id[r]): r for r in best_rows}
    by_key, key_of = defaultdict(set), {}
    with open(G["pkg_src"][stem], "rb") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("name"):
                k = (r["kind"], r["name"])
                by_key[k].update(r.get("versions") or [])
                if r["id"] in want:
                    key_of[want[r["id"]]] = k
    lin = {str(row): sorted(by_key[k]) for row, k in key_of.items()}
    (work / "lineage" / f"{stem}.json").write_text(json.dumps(lin))
    return f"{name}: {len(rows)} units ({len(ent_rows)} entries), {len(pairs[name])} bundles, {time.time() - t0:.0f} s"


def gather_sources(dirs, archives, suffix: str, dest: Path) -> dict[str, Path]:
    """{stem: path of <stem><suffix>.jsonl with texts}: from a local folder, else extracted from the archives."""
    out = {}
    if dirs:
        for f in Path(dirs).glob(f"*{suffix}.jsonl"):
            out[f.name[:-len(suffix + ".jsonl")]] = f
        return out
    dest.mkdir(parents=True, exist_ok=True)
    for arc in archives:
        with tarfile.open(arc) as tf:
            for m in tf.getmembers():
                if m.isfile() and m.name.endswith(suffix + ".jsonl"):
                    f = dest / Path(m.name).name
                    if not f.exists():
                        f.write_bytes(tf.extractfile(m).read())
                    out[f.name[:-len(suffix + ".jsonl")]] = f
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--emb-root", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--pkg-prefix", default="units")
    ap.add_argument("--bundle-prefix", default="bundle-units")
    ap.add_argument("--pkg-units", default="", help="folder of <pkg>.units.jsonl with texts (else: the archives)")
    ap.add_argument("--bundle-units", default="", help="folder of <bundle>.bundle.jsonl with texts")
    ap.add_argument("--new-bundles", default="", help="folder of <bundle>.bundle.jsonl + .summary.json of bundles that "
                    "have no embedding cache (e.g. rebuilt with other bundlers); their units and ground truth come "
                    "from there, ntok = jsnorm tokens")
    ap.add_argument("--topk", type=int, default=30)
    ap.add_argument("--sample", type=int, default=1, help="find candidates through every n-th 3-gram (memory)")
    ap.add_argument("--sample-above", type=int, default=500_000, help="--sample only for packages with more units")
    ap.add_argument("--dedup", action="store_true",
                    help="one entry per distinct normalised text of a package (versions merged) instead of one per unit")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s", datefmt="%H:%M:%S")
    er, out = a.emb_root.resolve(), a.out.resolve()
    emb_cache = er / "match" / f"simcache-{a.pkg_prefix}"
    idx = next(p for p in (er / "match" / "_index").iterdir() if f"_{a.pkg_prefix}_" in p.name)
    (out / "match" / "_index").mkdir(parents=True, exist_ok=True)
    link = out / "match" / "_index" / idx.name
    if not link.exists():
        link.symlink_to(idx)
    cache = out / "match" / f"simcache-{a.pkg_prefix}"
    work = out / "_work"
    for d in (cache, work / "norm-units", work / "norm-bundles", work / "partial", work / "lineage", work / "emb"):
        d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    index = simcache.Index(idx)

    psrc = gather_sources(a.pkg_units, sorted((er / "input").glob(f"{a.pkg_prefix}-part*.tgz")), ".units", work / "src-units")
    with ThreadPoolExecutor(min(4, max(1, (os.cpu_count() or 2) - 2))) as ex:
        if a.new_bundles:   # bundles without an embedding cache: their arrays come from their own units files
            bsrc = gather_sources(a.new_bundles, [], ".bundle", work / "src-bundles")
            bundles = sorted(bsrc)
            list(ex.map(lambda b: run_jsnorm(bsrc[b], work / "norm-bundles" / f"{b}.norm.jsonl"), bundles))
            base = work / "base"
            base.mkdir(exist_ok=True)
            for b in bundles:
                if not (base / f"{b}.npz").exists():
                    build_base(b, bsrc[b], work / "norm-bundles" / f"{b}.norm.jsonl", index, base / f"{b}.npz")
        else:
            base = emb_cache
            bundles = sorted(p.stem for p in emb_cache.glob("*.npz"))
            bsrc = gather_sources(a.bundle_units, sorted((er / "input").glob(f"{a.bundle_prefix}-part*.tgz")), ".bundle", work / "src-bundles")
        # the (bundle, package) pairs and each bundle's units
        pairs = defaultdict(list)
        for bid in bundles:
            z = np.load(base / f"{bid}.npz")
            f = work / "emb" / f"{bid}.ids.npz"
            if not f.exists():
                np.savez(f, unit_id=z["unit_id"], kind=z["kind"])
            for j, name in enumerate(str(x) for x in z["packages"]):
                pairs[name].append((bid, j))
        log.info("%d bundles, %d packages to match", len(bundles), len(pairs))
        todo = [(psrc[n.replace("/", "+")], work / "norm-units" / f"{n.replace('/', '+')}.norm.jsonl") for n in pairs]
        todo += [(bsrc[b], work / "norm-bundles" / f"{b}.norm.jsonl") for b in bundles]
        todo.sort(key=lambda x: -x[0].stat().st_size)
        list(ex.map(lambda x: run_jsnorm(*x), todo))
    log.info("normalised %d files (%.1f min)", len(todo), (time.time() - t0) / 60)

    G.update(index=index, work=work, pairs=pairs, args=a, pkg_src={n.replace("/", "+"): psrc[n.replace("/", "+")] for n in pairs})
    names = sorted(pairs, key=lambda n: -len(index.rows_of_package(index.pkg_of[n])))
    with ProcessPoolExecutor(a.jobs, mp_context=mp.get_context("fork")) as ex:
        for i, msg in enumerate(ex.map(package_job, names), 1):
            log.info("%d/%d %s (%.1f min)", i, len(names), msg, (time.time() - t0) / 60)

    for bid in bundles:   # assemble: the base arrays (embedding cache or build_base) with the text similarities
        z = np.load(base / f"{bid}.npz")
        arrays = {k: z[k] for k in z.files if not k.startswith(("M_", "best_", "row_"))}
        for j in range(len(z["packages"])):
            pz = np.load(work / "partial" / f"{bid}__{j}.npz")
            arrays |= {f"M_{j}": pz["M"], f"best_{j}": pz["best"], f"row_{j}": pz["row"]}
        tmp = cache / f"{bid}.tmp.npz"
        np.savez_compressed(tmp, **arrays)
        os.replace(tmp, cache / f"{bid}.npz")
    lineage = {n: json.loads((work / "lineage" / f"{n.replace('/', '+')}.json").read_text()) for n in pairs}
    (out / "match" / f"lineage-{a.pkg_prefix}.json").write_text(json.dumps(lineage))
    (cache / "cache.json").write_text(json.dumps({"index": str(link), "similarity": f"Dice of token {N}-gram sets of "
                                                  "jsnorm-normalised texts (same kind)", "topk": a.topk,
                                                  "sample": a.sample, "sample_above": a.sample_above, "dedup": a.dedup, "bundles": bundles}, indent=1))
    log.info("done in %.1f min -> %s", (time.time() - t0) / 60, cache)
    return 0


if __name__ == "__main__":
    sys.exit(main())

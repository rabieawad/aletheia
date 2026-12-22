# ARCHIVE: the earlier version, replaced by the files in match-and-score/ (see archive/README.md). Kept runnable.
"""Match bundle units against package units with their embeddings, identify the packages and versions in each
bundle, and evaluate against the ground truth. Runs on the cluster after embed.py (see slurm/job_match.slurm).

  python match.py --run jina-code-0.5b                          # bundles from bundle-units*.tgz vs units*.tgz
  python match.py --run jina-code-0.5b --name oracle --queries originals   # upper bound: unminified originals
  python match.py --run jina-code-0.5b --name t90 --tau 0.90 --neighbors-from default   # new scoring, same search
  python match.py --run jina-code-0.5b --name sweep --sweep --neighbors-from default    # test many thresholds
  python match.py --run jina-code-0.5b --name known --known-packages   # Aletheia's setting: packages given, versions only

Inputs (all under <root> = $EMBED_ROOT or ~/embed_runs, as embed.py leaves them):
  input/<pkg-prefix>*.tgz                     package units (<pkg>.units.jsonl: versions of every unit)
  output/<run>/<pkg-prefix>*.embeddings.tgz   their vectors (<pkg>.units.<model>.npz)
  input/<bundle-prefix>*.tgz                  bundle units (<bid>.bundle.jsonl, <bid>.originals.jsonl, summary)
  output/<run>/<bundle-prefix>*.embeddings.tgz  their vectors

Method (each step is saved, so a later look or a re-scoring does not need the earlier ones again):
  1 index      every package unit vector, sorted by kind, with its package and the versions it occurs in
  2 search     exact cosine top-K of every bundle unit among the package units of the SAME kind (GPU, blocked)
  3 evidence   per unit and package: best similarity. Candidate packages of a unit: best >= tau and within delta
               of the unit's overall best. Unit weight = specificity (idf over the number of candidate packages,
               as TF-IDF in BinCoFer) x size (log tokens): a tiny helper found in 40 packages says little.
  4 area       a vote counts fully only if another unit within --window positions of the bundle votes for the same
               package (bundlers keep a module's code together; cf. LibAM's area matching), else x --lone
  5 explain    each unit is credited to its strongest candidate package (iterated): a package that only shares
               code with the real one (lodash vs lodash-es vs lodash.isequal) loses the shared units
  6 versions   for every package with credit: exact similarity of its credited units to ALL its units, maximum per
               version (a version "contains" a unit if it has a unit that similar), version score = sum of weight
               x that maximum; ranked, with the set of versions tied for best (inclusion match as in DEBUN)
  7 evaluate   packages: precision/recall/F1 at --min-score and over all thresholds (PR curve, AP); versions:
               exact and inclusion accuracy; units: accuracy@1 and recall@K of the source-mapped package, by kind

Outputs: <root>/match/<name>/
  config.json, index/ (rows.npz: package, kind, unit id of every row; packages.json; versions.json)
  neighbors/<bid>.npz   top-K rows and similarities of every query unit (decode rows with index/rows.npz)
  units/<bid>.csv       per bundle unit: truth, best package, rank of the true package, weight, credited package
  packages/<bid>.json   per bundle: every scored package with its evidence and its ranked versions
  eval/summary.json, eval/report.md, eval/bundles.csv, eval/packages_pr.csv, eval/units_by_kind.csv,
  eval/versions.csv
  sweep/ (with --sweep): grid.csv, cv.csv, sensitivity.csv, summary.json, report.md (see sweep())
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import logging
import math
import os
import re
import shutil
import sys
import tarfile
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
KINDS = ("function", "object", "array", "regex", "class", "exports")   # as embeddings/hpc-code/common/records.py


def default_root() -> Path:   # as embeddings/hpc-code/common/run.py
    return Path(os.environ.get("EMBED_ROOT") or Path.home() / "embed_runs")


log = logging.getLogger("match")
KIND_ID = {k: i for i, k in enumerate(KINDS)}
SEARCH_KEYS = ("run", "pkg_prefix", "bundle_prefix", "queries", "k", "dims", "skip_packages", "cross_kind")


# =========================================================================== small helpers
def pkg_name(fs_name: str) -> str:
    return fs_name.replace("+", "/", 1) if fs_name.startswith("@") else fs_name


def archives(folder: Path, prefix: str, suffix: str) -> list[Path]:
    return sorted(p for p in folder.glob(f"{prefix}*{suffix}") if p.is_file()
                  and re.fullmatch(re.escape(prefix) + r"(-part\d+)?" + re.escape(suffix), p.name))


def safe_extract(archive: Path, dest: Path, suffixes: tuple[str, ...]) -> Path:
    """Extract the members ending in suffixes (regular files, no path escapes) into dest; return dest."""
    marker = dest / ".extracted"
    if marker.exists():
        return dest
    dest.mkdir(parents=True, exist_ok=True)
    root = dest.resolve()
    with tarfile.open(archive, "r:*") as tar:
        members = []
        for m in tar.getmembers():
            t = (root / m.name).resolve()
            if m.isfile() and m.name.endswith(suffixes) and root in t.parents:
                members.append(m)
        try:
            tar.extractall(dest, members=members, filter="data")
        except TypeError:
            tar.extractall(dest, members=members)
    marker.write_text(str(archive))
    return dest


def versions_of_line(line: str) -> list[str]:
    """The "versions" list of a units.jsonl line without parsing its (possibly huge) text."""
    i = line.rfind(',"bytes":')
    j = line.find('"versions":[', i)
    k = line.find("]", j)
    return json.loads(line[j + 11:k + 1])


def torch_device(req: str):
    import torch
    if req == "auto":
        return torch, torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch, torch.device(req)


# =========================================================================== 1 index
class Index:
    """Package unit vectors (float16, rows sorted by kind then package) and their metadata."""

    def __init__(self, d: Path):
        self.dir = d
        z = np.load(d / "rows.npz")
        self.row_pkg, self.row_kind, self.row_id = z["pkg"], z["kind"], z["id"]
        self.ver_ptr, self.ver_idx = z["ver_ptr"], z["ver_idx"]
        meta = json.loads((d / "meta.json").read_text())
        self.packages: list[str] = meta["packages"]
        self.versions: list[str] = meta["versions"]          # global version index -> version string
        self.pkg_ver_start = np.asarray(meta["pkg_ver_start"])  # versions of package p: [start[p], start[p+1])
        self.dim = meta["dim"]
        # the vectors are only needed by embedding methods; text methods (JSNorm) keep just the unit list
        self.emb = np.load(d / "emb.npy", mmap_mode="r") if (d / "emb.npy").exists() else None
        self.kind_range = {k: tuple(v) for k, v in meta["kind_range"].items()}
        self.pkg_of = {p: i for i, p in enumerate(self.packages)}
        order = np.argsort(self.row_pkg, kind="stable")
        bounds = np.searchsorted(self.row_pkg[order], np.arange(len(self.packages) + 1))
        self._pkg_rows = (order, bounds)

    def rows_of_package(self, p: int) -> np.ndarray:
        order, b = self._pkg_rows
        return np.sort(order[b[p]:b[p + 1]])

    def n_versions(self, p: int) -> int:
        return int(self.pkg_ver_start[p + 1] - self.pkg_ver_start[p])


def build_index(root: Path, run: str, prefix: str, out: Path, work: Path, skip: set[str], kinds: tuple[str, ...]) -> None:
    """Read every package's vectors (output/<run>/<prefix>*.embeddings.tgz) and versions (input/<prefix>*.tgz)."""
    emb_archives = archives(root / "output" / run, prefix, ".embeddings.tgz")
    unit_archives = archives(root / "input", prefix, ".tgz")
    if not emb_archives or not unit_archives:
        raise SystemExit(f"no {prefix}*.embeddings.tgz in {root / 'output' / run} or no {prefix}*.tgz in {root / 'input'}")
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "tmp"
    tmp.mkdir(exist_ok=True)
    # vectors of every package, by file name
    npz_of: dict[str, Path] = {}
    for a in emb_archives:
        d = safe_extract(a, work / ("emb_" + a.name), (".npz",))
        for f in d.rglob("*.units.*.npz"):
            npz_of[f.name.split(".units.")[0]] = f
    log.info("index: %d package vector files from %d archives", len(npz_of), len(emb_archives))

    kind_files = {k: open(tmp / f"{k}.f16", "wb") for k in KINDS}
    kind_meta = {k: {"pkg": [], "id": [], "vers": []} for k in KINDS}
    packages, versions, pkg_ver_start, dim = [], [], [0], None
    for a in unit_archives:
        d = safe_extract(a, work / ("units_" + a.name), (".units.jsonl",))
        for f in sorted(d.rglob("*.units.jsonl")):
            fs = f.name[:-len(".units.jsonl")]
            name = pkg_name(fs)
            if name in skip:
                continue
            if fs not in npz_of:
                log.warning("no vectors for %s (not embedded?)", name)
                continue
            z = np.load(npz_of[fs])
            ids, kinds_arr, emb = z["id"], z["kind"], z["embedding"]
            dim = dim or emb.shape[1]
            want = {str(i): n for n, i in enumerate(ids)}
            p = len(packages)
            packages.append(name)
            local_ver: dict[str, int] = {}
            vers_of_row: list[list[int] | None] = [None] * len(ids)
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    if not line.startswith('{"id":"'):
                        continue
                    uid = line[7:line.index('"', 7)]
                    n = want.get(uid)
                    if n is None:
                        continue
                    vers_of_row[n] = [local_ver.setdefault(v, len(local_ver)) for v in versions_of_line(line)]
            base = len(versions)
            versions.extend(sorted(local_ver, key=local_ver.get))
            pkg_ver_start.append(len(versions))
            for n in range(len(ids)):
                k = str(kinds_arr[n])
                if k not in kinds or vers_of_row[n] is None:
                    continue
                kind_files[k].write(np.ascontiguousarray(emb[n], dtype=np.float16).tobytes())
                m = kind_meta[k]
                m["pkg"].append(p)
                m["id"].append(str(ids[n]))
                m["vers"].append([base + v for v in vers_of_row[n]])
            log.info("index: %s %d units, %d versions", name, len(ids), len(local_ver))
        shutil.rmtree(work / ("units_" + a.name), ignore_errors=True)
    for fh in kind_files.values():
        fh.close()

    total = sum(len(m["pkg"]) for m in kind_meta.values())
    emb_out = np.lib.format.open_memmap(out / "emb.npy", mode="w+", dtype=np.float16, shape=(total, dim))
    row_pkg, row_kind, row_id, ver_ptr, ver_idx, kind_range = [], [], [], [0], [], {}
    pos = 0
    for k in KINDS:
        m = kind_meta[k]
        n = len(m["pkg"])
        kind_range[k] = (pos, pos + n)
        if n:  # copied in chunks: a whole kind block can be larger than the free memory
            src = np.memmap(tmp / f"{k}.f16", dtype=np.float16, mode="r", shape=(n, dim))
            for c0 in range(0, n, 200_000):
                emb_out[pos + c0:pos + min(n, c0 + 200_000)] = src[c0:c0 + 200_000]
            del src
        row_pkg += m["pkg"]
        row_kind += [KIND_ID[k]] * n
        row_id += m["id"]
        for vs in m["vers"]:
            ver_idx += vs
            ver_ptr.append(len(ver_idx))
        pos += n
    emb_out.flush()
    del emb_out
    np.savez(out / "rows.npz", pkg=np.asarray(row_pkg, np.int32), kind=np.asarray(row_kind, np.int8),
             id=np.asarray(row_id), ver_ptr=np.asarray(ver_ptr, np.int64), ver_idx=np.asarray(ver_idx, np.int32))
    (out / "meta.json").write_text(json.dumps({"packages": packages, "versions": versions, "pkg_ver_start": pkg_ver_start,
                                               "dim": dim, "kind_range": kind_range, "rows": total}))
    shutil.rmtree(tmp, ignore_errors=True)
    log.info("index: %d rows, %d packages, %d package versions, dim %d -> %s", total, len(packages), len(versions), dim, out)


# =========================================================================== bundles (queries)
class Bundle:
    def __init__(self, bid: str):
        self.id = bid
        self.ids: list[str] = []
        self.kind = np.zeros(0, np.int8)
        self.emb = np.zeros((0, 0), np.float16)
        self.ntok = np.zeros(0, np.int32)
        self.recs: list[dict] = []        # per query row: truth and position
        self.truth: dict[str, str] = {}   # ground-truth package -> version (meta.json of the bundle)


def load_bundles(root: Path, run: str, prefix: str, queries: str, work: Path, kinds: tuple[str, ...]) -> list[Bundle]:
    """Query units per bundle: its occurrences (<bid>.bundle.jsonl) or, with --queries originals, the unminified
    original units the bundle was built from (<bid>.originals.jsonl), with their vectors and ground truth."""
    emb_archives = archives(root / "output" / run, prefix, ".embeddings.tgz")
    unit_archives = archives(root / "input", prefix, ".tgz")
    if not emb_archives or not unit_archives:
        raise SystemExit(f"no {prefix}*.embeddings.tgz in {root / 'output' / run} or no {prefix}*.tgz in {root / 'input'}")
    suffix = ".bundle" if queries == "bundle" else ".originals"
    npz_of, jsonl_of, summary_of = {}, {}, {}
    for a in emb_archives:
        for f in safe_extract(a, work / ("bemb_" + a.name), (".npz",)).rglob(f"*{suffix}.*.npz"):
            npz_of[f.name.rsplit(suffix + ".", 1)[0]] = f
    for a in unit_archives:
        d = safe_extract(a, work / ("bunits_" + a.name), (".jsonl", ".summary.json"))
        for f in d.rglob(f"*{suffix}.jsonl"):
            jsonl_of[f.name[:-len(suffix + ".jsonl")]] = f
        for f in d.rglob("*.summary.json"):
            summary_of[f.name[:-len(".summary.json")]] = f
    out = []
    for fs in sorted(jsonl_of):
        if fs not in npz_of:
            log.warning("bundle %s has no vectors", fs)
            continue
        b = Bundle(fs)
        summ = json.loads(summary_of[fs].read_text()) if fs in summary_of else {}
        for gt in summ.get("groundTruth", []):
            i = gt.rfind("@")
            if i > 0:
                b.truth[gt[:i]] = gt[i + 1:]
        recs = {}
        with open(jsonl_of[fs], encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    r = json.loads(line)
                    if queries == "bundle":
                        src, orig = r.get("source") or {}, r.get("original") or {}
                        recs[r["id"]] = {"index": r["index"], "kind": r["kind"], "name": r.get("name", ""),
                                         "line": r.get("line"), "bytes": r.get("bytes"),
                                         "truth_pkg": src.get("package"), "truth_ver": src.get("version"),
                                         "orig_in_version": bool(orig.get("inPackageVersion"))}
                    else:
                        recs[r["id"]] = {"index": len(recs), "kind": r["kind"], "name": r.get("name", ""),
                                         "line": r.get("line"), "bytes": r.get("bytes"),
                                         "truth_pkg": r.get("package"), "truth_ver": r.get("version"), "orig_in_version": None}
        z = np.load(npz_of[fs])
        keep = [n for n, (i, k) in enumerate(zip(z["id"], z["kind"])) if str(k) in kinds and str(i) in recs]
        b.ids = [str(z["id"][n]) for n in keep]
        b.kind = np.asarray([KIND_ID[str(z["kind"][n])] for n in keep], np.int8)
        b.emb = z["embedding"][keep]
        b.ntok = z["n_tokens"][keep].astype(np.int32)
        b.recs = [recs[i] for i in b.ids]
        out.append(b)
    log.info("queries: %d bundles, %d %s units", len(out), sum(len(b.ids) for b in out), queries)
    return out


# =========================================================================== 2 search
def search(index: Index, bundles: list[Bundle], k: int, dims: int, cross_kind: bool, device: str,
           qblock: int, rblock: int, out_dir: Path) -> None:
    """Exact top-k cosine of every query among the index rows (of the same kind), saved per bundle."""
    torch, dev = torch_device(device)
    dt = torch.float16 if dev.type == "cuda" else torch.float32
    d = dims or index.dim
    out_dir.mkdir(parents=True, exist_ok=True)

    def prep(x):
        x = torch.as_tensor(np.asarray(x[:, :d], dtype=np.float32), device=dev)
        return torch.nn.functional.normalize(x, dim=1).to(dt)

    # all queries, grouped by kind (or all together)
    allq = [(bi, n) for bi, b in enumerate(bundles) for n in range(len(b.ids))]
    if not allq:
        return
    qkind = np.asarray([bundles[bi].kind[n] for bi, n in allq])
    groups = {"all": np.arange(len(allq))} if cross_kind else {k_: np.flatnonzero(qkind == KIND_ID[k_]) for k_ in KINDS}
    best_s = np.full((len(allq), k), -2.0, np.float32)
    best_r = np.full((len(allq), k), -1, np.int64)
    t0 = time.time()
    for g, qsel in groups.items():
        if not len(qsel):
            continue
        lo, hi = (0, len(index.row_pkg)) if g == "all" else index.kind_range[g]
        if hi <= lo:
            continue
        Q = np.stack([bundles[allq[i][0]].emb[allq[i][1]] for i in qsel])
        Qt = prep(Q)
        bs = torch.full((len(qsel), k), -2.0, device=dev)
        br = torch.full((len(qsel), k), -1, dtype=torch.int64, device=dev)
        for r0 in range(lo, hi, rblock):
            r1 = min(hi, r0 + rblock)
            R = prep(index.emb[r0:r1])
            kk = min(k, r1 - r0)
            for q0 in range(0, len(qsel), qblock):
                q1 = min(len(qsel), q0 + qblock)
                s, i = (Qt[q0:q1] @ R.T).float().topk(kk, dim=1)
                cs = torch.cat([bs[q0:q1], s], 1)
                cr = torch.cat([br[q0:q1], i + r0], 1)
                s2, j = cs.topk(k, dim=1)
                bs[q0:q1], br[q0:q1] = s2, cr.gather(1, j)
            del R
            log.info("search %s: rows %d/%d (%.0f s)", g, r1 - lo, hi - lo, time.time() - t0)
        best_s[qsel], best_r[qsel] = bs.cpu().numpy(), br.cpu().numpy()
    pos = 0
    for b in bundles:
        n = len(b.ids)
        np.savez(out_dir / f"{b.id}.npz", id=np.asarray(b.ids), rows=best_r[pos:pos + n], sims=best_s[pos:pos + n].astype(np.float16))
        pos += n
    log.info("search done: %d queries in %.0f s", len(allq), time.time() - t0)


# =========================================================================== 3-5 evidence, area, explain-away
def score_bundle(index: Index, b: Bundle, rows: np.ndarray, sims: np.ndarray, a) -> dict:
    """Per (unit, package) evidence -> candidate packages, weights, area factors, credited package, package scores."""
    nq, NP = len(b.ids), len(index.packages)
    sims = sims.astype(np.float32)
    valid = rows >= 0
    qq = np.repeat(np.arange(nq), rows.shape[1])[valid.ravel()]
    pp = index.row_pkg[rows[valid]].astype(np.int64)
    ss = sims[valid]
    # best similarity per (unit, package)
    key = qq * NP + pp
    order = np.lexsort((-ss, key))
    key, ss_o = key[order], ss[order]
    first = np.r_[True, key[1:] != key[:-1]]
    uq, up, us = key[first] // NP, key[first] % NP, ss_o[first]
    top = np.full(nq, -1.0, np.float32)
    np.maximum.at(top, uq, us)
    cand = (us >= a.tau) & (us >= top[uq] - a.delta)
    cq, cp, cs = uq[cand], up[cand], us[cand]
    ncand = np.bincount(cq, minlength=nq)
    idf = np.zeros(nq, np.float32)
    has = ncand > 0
    idf[has] = np.log1p(NP / ncand[has]) / math.log1p(NP)
    size = np.minimum(1.0, np.log2(1 + b.ntok.astype(np.float32)) / math.log2(1 + a.full_tokens))
    w = idf * size
    # area: another unit within --window positions votes for the same package
    pos = np.asarray([r["index"] for r in b.recs], np.int64)
    area = np.full(len(cq), a.lone, np.float32)
    o = np.lexsort((pos[cq], cp))
    sp, spos = cp[o], pos[cq][o]
    near = np.zeros(len(o), bool)
    same_prev = np.r_[False, sp[1:] == sp[:-1]]
    gap_prev = np.r_[np.inf, np.diff(spos)]
    near |= same_prev & (gap_prev <= a.window)
    near[:-1] |= same_prev[1:] & (gap_prev[1:] <= a.window)
    area[o[near]] = 1.0
    contrib = w[cq] * cs * area
    shared = np.bincount(cp, weights=contrib, minlength=NP)
    # explain away: credit each unit to its strongest candidate package, iterate with the credited scores
    strength = shared.copy()
    credited = np.full(nq, -1, np.int64)
    for _ in range(a.explain_iters):
        o = np.lexsort((-cs, -strength[cp], cq))
        firstq = np.r_[True, cq[o][1:] != cq[o][:-1]]
        credited[:] = -1
        credited[cq[o][firstq]] = cp[o][firstq]
        is_cred = credited[cq] == cp
        strength = np.bincount(cp[is_cred], weights=contrib[is_cred], minlength=NP)
    is_cred = credited[cq] == cp
    return {"cq": cq, "cp": cp, "cs": cs, "contrib": contrib, "area": area, "is_cred": is_cred, "w": w, "top": top,
            "ncand": ncand, "credited": credited, "shared": shared, "exclusive": strength, "uq": uq, "up": up, "us": us}


# =========================================================================== 6 versions
def version_scores(index: Index, b: Bundle, p: int, units: np.ndarray, w: np.ndarray, dims: int, cross_kind: bool,
                   torch, dev, budget: int = 200_000_000) -> np.ndarray | None:
    """M[q, v] = max similarity of unit q to a unit of version v of package p; returns sum_q w[q] * M[q, v]."""
    M = unit_version_max(index, b, p, units, dims, cross_kind, torch, dev, budget)
    if M is None:
        return None
    wt = torch.as_tensor(w[units], device=dev, dtype=torch.float32)
    vs = (wt[:, None] * M).sum(0)
    exact = (M >= 0.999).sum(0)
    return np.stack([vs.cpu().numpy(), exact.cpu().numpy().astype(np.float32)])


def unit_version_max(index: Index, b: Bundle, p: int, units: np.ndarray, dims: int, cross_kind: bool,
                     torch, dev, budget: int = 200_000_000):
    """Tensor M[q, v]: max cosine similarity of bundle unit units[q] to any unit (of the same kind) of version v of
    package p (0 if none), or None if there is nothing to compare."""
    nv = index.n_versions(p)
    rows = index.rows_of_package(p)
    if not len(units) or not len(rows) or not nv:
        return None
    d = dims or index.dim
    dt = torch.float16 if dev.type == "cuda" else torch.float32

    def prep(x):
        x = torch.as_tensor(np.asarray(x[:, :d], dtype=np.float32), device=dev)
        return torch.nn.functional.normalize(x, dim=1).to(dt)

    Q = prep(b.emb[units])
    qk = torch.as_tensor(b.kind[units].astype(np.int64), device=dev)
    M = torch.zeros((len(units), nv), device=dev)
    v0 = int(index.pkg_ver_start[p])
    step = max(1, budget // max(1, len(units)))
    for r0 in range(0, len(rows), step):
        rr = rows[r0:r0 + step]
        S = (Q @ prep(index.emb[rr]).T).float()
        if not cross_kind:
            rk = torch.as_tensor(index.row_kind[rr].astype(np.int64), device=dev)
            S = torch.where(qk[:, None] == rk[None, :], S, torch.zeros((), device=dev))
        starts, ends = index.ver_ptr[rr], index.ver_ptr[rr + 1]
        cnt = (ends - starts).astype(np.int64)
        local_r = np.repeat(np.arange(len(rr)), cnt)
        flat = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt) + np.repeat(starts, cnt)
        vidx = index.ver_idx[flat].astype(np.int64) - v0
        for c0 in range(0, len(local_r), step):
            lr = torch.as_tensor(local_r[c0:c0 + step], device=dev)
            lv = torch.as_tensor(np.asarray(vidx[c0:c0 + step], np.int64), device=dev)
            M.scatter_reduce_(1, lv.expand(len(units), -1), S[:, lr], reduce="amax", include_self=True)
    return M


# =========================================================================== per bundle: packages + versions + unit rows
def analyse_bundle(index: Index, b: Bundle, nb_dir: Path, a, torch, dev) -> dict:
    z = np.load(nb_dir / f"{b.id}.npz")
    rows, sims = z["rows"], z["sims"]
    sc = score_bundle(index, b, rows, sims, a)
    NP = len(index.packages)
    cp, cq, is_cred = sc["cp"], sc["cq"], sc["is_cred"]
    n_cand_units = np.bincount(cp, minlength=NP)
    n_cred_units = np.bincount(cp[is_cred], minlength=NP)
    exact_units = np.bincount(cp[is_cred & (sc["cs"] >= 0.999)], minlength=NP)
    pk = [p for p in np.argsort(-sc["exclusive"]) if sc["exclusive"][p] > 0 or n_cand_units[p] > 0][:a.max_packages]
    truth_idx = {index.pkg_of[t]: v for t, v in b.truth.items() if t in index.pkg_of}
    for p in truth_idx:  # always score the true packages too (for the evaluation)
        if p not in pk and n_cand_units[p] > 0:
            pk.append(p)
    packages = []
    for rank, p in enumerate(pk, 1):
        entry = {"package": index.packages[p], "rank": rank, "score": round(float(sc["exclusive"][p]), 4),
                 "shared_score": round(float(sc["shared"][p]), 4), "units_credited": int(n_cred_units[p]),
                 "units_candidate": int(n_cand_units[p]), "exact_units": int(exact_units[p]),
                 "truth": p in truth_idx, "truth_version": truth_idx.get(p)}
        if rank <= a.version_packages or p in truth_idx:
            units = np.unique(cq[(cp == p) & is_cred]) if n_cred_units[p] else np.unique(cq[cp == p])
            vsc = version_scores(index, b, p, units, sc["w"], a.dims, a.cross_kind, torch, dev)
            if vsc is not None:
                v0 = int(index.pkg_ver_start[p])
                names = index.versions[v0:v0 + index.n_versions(p)]
                order = np.lexsort((-vsc[1], -vsc[0]))
                topv = vsc[0, order[0]]
                best = [names[i] for i in order if vsc[0, i] >= topv - 1e-6 * max(1.0, topv) and vsc[1, i] == vsc[1, order[0]]]
                near = [names[i] for i in order if vsc[0, i] >= topv * (1 - a.near)]
                entry["versions"] = {"best": best, "near": near, "n_versions": len(names),
                                     "top": [[names[i], round(float(vsc[0, i]), 4), int(vsc[1, i])] for i in order[:a.top_versions]]}
                tv = truth_idx.get(p)
                if tv is not None:
                    entry["versions"]["truth_indexed"] = tv in names
                    entry["versions"]["truth_rank"] = int(np.flatnonzero(np.asarray(names)[order] == tv)[0]) + 1 if tv in names else None
        packages.append(entry)
    # per unit rows (for the unit-level evaluation and for looking at single units)
    best_pkg_of = np.full(len(b.ids), -1, np.int64)
    order = np.lexsort((-sc["us"], sc["uq"]))
    f = np.r_[True, sc["uq"][order][1:] != sc["uq"][order][:-1]] if len(order) else np.zeros(0, bool)
    best_pkg_of[sc["uq"][order][f]] = sc["up"][order][f]
    unit_rows = []
    by_q = defaultdict(list)
    for q, p, s in zip(sc["uq"], sc["up"], sc["us"]):
        by_q[q].append((s, p))
    for q, r in enumerate(b.recs):
        ranked = sorted(by_q.get(q, []), reverse=True)
        tp = index.pkg_of.get(r["truth_pkg"]) if r["truth_pkg"] else None
        trank = next((i + 1 for i, (_, p) in enumerate(ranked) if p == tp), 0) if tp is not None else None
        tsim = next((s for s, p in ranked if p == tp), None) if tp is not None else None
        unit_rows.append({"query": b.ids[q], "index": r["index"], "kind": KINDS[b.kind[q]], "name": r["name"][:60],
                          "tokens": int(b.ntok[q]), "truth_package": r["truth_pkg"] or "", "truth_version": r["truth_ver"] or "",
                          "truth_indexed": tp is not None, "original_in_version": r["orig_in_version"],
                          "best_package": index.packages[best_pkg_of[q]] if best_pkg_of[q] >= 0 else "",
                          "best_sim": round(float(sc["top"][q]), 4) if sc["top"][q] > -1 else "",
                          "truth_rank": trank if trank is not None else "", "truth_sim": round(float(tsim), 4) if tsim is not None else "",
                          "candidates": int(sc["ncand"][q]), "weight": round(float(sc["w"][q]), 4),
                          "credited_package": index.packages[sc["credited"][q]] if sc["credited"][q] >= 0 else ""})
    return {"bundle": b.id, "truth": b.truth, "truth_not_indexed": sorted(t for t in b.truth if t not in index.pkg_of),
            "packages": packages, "units": unit_rows}


# =========================================================================== 7 evaluation
def evaluate(results: list[dict], a, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    # ---- packages: all (bundle, package, score, is_truth) for the PR curve
    pts, n_truth = [], 0
    per_bundle = []
    for r in results:
        truth = {t for t in r["truth"] if t not in r["truth_not_indexed"]}
        n_truth += len(truth)
        found = {p["package"]: p for p in r["packages"]}
        for p in r["packages"]:
            pts.append((p["score"], p["truth"]))
        pred = {p["package"] for p in r["packages"] if p["score"] >= a.min_score and p["units_credited"] >= a.min_units}
        tp = len(pred & truth)
        prec = tp / len(pred) if pred else (1.0 if not truth else 0.0)
        rec = tp / len(truth) if truth else 1.0
        vexact = vincl = vn = 0
        for t in truth & pred:
            v = found[t].get("versions")
            if v and v.get("truth_indexed"):
                vn += 1
                vexact += v["top"][0][0] == r["truth"][t]
                vincl += r["truth"][t] in v["best"]
        per_bundle.append({"bundle": r["bundle"], "truth": len(truth), "truth_not_indexed": len(r["truth_not_indexed"]),
                           "predicted": len(pred), "tp": tp, "precision": round(prec, 4), "recall": round(rec, 4),
                           "f1": round(2 * prec * rec / (prec + rec), 4) if prec + rec else 0.0,
                           "versions_checked": vn, "version_exact": vexact, "version_inclusion": vincl,
                           "missed": " ".join(sorted(truth - pred)), "false": " ".join(sorted(pred - truth))})
    pts.sort(key=lambda x: -x[0])
    pr, tp_c, best = [], 0, (0, None)
    ap, prev_rec = 0.0, 0.0
    for i, (s, t) in enumerate(pts, 1):
        tp_c += t
        p_, r_ = tp_c / i, tp_c / max(1, n_truth)
        if t:
            ap += p_ * (r_ - prev_rec)
            prev_rec = r_
        f = 2 * p_ * r_ / (p_ + r_) if p_ + r_ else 0
        if f > best[0]:
            best = (f, s)
        if i == len(pts) or pts[i][0] != s:
            pr.append({"threshold": round(s, 4), "predicted": i, "tp": tp_c, "precision": round(p_, 4), "recall": round(r_, 4), "f1": round(f, 4)})
    _csv(out / "packages_pr.csv", pr)
    _csv(out / "bundles.csv", per_bundle)
    TP = sum(x["tp"] for x in per_bundle)
    PRED = sum(x["predicted"] for x in per_bundle)
    VN = sum(x["versions_checked"] for x in per_bundle)
    # ---- versions of every true package that got scored (independent of the package threshold)
    vrows = []
    for r in results:
        for p in r["packages"]:
            v = p.get("versions")
            if p["truth"] and v:
                vrows.append({"bundle": r["bundle"], "package": p["package"], "truth_version": p["truth_version"],
                              "truth_indexed": v.get("truth_indexed"), "top1": v["top"][0][0], "best_set": len(v["best"]),
                              "near_set": len(v["near"]), "n_versions": v["n_versions"], "truth_rank": v.get("truth_rank"),
                              "exact": v["top"][0][0] == p["truth_version"], "inclusion": p["truth_version"] in v["best"],
                              "in_near": p["truth_version"] in v["near"]})
    _csv(out / "versions.csv", vrows)
    vi = [x for x in vrows if x["truth_indexed"]]
    # ---- units
    by_kind = defaultdict(lambda: defaultdict(int))
    for r in results:
        for u in r["units"]:
            if not u["truth_indexed"]:
                continue
            keys = [u["kind"], "all"]
            if u["original_in_version"] is not None:  # bundle queries: is the unit's original text in that version's units
                keys.append("all/original-in-version" if u["original_in_version"] else "all/original-not-in-version")
            for key in keys:
                d = by_kind[key]
                d["units"] += 1
                d["top1"] += u["best_package"] == u["truth_package"]
                d["in_topk"] += u["truth_rank"] not in ("", 0)
                d["credited"] += u["credited_package"] == u["truth_package"]
                d["rr"] += 1 / u["truth_rank"] if u["truth_rank"] not in ("", 0) else 0
    unit_tab = [{"kind": k, "units": d["units"], "acc@1": round(d["top1"] / d["units"], 4),
                 f"recall@{a.k}": round(d["in_topk"] / d["units"], 4), "credited_correct": round(d["credited"] / d["units"], 4),
                 "mrr": round(d["rr"] / d["units"], 4)} for k, d in sorted(by_kind.items()) if d["units"]]
    _csv(out / "units_by_kind.csv", unit_tab)
    summary = {
        "bundles": len(results), "truth_packages_indexed": n_truth,
        "truth_packages_not_indexed": sum(len(r["truth_not_indexed"]) for r in results),
        "packages": {"threshold": a.min_score, "min_units": a.min_units, "predicted": PRED, "tp": TP,
                     "precision": round(TP / PRED, 4) if PRED else None, "recall": round(TP / n_truth, 4) if n_truth else None,
                     "average_precision": round(ap, 4), "best_f1": round(best[0], 4), "best_f1_threshold": best[1],
                     "macro_f1": round(sum(x["f1"] for x in per_bundle) / max(1, len(per_bundle)), 4)},
        "versions_of_detected_packages": {"checked": VN, "exact": round(sum(x["version_exact"] for x in per_bundle) / VN, 4) if VN else None,
                                          "inclusion": round(sum(x["version_inclusion"] for x in per_bundle) / VN, 4) if VN else None},
        "versions_of_all_true_packages": {"checked": len(vi), "exact": _mean(vi, "exact"), "inclusion": _mean(vi, "inclusion"),
                                          "in_near_set": _mean(vi, "in_near"),
                                          "mean_best_set": round(sum(x["best_set"] for x in vi) / len(vi), 2) if vi else None},
        "units": {r_["kind"]: {k: v for k, v in r_.items() if k != "kind"} for r_ in unit_tab},
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    _report(summary, per_bundle, out / "report.md", a)
    return summary


def _mean(rows, key):
    return round(sum(bool(x[key]) for x in rows) / len(rows), 4) if rows else None


def _csv(path: Path, rows: list[dict]) -> None:
    with open(path, "w", newline="") as fh:
        if not rows:
            return
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)


def _report(s: dict, per_bundle: list[dict], path: Path, a) -> None:
    p, v, va = s["packages"], s["versions_of_detected_packages"], s["versions_of_all_true_packages"]
    lines = [f"# Matching report: {a.name}", "",
             f"{s['bundles']} bundles, {s['truth_packages_indexed']} true packages that are indexed "
             f"({s['truth_packages_not_indexed']} true packages are not indexed and cannot be found).", "",
             "## Packages", "",
             f"At score >= {p['threshold']} and >= {p['min_units']} credited units: precision {p['precision']}, "
             f"recall {p['recall']} ({p['tp']} of {p['predicted']} predicted are true). Macro F1 {p['macro_f1']}.",
             f"Over all thresholds: average precision {p['average_precision']}; best F1 {p['best_f1']} at threshold "
             f"{p['best_f1_threshold']} (chosen on this data, so optimistic). Curve: packages_pr.csv.", "",
             "## Versions", "",
             f"Detected true packages: version exact {v['exact']}, inclusion (true version in the tied best set) "
             f"{v['inclusion']} ({v['checked']} packages).",
             f"All true packages that got any evidence: exact {va['exact']}, inclusion {va['inclusion']}, in near set "
             f"{va['in_near_set']}, mean tied best set {va['mean_best_set']} versions ({va['checked']} packages). See versions.csv.", "",
             "## Units (source-mapped to an indexed package)", "",
             f"| kind | units | acc@1 | recall@{a.k} | credited correct | MRR |", "|---|---|---|---|---|---|"]
    for k, d in s["units"].items():
        lines.append(f"| {k} | {d['units']} | {d['acc@1']} | {d[f'recall@{a.k}']} | {d['credited_correct']} | {d['mrr']} |")
    lines += ["", "## Worst bundles (F1)", "", "| bundle | truth | predicted | tp | F1 | missed | false |", "|---|---|---|---|---|---|---|"]
    for x in sorted(per_bundle, key=lambda x: x["f1"])[:15]:
        lines.append(f"| {x['bundle']} | {x['truth']} | {x['predicted']} | {x['tp']} | {x['f1']} | {x['missed'][:80]} | {x['false'][:80]} |")
    path.write_text("\n".join(lines) + "\n")


def run_full(index: Index, bundles: list[Bundle], nb_dir: Path, a, out: Path) -> dict:
    """Steps 3-7 with the settings in `a`: per bundle packages, versions and unit rows, then the evaluation."""
    torch, dev = torch_device(a.device)
    (out / "packages").mkdir(parents=True, exist_ok=True)
    (out / "units").mkdir(exist_ok=True)
    results = []
    for i, b in enumerate(bundles, 1):
        r = analyse_bundle(index, b, nb_dir, a, torch, dev)
        (out / "packages" / f"{b.id}.json").write_text(json.dumps({k: v for k, v in r.items() if k != "units"}, indent=1))
        _csv(out / "units" / f"{b.id}.csv", r["units"])
        results.append(r)
        if i % 20 == 0 or i == len(bundles):
            log.info("scored %d/%d bundles", i, len(bundles))
    return evaluate(results, a, out / "eval")


# =========================================================================== known packages: versions only
def _vkey(v: str) -> list:
    return [int(x) if x.isdigit() else x for x in re.split(r"[.+-]", v)]


def analyse_known(index: Index, b: Bundle, a, torch, dev) -> dict:
    """Aletheia's setting: the bundle's packages are GIVEN (its ground truth, as Aletheia's no-compartments mode is
    given the pnpm ground truth); only their versions are found. No search over all packages.
      1 every bundle unit vs every version of every given package: M_p[q, v] = best similarity of unit q to a unit of
        version v of package p (same kind)
      2 each unit is credited to the given package it matches best, if that similarity is >= --tau; weight =
        specificity among the given packages (idf over the packages within --delta of its best) x size
      3 version score of p = sum over its credited units of weight x M_p[q, v]; detected = the versions tied for the
        top score (as Aletheia reports every version with the top score)"""
    known = [(t, v) for t, v in sorted(b.truth.items())]
    pk = [(t, v, index.pkg_of[t]) for t, v in known if t in index.pkg_of]
    nq = len(b.ids)
    rows_out = []
    for t, v in known:
        if t not in index.pkg_of:
            rows_out.append({"bundle": b.id, "package": t, "truth_version": v, "status": "package_not_indexed"})
    if not pk or not nq:
        for t, v, _ in pk:
            rows_out.append({"bundle": b.id, "package": t, "truth_version": v, "status": "no_bundle_units"})
        return {"bundle": b.id, "truth": b.truth, "instances": rows_out}
    units = np.arange(nq)
    Ms, best = [], np.full((len(pk), nq), -1.0, np.float32)
    for j, (_, _, p) in enumerate(pk):
        M = unit_version_max(index, b, p, units, a.dims, a.cross_kind, torch, dev)
        Ms.append(None if M is None else M.to(torch.float16).cpu())
        if M is not None:
            best[j] = M.max(1).values.float().cpu().numpy()
    top = best.max(0)
    cand = (best >= a.tau) & (best >= top[None, :] - a.delta)
    ncand = cand.sum(0)
    K = len(pk)
    idf = np.where(ncand > 0, np.log1p(K / np.maximum(ncand, 1)) / math.log1p(K), 0.0).astype(np.float32)
    size = np.minimum(1.0, np.log2(1 + b.ntok.astype(np.float32)) / math.log2(1 + a.full_tokens))
    w = idf * size
    credited = np.where(top >= a.tau, best.argmax(0), -1)
    for j, (t, tv, p) in enumerate(pk):
        v0, nv = int(index.pkg_ver_start[p]), index.n_versions(p)
        names = index.versions[v0:v0 + nv]
        row = {"bundle": b.id, "package": t, "truth_version": tv, "n_versions": nv,
               "truth_indexed": tv in names, "units_credited": int((credited == j).sum()),
               "units_candidate": int(cand[j].sum())}
        if Ms[j] is None:
            rows_out.append(row | {"status": "no_vectors"})
            continue
        sel, ww, basis = credited == j, w, "credited"
        if not sel.any():           # no unit is best for this package: its candidates, else every unit by size
            sel, basis = cand[j], "candidates"
        if not sel.any():
            sel, ww, basis = np.ones(nq, bool), size, "all-units"
        M = Ms[j][torch.as_tensor(np.flatnonzero(sel))].float()
        sc = (torch.as_tensor(ww[sel])[:, None] * M).sum(0).numpy()
        ex = (M >= 0.999).sum(0).numpy()
        order = np.lexsort((-ex, -sc))
        topv = sc[order[0]]
        tied = [names[i] for i in order if sc[i] >= topv - 1e-6 * max(1.0, abs(topv)) and ex[i] == ex[order[0]]]
        rank = int(np.flatnonzero(np.asarray(names)[order] == tv)[0]) + 1 if tv in names else None
        maj = tv.split(".")[0]
        minor = ".".join(tv.split(".")[:2])
        row |= {"basis": basis, "top1": names[order[0]], "detected": " ".join(sorted(tied, key=_vkey)),
                "n_detected": len(tied), "truth_rank": rank, "score": round(float(topv), 4),
                "correct": tv in tied, "correct_unique": tied == [tv], "exact_top1": names[order[0]] == tv,
                "correct_major": any(x.split(".")[0] == maj for x in tied),
                "correct_minor": any(".".join(x.split(".")[:2]) == minor for x in tied),
                "top": [[names[i], round(float(sc[i]), 4), int(ex[i])] for i in order[:a.top_versions]]}
        row["status"] = ("correct" if row["correct"] else "wrong") if row["truth_indexed"] else "true_version_not_indexed"
        rows_out.append(row)
    return {"bundle": b.id, "truth": b.truth, "instances": rows_out}


def run_known(index: Index, bundles: list[Bundle], a, out: Path) -> dict:
    """--known-packages: versions of the given (ground-truth) packages of every bundle, evaluated per instance
    (bundle, true package) as Aletheia's real_version_detection: correct = true version among the versions tied
    for the top score; correct & unique = it is the only one."""
    torch, dev = torch_device(a.device)
    (out / "packages").mkdir(parents=True, exist_ok=True)
    inst = []
    t0 = time.time()
    for i, b in enumerate(bundles, 1):
        r = analyse_known(index, b, a, torch, dev)
        (out / "packages" / f"{b.id}.json").write_text(json.dumps(r, indent=1))
        inst += r["instances"]
        if i % 10 == 0 or i == len(bundles):
            log.info("known packages: %d/%d bundles (%.0f s)", i, len(bundles), time.time() - t0)
    ev = out / "eval"
    ev.mkdir(parents=True, exist_ok=True)
    cols = ["bundle", "package", "truth_version", "status", "n_versions", "truth_indexed", "basis", "units_credited",
            "units_candidate", "top1", "detected", "n_detected", "truth_rank", "score", "correct", "correct_unique",
            "exact_top1", "correct_major", "correct_minor"]
    _csv(ev / "instances.csv", [{c: x.get(c, "") for c in cols} for x in inst])
    scored = [x for x in inst if x["status"] in ("correct", "wrong")]
    st = defaultdict(int)
    for x in inst:
        st[x["status"]] += 1
    n = len(scored)
    pct = lambda k: round(100 * sum(bool(x[k]) for x in scored) / n, 2) if n else None  # noqa: E731
    tied = sorted(x["n_detected"] for x in scored)
    summary = {"mode": "known-packages", "bundles": len(bundles), "instances": len(inst), "status": dict(st),
               "scored_instances": n, "correct_pct": pct("correct"), "correct_unique_pct": pct("correct_unique"),
               "exact_top1_pct": pct("exact_top1"), "correct_major_pct": pct("correct_major"),
               "correct_minor_pct": pct("correct_minor"),
               "mean_tied_versions": round(sum(tied) / n, 2) if n else None,
               "median_tied_versions": tied[n // 2] if n else None,
               "settings": {k: getattr(a, k) for k in ("tau", "delta", "full_tokens", "dims", "cross_kind", "queries")}}
    (ev / "summary.json").write_text(json.dumps(summary, indent=1))
    lines = [f"# Version detection with known packages: {a.name}", "",
             f"{len(bundles)} bundles, {len(inst)} instances (bundle, true package); {n} scored (package and its true "
             f"version are indexed). Status: {dict(st)}.", "",
             "As Aletheia's no-compartments mode: the bundle's packages are given, only the versions are found. "
             "Detected = every version tied for the top score.", "",
             "| measure | % of scored instances |", "|---|---|",
             f"| correct (true version among the detected) | {summary['correct_pct']} |",
             f"| correct and unique (only the true version detected) | {summary['correct_unique_pct']} |",
             f"| top-1 version exact | {summary['exact_top1_pct']} |",
             f"| correct major / minor | {summary['correct_major_pct']} / {summary['correct_minor_pct']} |",
             f"| tied versions, mean / median | {summary['mean_tied_versions']} / {summary['median_tied_versions']} |",
             "", "Per instance: instances.csv; per bundle with the ranked versions: ../packages/<bundle>.json", "",
             "## Wrong instances (first 30)", "", "| bundle | package | true | detected | rank | credited units |",
             "|---|---|---|---|---|---|"]
    for x in [x for x in scored if not x["correct"]][:30]:
        lines.append(f"| {x['bundle']} | {x['package']} | {x['truth_version']} | {x['detected'][:60]} | "
                     f"{x['truth_rank']} | {x['units_credited']} |")
    (ev / "report.md").write_text("\n".join(lines) + "\n")
    return summary


# =========================================================================== threshold sweep
SCORING_GRID = ("tau", "delta", "window", "lone")      # change the evidence -> rescoring needed
DECISION_GRID = ("min_score", "min_units")             # only change which packages are reported


def _floats(text: str) -> list[float]:
    return [float(x) for x in text.split(",") if x.strip()]


def sweep(index: Index, bundles: list[Bundle], nb_dir: Path, a, out: Path) -> dict:
    """Score every combination of the --sweep-* values on the saved neighbours (no new search) and measure package
    detection for each. The settings are then chosen by k-fold cross-validation over bundles: for every fold the
    best combination on the OTHER bundles is applied to the fold, so the cross-validated numbers are not tuned on
    the bundles they are measured on. Returns the combination that is best on all bundles (used for the final run).

    Writes: grid.csv (every combination: precision, recall, F1, macro F1, AP, unit credit accuracy),
    cv.csv (per fold: chosen settings and held-out result), sensitivity.csv (best F1 per value of each setting),
    summary.json, report.md."""
    import itertools
    out.mkdir(parents=True, exist_ok=True)
    grids = {"tau": _floats(a.sweep_tau), "delta": _floats(a.sweep_delta), "window": [int(x) for x in _floats(a.sweep_window)],
             "lone": _floats(a.sweep_lone), "min_score": _floats(a.sweep_min_score), "min_units": [int(x) for x in _floats(a.sweep_min_units)]}
    nb = {b.id: np.load(nb_dir / f"{b.id}.npz") for b in bundles}
    nb = {k: (v["rows"], v["sims"]) for k, v in nb.items()}
    truth = [{index.pkg_of[t] for t in b.truth if t in index.pkg_of} for b in bundles]
    unit_truth = [np.asarray([index.pkg_of.get(r["truth_pkg"], -1) if r["truth_pkg"] else -1 for r in b.recs]) for b in bundles]
    folds = np.asarray([int(hashlib.sha256(b.id.encode()).hexdigest(), 16) % a.cv_folds for b in bundles])

    # per scoring combination: per bundle the scored packages (score, credited units, is true)
    combos = list(itertools.product(*(grids[g] for g in SCORING_GRID)))
    log.info("sweep: %d scoring combinations x %d decision thresholds, %d bundles, %d folds",
             len(combos), len(grids["min_score"]) * len(grids["min_units"]), len(bundles), a.cv_folds)
    points: list[list[tuple[np.ndarray, np.ndarray, np.ndarray]]] = []
    unit_ok = []
    t0 = time.time()
    for ci, combo in enumerate(combos):
        ca = argparse.Namespace(**(vars(a) | dict(zip(SCORING_GRID, combo))))
        per_b, ok, n_u = [], 0, 0
        for bi, b in enumerate(bundles):
            sc = score_bundle(index, b, *nb[b.id], ca)
            ex = sc["exclusive"]
            ncred = np.bincount(sc["cp"][sc["is_cred"]], minlength=len(ex))
            ps = np.flatnonzero(ex > 0)
            per_b.append((ex[ps], ncred[ps], np.asarray([p in truth[bi] for p in ps], bool)))
            m = unit_truth[bi] >= 0
            ok += int((sc["credited"][m] == unit_truth[bi][m]).sum())
            n_u += int(m.sum())
        points.append(per_b)
        unit_ok.append(ok / max(1, n_u))
        if (ci + 1) % 10 == 0 or ci + 1 == len(combos):
            log.info("sweep: scored %d/%d combinations (%.0f s)", ci + 1, len(combos), time.time() - t0)

    def counts(ci: int, ms: float, mu: int, sel: np.ndarray):
        tp = pred = tru = 0
        f1s = []
        for bi in np.flatnonzero(sel):
            sco, ncr, ist = points[ci][bi]
            keep = (sco >= ms) & (ncr >= mu)
            t_, p_, n_ = int((keep & ist).sum()), int(keep.sum()), len(truth[bi])
            tp, pred, tru = tp + t_, pred + p_, tru + n_
            pr = t_ / p_ if p_ else (1.0 if not n_ else 0.0)
            rc = t_ / n_ if n_ else 1.0
            f1s.append(2 * pr * rc / (pr + rc) if pr + rc else 0.0)
        return tp, pred, tru, (sum(f1s) / len(f1s) if f1s else 0.0)

    def prf(tp, pred, tru):
        p_ = tp / pred if pred else 0.0
        r_ = tp / tru if tru else 0.0
        return p_, r_, (2 * p_ * r_ / (p_ + r_) if p_ + r_ else 0.0)

    def ap(ci: int, mu: int, sel: np.ndarray) -> float:
        sc_, is_ = [], []
        for bi in np.flatnonzero(sel):
            sco, ncr, ist = points[ci][bi]
            k_ = ncr >= mu
            sc_.append(sco[k_]); is_.append(ist[k_])
        if not sc_:
            return 0.0
        sco, ist = np.concatenate(sc_), np.concatenate(is_)
        tru = sum(len(truth[bi]) for bi in np.flatnonzero(sel))
        o = np.argsort(-sco)
        hits = np.cumsum(ist[o])
        prec = hits / np.arange(1, len(o) + 1)
        return float((prec * ist[o]).sum() / max(1, tru))

    settings = [(ci, ms, mu) for ci in range(len(combos)) for ms in grids["min_score"] for mu in grids["min_units"]]
    every = np.ones(len(bundles), bool)
    rows, f1_all = [], {}
    for ci, ms, mu in settings:
        tp, pred, tru, macro = counts(ci, ms, mu, every)
        p_, r_, f_ = prf(tp, pred, tru)
        f1_all[(ci, ms, mu)] = f_
        rows.append(dict(zip(SCORING_GRID, combos[ci])) | {"min_score": ms, "min_units": mu, "predicted": pred, "tp": tp,
                    "truth": tru, "precision": round(p_, 4), "recall": round(r_, 4), "f1": round(f_, 4),
                    "macro_f1": round(macro, 4), "ap": round(ap(ci, mu, every), 4), "units_credited_correct": round(unit_ok[ci], 4)})
    rows.sort(key=lambda r: (-r["f1"], -r["precision"], -r["ap"], -r["units_credited_correct"]))  # ties: prefer precision
    _csv(out / "grid.csv", rows)

    # cross-validation: choose on the other folds, measure on this fold
    cv_rows, TP = [], [0, 0, 0]
    for f in range(a.cv_folds):
        test = folds == f
        if not test.any():
            continue
        train = ~test
        best = max(settings, key=lambda s_: prf(*counts(*s_, train)[:3])[2::-2])  # F1, then precision
        tp, pred, tru, macro = counts(*best, test)
        p_, r_, f_ = prf(tp, pred, tru)
        TP = [TP[0] + tp, TP[1] + pred, TP[2] + tru]
        cv_rows.append({"fold": f, "bundles": int(test.sum())} | dict(zip(SCORING_GRID, combos[best[0]])) |
                       {"min_score": best[1], "min_units": best[2], "precision": round(p_, 4), "recall": round(r_, 4), "f1": round(f_, 4)})
    _csv(out / "cv.csv", cv_rows)
    cvp, cvr, cvf = prf(*TP)

    # sensitivity: best F1 for each value of each setting (all other settings at their best)
    sens = []
    for g in SCORING_GRID + DECISION_GRID:
        for v in grids[g]:
            sel = [r for r in rows if r[g] == v]
            if sel:
                r = sel[0]  # rows are sorted by F1
                sens.append({"setting": g, "value": v, "best_f1": r["f1"], "precision": r["precision"], "recall": r["recall"]})
    _csv(out / "sensitivity.csv", sens)

    top = rows[0]
    chosen = {g: top[g] for g in SCORING_GRID + DECISION_GRID}
    summary = {"grids": grids, "combinations": len(settings), "folds": a.cv_folds,
               "cross_validated": {"precision": round(cvp, 4), "recall": round(cvr, 4), "f1": round(cvf, 4),
                                   "note": "settings chosen on the other folds: an honest estimate"},
               "best_in_sample": top | {"note": "chosen and measured on the same bundles: optimistic"},
               "chosen_for_final_run": chosen}
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    lines = [f"# Threshold sweep ({len(settings)} settings, {len(bundles)} bundles)", "",
             f"**Cross-validated ({a.cv_folds} folds over bundles, settings chosen on the other folds):** precision "
             f"{cvp:.4f}, recall {cvr:.4f}, F1 {cvf:.4f}.", "",
             f"Best in sample (optimistic): F1 {top['f1']}, precision {top['precision']}, recall {top['recall']} with "
             + ", ".join(f"{g}={top[g]}" for g in SCORING_GRID + DECISION_GRID) + ". The final run uses these settings.", "",
             "## Top 15 settings", "", "| " + " | ".join(SCORING_GRID + DECISION_GRID) + " | P | R | F1 | macro F1 | AP |",
             "|" + "---|" * (len(SCORING_GRID) + len(DECISION_GRID) + 5)]
    for r in rows[:15]:
        lines.append("| " + " | ".join(str(r[g]) for g in SCORING_GRID + DECISION_GRID) +
                     f" | {r['precision']} | {r['recall']} | {r['f1']} | {r['macro_f1']} | {r['ap']} |")
    lines += ["", "## Sensitivity (best F1 for each value, the other settings at their best)", "",
              "| setting | value | best F1 | P | R |", "|---|---|---|---|---|"]
    lines += [f"| {x['setting']} | {x['value']} | {x['best_f1']} | {x['precision']} | {x['recall']} |" for x in sens]
    lines += ["", "## Folds", "", "| fold | bundles | settings | P | R | F1 |", "|---|---|---|---|---|---|"]
    lines += [f"| {x['fold']} | {x['bundles']} | " + ", ".join(f"{g}={x[g]}" for g in SCORING_GRID + DECISION_GRID) +
              f" | {x['precision']} | {x['recall']} | {x['f1']} |" for x in cv_rows]
    (out / "report.md").write_text("\n".join(lines) + "\n")
    log.info("sweep: cross-validated P %.4f R %.4f F1 %.4f; best in sample F1 %s with %s -> %s", cvp, cvr, cvf, top["f1"], chosen, out)
    return chosen


# =========================================================================== main
def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--run", required=True, help="embedding run name (output/<run>/)")
    p.add_argument("--name", default="default", help="name of this matching (match/<name>/)")
    p.add_argument("--root", type=Path, default=None, help="default: $EMBED_ROOT or ~/embed_runs")
    p.add_argument("--pkg-prefix", default="units", help="package archives: <prefix>-partNNN.tgz")
    p.add_argument("--bundle-prefix", default="bundle-units", help="bundle archives: <prefix>-partNNN.tgz")
    p.add_argument("--queries", default="bundle", choices=["bundle", "originals"],
                   help="bundle units (default) or the unminified originals they come from (upper bound)")
    p.add_argument("--kinds", default=",".join(KINDS))
    p.add_argument("--skip-packages", default="", help="comma-separated packages left out of the index")
    p.add_argument("--workdir", type=Path, default=None, help="where archives are unpacked (default: $TMPDIR)")
    p.add_argument("--device", default="auto")
    # search
    p.add_argument("--k", type=int, default=50, help="neighbours kept per query unit")
    p.add_argument("--dims", type=int, default=0, help="use the first N dims (Matryoshka); 0 = all")
    p.add_argument("--cross-kind", action="store_true", help="search all kinds together (default: same kind only)")
    p.add_argument("--query-block", type=int, default=1024)
    p.add_argument("--row-block", type=int, default=1_000_000)
    # scoring
    p.add_argument("--tau", type=float, default=0.85, help="minimum similarity of a candidate package")
    p.add_argument("--delta", type=float, default=0.03, help="candidates within delta of the unit's best similarity")
    p.add_argument("--full-tokens", type=float, default=256, help="units with this many tokens get full size weight")
    p.add_argument("--window", type=int, default=8, help="area: neighbour units within this many positions")
    p.add_argument("--lone", type=float, default=0.5, help="area: factor of a vote with no neighbour for the package")
    p.add_argument("--explain-iters", type=int, default=3)
    p.add_argument("--min-score", type=float, default=2.0, help="report a package at this score (exclusive)")
    p.add_argument("--min-units", type=int, default=2, help="... and this many credited units")
    p.add_argument("--max-packages", type=int, default=100, help="packages kept per bundle in packages/<bid>.json")
    p.add_argument("--version-packages", type=int, default=30, help="versions are ranked for this many top packages")
    p.add_argument("--top-versions", type=int, default=20)
    p.add_argument("--near", type=float, default=0.01, help="near set: versions within this fraction of the best")
    p.add_argument("--known-packages", action="store_true",
                   help="Aletheia's setting: each bundle's packages are given (its ground truth); only their versions "
                        "are found and evaluated (no search over all packages; --tau, --delta apply)")
    p.add_argument("--rescore", action="store_true", help="reuse this matching's saved neighbours (same search settings)")
    p.add_argument("--neighbors-from", default=None, help="reuse the saved neighbours of matching NAME (same search settings)")
    p.add_argument("--rebuild-index", action="store_true")
    # threshold sweep
    p.add_argument("--sweep", action="store_true",
                   help="try every combination of the --sweep-* values (saved neighbours, no new search), choose by "
                        "cross-validation over bundles, then run the full matching with the choice (results in "
                        "sweep/ and as usual)")
    p.add_argument("--sweep-tau", default="0.70,0.75,0.80,0.85,0.90,0.95")
    p.add_argument("--sweep-delta", default="0.01,0.03,0.05")
    p.add_argument("--sweep-window", default="4,16")
    p.add_argument("--sweep-lone", default="0.5,1.0", help="1.0 = no area factor")
    p.add_argument("--sweep-min-score", default="0.5,1,2,3,5,8,13,20")
    p.add_argument("--sweep-min-units", default="1,2,3")
    p.add_argument("--cv-folds", type=int, default=5)
    return p.parse_args(argv)


def main(argv=None) -> int:
    a = parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s", datefmt="%H:%M:%S")
    root = a.root or default_root()
    kinds = tuple(k for k in a.kinds.split(",") if k)
    skip = {s for s in a.skip_packages.split(",") if s}
    out = root / "match" / a.name
    out.mkdir(parents=True, exist_ok=True)
    work = (a.workdir or Path(os.environ.get("TMPDIR") or "/tmp")) / f"match_{a.name}_{os.getpid()}"
    t0 = time.time()
    try:
        # 1 index (shared by every matching of the same run, kinds and skipped packages)
        idx_key = {"run": a.run, "pkg_prefix": a.pkg_prefix, "kinds": list(kinds), "skip_packages": sorted(skip)}
        idx_dir = root / "match" / "_index" / re.sub(r"[^A-Za-z0-9_.-]+", "_", f"{a.run}_{a.pkg_prefix}_{len(kinds)}k_{hashlib.sha256(json.dumps(idx_key, sort_keys=True).encode()).hexdigest()[:10]}")
        if a.rebuild_index or not (idx_dir / "meta.json").exists() or json.loads((idx_dir / "key.json").read_text()) != idx_key:
            shutil.rmtree(idx_dir, ignore_errors=True)
            build_index(root, a.run, a.pkg_prefix, idx_dir, work, skip, kinds)
            (idx_dir / "key.json").write_text(json.dumps(idx_key))
        index = Index(idx_dir)
        (out / "index").mkdir(exist_ok=True)
        for f in ("rows.npz", "meta.json"):
            if not (out / "index" / f).exists():
                try:
                    os.link(idx_dir / f, out / "index" / f)
                except OSError:
                    shutil.copy2(idx_dir / f, out / "index" / f)
        # 2 search
        bundles = load_bundles(root, a.run, a.bundle_prefix, a.queries, work, kinds)
        if a.known_packages:  # versions of the given packages only: no search, no package detection
            (out / "config.json").write_text(json.dumps(vars(a) | {"root": str(root), "workdir": str(work)}, indent=1, default=str))
            s = run_known(index, bundles, a, out)
            log.info("known packages: %s scored instances, correct %s%%, correct & unique %s%%, top-1 exact %s%%, "
                     "mean tied %s  (%.1f min) -> %s", s["scored_instances"], s["correct_pct"], s["correct_unique_pct"],
                     s["exact_top1_pct"], s["mean_tied_versions"], (time.time() - t0) / 60, out)
            return 0
        search_cfg = {k: getattr(a, k) for k in SEARCH_KEYS} | {"kinds": list(kinds), "index": str(idx_dir)}
        src = root / "match" / a.neighbors_from if a.neighbors_from else out
        cfg_file = src / "search.json"
        nb_dir = src / "neighbors"
        same = cfg_file.exists() and json.loads(cfg_file.read_text()) == search_cfg and all((nb_dir / f"{b.id}.npz").exists() for b in bundles)
        if (a.rescore or a.neighbors_from) and same:
            log.info("reusing saved neighbours in %s", nb_dir)
        else:
            if a.rescore or a.neighbors_from:
                log.warning("saved neighbours in %s missing or made with other search settings; searching again", nb_dir)
            nb_dir, cfg_file = out / "neighbors", out / "search.json"
            shutil.rmtree(nb_dir, ignore_errors=True)
            search(index, bundles, a.k, a.dims, a.cross_kind, a.device, a.query_block, a.row_block, nb_dir)
            cfg_file.write_text(json.dumps(search_cfg, indent=1))
        if a.sweep:  # try every threshold combination, choose by cross-validation, then run with the choice
            best = sweep(index, bundles, nb_dir, a, out / "sweep")
            for k_, v_ in best.items():
                setattr(a, k_, v_)
            log.info("running the full matching with the selected settings: %s", best)
        (out / "config.json").write_text(json.dumps(vars(a) | {"root": str(root), "workdir": str(work)}, indent=1, default=str))
        s = run_full(index, bundles, nb_dir, a, out)
        log.info("packages: P %s R %s AP %s | versions inclusion %s | units acc@1 %s  (%.1f min) -> %s",
                 s["packages"]["precision"], s["packages"]["recall"], s["packages"]["average_precision"],
                 s["versions_of_all_true_packages"]["inclusion"], s["units"].get("all", {}).get("acc@1"),
                 (time.time() - t0) / 60, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The unit index: every package unit's vector, with its package and the versions it occurs in, and the bundle units.

Inputs (as embed.py leaves them under a run folder <root>):
  input/<prefix>*.tgz                   units: <pkg>.units.jsonl (packages), <bundle>.bundle.jsonl + .summary.json (bundles)
  output/<run>/<prefix>*.embeddings.tgz  their vectors: <name>.units.<model>.npz, <bundle>.bundle.<model>.npz

The index folder (built once by build_index):
  emb.npy     float16 vectors, one row per package unit, sorted by kind, then package
  rows.npz    per row: pkg, kind, id; its versions are ver_idx[ver_ptr[row]:ver_ptr[row + 1]] (global version numbers)
  meta.json   packages, versions (global version number -> version string), pkg_ver_start (versions of package p
              are pkg_ver_start[p] .. pkg_ver_start[p + 1] - 1), dim, kind_range, rows
"""
from __future__ import annotations

import json
import logging
import re
import shutil
import tarfile
from pathlib import Path

import numpy as np

KINDS = ("function", "object", "array", "regex", "class", "exports")   # as embeddings/hpc-code/common/records.py
KIND_ID = {k: i for i, k in enumerate(KINDS)}
log = logging.getLogger("unit_index")


def pkg_name(fs_name: str) -> str:
    """File name -> package name (@scope+name -> @scope/name)."""
    return fs_name.replace("+", "/", 1) if fs_name.startswith("@") else fs_name


def archives(folder: Path, prefix: str, suffix: str) -> list[Path]:
    """<prefix><suffix> and its parts <prefix>-partNNN<suffix>."""
    pattern = re.escape(prefix) + r"(-part\d+)?" + re.escape(suffix)
    return sorted(p for p in folder.glob(f"{prefix}*{suffix}") if p.is_file() and re.fullmatch(pattern, p.name))


def extract(archive: Path, dest: Path, suffixes: tuple[str, ...]) -> Path:
    """Unpack the regular files ending in suffixes into dest (once; nothing outside dest)."""
    if (dest / ".extracted").exists():
        return dest
    dest.mkdir(parents=True, exist_ok=True)
    root = dest.resolve()
    with tarfile.open(archive, "r:*") as tar:
        members = [m for m in tar.getmembers()
                   if m.isfile() and m.name.endswith(suffixes) and root in (root / m.name).resolve().parents]
        try:
            tar.extractall(dest, members=members, filter="data")
        except TypeError:   # Python without the filter argument
            tar.extractall(dest, members=members)
    (dest / ".extracted").write_text(str(archive))
    return dest


def both_archives(root: Path, run: str, prefix: str) -> tuple[list[Path], list[Path]]:
    vectors, units = archives(root / "output" / run, prefix, ".embeddings.tgz"), archives(root / "input", prefix, ".tgz")
    if not vectors or not units:
        raise SystemExit(f"no {prefix}*.embeddings.tgz in {root / 'output' / run} or no {prefix}*.tgz in {root / 'input'}")
    return vectors, units


def versions_of_line(line: str) -> list[str]:
    """The "versions" list of a units.jsonl line, without parsing its (possibly huge) text."""
    j = line.find('"versions":[', line.rfind(',"bytes":'))
    return json.loads(line[j + 11:line.find("]", j) + 1])


class Index:
    """A built index folder (see the top of this file)."""

    def __init__(self, d: Path):
        self.dir = d
        z = np.load(d / "rows.npz")
        self.row_pkg, self.row_kind, self.row_id = z["pkg"], z["kind"], z["id"]
        self.ver_ptr, self.ver_idx = z["ver_ptr"], z["ver_idx"]
        meta = json.loads((d / "meta.json").read_text())
        self.packages: list[str] = meta["packages"]
        self.versions: list[str] = meta["versions"]
        self.pkg_ver_start = np.asarray(meta["pkg_ver_start"])
        self.dim = meta["dim"]
        self.kind_range = {k: tuple(v) for k, v in meta["kind_range"].items()}
        self.pkg_of = {p: i for i, p in enumerate(self.packages)}
        # vectors: only embedding methods need them (JSNorm keeps just the unit list)
        self.emb = np.load(d / "emb.npy", mmap_mode="r") if (d / "emb.npy").exists() else None
        self._by_pkg = np.argsort(self.row_pkg, kind="stable")
        self._pkg_bounds = np.searchsorted(self.row_pkg[self._by_pkg], np.arange(len(self.packages) + 1))

    def rows_of_package(self, p: int) -> np.ndarray:
        return np.sort(self._by_pkg[self._pkg_bounds[p]:self._pkg_bounds[p + 1]])

    def n_versions(self, p: int) -> int:
        return int(self.pkg_ver_start[p + 1] - self.pkg_ver_start[p])


def build_index(root: Path, run: str, prefix: str, out: Path, work: Path, skip: set[str], kinds: tuple[str, ...]) -> None:
    """Build the index folder `out` from the package archives (packages in `skip` and kinds not in `kinds` left out)."""
    vector_archives, unit_archives = both_archives(root, run, prefix)
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "tmp"
    tmp.mkdir(exist_ok=True)
    npz_of = {f.name.split(".units.")[0]: f for a in vector_archives
              for f in extract(a, work / ("emb_" + a.name), (".npz",)).rglob("*.units.*.npz")}
    log.info("index: %d package vector files from %d archives", len(npz_of), len(vector_archives))

    # pass 1: per kind, the vectors go to a temporary file, their package, id and versions to a list
    files = {k: open(tmp / f"{k}.f16", "wb") for k in KINDS}
    rows = {k: {"pkg": [], "id": [], "vers": []} for k in KINDS}
    packages, versions, pkg_ver_start, dim = [], [], [0], None
    for a in unit_archives:
        for f in sorted(extract(a, work / ("units_" + a.name), (".units.jsonl",)).rglob("*.units.jsonl")):
            fs = f.name[:-len(".units.jsonl")]
            name = pkg_name(fs)
            if name in skip:
                continue
            if fs not in npz_of:
                log.warning("no vectors for %s (not embedded?)", name)
                continue
            z = np.load(npz_of[fs])
            ids, unit_kinds, emb = z["id"], z["kind"], z["embedding"]
            dim = dim or emb.shape[1]
            position = {str(i): n for n, i in enumerate(ids)}
            local: dict[str, int] = {}                    # this package's versions, numbered in order of appearance
            unit_versions: list = [None] * len(ids)
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    if line.startswith('{"id":"'):
                        n = position.get(line[7:line.index('"', 7)])
                        if n is not None:
                            unit_versions[n] = [local.setdefault(v, len(local)) for v in versions_of_line(line)]
            p, base = len(packages), len(versions)
            packages.append(name)
            versions.extend(sorted(local, key=local.get))
            pkg_ver_start.append(len(versions))
            for n in range(len(ids)):
                k = str(unit_kinds[n])
                if k in kinds and unit_versions[n] is not None:
                    files[k].write(np.ascontiguousarray(emb[n], dtype=np.float16).tobytes())
                    rows[k]["pkg"].append(p)
                    rows[k]["id"].append(str(ids[n]))
                    rows[k]["vers"].append([base + v for v in unit_versions[n]])
            log.info("index: %s %d units, %d versions", name, len(ids), len(local))
        shutil.rmtree(work / ("units_" + a.name), ignore_errors=True)
    for fh in files.values():
        fh.close()

    # pass 2: the kinds one after the other into emb.npy (copied in chunks: a kind can be larger than the memory)
    total = sum(len(r["pkg"]) for r in rows.values())
    emb_out = np.lib.format.open_memmap(out / "emb.npy", mode="w+", dtype=np.float16, shape=(total, dim))
    row_pkg, row_kind, row_id, ver_ptr, ver_idx, kind_range = [], [], [], [0], [], {}
    for k in KINDS:
        r, start = rows[k], len(row_pkg)
        n = len(r["pkg"])
        kind_range[k] = (start, start + n)
        if n:
            src = np.memmap(tmp / f"{k}.f16", dtype=np.float16, mode="r", shape=(n, dim))
            for c in range(0, n, 200_000):
                emb_out[start + c:start + min(n, c + 200_000)] = src[c:c + 200_000]
            del src
        row_pkg += r["pkg"]
        row_kind += [KIND_ID[k]] * n
        row_id += r["id"]
        for vs in r["vers"]:
            ver_idx += vs
            ver_ptr.append(len(ver_idx))
    emb_out.flush()
    del emb_out
    np.savez(out / "rows.npz", pkg=np.asarray(row_pkg, np.int32), kind=np.asarray(row_kind, np.int8),
             id=np.asarray(row_id), ver_ptr=np.asarray(ver_ptr, np.int64), ver_idx=np.asarray(ver_idx, np.int32))
    (out / "meta.json").write_text(json.dumps({"packages": packages, "versions": versions, "pkg_ver_start": pkg_ver_start,
                                               "dim": dim, "kind_range": kind_range, "rows": total}))
    shutil.rmtree(tmp, ignore_errors=True)
    log.info("index: %d rows, %d packages, %d package versions, dim %d -> %s", total, len(packages), len(versions), dim, out)


class Bundle:
    """One bundle's units (the queries): ids, kind, vectors, tokens, per unit its source-map truth, and the
    bundle's ground truth {package: version}."""

    def __init__(self, bid: str):
        self.id = bid
        self.ids: list[str] = []
        self.kind = np.zeros(0, np.int8)
        self.emb = np.zeros((0, 0), np.float16)
        self.ntok = np.zeros(0, np.int32)
        self.recs: list[dict] = []
        self.truth: dict[str, str] = {}


def load_bundles(root: Path, run: str, prefix: str, queries: str, work: Path, kinds: tuple[str, ...]) -> list[Bundle]:
    """Every bundle of the run, with its units and their vectors. queries: "bundle" (the units of the bundle) or
    "originals" (the unminified units it was built from)."""
    vector_archives, unit_archives = both_archives(root, run, prefix)
    suffix = ".bundle" if queries == "bundle" else ".originals"
    npz_of, jsonl_of, summary_of = {}, {}, {}
    for a in vector_archives:
        for f in extract(a, work / ("bemb_" + a.name), (".npz",)).rglob(f"*{suffix}.*.npz"):
            npz_of[f.name.rsplit(suffix + ".", 1)[0]] = f
    for a in unit_archives:
        d = extract(a, work / ("bunits_" + a.name), (".jsonl", ".summary.json"))
        jsonl_of |= {f.name[:-len(suffix + ".jsonl")]: f for f in d.rglob(f"*{suffix}.jsonl")}
        summary_of |= {f.name[:-len(".summary.json")]: f for f in d.rglob("*.summary.json")}
    out = []
    for bid in sorted(jsonl_of):
        if bid not in npz_of:
            log.warning("bundle %s has no vectors", bid)
            continue
        b = Bundle(bid)
        summary = json.loads(summary_of[bid].read_text()) if bid in summary_of else {}
        for gt in summary.get("groundTruth", []):   # "<package>@<version>"
            i = gt.rfind("@")
            if i > 0:
                b.truth[gt[:i]] = gt[i + 1:]
        recs = {}
        with open(jsonl_of[bid], encoding="utf-8") as fh:
            for line in filter(str.strip, fh):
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
        z = np.load(npz_of[bid])
        keep = [n for n, (i, k) in enumerate(zip(z["id"], z["kind"])) if str(k) in kinds and str(i) in recs]
        b.ids = [str(z["id"][n]) for n in keep]
        b.kind = np.asarray([KIND_ID[str(z["kind"][n])] for n in keep], np.int8)
        b.emb = z["embedding"][keep]
        b.ntok = z["n_tokens"][keep].astype(np.int32)
        b.recs = [recs[i] for i in b.ids]
        out.append(b)
    log.info("queries: %d bundles, %d %s units", len(out), sum(len(b.ids) for b in out), queries)
    return out

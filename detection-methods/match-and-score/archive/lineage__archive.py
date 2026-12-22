# ARCHIVE: the earlier version, replaced by the files in match-and-score/ (see archive/README.md). Kept runnable.
"""Function lineages: one function with all its edits, so that an edit is not a new birth.

A package unit's "where" (dataset/before-min/packages/<pkg>.units.jsonl) gives, per version, the file and the
structural path of the unit (e.g. "/#~1/Slick.prototype.slickAdd"). An edited function gets a new text and so a new
unit id, but keeps its file and path. A lineage key is (file, path); a lineage's versions are all versions in which
any unit with that key occurs.

For every index row that is the best match of some bundle unit in the similarity cache, this writes the versions of
its lineage(s) (the union when the unit occurs at several places):

  match/lineage-<prefix>.json   {package: {row: [versions]}}

Usage:
  python lineage.py --root ~/embed_runs_af --units dataset/top-50/units/before-min/packages
"""
from __future__ import annotations

import argparse
import json
import logging
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import simcache__archive as simcache  # noqa: E402

log = logging.getLogger("lineage")


def unit_file(units: Path, pkg: str) -> Path:
    return units / (pkg.replace("/", "+") + ".units.jsonl")


def lineages(path: Path, wanted_ids: set[str]) -> dict[str, set[str]]:
    """unit id -> versions of its lineage(s), for the wanted ids of one package."""
    key_versions: dict[tuple, set[str]] = defaultdict(set)
    id_keys: dict[str, set[tuple]] = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            keys = set()
            for w in r.get("where") or []:
                v, file, _line, upath = w[0], w[1], w[2], w[3]
                k = (r.get("kind"), file, upath)
                key_versions[k].add(v)
                keys.add(k)
            if r["id"] in wanted_ids:
                id_keys[r["id"]] = keys
    out = {}
    for uid, keys in id_keys.items():
        vs: set[str] = set()
        for k in keys:
            vs |= key_versions[k]
        out[uid] = vs
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--units", type=Path, required=True, help="before-min packages folder (units with 'where')")
    ap.add_argument("--pkg-prefix", default="units-complete")
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    root = a.root.resolve()
    cache = root / "match" / f"simcache-{a.pkg_prefix}"
    t0 = time.time()
    need: dict[str, set[int]] = defaultdict(set)
    index_name = None
    for f in sorted(cache.glob("*.npz")):
        d = simcache.load(f)
        index_name = index_name or d["meta"].get("index")
        for p, x in d["packages"].items():
            need[p] |= {int(r) for r in x["row"] if r >= 0}
    idx = next((root / "match" / "_index").glob(f"*{Path(str(index_name)).name}*")) if index_name else None
    if idx is None or not (idx / "rows.npz").exists():
        idx = next(p for p in (root / "match" / "_index").iterdir() if a.pkg_prefix in p.name)
    ids = np.load(idx / "rows.npz")["id"]
    log.info("index %s; %d packages, %d rows needed", idx.name, len(need), sum(map(len, need.values())))
    out, missing = {}, 0
    for i, (p, rows) in enumerate(sorted(need.items())):
        f = unit_file(a.units, p)
        if not f.exists():
            log.warning("no unit file for %s", p)
            continue
        row_id = {r: str(ids[r]) for r in rows}
        lin = lineages(f, set(row_id.values()))
        out[p] = {}
        for r, uid in row_id.items():
            if uid in lin:
                out[p][str(r)] = sorted(lin[uid])
            else:
                missing += 1
        if i % 25 == 0:
            log.info("%d/%d packages", i + 1, len(need))
    dst = root / "match" / f"lineage-{a.pkg_prefix}.json"
    dst.write_text(json.dumps(out))
    log.info("wrote %s (%d rows without a unit line) in %.0fs", dst, missing, time.time() - t0)
    return 0


if __name__ == "__main__":
    sys.exit(main())

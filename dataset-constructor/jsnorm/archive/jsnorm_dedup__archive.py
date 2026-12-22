"""ARCHIVE (side experiment; the reported JSNorm results do not use it, detect.py --dedup does the same merge). Deduplicated JSNorm dataset: per package, one entry per distinct (kind, normalised text).

Many package units differ only in what jsnorm.mjs normalises away (local names, literal style, ...). Here they become
ONE entry whose versions are the union of theirs:

  <out>/<pkg>.units.jsonl   {"id": first unit's id, "kind", "norm", "versions": [...], "ids": [all unit ids],
                             "names": [distinct structural names]}
  <out>/summary.json        per package: units, entries

Inputs: the normalised texts (detect.py's _work/norm-units/<pkg>.norm.jsonl) and the original unit files
(<pkg>.units.jsonl: kind, name, versions). Nothing is changed in either.

  python dataset-constructor/jsnorm/archive/jsnorm_dedup__archive.py --norm detection-methods/jsnorm/runs/top-50/_work/norm-units \
      --units dataset/top-50/units/after-min/packages --out dataset/top-50/jsnorm-dedup
"""
from __future__ import annotations

import argparse
import json
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path


def one(job) -> tuple[str, int, int]:
    norm_f, unit_f, out_f = job
    norm = {}
    with open(norm_f, "rb") as fh:
        for line in fh:          # binary lines: only "\n" separates records
            if line.strip():
                r = json.loads(line)
                norm[r["id"]] = r["norm"]
    entries: dict[tuple, dict] = {}
    n = 0
    with open(unit_f, "rb") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            n += 1
            key = (r["kind"], norm[r["id"]])
            e = entries.get(key)
            if e is None:
                e = entries[key] = {"id": r["id"], "kind": r["kind"], "norm": key[1], "versions": set(), "ids": [],
                                    "names": set()}
            e["versions"].update(r.get("versions") or [])
            e["ids"].append(r["id"])
            if r.get("name"):
                e["names"].add(r["name"])
    tmp = out_f.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as fo:
        for e in entries.values():
            e["versions"], e["names"] = sorted(e["versions"]), sorted(e["names"])
            fo.write(json.dumps(e, ensure_ascii=False) + "\n")
    os.replace(tmp, out_f)
    return unit_f.name[:-len(".units.jsonl")], n, len(entries)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--norm", type=Path, required=True)
    ap.add_argument("--units", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for nf in sorted(a.norm.glob("*.norm.jsonl")):
        stem = nf.name[:-len(".norm.jsonl")]
        uf = a.units / f"{stem}.units.jsonl"
        if uf.exists():
            jobs.append((nf, uf, a.out / f"{stem}.units.jsonl"))
    jobs.sort(key=lambda j: -j[1].stat().st_size)
    summary = {}
    with ProcessPoolExecutor(a.jobs) as ex:
        for pkg, n, m in ex.map(one, jobs):
            summary[pkg] = {"units": n, "entries": m}
    tot_u = sum(x["units"] for x in summary.values())
    tot_e = sum(x["entries"] for x in summary.values())
    (a.out / "summary.json").write_text(json.dumps({"packages": len(summary), "units": tot_u, "entries": tot_e,
                                                    "per_package": summary}, indent=1))
    print(f"{len(summary)} packages: {tot_u} units -> {tot_e} entries ({tot_e / max(tot_u, 1):.1%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

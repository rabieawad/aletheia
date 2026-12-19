"""Aletheia version detection on the crawled website code (input/bundles/), scored with the ORIGINAL evaluation.

What is matched (as is: no transpilation, query_transpile false): for every row of ground-truth/ground-truth-clean.csv
the crawled file it names (input/bundles/<site>/<file>). One "bundle" = one (site, file); its ground truth = the
clean rows of that file. Matching is Aletheia's no-compartment mode (detection-methods/aletheia/tools/aletheia_tools/detect.py): the file
is tokenized once by dolospy and matched (matchTokens) against the index of every ground-truth library of that file;
score = covered / leftTotal (shared fingerprints / fingerprints of the file); ties are kept.
(Compartment mode needs module -> package names from a source map; the crawled files have none.)

Databases (indexes merged per package with reindex.merge_index; nothing in the source work folders changes):
  complete  work/ (npm) + work-cdn/ + work-github/ + work-repair/  -> work-detect/index-complete/
  npm       work/ only                                              -> work/index/ as is

Scoring: real_version_detection() of the original real-aletheia.ipynb via detection-methods/aletheia/tools/aletheia_tools/evaluate.py
(major / minor / patch correct %, ties count as correct, instances whose true version is not indexed are skipped).
-> work-detect/<db>/bundles/<id>/result.no-compartments.json, work-detect/<db>/results/{metrics.json, detections.csv}
   work-detect/rows.csv (one row per ground-truth row, both databases)

Usage (repository root): .venv/bin/python dataset-constructor/debun/detect_sites.py
"""
import csv
import dataclasses
import json
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[2] / "results/debun")
REPO = PROJ.parents[1]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/tools"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
from aletheia_tools.config import load_config  # noqa: E402
from aletheia_tools.detect import best_versions  # noqa: E402
from aletheia_tools.evaluate import evaluate  # noqa: E402
from aletheia_tools.reindex import merge_index  # noqa: E402
from aletheia_tools.util import fs_name, load_dolospy, write_json  # noqa: E402

OUT = PROJ / "work-detect"
SOURCES = ["work", "work-cdn", "work-github", "work-repair"]


def merged_index(pkg: str) -> Path:
    dest = OUT / "index-complete" / f"{fs_name(pkg)}.index.json"
    if dest.exists():
        return dest
    m = None
    for w in SOURCES:
        f = PROJ / w / "index" / f"{fs_name(pkg)}.index.json"
        if f.exists():
            m = merge_index(m, json.loads(f.read_text()))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(m))
    return dest


def main():
    cfg = load_config(str(PROJ.parents[1] / "configs/debun/aletheia.yaml"))
    dolospy = load_dolospy(cfg)
    rows = list(csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth/ground-truth-clean.csv")))
    for r in rows:  # version as the index names it: "2.1" -> "2.1.0" (swfobject 2.1 is indexed as 2.1.0)
        parts = r["version"].split(".")
        r["version"] = ".".join(parts + ["0"] * (3 - len(parts)))
    files, skipped = {}, []
    for r in rows:
        path = PROJ.parents[1] / "dataset/debun/input/bundles" / r["site"] / r["file"] if r["file"] else None
        if not path or not path.is_file():
            skipped.append((r["site"], r["npm_package"], r["version"], "no crawled file named in the ground truth"))
            continue
        files.setdefault((r["site"], r["file"]), []).append(r)
    dbs = {"complete": lambda p: merged_index(p), "npm": lambda p: PROJ / "work/index" / f"{fs_name(p)}.index.json"}
    idx_cache = {}
    per_row = []
    for n, ((site, file), rs) in enumerate(sorted(files.items()), 1):
        code = (PROJ.parents[1] / "dataset/debun/input/bundles" / site / file).read_text(errors="replace")
        tokens = dolospy.tokenize(code)
        bid = (site + "__" + file).replace("/", "__")[:200]
        for db, where in dbs.items():
            sims = {}
            for r in rs:
                pkg = r["npm_package"]
                key = (db, pkg)
                if key not in idx_cache:
                    f = where(pkg)
                    idx_cache[key] = dolospy.Index.deserialize(f.read_text()) if f.exists() else None
                ix = idx_cache[key]
                if ix is not None:
                    sims[pkg] = {p.right: {"covered": p.covered, "leftTotal": p.leftTotal, "rightTotal": p.rightTotal}
                                 for p in ix.matchTokens(tokens)}
            res = {"id": bid, "mode": "no-compartments", "site": site, "file": file,
                   "groundTruth": sorted({f"{r['npm_package']}@{r['version']}" for r in rs}),
                   "similarities": sims, "noCompartments": True, "queryTranspiled": False,
                   "detected": best_versions(sims)}
            (OUT / db / "bundles" / bid).mkdir(parents=True, exist_ok=True)
            write_json(OUT / db / "bundles" / bid / "result.no-compartments.json", res)
            for r in rs:
                d = res["detected"].get(r["npm_package"], {})
                per_row.append({"db": db, "site": site, "library": r["npm_package"], "true_version": r["version"],
                                "detected": ";".join(d.get("versions", [])), "score": round(d.get("score", 0), 4),
                                "tied": len(d.get("versions", [])),
                                "true_indexed": r["version"] in sims.get(r["npm_package"], {}),
                                "exact": r["version"] in d.get("versions", []), "source": r["source"], "file": file})
        if n % 20 == 0:
            print(f"{n}/{len(files)} files", flush=True)
    with open(OUT / "rows.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(per_row[0]))
        w.writeheader()
        w.writerows(per_row)
    summary = {"skipped_rows": skipped, "files": len(files)}
    for db in dbs:
        c = cfg.with_work_dir(str(OUT / db), modes=["no-compartments"])
        c.ensure_dirs()
        summary[db] = evaluate(c)["no-compartments"]
    write_json(OUT / "summary.json", summary)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

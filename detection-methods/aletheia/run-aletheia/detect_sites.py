"""Aletheia version detection on the crawled website code (input/bundles/), scored with the ORIGINAL evaluation.

What is matched (as is: no transpilation, query_transpile false): for every row of ground-truth/ground-truth-clean.csv
the crawled file it names (input/bundles/<site>/<file>). One "bundle" = one (site, file); its ground truth = the
clean rows of that file. Matching is Aletheia's no-compartment mode (detection-methods/aletheia/run-aletheia/aletheia_runner/detect.py): the file
is tokenized once by dolospy and matched (matchTokens) against the index of every ground-truth library of that file;
score = covered / leftTotal (shared fingerprints / fingerprints of the file); ties are kept.
(Compartment mode needs module -> package names from a source map; the crawled files have none.)

Database: detection-methods/aletheia/indexes/debun/fingerprints/index/, one fingerprint index per library with every
version from all sources (npm, CDN, GitHub, repaired), merged with reindex.merge_index when it was built.

Scoring: real_version_detection() of the original real-aletheia.ipynb via detection-methods/aletheia/run-aletheia/aletheia_runner/evaluate.py
(major / minor / patch correct %, ties count as correct, instances whose true version is not indexed are skipped).
-> work-detect/<db>/bundles/<id>/result.no-compartments.json, work-detect/<db>/results/{metrics.json, detections.csv}
   work-detect/rows.csv (one row per ground-truth row, both databases)

Usage (repository root): .venv/bin/python detection-methods/aletheia/run-aletheia/detect_sites.py
"""
import csv
import dataclasses
import json
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.detect import best_versions  # noqa: E402
from aletheia_runner.evaluate import evaluate  # noqa: E402
from aletheia_runner.reindex import merge_index  # noqa: E402
from aletheia_runner.util import fs_name, load_dolospy, write_json  # noqa: E402

OUT = PROJ / "work-detect"
INDEX = REPO / "detection-methods/aletheia/indexes/debun/fingerprints/index"   # merged per library (was index-complete/)


def merged_index(pkg: str) -> Path:
    """The library's fingerprint index: all sources (npm, CDN, GitHub, repaired) already merged into one file."""
    return INDEX / f"{fs_name(pkg)}.index.json"


def main():
    cfg = load_config(str(PROJ.parents[1] / "detection-methods/aletheia/configs/debun/aletheia.yaml"))
    dolospy = load_dolospy(cfg)
    rows = list(csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv")))
    for r in rows:  # version as the index names it: "2.1" -> "2.1.0" (swfobject 2.1 is indexed as 2.1.0)
        parts = r["version"].split(".")
        r["version"] = ".".join(parts + ["0"] * (3 - len(parts)))
    files, skipped = {}, []
    for r in rows:
        path = PROJ.parents[1] / "dataset/debun/website/bundles" / r["site"] / r["file"] if r["file"] else None
        if not path or not path.is_file():
            skipped.append((r["site"], r["npm_package"], r["version"], "no crawled file named in the ground truth"))
            continue
        files.setdefault((r["site"], r["file"]), []).append(r)
    dbs = {"complete": lambda p: merged_index(p)}   # the npm-only database (work/index) was deleted
    idx_cache = {}
    per_row = []
    for n, ((site, file), rs) in enumerate(sorted(files.items()), 1):
        code = (PROJ.parents[1] / "dataset/debun/website/bundles" / site / file).read_text(errors="replace")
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

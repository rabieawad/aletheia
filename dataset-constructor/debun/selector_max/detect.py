"""Aletheia's no-compartments detection on the crawled bundles with the database of the "max" file selector, scored
with the ORIGINAL evaluation, next to the current complete database (work-detect/complete/).

Database "maxsel": work-selector/index (npm versions, max selector) + work-cdn + work-github + work-repair, merged per
package with reindex.merge_index -> work-selector/index-complete/. Same bundles, ids, matching and scoring as
scripts/detect_sites.py; nothing outside work-selector/ is written.
  -> work-selector/detect/bundles/<id>/result.no-compartments.json, work-selector/detect/results/, compare.csv

Usage (repository root): .venv/bin/python dataset-constructor/debun/selector_max/detect.py [--work work-hand]
"""
import csv
import dataclasses
import json
import sys
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
sys.path.insert(0, str(REPO / "detection-methods/aletheia/tools"))
sys.path.insert(0, str(REPO / "dataset-constructor/units"))
from aletheia_tools.config import load_config  # noqa: E402
from aletheia_tools.detect import best_versions  # noqa: E402
from aletheia_tools.evaluate import evaluate, format_table  # noqa: E402
from aletheia_tools.reindex import merge_index  # noqa: E402
from aletheia_tools.util import fs_name, load_dolospy, write_json  # noqa: E402

# default: the max-selector database; "--work work-hand" scores the hand selection (work-hand/ already holds every
# source, so it is used alone)
OUT = PROJ / (sys.argv[sys.argv.index("--work") + 1] if "--work" in sys.argv else "work-selector")
SOURCES = [OUT] if OUT.name in ("work-hand", "work-explicit", "work-react-dom", "work-original", "work-final") else [OUT, PROJ / "work-cdn", PROJ / "work-github", PROJ / "work-repair"]


def merged_index(pkg):
    dest = OUT / "index-complete" / f"{fs_name(pkg)}.index.json"
    if not dest.exists():
        m = None
        for w in SOURCES:
            f = w / "index" / f"{fs_name(pkg)}.index.json"
            if f.exists():
                m = merge_index(m, json.loads(f.read_text()))
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(m))
    return dest


def main():
    cfg = load_config(str(PROJ.parents[1] / "configs/debun/aletheia.yaml"))
    dp = load_dolospy(cfg)
    rows = list(csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth/ground-truth-clean.csv")))
    files = {}
    for r in rows:
        parts = r["version"].split(".")
        r["version"] = ".".join(parts + ["0"] * (3 - len(parts)))
        p = PROJ.parents[1] / "dataset/debun/input/bundles" / r["site"] / r["file"] if r["file"] else None
        if p and p.is_file():
            files.setdefault((r["site"], r["file"]), []).append(r)
    ixs = {}
    det = OUT / "detect"
    for (site, file), rs in sorted(files.items()):
        bid = (site + "__" + file).replace("/", "__")[:200]
        tokens = dp.tokenize((PROJ.parents[1] / "dataset/debun/input/bundles" / site / file).read_text(errors="replace"))
        sims = {}
        for r in rs:
            pkg = r["npm_package"]
            if pkg not in ixs:
                ixs[pkg] = dp.Index.deserialize(merged_index(pkg).read_text())
            sims[pkg] = {p.right: {"covered": p.covered, "leftTotal": p.leftTotal, "rightTotal": p.rightTotal}
                         for p in ixs[pkg].matchTokens(tokens)}
        res = {"id": bid, "mode": "no-compartments", "site": site, "file": file,
               "groundTruth": sorted({f"{r['npm_package']}@{r['version']}" for r in rs}), "similarities": sims,
               "noCompartments": True, "queryTranspiled": False, "detected": best_versions(sims)}
        (det / "bundles" / bid).mkdir(parents=True, exist_ok=True)
        write_json(det / "bundles" / bid / "result.no-compartments.json", res)
    c = cfg.with_work_dir(str(det), modes=["no-compartments"])
    c.ensure_dirs()
    new = evaluate(c)
    old = json.loads((PROJ / "work-detect/complete/results/metrics.json").read_text())
    print("CURRENT complete database\n" + format_table(old) + f"\n\n{OUT.name} database\n" + format_table(new))
    # per instance
    def load(p):
        return {(r["bundle"], r["package"]): r for r in csv.DictReader(open(p))}
    a = load(PROJ / "work-detect/complete/results/detections.csv")
    b = load(det / "results/detections.csv")
    out = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k, {}), b.get(k, {})
        out.append({"bundle": k[0], "package": k[1], "true": x.get("true_version") or y.get("true_version"),
                    "before": x.get("detected_versions"), "before_status": x.get("status"),
                    "after": y.get("detected_versions"), "after_status": y.get("status")})
    with open(OUT / "compare.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    for o in out:
        if o["before_status"] != o["after_status"]:
            print(f"{o['before_status']:>8} -> {o['after_status']:<8} {o['package']}@{o['true']} {o['bundle'].split('__')[0]}: "
                  f"{(o['before'] or '')[:40]} -> {(o['after'] or '')[:40]}")


if __name__ == "__main__":
    main()

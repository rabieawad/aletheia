"""Everything Marvin needs for embeddings, matching and the similarity cache of the DEBUN real-world evaluation, as
a NEW, standalone embedding root (its own folder on Marvin; nothing of the earlier runs is used or touched).

  1. site bundles   work-detect/sites/<bid>/bundle.js (hard link to the crawled file, as is) + meta.json
                    {"groundTruth": [pkg@version]}; <bid> = the bundle id of detection-methods/aletheia/run-aletheia/detect_sites.py, so the embedding
                    results line up with Aletheia's (work-detect/complete/bundles/<bid>/result.no-compartments.json)
  2. bundle units   dataset-constructor/units/extract_bundle_units.mjs --kinds function -> work-detect/site-units/
                    (every function occurrence of each crawled file, NOT minified: the real-world code as shipped)
  3. archives       units-partNNN.tgz         package units, unified across npm/cdnjs/GitHub/repairs, minified copy
                                              (work-units/dataset/after-min/packages), functions only
                    bundle-units-partNNN.tgz  the site bundle units of step 2
  4. aletheia       aletheia-debun.tgz: Aletheia's results on the same bundles (eval_aletheia.py --aletheia)
-> results/debun/marvin-upload/

Usage (repository root): .venv/bin/python detection-methods/embeddings/prepare-marvin-data/prepare_marvin.py
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
SITES = PROJ / "work-detect/sites"
UNITS = PROJ / "work-detect/site-units"
OUT = PROJ / "marvin-upload"


def main():
    # 1. site bundles (the same grouping and ids as run-aletheia/detect_sites.py)
    rows = list(csv.DictReader(open(PROJ.parents[1] / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv")))
    files = {}
    for r in rows:
        parts = r["version"].split(".")
        r["version"] = ".".join(parts + ["0"] * (3 - len(parts)))
        p = PROJ.parents[1] / "dataset/debun/website/bundles" / r["site"] / r["file"] if r["file"] else None
        if p and p.is_file():
            files.setdefault((r["site"], r["file"]), []).append(r)
    if SITES.exists():
        shutil.rmtree(SITES)
    for (site, file), rs in sorted(files.items()):
        bid = (site + "__" + file).replace("/", "__")[:200]
        d = SITES / bid
        d.mkdir(parents=True)
        os.link(PROJ.parents[1] / "dataset/debun/website/bundles" / site / file, d / "bundle.js")
        (d / "meta.json").write_text(json.dumps({"site": site, "file": file, "groundTruth":
                                                 sorted({f"{r['npm_package']}@{r['version']}" for r in rs})}))
    print(f"{len(files)} site bundles -> {SITES}")
    # 2. bundle units
    if UNITS.exists():
        shutil.rmtree(UNITS)
    UNITS.mkdir(parents=True)
    env = dict(os.environ, PATH=str(REPO / ".deps/node/bin") + os.pathsep + os.environ["PATH"])
    r = subprocess.run(["node", "--max-old-space-size=8192", "--stack-size=20000",
                        str(REPO / "dataset-constructor/units/extract_bundle_units.mjs"), "--bundles", str(SITES), "--out", str(UNITS), "--kinds", "function"],
                       env=env, capture_output=True, text=True)
    (PROJ / "work-detect/site-units.log").write_text(r.stdout + r.stderr)
    print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-2000:])
    if r.returncode:
        sys.exit("bundle unit extraction failed (see work-detect/site-units.log)")
    # 3. archives (full texts)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    sys.path.insert(0, str(Path(__file__).resolve().parent))   # delta_units.py, next to this file
    from delta_units import pack
    pack(sorted((PROJ / "work-units/dataset/after-min/packages").glob("*.units.jsonl")), "units", OUT, 500)
    pack(sorted(UNITS.glob("*.bundle.jsonl")), "bundle-units", OUT, 500)
    # 4. Aletheia's results on the same bundles
    with tarfile.open(OUT / "aletheia-debun.tgz", "w:gz") as t:
        for f in sorted((PROJ / "work-detect/complete/bundles").glob("*/result.no-compartments.json")):
            t.add(f, arcname=f"aletheia-debun/{f.parent.name}/{f.name}")
    print("->", OUT)


if __name__ == "__main__":
    main()

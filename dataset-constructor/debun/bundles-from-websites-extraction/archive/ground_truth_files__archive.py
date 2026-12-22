"""ARCHIVE (replaced by ../ground_truth_files.py). Take the files named by the clean ground truth out of the crawled websites, one folder per file.

    python dataset-constructor/debun/bundles-from-websites-extraction/ground_truth_files.py

Input:  dataset/debun/website/bundles/<site>/...          the crawled websites (DEBUN's Zenodo crawl)
        dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv   site, file, npm_package, version per row
Output: dataset/debun/bundles-from-websites/<group>/<id>/
          bundle.js   hard link to the crawled file (same bytes, no copy)
          meta.json   {"site", "file", "groundTruth": ["pkg@version", ...], "bundlers": [...]}
        <group> = bundler-detected / bundler-not-detected, by Aletheia's own bundler detector
                  (identify_bundlers.mjs); "not detected" does not mean the file is not bundled.
        <id>    = site + "__" + file path with "/" -> "__" (the bundle id every method's results use)
        bundlers.json  the detector's output for every file

These 139 files (163 rows) are the files every method was evaluated on, one file at a time.
"""
import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
CRAWL = REPO / "dataset/debun/website/bundles"
TRUTH = REPO / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv"
OUT = REPO / "dataset/debun/bundles-from-websites"
NODE = REPO / ".deps/node/bin/node"


def main():
    # 1. the files and their ground truth (a file holding two libraries has two rows)
    truth = {}
    for r in csv.DictReader(open(TRUTH)):
        if (CRAWL / r["site"] / r["file"]).is_file():
            version = ".".join(r["version"].split(".") + ["0"] * (3 - len(r["version"].split("."))))  # 2.1 -> 2.1.0
            truth.setdefault((r["site"], r["file"]), set()).add(f"{r['npm_package']}@{version}")

    # 2. which bundler made each file
    paths = [str(CRAWL / site / file) for site, file in truth]
    found = subprocess.run([str(NODE), str(Path(__file__).parent.parent / "identify_bundlers.mjs")],
                           input=json.dumps(paths), capture_output=True, text=True, check=True).stdout
    bundlers = json.loads(found)

    # 3. one folder per file
    for group in ("bundler-detected", "bundler-not-detected"):
        shutil.rmtree(OUT / group, ignore_errors=True)
    by_id = {}
    for (site, file), gt in sorted(truth.items()):
        bid = (site + "__" + file).replace("/", "__")[:200]
        b = bundlers[str(CRAWL / site / file)]
        folder = OUT / ("bundler-detected" if b else "bundler-not-detected") / bid
        folder.mkdir(parents=True)
        os.link(CRAWL / site / file, folder / "bundle.js")
        (folder / "meta.json").write_text(json.dumps({"site": site, "file": file, "groundTruth": sorted(gt), "bundlers": b}))
        by_id[bid] = b
    (OUT / "bundlers.json").write_text(json.dumps(by_id, indent=1))
    print(f"{len(truth)} files: {sum(map(bool, by_id.values()))} bundler detected, "
          f"{sum(not b for b in by_id.values())} not detected -> {OUT}")


if __name__ == "__main__":
    main()

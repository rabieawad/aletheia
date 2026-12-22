"""Take the files the clean ground truth names out of the crawled websites: one folder per file.

    python dataset-constructor/debun/bundles-from-websites-extraction/ground_truth_files.py

Input:  dataset/debun/website/bundles/<site>/<file>                    the crawled websites (DEBUN's Zenodo crawl)
        dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv   made by extract_ground_truth.py
Output: dataset/debun/bundles-from-websites/
          bundler-detected/<id>/      Aletheia's own bundler detector (identify_bundlers.mjs) recognises the file
          bundler-not-detected/<id>/  it does not (the file may still be a bundle)
              bundle.js   hard link to the crawled file (same bytes, no copy)
              meta.json   {"site", "file", "groundTruth": ["pkg@version", ...], "bundlers": [...]}
          bundlers.json   the detector's answer for every file
        <id> = site + "__" + file, with "/" -> "__" (the id every method's results use)
"""
import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
CRAWL = REPO / "dataset/debun/website/bundles"
TRUTH = REPO / "dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv"
OUT = REPO / "dataset/debun/bundles-from-websites"
NODE = REPO / ".deps/node/bin/node"


def main():
    # 1. the files and their libraries (a file with two libraries has two rows); versions as x.y.z
    truth = {}
    for r in csv.DictReader(open(TRUTH)):
        if (CRAWL / r["site"] / r["file"]).is_file():
            parts = r["version"].split(".")
            version = ".".join(parts + ["0"] * (3 - len(parts)))  # 2.1 -> 2.1.0
            truth.setdefault((r["site"], r["file"]), set()).add(f"{r['npm_package']}@{version}")

    # 2. which bundler made each file
    paths = [str(CRAWL / site / file) for site, file in truth]
    detector = subprocess.run([str(NODE), str(Path(__file__).with_name("identify_bundlers.mjs"))],
                              input=json.dumps(paths), capture_output=True, text=True, check=True)
    bundlers = json.loads(detector.stdout)

    # 3. one folder per file
    for group in ("bundler-detected", "bundler-not-detected"):
        shutil.rmtree(OUT / group, ignore_errors=True)
    by_id = {}
    for (site, file), libraries in sorted(truth.items()):
        bid = (site + "__" + file).replace("/", "__")[:200]
        found = by_id[bid] = bundlers[str(CRAWL / site / file)]
        folder = OUT / ("bundler-detected" if found else "bundler-not-detected") / bid
        folder.mkdir(parents=True)
        os.link(CRAWL / site / file, folder / "bundle.js")
        (folder / "meta.json").write_text(json.dumps({"site": site, "file": file, "groundTruth": sorted(libraries),
                                                      "bundlers": found}))
    (OUT / "bundlers.json").write_text(json.dumps(by_id, indent=1))
    detected = sum(map(bool, by_id.values()))
    print(f"{len(truth)} files: {detected} bundler detected, {len(by_id) - detected} not detected -> {OUT}")


if __name__ == "__main__":
    main()

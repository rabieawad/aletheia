"""ARCHIVE (one-off measurement; output in results-old/jsnorm-dedup-check/). Is there deduplication left in the experimental-JSNorm index (top-50)? Read-only check.

Within a package the dataset already has one line per distinct normalised text (exact duplicates merged, versions
unioned). This measures what remains:
  1 literal-only variants: texts that become equal when every string literal -> S and every number -> N
  2 near duplicates: for a sample of entries, the best OTHER entry of the same package by 3-gram Dice
    (textcache.PackageText, as detection), share >= 0.95 / >= 0.90
  3 version spread: mean versions per entry, share of entries in a single version only
  4 across packages: texts that occur in more than one package (all 352 packages)

  .venv/bin/python dataset-constructor/jsnorm/archive/dedup_check__archive.py
"""
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "detection-methods/match-and-score"))   # simcache.py, match.py (master copy of the shared code)
sys.path.insert(0, str(R / "detection-methods/jsnorm/run-jsnorm"))
import detect as T  # noqa: E402   (JSNorm's text comparison, was textcache.py)

DS = R / "dataset/top-50/jsnorm/dataset"
SAMPLE_PKGS = ["bitmovin-player", "elkjs", "webpack", "yandex-metrica-watch", "@clerk/clerk-js", "echarts", "three",
               "pdfjs-dist", "instantsearch.js", "@ionic/core", "video.js", "mermaid"]
NQ = 300
MAX_INDEX = 100_000        # bitmovin-player (1.1 M entries): near duplicates within a random 100 k subset (lower bound)
STR = re.compile(r'"(?:[^"\\]|\\.)*"')
NUM = re.compile(r"(?<![\w$])-?(?:\d+\.?\d*(?:e[+-]?\d+)?)(?![\w$])")


def skeleton(n):
    return NUM.sub("N", STR.sub("S", n))


pk = json.loads((DS / "packages.json").read_text())
random.seed(3)
rows = []
for name in SAMPLE_PKGS:
    ents = [json.loads(l) for l in open(DS / pk[name]["file"], encoding="utf-8")]
    norms = [e["norm"] for e in ents]
    nv = len(pk[name]["versions"])
    vc = np.array([len(e["versions"]) for e in ents])
    sk = len(set(map(skeleton, norms)))
    idx = list(range(len(norms))) if len(norms) <= MAX_INDEX else random.sample(range(len(norms)), MAX_INDEX)
    sub = [norms[i] for i in idx]
    pt = T.PackageText(np.arange(len(sub)), np.ones(len(sub), np.int8), sub, 1)
    best = []
    for q in random.sample(range(len(sub)), min(NQ, len(sub))):
        s = max((s for i, s in pt.match(1, sub[q], 30) if i != q), default=0.0)
        best.append(s)
    best = np.array(best)
    r = {"package": name, "entries": len(norms), "versions": nv,
         "literal_only_merge_pct": round(100 * (1 - sk / len(norms)), 1),
         "near_dup_095_pct": round(100 * (best >= 0.95).mean(), 1), "near_dup_090_pct": round(100 * (best >= 0.90).mean(), 1),
         "median_best_other": round(float(np.median(best)), 3),
         "mean_versions_per_entry": round(float(vc.mean()), 1), "single_version_pct": round(100 * (vc == 1).mean(), 1),
         "near_dup_index": "all" if len(norms) <= MAX_INDEX else f"random {MAX_INDEX:,}"}
    rows.append(r)
    print(json.dumps(r), flush=True)
    del ents, norms, sub, pt

# across packages
seen = Counter()
for name, p in pk.items():
    for l in open(DS / p["file"], encoding="utf-8"):
        seen[hash(json.loads(l)["norm"])] += 1
multi = sum(1 for c in seen.values() if c > 1)
extra = sum(c - 1 for c in seen.values() if c > 1)
total = sum(seen.values())
cross = {"entries_all_packages": total, "distinct_texts": len(seen), "texts_in_2plus_packages": multi,
         "entries_saved_by_cross_package_merge": extra, "saved_pct": round(100 * extra / total, 2)}
print(json.dumps(cross))
(R / "results/jsnorm-dedup-check/dedup_check.json").write_text(json.dumps({"packages": rows, "across": cross}, indent=1))

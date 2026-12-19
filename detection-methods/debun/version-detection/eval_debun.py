"""DEBUN's own version ranking (debun-eval/src/scorer.ts, ported from debun-tosem26 lib-scorer), adapted to version
detection with the packages given (no compartments: the whole bundle, as DEBUN), scored by Aletheia's unmodified
real_version_detection() on the matched database, exactly as detection-methods/debun/version-detection/shared/eval_aletheia.py does.

Per bundle and given package, with the bundle's distinct POG hashes (function units, nodes > 6, as DEBUN):
  matches[v]  = number of the bundle's hashes that are hashes of version v (web blacklist removed)
  percentage  = matches[v] / hashCnt[v]          (hashCnt = distinct hashes of version v)
  kept        = matches[v] >= MIN_FUNCTION_COUNT and percentage > SCORE_THRESHOLD
  detected    = the kept versions with the highest percentage (ties all returned) = DEBUN's topVersions
Variants: "debun" (thresholds 5 / 0.2 as DEBUN), "debun-nothr" (no thresholds: highest percentage among versions
with at least one match).
Web blacklist (DEBUN: hashes on >= 60 % of the crawled sites): hashes in >= 60 % of this dataset's bundles.
Not ported: the birth-based duplicate filter (needs release dates of all libraries); a version's own duplicate
hashes cannot occur here (hashes are distinct per version).

  .venv/bin/python detection-methods/debun/version-detection/eval_debun.py debun|top-50
"""
import copy
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pog_lib import DATASETS, HERE, MIN_NODES, R, bundle_pogs, package_db, simcache  # noqa: E402

from eval_aletheia import load_original, run_original  # noqa: E402

MIN_FUNCTION_COUNT, SCORE_THRESHOLD, WEB_BLACKLIST = 5, 0.2, 0.6
MODE = "no-compartments"

ds = sys.argv[1]
cfg = DATASETS[ds]
files = {f.stem: f for f in cfg["truth"].glob("*.npz")}
bh = {}
for b in files:
    pogs = bundle_pogs(ds, b)
    bh[b] = {h for h, n in pogs.values() if h and n > MIN_NODES}
df = Counter(h for s in bh.values() for h in s)
black = {h for h, c in df.items() if c >= WEB_BLACKLIST * len(bh)}
print(f"{len(bh)} bundles; web blacklist (>= {WEB_BLACKLIST:.0%} of bundles): {len(black)} hashes", flush=True)


def debun_versions(hashes, db, allowed, thresholds):
    vers = db["versions"]
    keep = [i for i, v in enumerate(vers) if v in allowed]
    m = Counter()
    for h in hashes:
        for i in db["hv"].get(h, ()):
            m[i] += 1
    best, top = 0.0, []
    for i in keep:
        s, n = m.get(i, 0), db["hashCnt"][i]
        if s == 0 or n == 0:
            continue
        pct = s / n
        if thresholds and (s < MIN_FUNCTION_COUNT or not pct > SCORE_THRESHOLD):
            continue
        if pct > best:
            best, top = pct, [vers[i]]
        elif pct == best:
            top.append(vers[i])
    return [vers[i] for i in keep], top


ns = load_original()
al_all = [json.loads(f.read_text()) for f in sorted(cfg["aletheia"].glob(f"*/result.{MODE}.json"))]
summary, lines = {}, [f"# DEBUN-POG version detection on {ds}, scored by Aletheia's real_version_detection()", "",
                      f"No compartments, matched database. Web blacklist: {len(black)} hashes. "
                      f"Thresholds (debun): >= {MIN_FUNCTION_COUNT} matched functions, > {SCORE_THRESHOLD} of the "
                      "version's hashes.", "",
                      "| method | instances | correct major / minor / patch % | correct & unique % | tied mean / median |",
                      "|---|---|---|---|---|"]
dbs = {}
for variant, thr in (("debun", True), ("debun-nothr", False)):
    al_common, em_common, undetected = [], [], 0
    al_ret, em_ret = [], []   # only the package instances where the method returned a version
    for orig in al_all:
        f = files.get(orig["id"])
        if f is None:
            continue
        d = simcache.load(f)
        truth = d["meta"]["truth"]
        r = copy.deepcopy(orig)
        r["similarities"] = {}
        em = copy.deepcopy(orig)
        em["similarities"] = {}
        hashes = bh[orig["id"]] - black
        nodet = set()
        for pkg in d["packages"]:
            al_sims = orig.get("similarities", {}).get(pkg) or {}
            allowed = {v for v, x in al_sims.items() if x.get("rightTotal", 0) > 0} & set(d["packages"][pkg]["versions"])
            if not allowed:
                continue
            r["similarities"][pkg] = {v: x for v, x in al_sims.items() if v in allowed}
            if pkg not in dbs:
                dbs[pkg] = package_db(ds, pkg, d["packages"][pkg]["versions"])
            vs, det = debun_versions(hashes, dbs[pkg], allowed, thr)
            undetected += not det
            if not det:
                nodet.add(pkg)
            em["similarities"][pkg] = {v: {"covered": int(v in det), "leftTotal": 1, "rightTotal": 1} for v in vs}
        both = {p for p in em["similarities"] if p in r["similarities"] and r["similarities"][p]
                and truth.get(p) in em["similarities"][p] and truth.get(p) in r["similarities"][p]}
        ac, ec = copy.deepcopy(r), copy.deepcopy(em)
        ac["similarities"] = {p: v for p, v in r["similarities"].items() if p in both}
        ec["similarities"] = {p: v for p, v in em["similarities"].items() if p in both}
        al_common.append(ac), em_common.append(ec)
        ar, er = copy.deepcopy(ac), copy.deepcopy(ec)
        ar["similarities"] = {p: v for p, v in ac["similarities"].items() if p not in nodet}
        er["similarities"] = {p: v for p, v in ec["similarities"].items() if p not in nodet}
        al_ret.append(ar), em_ret.append(er)
    res = {"aletheia": run_original(ns, al_common, MODE), variant: run_original(ns, em_common, MODE),
           "no_version_returned": undetected,
           "aletheia_returned_only": run_original(ns, al_ret, MODE), f"{variant}_returned_only": run_original(ns, em_ret, MODE)}
    summary[variant] = res
    for name, s in (("Aletheia", res["aletheia"]), (variant, res[variant])):
        if name == "Aletheia" and variant != "debun":
            continue
        mmp = " / ".join(str(x) for x in s["correct_major_minor_patch"])
        lines.append(f"| {name} | {s['instances']} | {mmp} | {s['correct_and_unique_pct']} | "
                     f"{s['mean_tied_versions']} / {s['median_tied']} |")
    lines.append(f"| ({variant}: no version returned for {undetected} package instances; Aletheia's scorer then "
                 "counts every version as tied) | | | | |")
    if undetected:
        for name, key in (("Aletheia, same instances", "aletheia_returned_only"), (f"{variant}, only where it returned a version", f"{variant}_returned_only")):
            s_ = res[key]
            lines.append(f"| {name} | {s_['instances']} | {' / '.join(str(x) for x in s_['correct_major_minor_patch'])} | "
                         f"{s_['correct_and_unique_pct']} | {s_['mean_tied_versions']} / {s_['median_tied']} |")
out = HERE / ds / "eval-debun"
out.mkdir(parents=True, exist_ok=True)
(out / "summary.json").write_text(json.dumps(summary, indent=1))
(out / "report.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

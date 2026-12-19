"""Package (library) detection on DEBUN's real websites, the user's algorithm:

  1 candidates  split the bundle into function units; for every function (>= MIN_TOK JSNorm tokens) look up which
                libraries of the database contain it (exact normalised text, or JSNorm Dice >= tau). Every library hit
                becomes a candidate; the queue is ordered by the number of functions hitting it.
  2 verify      for every candidate, count the DISTINCT bundle units of ANY kind (function, object, array, regex,
                class) with >= MIN_TOK tokens that match a unit of that library. The library is reported present if
                the count is >= K (the user's rule: "more than 2 units with more than 20 tokens" -> K = 3).

Variants scored: match = exact | dice>=tau; units for verification = functions only | all kinds; K = 1..10;
"exclusive" = only units that match no other candidate count (to separate lodash/underscore, jquery/jquery-ui ...).

Data (nothing recomputed, nothing changed):
  database  26 libraries, all versions: functions detection-methods/jsnorm/runs/debun-exp/_work/norm-units (swc + JSNorm),
            other kinds detection-methods/jsnorm/runs/debun-exp-allkinds/_work/norm-units (kinds from work-units-otherkinds)
  bundles   the 139 script files named by the ground truth (61 sites): functions jsnorm-exp/_work/norm-bundles,
            other kinds jsnorm-exp-allkinds/_work/norm-sites (kinds from site-units-min)
  truth     ground-truth/ground-truth-evidence.csv: libraries per FILE (all rows, with or without version)

  python detection-methods/jsnorm/pkg-detect/pkgdetect.py [--tau 0.8] [--min-tok 20]
-> detection-methods/jsnorm/runs/pkg-detect-debun/{hits.json, results.json, report.md}
"""
import argparse
import csv
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
JS = HERE.parent   # the JSNorm method folder: pkg-detect is built on its normalised units
R = HERE.parents[2]   # repository root (dataset/)
sys.path.insert(0, str(JS / "shared"))   # simcache, match (JSNorm's copy of the shared code)
sys.path.insert(0, str(JS))   # textcache
import textcache as T  # noqa: E402
from match import KIND_ID  # noqa: E402

FUNC_NORM_PKG = JS / "runs/debun-exp/_work/norm-units"
OTH_NORM_PKG = JS / "runs/debun-exp-allkinds/_work/norm-units"
OTH_UNITS_PKG = R / "dataset/debun/units/work-units-otherkinds/after-min/packages"
FUNC_NORM_BUN = JS / "runs/debun-exp/_work/norm-bundles"
OTH_NORM_BUN = JS / "runs/debun-exp-allkinds/_work/norm-sites"
OTH_UNITS_BUN = JS / "runs/debun-exp-allkinds/site-units-min"
TRUTH = R / "dataset/debun/ground-truth/ground-truth-evidence.csv"
CDNJS = {"backbone.js": "backbone", "hammer.js": "hammerjs", "handlebars.js": "handlebars", "jqueryui": "jquery-ui",
         "lodash.js": "lodash", "moment.js": "moment", "require.js": "requirejs", "three.js": "three",
         "underscore.js": "underscore"}
FUNC = KIND_ID["function"]
DBSIZE = defaultdict(int)   # library -> distinct units in the database (all versions)


def jl(path):
    with open(path, "rb") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def kinds_of(path):
    return {r["id"]: KIND_ID[r["kind"]] for r in jl(path) if r["kind"] in KIND_ID} if path.exists() else {}


def load_db(min_tok):
    """unique (kind, norm) of all libraries -> set of libraries"""
    owners = defaultdict(set)
    pkgs = sorted(f.name[:-len(".norm.jsonl")] for f in FUNC_NORM_PKG.glob("*.norm.jsonl"))
    for p in pkgs:
        for r in jl(FUNC_NORM_PKG / f"{p}.norm.jsonl"):
            if r["ntok"] >= min_tok:
                owners[(FUNC, r["norm"])].add(p)
        kd = kinds_of(OTH_UNITS_PKG / f"{p}.units.jsonl")
        f = OTH_NORM_PKG / f"{p}.norm.jsonl"
        if f.exists():
            for r in jl(f):
                if r["ntok"] >= min_tok and r["id"] in kd:
                    owners[(kd[r["id"]], r["norm"])].add(p)
    return pkgs, owners


def load_bundle(bid, min_tok):
    units = []
    f = FUNC_NORM_BUN / f"{bid}.norm.jsonl"
    if f.exists():
        units += [(FUNC, r["norm"]) for r in jl(f) if r["ntok"] >= min_tok]
    kd = kinds_of(OTH_UNITS_BUN / f"{bid}.bundle.jsonl")
    f = OTH_NORM_BUN / f"{bid}.norm.jsonl"
    if f.exists():
        units += [(kd[r["id"]], r["norm"]) for r in jl(f) if r["ntok"] >= min_tok and r["id"] in kd]
    return list(dict.fromkeys(units))   # distinct units


def truth_by_file(pkgs):
    t, undetectable = defaultdict(set), defaultdict(set)
    for r in csv.DictReader(open(TRUTH)):
        bid = r["site"] + "__" + r["file"].replace("/", "__")
        lib = CDNJS.get(r["library_cdnjs"], r["library_cdnjs"])
        (t if lib in pkgs else undetectable)[bid].add(lib)
    return t, undetectable


def detect(rows, match, kinds, K, exclusive):
    cand = defaultdict(int)          # step 1: candidates from functions
    for r in rows:
        if r["k"] == FUNC:
            for p in r[match]:
                cand[p] += 1
    use = [[p for p in r[match] if p in cand] for r in rows if not (kinds == "functions" and r["k"] != FUNC)]
    if exclusive == "claim-db":      # a shared unit belongs to the candidate with the most units in the database
        count = defaultdict(int)
        for ps in use:
            if ps:
                count[max(ps, key=lambda p: (DBSIZE[p], p))] += 1
        return {p for p, c in count.items() if c >= K}, dict(cand)
    if exclusive == "claim":         # a shared unit belongs to the candidate with the most matched units
        total = defaultdict(int)
        for ps in use:
            for p in ps:
                total[p] += 1
        count = defaultdict(int)
        for ps in use:
            if ps:
                count[max(ps, key=lambda p: (total[p], p))] += 1
        return {p for p, c in count.items() if c >= K}, dict(cand)
    if exclusive == "greedy":        # queue: strongest candidate first; the units it explains are used up
        det, left = set(), [set(ps) for ps in use if ps]
        while True:
            count = defaultdict(int)
            for ps in left:
                for p in ps:
                    count[p] += 1
            if not count:
                break
            p, c = max(count.items(), key=lambda x: (x[1], x[0]))
            if c < K:
                break
            det.add(p)
            left = [ps for ps in left if p not in ps]
        return det, dict(cand)
    count = defaultdict(int)         # step 2: verification with units of the chosen kinds
    for ps in use:
        if exclusive and len(ps) != 1:
            continue
        for p in ps:
            count[p] += 1
    return {p for p, c in count.items() if c >= K}, dict(cand)


def truth_by_site(pkgs):
    """site -> libraries (in the database) from DEBUN's ground-truth.csv AND the evidence notes"""
    t = defaultdict(set)
    for r in csv.DictReader(open(R / "dataset/debun/ground-truth/ground-truth.csv")):
        for x in r["ground truth"].split(","):
            lib = CDNJS.get(x.strip().split("@")[0], x.strip().split("@")[0])
            if lib in pkgs:
                t[r["url"]].add(lib)
    for r in csv.DictReader(open(TRUTH)):
        lib = CDNJS.get(r["library_cdnjs"], r["library_cdnjs"])
        if lib in pkgs:
            t[r["site"]].add(lib)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tau", type=float, default=0.8)
    ap.add_argument("--min-tok", type=int, default=20)
    ap.add_argument("--topk", type=int, default=100)
    ap.add_argument("--out", default="", help="output folder (default: jsnorm/runs/pkg-detect-debun)")
    a = ap.parse_args()
    out = Path(a.out) if a.out else JS / "runs/pkg-detect-debun"
    out.mkdir(exist_ok=True)
    t0 = time.time()
    pkgs, owners = load_db(a.min_tok)
    keys = list(owners)
    for ps in owners.values():
        for p in ps:
            DBSIZE[p] += 1
    idx = T.PackageText(np.arange(len(keys)), np.asarray([k for k, _ in keys]), [n for _, n in keys], 1)
    print(f"database: {len(pkgs)} libraries, {len(keys)} distinct units >= {a.min_tok} tokens ({time.time() - t0:.0f} s)",
          flush=True)
    truth, undet = truth_by_file(pkgs)
    full_site = truth_by_site(pkgs)
    bids = sorted(f.name[:-len(".norm.jsonl")] for f in FUNC_NORM_BUN.glob("*.norm.jsonl"))
    for t in (truth, undet):     # long file names are truncated in the bundle ids: match by prefix
        for key in list(t):
            if key not in bids:
                m = [b for b in bids if key.startswith(b)]
                if len(m) == 1:
                    t[m[0]] |= t.pop(key)

    # per bundle unit: libraries hit exactly / by similarity (best Dice per library); reuse saved hits
    hits = {}
    hf = out / "hits.json"
    if hf.exists():
        old = json.loads(hf.read_text())
        if old["tau"] == a.tau and old["min_tok"] == a.min_tok:
            hits = old["hits"]
    for i, bid in enumerate([b for b in bids if b not in hits], 1):
        rows = []
        for kind, norm in load_bundle(bid, a.min_tok):
            exact = sorted(owners.get((kind, norm), ()))
            sim = {}
            for e, s in idx.match(kind, norm, a.topk):
                if s >= a.tau:
                    for p in owners[keys[e]]:
                        sim[p] = max(sim.get(p, 0), s)
            rows.append({"k": kind, "exact": exact, "sim": sorted(sim)})
        hits[bid] = rows
        if i % 10 == 0:
            print(f"{i}/{len(bids)} bundles ({time.time() - t0:.0f} s)", flush=True)
    hf.write_text(json.dumps({"tau": a.tau, "min_tok": a.min_tok, "hits": hits}))

    res, lines = {}, ["# Package detection on DEBUN real websites (139 ground-truth files, 61 sites)", "",
                      f"Database: {len(pkgs)} libraries (all versions). Units >= {a.min_tok} JSNorm tokens. "
                      f"Similarity: JSNorm Dice >= {a.tau}. Truth: ground-truth-evidence.csv per file, libraries in "
                      "the database only.", "",
                      "| Match | Verify with | Shared units | K | TP | FP | FN | Precision | Recall | F1 | Sites P / R (full site truth) |",
                      "|---|---|---|---|---|---|---|---|---|---|---|"]
    for match in ("exact", "sim"):
        for kinds in ("functions", "all kinds"):
            for exclusive in (False, True, "greedy", "claim", "claim-db"):
                for K in (1, 2, 3, 5, 10):
                    tp = fp = fn = 0
                    sp, st = defaultdict(set), defaultdict(set)
                    per = {}
                    for bid, rows in hits.items():
                        det, _ = detect(rows, match, kinds, K, exclusive)
                        tr = truth.get(bid, set())
                        tp += len(det & tr); fp += len(det - tr); fn += len(tr - det)
                        site = bid.split("__")[0]
                        sp[site] |= det; st[site] |= tr
                        per[bid] = {"detected": sorted(det), "truth": sorted(tr), "fp": sorted(det - tr),
                                    "fn": sorted(tr - det)}
                    st = {x: full_site[x] for x in sp}      # full site truth (CSV + notes)
                    stp = sum(len(sp[x] & st[x]) for x in sp)
                    sP = stp / max(1, sum(len(v) for v in sp.values()))
                    sR = stp / max(1, sum(len(v) for v in st.values()))
                    sfp = sorted(f"{x}:{p}" for x in sp for p in sp[x] - st[x])
                    P, Rc = tp / max(1, tp + fp), tp / max(1, tp + fn)
                    F = 2 * P * Rc / max(1e-9, P + Rc)
                    key = f"{match}|{kinds}|{exclusive if isinstance(exclusive, str) else 'excl' if exclusive else 'all'}|K{K}"
                    res[key] = {"tp": tp, "fp": fp, "fn": fn, "precision": P, "recall": Rc, "f1": F,
                                "site_precision": sP, "site_recall": sR, "site_fp": sfp, "per_file": per}
                    row = (f"| {'exact' if match == 'exact' else f'Dice >= {a.tau}'} | {kinds} | "
                           f"{ {'greedy': 'greedy queue', 'claim': 'claimed by most matches in bundle', 'claim-db': 'claimed by largest in database'}.get(exclusive) if isinstance(exclusive, str) else 'exclusive only' if exclusive else 'counted for all'} | {K} | {tp} | {fp} | {fn} | {100 * P:.1f} | "
                           f"{100 * Rc:.1f} | {100 * F:.1f} | {100 * sP:.1f} / {100 * sR:.1f} |")
                    lines.append(row)
                    print(row, flush=True)
    n_undet = sum(len(v) for v in undet.values())
    lines += ["", f"Truth entries of libraries NOT in the database (cannot be detected, left out): {n_undet} "
              f"({', '.join(sorted({x for v in undet.values() for x in v}))}).", ""]
    (out / "results.json").write_text(json.dumps(res, indent=1))
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print(f"done ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()

"""Package detection (the algorithm of pkgdetect.py) on the LAB bundles: top-50, each bundle = one npm package built
with its dependencies; truth = meta.json groundTruth (from the build), so every package in a bundle is known.

  database  every package of the top-50 index, all versions: detection-methods/jsnorm/runs/top-50/_work/norm-units (JSNorm; the kind
            is the first letter of the unit id: f function, o object, a array, r regex, c class, e exports)
  bundles   detection-methods/jsnorm/runs/top-50/_work/norm-bundles; kinds from work-complete/bundle-units-aletheia
  match     exact normalised text, any version of the package (the database holds 4 M units: no Dice here)
  subsets   bundles with more than --min-deps packages in their truth (default 7), and all bundles

  python detection-methods/jsnorm/pkg-detect/pkgdetect_lab.py [--min-deps 7] [--min-tok 20]
-> detection-methods/jsnorm/runs/pkg-detect-top-50/{results.json, report.md}
"""
import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pkgdetect as P  # noqa: E402

NORM_UNITS = P.JS / "indexes/top-50/norm-units"
NORM_BUN = P.JS / "indexes/top-50/norm-bundles/original"
UNITS_BUN = P.R / "dataset/top-50/units-bundles-aletheia"
META = P.R / "dataset/top-50/bundler-variants/original-aletheia-lab-settings"
LETTER = {"f": "function", "o": "object", "a": "array", "r": "regex", "c": "class"}
RULES = [(False, "counted for all"), ("claim", "claimed by most matches in bundle (user's rule)"),
         ("claim-db", "claimed by largest in database"), ("greedy", "greedy queue"), (True, "exclusive only")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-deps", type=int, default=7)
    ap.add_argument("--min-tok", type=int, default=20)
    ap.add_argument("--out", default="", help="output folder (default: jsnorm/runs/pkg-detect-top-50)")
    a = ap.parse_args()
    out = Path(a.out) if a.out else P.JS / "runs/pkg-detect-top-50"
    out.mkdir(exist_ok=True)
    t0 = time.time()
    owners = defaultdict(set)    # hash((kind, norm)) -> packages
    pkgs = []
    for f in sorted(NORM_UNITS.glob("*.norm.jsonl")):
        p = f.name[:-len(".norm.jsonl")].replace("+", "/", 1)
        pkgs.append(p)
        for r in P.jl(f):
            k = LETTER.get(r["id"][0])
            if k and r["ntok"] >= a.min_tok:
                owners[hash((P.KIND_ID[k], r["norm"]))].add(p)
    for ps in owners.values():
        for p in ps:
            P.DBSIZE[p] += 1
    print(f"database: {len(pkgs)} packages, {len(owners)} distinct units ({time.time() - t0:.0f} s)", flush=True)

    hits, truth, undet = {}, {}, {}
    for f in sorted(NORM_BUN.glob("*.norm.jsonl")):
        bid = f.name[:-len(".norm.jsonl")]
        gt = {x.rsplit("@", 1)[0] for x in json.loads((META / bid / "meta.json").read_text())["groundTruth"]}
        truth[bid], undet[bid] = gt & set(pkgs), gt - set(pkgs)
        kd = P.kinds_of(UNITS_BUN / f"{bid}.bundle.jsonl")
        seen, rows = set(), []
        for r in P.jl(f):
            k = kd.get(r["id"])
            if k is None or k == P.KIND_ID["exports"] or r["ntok"] < a.min_tok:
                continue
            h = hash((k, r["norm"]))
            if h in seen:
                continue
            seen.add(h)
            rows.append({"k": k, "exact": sorted(owners.get(h, ()))})
        hits[bid] = rows
    print(f"bundles: {len(hits)} ({time.time() - t0:.0f} s)", flush=True)

    res = {}
    lines = ["# Package detection on the lab bundles (top-50)", "",
             f"Database: {len(pkgs)} packages, all versions, {len(owners)} distinct units >= {a.min_tok} JSNorm tokens. "
             "Exact match against any version. Truth: the packages the bundle was built from (meta.json).", ""]
    subsets = [(f"> {a.min_deps} dependencies", [b for b in hits if len(truth[b]) + len(undet[b]) > a.min_deps]),
               ("all bundles", list(hits))]
    for name, bids in subsets:
        nt = sum(len(truth[b]) for b in bids)
        nu = sum(len(undet[b]) for b in bids)
        lines += [f"## {name}: {len(bids)} bundles, {nt} truth packages in the database ({nu} not in it, left out)", "",
                  "| Verify with | Shared units | K | TP | FP | FN | Precision | Recall | F1 |",
                  "|---|---|---|---|---|---|---|---|---|"]
        print(f"\n## {name}: {len(bids)} bundles, {nt} truth packages", flush=True)
        for kinds in ("functions", "all kinds"):
            for rule, label in RULES:
                for K in (1, 2, 3, 5, 10, 20):
                    tp = fp = fn = 0
                    per = {}
                    for b in bids:
                        det, _ = P.detect(hits[b], "exact", kinds, K, rule)
                        tr = truth[b]
                        tp += len(det & tr); fp += len(det - tr); fn += len(tr - det)
                        per[b] = {"fp": sorted(det - tr), "fn": sorted(tr - det)}
                    Pr, Rc = tp / max(1, tp + fp), tp / max(1, tp + fn)
                    F = 2 * Pr * Rc / max(1e-9, Pr + Rc)
                    res[f"{name}|{kinds}|{label}|K{K}"] = {"tp": tp, "fp": fp, "fn": fn, "precision": Pr, "recall": Rc,
                                                           "f1": F, "per_bundle": per}
                    row = (f"| {kinds} | {label} | {K} | {tp} | {fp} | {fn} | {100 * Pr:.1f} | {100 * Rc:.1f} | "
                           f"{100 * F:.1f} |")
                    lines.append(row)
                    print(row, flush=True)
        lines.append("")
    (out / "results.json").write_text(json.dumps(res, indent=1))
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print(f"done ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()

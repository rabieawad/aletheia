"""Score DEBUN-POG version detection with Aletheia's own real_version_detection() on the matched database, exactly as
detection-methods/debun-graphs/debun-graph-similarity/match-and-score/eval_aletheia.py scores JSNorm (same instances: per package only versions with fingerprints in Aletheia's
index AND in the dataset's index; Aletheia's results restricted to the same versions).

Detectors (packages given, as Aletheia's no-compartments setting):
  debun          DEBUN's own version choice: per version, score = matched / hashcnt (the share of the version's
                 distinct fingerprints found in the bundle); the top-scoring versions (ties) are the answer
                 (lib-scorer.ts: topVersions). DEBUN's presence thresholds (score > 0.2, >= 5 matched functions) decide
                 whether a library is present at all; here the package is given, so they are only counted.
  intersection   our detection (versions.detect_versions: intersection over exactly matched functions) on POG
                 matches instead of JSNorm text matches; --min-tok: JSNorm token filter (0 = POG's > 6 nodes only)

  python detection-methods/debun-graphs/debun-graph-similarity/evaluate.py --root detection-methods/debun-graphs/runs/debun-exp --aletheia detection-methods/debun-graphs/indexes/debun/aletheia-detections/original
"""
import argparse
import copy
import json
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent / "match-and-score"))   # own copy of the shared code (versions, eval_aletheia)
import eval_aletheia as E  # noqa: E402
from versions import detect_versions, vkey  # noqa: E402

SCORE_THRESHOLD, MIN_FUNCTION_COUNT = 0.2, 5


def load(path: Path) -> dict:
    z = np.load(path)
    d = {k: z[k] for k in ("unit_id", "kind", "ntok", "truth_pkg", "truth_ver")}
    d["meta"] = json.loads(str(z["meta"]))
    d["packages"] = {str(n): {"M": z[f"M_{j}"].astype(np.float32), "best": z[f"best_{j}"].astype(np.float32),
                              "row": z[f"row_{j}"], "versions": [str(v) for v in z[f"versions_{j}"]],
                              **{k: z[f"{k}_{j}"] for k in ("hashcnt", "matched", "type3", "type2") if f"{k}_{j}" in z}}
                     for j, n in enumerate(z["packages"])}
    return d


def debun_versions(x: dict, allowed: set | None, rules: bool = True):
    """DEBUN's version decision (paper section IV-C, lib-scorer.ts), in order, moving on if a rule selects nothing:
    1 versions holding version-unique fingerprints (type 3); 2 the versions with the most library-unique fingerprints
    (type 2, more than 3, as the code); 3 the versions with the highest score (matched / hashcnt).
    rules=False: rule 3 only."""
    vers = x["versions"]
    keep = [i for i in range(len(vers)) if (allowed is None or vers[i] in allowed)]
    vs = [vers[i] for i in sorted(keep, key=lambda i: vkey(vers[i]))]
    pos = {v: i for i, v in enumerate(vers)}
    sc = {v: (x["matched"][pos[v]] / x["hashcnt"][pos[v]]) if x["hashcnt"][pos[v]] else 0.0 for v in vs}
    top = max(sc.values(), default=0.0)
    det = [v for v in vs if sc[v] == top]
    if rules:
        t3 = [v for v in vs if x["type3"][pos[v]] > 0]
        t2max = max((int(x["type2"][pos[v]]) for v in vs), default=0)
        if t3:
            det = t3
        elif t2max > 3:
            det = [v for v in vs if x["type2"][pos[v]] == t2max]
    present = any(sc[v] > SCORE_THRESHOLD and x["matched"][pos[v]] >= MIN_FUNCTION_COUNT for v in vs)
    return vs, det, present


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--aletheia", type=Path, required=True)
    ap.add_argument("--min-tok", type=int, default=0)
    ap.add_argument("--modes", default="no-compartments")
    ap.add_argument("--detectors", default="intersection")   # DEBUN's own rules need exact hashes, so only our intersection here
    ap.add_argument("--tau", type=float, default=0.9, help="intersection: minimum graph similarity for a bundle function to match")
    ap.add_argument("--out-suffix", default="")
    a = ap.parse_args()
    cache = a.root / "match" / "simcache-units"
    ns = E.load_aletheia()
    summary, lines = {}, [f"# DEBUN-POG version detection vs Aletheia: {a.root.name}", "",
                          "Scored by Aletheia's own real_version_detection(), matched database (as the JSNorm report).", ""]
    instances = {}
    for mode in a.modes.split(","):
        al_all = [json.loads(f.read_text()) for f in sorted(a.aletheia.glob(f"*/result.{mode}.json"))]
        for det_name in a.detectors.split(","):
            al_c, em_c, present_n, inst_n = [], [], 0, 0
            for orig in al_all:
                f = cache / f"{orig['id']}.npz"
                if not f.exists():
                    continue
                d = load(f)
                truth = d["meta"]["truth"]
                r, em = copy.deepcopy(orig), copy.deepcopy(orig)
                r["similarities"], em["similarities"] = {}, {}
                for pkg, x in d["packages"].items():
                    if mode == "compartments" and pkg not in orig.get("similarities", {}):
                        continue
                    al_sims = orig.get("similarities", {}).get(pkg) or {}
                    allowed = {v for v, s in al_sims.items() if s.get("rightTotal", 0) > 0} & set(x["versions"])
                    if not allowed:
                        continue
                    r["similarities"][pkg] = {v: s for v, s in al_sims.items() if v in allowed}
                    if det_name.startswith("debun"):
                        vs, det, present = debun_versions(x, allowed, rules=(det_name == "debun"))
                    else:
                        vs, det = detect_versions(d, pkg, mode, a.tau, 1e-3, "functions", a.min_tok, "intersection", allowed)
                        present = True
                    em["similarities"][pkg] = {v: {"covered": int(v in det), "leftTotal": 1, "rightTotal": 1} for v in vs}
                    if truth.get(pkg) in allowed:
                        inst_n += 1
                        present_n += present
                both = {p for p in em["similarities"] if p in r["similarities"] and truth.get(p) in em["similarities"][p]
                        and truth.get(p) in r["similarities"][p]}
                ac, ec = copy.deepcopy(r), copy.deepcopy(em)
                ac["similarities"] = {p: v for p, v in r["similarities"].items() if p in both}
                ec["similarities"] = {p: v for p, v in em["similarities"].items() if p in both}
                al_c.append(ac), em_c.append(ec)
            res = {"aletheia": E.score(ns, al_c, mode), "debun_pog": E.score(ns, em_c, mode),
                   "debun_presence_passed": f"{present_n}/{inst_n}"}
            summary.setdefault(mode, {})[det_name] = res
            instances.setdefault(mode, {})[det_name] = {"aletheia": E._instance_rows(al_c, mode),
                                                        "method": E._instance_rows(em_c, mode)}
            lines += [f"## {mode}, detector: {det_name}" + (f" (min tokens {a.min_tok}, tau {a.tau})" if det_name == "intersection" else ""), "",
                      "| Method | Instances | Correct major / minor / patch | Correct & unique % | Tied mean / median |",
                      "|---|---|---|---|---|", E.row("Aletheia", res["aletheia"]), E.row("DEBUN-POG", res["debun_pog"]), "",
                      f"DEBUN's presence thresholds (score > {SCORE_THRESHOLD}, >= {MIN_FUNCTION_COUNT} functions) passed: "
                      f"{res['debun_presence_passed']} instances.", ""]
    out = a.root / "match" / f"eval{'-tok' + str(a.min_tok) if a.min_tok else ''}{a.out_suffix}"
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=1, default=str))
    (out / "instances.json").write_text(json.dumps(instances, default=str))   # per instance: detected versions
    (out / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

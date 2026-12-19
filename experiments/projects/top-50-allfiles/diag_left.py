"""For the instances still wrong with the all-files index: per selected bundle unit, its best similarity, its
similarity to the true version, and the versions holding its best match; plus the closest truth-version text."""
import json, sys, collections
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; H = Path(__file__).resolve().parent
sys.path.insert(0, str(R / "embed-detect"))
sys.path.insert(0, str(R / "evaluation"))
sys.path.insert(0, str(R / "jsnorm"))
import eval_aletheia as E, simcache, textcache as T
from match import KIND_ID
from simcache_grid import KIND_SETS
CASES = [("original", "@clerk+ui@1.47.0", "@emotion/sheet"), ("original", "@clerk+ui@1.47.0", "react-is"),
         ("original", "@floating-ui+dom@1.8.0", "@floating-ui/core"), ("original", "quill@2.0.3", "parchment"),
         ("original", "mermaid@12.4.1", "d3-transition"), ("original", "@clerk+ui@1.47.0", "@emotion/react"),
         ("original", "fullcalendar@7.1.5", "preact"), ("original", "mermaid@12.4.1", "d3-force")]
ROOT = {"original": R/"projects/top-50/jsnorm"}
for sname, bid, pkg in CASES:
    stem = pkg.replace("/", "+"); norm = T.read_norm(H/"norm"/f"{stem}.norm.jsonl"); ent = {}
    for line in open(H/"units-min"/f"{stem}.units.jsonl", "rb"):
        r = json.loads(line); ent.setdefault((KIND_ID[r["kind"]], norm[r["id"]]), set()).update(r["versions"])
    keys = list(ent); pt = T.PackageText(np.arange(len(keys)), np.array([k for k, _ in keys], np.int8), [n for _, n in keys], 1)
    d = simcache.load(next((ROOT[sname]/"match").glob("simcache-*"))/f"{bid}.npz"); x = d["packages"][pkg]
    t = d["meta"]["truth"][pkg]; bn = T.read_norm(ROOT[sname]/"_work/norm-bundles"/f"{bid}.norm.jsonl")
    sel = (d["truth_pkg"] == pkg) & (d["ntok"] >= 20) & np.isin(d["kind"], list(KIND_SETS["functions"]))
    print(f"\n===== {bid} / {pkg}  truth {t}: {int(sel.sum())} function units (>=20 tokens) of this package in the bundle")
    votes = collections.Counter(); nmiss = 0
    for q in np.flatnonzero(sel):
        m = pt.match(int(d["kind"][q]), bn[str(d["unit_id"][q])], 30)
        if not m: print("  no candidate at all:", bn[str(d["unit_id"][q])][:110]); continue
        b = max(s for _, s in m)
        if b < 0.8: print(f"  best {b:.2f} < 0.8 (dropped):", bn[str(d['unit_id'][q])][:110]); continue
        top = set().union(*[vlists for i, s in m if s >= b - 1e-3 for vlists in [ent[keys[i]]]])
        st = max([s for i, s in m if t in ent[keys[i]]], default=0)
        if t not in top:
            nmiss += 1
            vs = sorted(top, key=E.vkey)
            print(f"  MISS best {b:.2f} in {vs[0]}..{vs[-1]} ({len(vs)} vers), truth sim {st:.2f}")
            print("     bundle:", bn[str(d['unit_id'][q])][:160])
            ti = max([(s, i) for i, s in m if t in ent[keys[i]]], default=(0, None))[1]
            bi = max([(s, i) for i, s in m], default=(0, None))[1]
            print("     best  :", keys[bi][1][:160])
            print("     truth :", keys[ti][1][:160] if ti is not None else "(no candidate from the true version)")
    print(f"  -> {nmiss} unit(s) whose best match is not in {t}")

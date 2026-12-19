"""EXPERIMENTAL JSNorm WITHOUT mangle (swc ES5 + compress, Aletheia settings, on BOTH sides, then jsnorm). Re-match the failed packages against the ALL-FILES index (units-min/ normalised by jsnorm) and score per instance:
JSNorm with the current index vs JSNorm with the all-files index vs Aletheia, same scoring (eval_aletheia.embed_versions:
functions >= 20 tokens, intersection, tau 0.8, eps 0.001, matched database). Nothing existing is changed.
  python projects/top-50-allfiles/rematch.py"""
import json, sys, subprocess, collections
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[3]; H = Path(__file__).resolve().parents[1]; X = H/"expjsnorm-nomangle"
sys.path.insert(0, str(R / "embed-detect"))
sys.path.insert(0, str(R / "evaluation"))
sys.path.insert(0, str(R / "jsnorm"))
import eval_aletheia as E, simcache, textcache as T
from match import KIND_ID
SET = {"original": (R/"projects/top-50/jsnorm", R/"projects/top-50/work-complete/bundles"),
       "webpack-hoist": (R/"projects/top-50-bundlers/jsnorm/webpack-hoist", R/"projects/top-50-bundlers/out/webpack-hoist/work/bundles")}
SETUP = ("functions", 20, "intersection", None)
PKGS = json.loads((H/"packages.json").read_text())
(X/"norm").mkdir(exist_ok=True)
PREV = {(r["setting"], r["mode"], r["bundle"], r["pkg"]): r for r in map(json.loads, open(H/"rematch.jsonl"))}
def bnorm(sname, bid):
    dst = X/f"norm-bundles-{sname}"/f"{bid}.norm.jsonl"; dst.parent.mkdir(exist_ok=True)
    if not dst.exists():
        with open(X/f"bundles-{sname}"/f"{bid}.bundle.jsonl", "rb") as fi, open(dst.with_suffix(".tmp"), "wb") as fo:
            subprocess.run([str(T.NODE), str(R/"jsnorm/jsnorm.mjs")], stdin=fi, stdout=fo, check=True)
        dst.with_suffix(".tmp").rename(dst)
    return T.read_norm(dst)

def entries(pkg):   # one entry per distinct (kind, normalised text), versions merged
    stem = pkg.replace("/", "+"); src = H/"units-min"/f"{stem}.units.jsonl"; dst = H/"norm"/f"{stem}.norm.jsonl"
    if not dst.exists():
        with open(src, "rb") as fi, open(dst.with_suffix(".tmp"), "wb") as fo:
            subprocess.run([str(T.NODE), str(R/"jsnorm/jsnorm.mjs")], stdin=fi, stdout=fo, check=True)
        dst.with_suffix(".tmp").rename(dst)
    norm = T.read_norm(dst); ent = {}
    for line in open(src, "rb"):
        if not line.strip(): continue
        r = json.loads(line); k = (KIND_ID[r["kind"]], norm[r["id"]])
        ent.setdefault(k, set()).update(r["versions"])
    return ent

def rematch(x, pt, vlists, d, bn):
    vpos = {v: i for i, v in enumerate(x["versions"])}
    M = np.zeros_like(x["M"]); best = np.zeros_like(x["best"])
    for q, (uid, k) in enumerate(zip(d["unit_id"], d["kind"])):
        t = bn.get(str(uid))
        if t is None: continue
        for i, s in pt.match(int(k), t, 30):
            best[q] = max(best[q], s)
            cols = [vpos[v] for v in vlists[i] if v in vpos]
            M[q, cols] = np.maximum(M[q, cols], s)
    return M, best

res = collections.defaultdict(lambda: collections.Counter()); rows = []
for pkg in PKGS:
    ent = entries(pkg); keys = list(ent)
    pt = T.PackageText(np.arange(len(keys)), np.array([k for k, _ in keys], np.int8), [n for _, n in keys], 1)
    vlists = [ent[k] for k in keys]
    for sname, (root, al_dir) in SET.items():
        cache = next((root/"match").glob("simcache-*"))
        for f in sorted(cache.glob("*.npz")):
            d = simcache.load(f)
            if pkg not in d["packages"]: continue
            bn = None
            for mode in ("compartments", "no-compartments"):
                af = al_dir/d["meta"]["bundle"]/f"result.{mode}.json"
                if not af.exists(): continue
                r = json.loads(af.read_text()); sims = r.get("similarities", {}).get(pkg); t = d["meta"]["truth"].get(pkg)
                if not sims: continue
                allowed = {v for v, y in sims.items() if y.get("rightTotal", 0) > 0} & set(d["packages"][pkg]["versions"])
                if not allowed or t not in allowed: continue
                sc = {v: (sims[v]["covered"]/sims[v]["leftTotal"] if sims[v]["leftTotal"] else 0) for v in allowed}
                al = [v for v in allowed if sc[v] == max(sc.values())]
                _, old = E.embed_versions(d, pkg, mode, SETUP, 0.8, 1e-3, allowed, None)
                if bn is None:
                    bn = bnorm(sname, f.stem)
                    x = d["packages"][pkg]; newM, newb = rematch(x, pt, vlists, d, bn)
                    d2 = dict(d); d2["packages"] = dict(d["packages"]); d2["packages"][pkg] = dict(x, M=newM, best=newb)
                _, new = E.embed_versions(d2, pkg, mode, SETUP, 0.8, 1e-3, allowed, None)
                c = res[(sname, mode)]; c["n"] += 1
                p = PREV[(sname, mode, f.stem, pkg)]
                for name, det, ok in (("aletheia", al, t in al), ("jsnorm", old, t in old), ("allfiles", None, p["new_ok"]), ("exp", new, t in new)):
                    if det is None:
                        c[name] += ok; c[name+"_ties"] += (p["new"] if isinstance(p["new"], int) else len(p["new"])); c[name+"_uniq"] += ok and p["new"] != None and not isinstance(p["new"], int) and len(p["new"]) == 1; continue
                    c[name] += t in det; c[name+"_ties"] += len(det); c[name+"_uniq"] += (t in det and len(det) == 1)
                rows.append(dict(prev_ok=p["new_ok"], setting=sname, mode=mode, bundle=f.stem, pkg=pkg, truth=t, aletheia=len(al), al_ok=t in al,
                                 old=old if len(old) < 6 else len(old), old_ok=t in old, new=new if len(new) < 6 else len(new), new_ok=t in new))
    print("done", pkg, len(keys), "entries", flush=True)
(X/"rematch-exp.jsonl").write_text("\n".join(json.dumps(x) for x in rows))
out = ["| Setting | Mode | Instances | Aletheia patch / ties / unique | JSNorm patch / ties / unique | JSNorm all-files | Experimental JSNorm all-files |", "|---|---|---|---|---|---|---|"]
for (s, m), c in sorted(res.items()):
    n = c["n"]; f = lambda k: f'{100*c[k]/n:.1f} / {c[k+"_ties"]/n:.1f} / {100*c[k+"_uniq"]/n:.1f}'
    out.append(f"| {s} | {m} | {n} | {f('aletheia')} | {f('jsnorm')} | {f('allfiles')} | {f('exp')} |")
(X/"rematch-exp.md").write_text("\n".join(out) + "\n"); print("\n".join(out))

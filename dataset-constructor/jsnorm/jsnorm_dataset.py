"""Experimental-JSNorm dataset: the functions detection uses, both sides, as standalone files.

Experimental JSNorm = Aletheia's swc settings (compress, no mangling, ES5) on BOTH sides, then JSNorm
(dataset-constructor/jsnorm/jsnorm.mjs, a copy of detection-methods/jsnorm/run-jsnorm/jsnorm.mjs). Only functions with at least MIN_TOK JSNorm tokens are kept (the units that vote in
detection: "functions >= 20, intersection").

Output (<out>/):
  packages/<pkg>.jsonl   index side: one line per distinct normalised function of the package
                         {"norm", "ntok", "versions": [every version that contains it], "ids": [its unit ids]}
  bundles/<bundle>.jsonl bundle side: one line per function of the bundle
                         {"id", "ntok", "norm", "truth_pkg", "truth_ver"} (truth from the bundle's source map;
                         "" = code of no indexed package)
  packages.json          per package: every indexed version, number of functions kept, units read
  bundles.json           per bundle: ground truth {package: version}, the indexed packages to search, functions kept
  README.md              what this is and where it came from

  python dataset-constructor/jsnorm/jsnorm_dataset.py --name debun --out dataset/debun/jsnorm \
     --pkg-meta <dir of <pkg>.units.jsonl> --pkg-norm <dir of <pkg>.norm.jsonl> \
     --bundle-norm <dir of <bundle>.norm.jsonl> --bundle-units <dir of <bundle>.bundle.jsonl> \
     --truth <dir of <bundle>.npz (simcache format: unit_id, truth_pkg, truth_ver, meta.truth, packages)>
"""
import argparse
import ast
import json
import re
import time
from pathlib import Path

import numpy as np

MIN_TOK = 20


def vkey(v: str):
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.split(r"[.+-]", v)]


def jsonl(path: Path):
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def as_list(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


def build(a):
    out = a.out
    (out / "bundles").mkdir(parents=True, exist_ok=False)
    (out / "packages").mkdir(parents=True)
    t0 = time.time()

    # ---- index side
    pk = {}
    for nf in ([] if a.no_packages else sorted(a.pkg_norm.glob("*.norm.jsonl"))):
        stem = nf.name[: -len(".norm.jsonl")]
        meta = {r["id"]: (r["kind"], as_list(r["versions"])) for r in jsonl(a.pkg_meta / f"{stem}.units.jsonl")}
        allv, ent, n_in = set(), {}, 0
        for k, vs in meta.values():
            allv.update(vs)
        for r in jsonl(nf):
            n_in += 1
            kind, vs = meta[r["id"]]
            if kind != "function" or int(r["ntok"]) < MIN_TOK:
                continue
            e = ent.setdefault(r["norm"], [int(r["ntok"]), set(), []])
            e[1].update(vs)
            e[2].append(r["id"])
        with open(out / "packages" / f"{stem}.jsonl", "w", encoding="utf-8") as fo:
            for norm, (nt, vs, ids) in ent.items():
                fo.write(json.dumps({"norm": norm, "ntok": nt, "versions": sorted(vs, key=vkey), "ids": ids},
                                    ensure_ascii=False) + "\n")
        pk[stem.replace("+", "/", 1) if stem.startswith("@") else stem] = {
            "file": f"packages/{stem}.jsonl", "versions": sorted(allv, key=vkey), "functions": len(ent), "units_read": n_in}
    print(f"index side: {len(pk)} packages, {sum(p['functions'] for p in pk.values()):,} distinct functions "
          f"(from {sum(p['units_read'] for p in pk.values()):,} units) ({time.time() - t0:.0f} s)", flush=True)

    # ---- bundle side
    bd, n_truth = {}, 0
    for tf in sorted(a.truth.glob("*.npz")):
        b = tf.stem
        z = np.load(tf)
        tp = dict(zip((str(x) for x in z["unit_id"]), zip((str(x) for x in z["truth_pkg"]), (str(x) for x in z["truth_ver"]))))
        meta = json.loads(str(z["meta"]))
        kinds = {r["id"]: r["kind"] for r in jsonl(a.bundle_units / f"{b}.bundle.jsonl")}
        n = 0
        with open(out / "bundles" / f"{b}.jsonl", "w", encoding="utf-8") as fo:
            for r in jsonl(a.bundle_norm / f"{b}.norm.jsonl"):
                if kinds.get(r["id"]) != "function" or int(r["ntok"]) < MIN_TOK:
                    continue
                p, v = tp.get(r["id"], ("", ""))
                fo.write(json.dumps({"id": r["id"], "ntok": int(r["ntok"]), "norm": r["norm"], "truth_pkg": p,
                                     "truth_ver": v}, ensure_ascii=False) + "\n")
                n += 1
                n_truth += bool(p)
        bd[b] = {"file": f"bundles/{b}.jsonl", "truth": meta.get("truth", {}),
                 "packages": [str(x) for x in z["packages"]], "functions": n}
    print(f"bundle side: {len(bd)} bundles, {sum(x['functions'] for x in bd.values()):,} functions "
          f"({time.time() - t0:.0f} s)", flush=True)

    if a.no_packages:
        (out / "packages").rmdir()
    else:
        (out / "packages.json").write_text(json.dumps(pk, indent=1))
    (out / "bundles.json").write_text(json.dumps(bd, indent=1))
    size = lambda d: sum(f.stat().st_size for f in (out / d).glob("*.jsonl")) if (out / d).exists() else 0
    (out / "README.md").write_text(f"""# Experimental-JSNorm dataset: {a.name}

Built {time.strftime('%Y-%m-%d')} by `dataset-constructor/jsnorm/jsnorm_dataset.py`.

Both sides went through Aletheia's swc settings (compress, no mangling, ES5 target; `dataset-constructor/units/minify_units.mjs`)
and then JSNorm (`dataset-constructor/jsnorm/jsnorm.mjs`). Kept: functions with at least {MIN_TOK} JSNorm tokens.

| | Count | Size |
|---|---|---|
| Index side: packages | {len(pk)} | |
| Index side: distinct normalised functions | {sum(p['functions'] for p in pk.values()):,} | {size('packages') / 1e6:.0f} MB |
| Bundle side: bundles | {len(bd)} | |
| Bundle side: functions | {sum(x['functions'] for x in bd.values()):,} | {size('bundles') / 1e6:.0f} MB |
| Bundle functions with a per-function truth | {n_truth:,} | |

{"No bundle has a source map, so the ground truth is per bundle only (`bundles.json`: `truth`); `truth_pkg` / "
 "`truth_ver` are empty." if n_truth == 0 else "Per-function truth comes from the bundle's source map; per-bundle truth is in `bundles.json`."}

- `packages/<pkg>.jsonl`: one line per distinct normalised function: `norm`, `ntok`, `versions` (every indexed
  version that contains it), `ids` (the unit ids it came from).
- `bundles/<bundle>.jsonl`: one line per bundle function: `id`, `ntok`, `norm`, `truth_pkg`, `truth_ver` (from the
  bundle's source map; empty = code of no indexed package).
- `packages.json`: per package its indexed versions; `bundles.json`: per bundle its ground truth and the packages
  to search.

Sources: index units `{a.pkg_meta}`, their JSNorm texts `{a.pkg_norm}`; bundle units `{a.bundle_units}`, their
JSNorm texts `{a.bundle_norm}`; ground truth `{a.truth}`.
""")


def main():
    ap = argparse.ArgumentParser()
    for k in ("out", "bundle_norm", "bundle_units", "truth"):
        ap.add_argument("--" + k.replace("_", "-"), type=Path, required=True)
    ap.add_argument("--pkg-meta", type=Path)
    ap.add_argument("--pkg-norm", type=Path)
    ap.add_argument("--no-packages", action="store_true",
                    help="bundle side only (another bundling of the same packages: the index side is shared)")
    ap.add_argument("--name", required=True)
    build(ap.parse_args())


if __name__ == "__main__":
    main()

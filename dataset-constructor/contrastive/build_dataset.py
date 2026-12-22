"""Contrastive training set from the INDEX side only (package functions; no bundle is ever used), DEBUN + top-50.

Anchors: the distinct functions (>= 20 JSNorm tokens) of the experimental-JSNorm datasets
(dataset/<ds>/jsnorm/dataset/packages): ALL of them (DEBUN and top-50; --cap limits top-50 for tests),
processed one package at a time, packages larger than --chunk in chunks (hard negatives within a chunk).
Views of one anchor (the same function, so any two of them are a POSITIVE pair):
  raw           the package source (unit text before swc)
  swc           Aletheia's index settings (swc compress unsafe, names kept)
  mangled       another minifier setting: swc with names mangled, 2 compress passes, ES2015 (minify_units MINIFY_MODE=mangle)
  norm          JSNorm of swc (the text the Marvin runs embed)
  norm_mangled  JSNorm of mangled
Negatives: every other anchor of a batch (the trainer masks false negatives: same JSNorm text, same package+name),
plus mined HARD negatives: up to --hard functions of the SAME package, another name (never the same lineage),
3-gram Dice of the JSNorm texts between --lo and --hi (similar-looking, not the same function).
Output (<out>/): contrastive-partNNN.tgz (each one part.jsonl of --part anchors), manifest.json. One line:
  {"i", "ds", "pkg", "id", "name", "views": {...}, "neg": [global anchor indices]}

  .venv/bin/python dataset-constructor/contrastive/build_dataset.py --out dataset/contrastive-training/dataset
"""
import argparse
import io
import json
import os
import random
import subprocess
import sys
import tarfile
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "detection-methods/match-and-score"))   # simcache.py, match.py (master copy of the shared code)
sys.path.insert(0, str(R / "detection-methods/jsnorm/run-jsnorm"))
import detect as T  # noqa: E402   (JSNorm's text comparison, was textcache.py)

NODE = str(R / ".deps/node/bin/node")
DS = {
    "debun": dict(data=R / "dataset/debun/jsnorm/dataset",
                  swc=[R / "dataset/debun/units-exp/packages"],
                  raw=sorted((R / "results/debun").glob("work*/dataset/before-min/packages"))),
    "top-50": dict(data=R / "dataset/top-50/jsnorm/dataset",
                   swc=[R / "dataset/top-50/units/after-min/packages"],
                   raw=[R / "dataset/top-50/units/before-min/packages"]),
}
MAXC = 4000   # characters kept per view (training truncates to tokens anyway)


def read_units(dirs, stem, want):
    """{id: (name, text)} for the wanted ids, from the first folder that has them."""
    out = {}
    for d in dirs:
        f = d / f"{stem}.units.jsonl"
        if not f.exists():
            continue
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                i = line[7:line.index('"', 7)] if line.startswith('{"id":"') else json.loads(line)["id"]
                if i in want and i not in out:
                    r = json.loads(line)
                    out[i] = (r.get("name") or "", r["text"])
        if len(out) == len(want):
            break
    return out


def run_node(args, env=None):
    subprocess.run([NODE, "--max-old-space-size=6000", *args], check=True, env={**os.environ, **(env or {})},
                   stdout=subprocess.DEVNULL)


def views_and_negs(anchors, work, a):
    """Adds the mangled + norm_mangled views and the hard negatives (local indices) to one chunk of anchors."""
    src, mang = work / "src", work / "mangled"
    for d in (src, mang):
        subprocess.run(["rm", "-rf", str(d)], check=True)
    src.mkdir(parents=True)
    with open(src / "c.units.jsonl", "w", encoding="utf-8") as fo:
        for k, x in enumerate(anchors):
            fo.write(json.dumps({"id": f"a{k}", "kind": "function", "name": x["name"],
                                 "text": x["views"]["raw"] or x["views"]["swc"], "versions": []},
                                ensure_ascii=False) + "\n")
    run_node([str(R / "dataset-constructor/units/minify_units.mjs"), "--dir", str(src), str(mang)],
             {"MINIFY_MODE": "mangle", "MINIFY_WORKERS": str(a.workers)})
    for line in open(mang / "c.units.jsonl", encoding="utf-8"):
        r = json.loads(line)
        anchors[int(r["id"][1:])]["views"]["mangled"] = r["text"] if r.get("minified") is not False else None
    with open(mang / "c.units.jsonl", "rb") as fi:
        out = subprocess.run([NODE, str(R / "dataset-constructor/jsnorm/jsnorm.mjs")], stdin=fi, capture_output=True, check=True).stdout
    for line in out.decode("utf-8", "surrogatepass").split("\n"):
        if not line:
            continue
        r = json.loads(line)
        anchors[int(r["id"][1:])]["views"]["norm_mangled"] = r["norm"]
    # hard negatives: same package (this chunk), another name (never the same lineage), Dice in [lo, hi]
    norms = [x["views"]["norm"] for x in anchors]
    pt = T.PackageText(np.arange(len(norms)), np.ones(len(norms), np.int8), norms, 1)
    for j, x in enumerate(anchors):
        neg = []
        for loc, sc in pt.match(1, norms[j], 30):
            y = anchors[loc]
            if loc == j or not (a.lo <= sc <= a.hi) or norms[loc] == norms[j]:
                continue
            if x["name"] and x["name"] == y["name"]:
                continue
            neg.append(loc)
            if len(neg) == a.hard:
                break
        x["neg"] = neg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--cap", type=int, default=0, help="max anchors per top-50 package (0: all)")
    ap.add_argument("--chunk", type=int, default=200_000, help="anchors processed together (hard negatives within)")
    ap.add_argument("--hard", type=int, default=2)
    ap.add_argument("--lo", type=float, default=0.4)
    ap.add_argument("--hi", type=float, default=0.8)
    ap.add_argument("--part", type=int, default=50_000)
    ap.add_argument("--only", default="", help="test: comma-separated package stems")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=False)
    work = a.out / "_work"
    rng = random.Random(0)
    t0 = time.time()
    state = {"n": 0, "buf": [], "parts": [], "hard": 0, "views": defaultdict(int), "by_ds": defaultdict(int), "pkgs": 0}

    def write_part():
        if not state["buf"]:
            return
        name = f"contrastive-part{len(state['parts']) + 1:03d}.tgz"
        data = "".join(state["buf"]).encode("utf-8", "surrogatepass")
        with tarfile.open(a.out / name, "w:gz") as tf:
            ti = tarfile.TarInfo(name.replace(".tgz", ".jsonl"))
            ti.size = len(data)
            tf.addfile(ti, io.BytesIO(data))
        state["parts"].append(name)
        state["buf"] = []

    def emit(chunk):
        views_and_negs(chunk, work, a)
        base = state["n"]
        for k, x in enumerate(chunk):
            v = {n: (t[:MAXC] if t else None) for n, t in x["views"].items()}
            for n, t in v.items():
                state["views"][n] += bool(t)
            state["hard"] += bool(x["neg"])
            state["buf"].append(json.dumps({"i": base + k, "ds": x["ds"], "pkg": x["pkg"], "id": x["id"],
                                            "name": x["name"], "views": v, "neg": [base + n for n in x["neg"]]},
                                           ensure_ascii=False) + "\n")
            if len(state["buf"]) == a.part:
                write_part()
        state["n"] += len(chunk)

    for ds, cfg in DS.items():
        pk = json.loads((cfg["data"] / "packages.json").read_text())
        for pkg, p in sorted(pk.items()):
            stem = Path(p["file"]).stem
            if a.only and stem not in a.only.split(","):
                continue
            ents = [json.loads(l) for l in open(cfg["data"] / p["file"], encoding="utf-8")]
            if a.cap and ds != "debun" and len(ents) > a.cap:
                ents = rng.sample(ents, a.cap)
            for c0 in range(0, len(ents), a.chunk):
                part = ents[c0:c0 + a.chunk]
                want = {e["ids"][0] for e in part}
                swc = read_units(cfg["swc"], stem, want)
                raw = read_units(cfg["raw"], stem, want)
                chunk = []
                for e in part:
                    i = e["ids"][0]
                    if i not in swc:
                        continue
                    chunk.append({"ds": ds, "pkg": pkg, "id": i, "name": (raw.get(i) or swc[i])[0],
                                  "views": {"raw": raw[i][1] if i in raw else None, "swc": swc[i][1],
                                            "norm": e["norm"]}})
                del swc, raw
                if chunk:
                    state["by_ds"][ds] += len(chunk)
                    emit(chunk)
            state["pkgs"] += 1
            print(f"{ds} {pkg}: {len(ents):,} entries; total {state['n']:,} anchors ({time.time() - t0:.0f} s)",
                  flush=True)
            del ents
    write_part()
    man = {"anchors": state["n"], "by_dataset": state["by_ds"], "packages": state["pkgs"],
           "views_present": state["views"], "with_hard_negative": state["hard"], "parts": state["parts"],
           "settings": {"cap": a.cap, "chunk": a.chunk, "hard": a.hard, "dice": [a.lo, a.hi], "max_chars": MAXC}}
    (a.out / "manifest.json").write_text(json.dumps(man, indent=1))
    subprocess.run(["rm", "-rf", str(work)], check=True)
    print(json.dumps(man), f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()

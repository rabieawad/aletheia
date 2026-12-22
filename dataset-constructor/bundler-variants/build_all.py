"""Rebuild the top-50 lab bundles with other bundlers and settings (tools/build.mjs variants).

For every lab bundle in dataset/top-50/bundles-bundler-variants/original-aletheia-lab-settings (one npm package@version each, Aletheia's lab setting):
  work/top-50-bundlers-tmp/<id>/  index.js (`import * as pkg0 from "<pkg>"; globalThis.__pkg0 = pkg0;`) + the package installed
                       with pnpm (exact version, no scripts), as generate_bundles.py does
  dataset/top-50/bundles-bundler-variants/<variant>/<id>.js + .js.map   one bundle per variant (Aletheia input_type "bundles")
  results/top-50-bundlers/status.jsonl   one line per (id, variant): ok / error, bytes, seconds

Resumable: a bundle that exists is not built again.
  python dataset-constructor/bundler-variants/build_all.py [--jobs 4] [--variants a,b] [--only id,id]
"""
import argparse
import json
import os
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CODE = Path(__file__).resolve().parent   # this code (dataset-constructor/bundler-variants)
REPO = CODE.parents[1]
HERE = REPO / "results/top-50-bundlers"   # runs: out/<variant>/, status.jsonl (scratch in work/top-50-bundlers-tmp)
SRC = REPO / "dataset/top-50/bundles-bundler-variants/original-aletheia-lab-settings"   # the lab bundles: <id>/meta.json names the package@version
NODE_BIN = REPO / ".deps/node/bin"
VARIANTS = ["webpack-orig", "webpack-hoist", "webpack-nomin", "rollup-min", "rollup-nomin", "esbuild-min", "esbuild-nomin", "webpack-aggressive"]
ENV = dict(os.environ, PATH=f"{NODE_BIN}:{os.environ['PATH']}", NODE_OPTIONS="--max-old-space-size=6000")


def log(rec):
    with open(HERE / "status.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")


def one(bid: str, variants: list[str]) -> str:
    meta = json.loads((SRC / bid / "meta.json").read_text())
    pkg, ver = meta["package"], meta["version"]
    todo = [v for v in variants if not (REPO / "dataset/top-50/bundles-bundler-variants" / v / f"{bid}.js").exists()]
    if not todo:
        return f"{bid}: done before"
    d = REPO / "work/top-50-bundlers-tmp" / bid   # scratch: the package installed per bundle
    if not (d / "node_modules" / pkg / "package.json").exists():
        d.mkdir(parents=True, exist_ok=True)
        (d / "package.json").write_text('{"name":"b","private":true}')
        (d / "index.js").write_text(f'import * as pkg0 from "{pkg}"; globalThis.__pkg0 = pkg0;\n')
        r = subprocess.run(["pnpm", "add", "--save-exact", "--ignore-scripts", "--config.confirmModulesPurge=false",
                            f"{pkg}@{ver}"], cwd=d, env=ENV, capture_output=True, text=True, timeout=600)
        if r.returncode:
            for v in todo:
                log({"id": bid, "variant": v, "ok": False, "error": "install: " + r.stderr[-400:]})
            return f"{bid}: install failed"
    res = []
    for v in todo:
        t0 = time.time()
        out = HERE / "out" / v / "work" / bid
        try:
            r = subprocess.run(["node", str(CODE / "tools/build.mjs"), v, str(d), str(out)], env=ENV,
                               capture_output=True, text=True, timeout=1800)
            last = (r.stdout.strip().splitlines() or ['{"ok": false, "error": "no output"}'])[-1]
            rec = json.loads(last)
        except subprocess.TimeoutExpired:
            rec = {"ok": False, "error": "timeout"}
        except json.JSONDecodeError:
            rec = {"ok": False, "error": (r.stderr or r.stdout)[-400:]}
        if rec.get("ok"):
            inp = REPO / "dataset/top-50/bundles-bundler-variants" / v
            inp.mkdir(parents=True, exist_ok=True)
            shutil.move(out / "bundle.js.map", inp / f"{bid}.js.map")
            shutil.move(out / "bundle.js", inp / f"{bid}.js")   # last: its existence marks the bundle as done
        shutil.rmtree(out, ignore_errors=True)
        log({"id": bid, "variant": v, "ok": bool(rec.get("ok")), "bytes": rec.get("bytes"), "error": rec.get("error"),
             "seconds": round(time.time() - t0, 1)})
        res.append(f"{v}:{'ok' if rec.get('ok') else 'FAIL'}")
    return f"{bid}: " + " ".join(res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--variants", default=",".join(VARIANTS))
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    ids = sorted(p.name for p in SRC.iterdir() if (p / "meta.json").exists())
    if a.only:
        ids = [i for i in ids if i in a.only.split(",")]
    variants = a.variants.split(",")
    t0 = time.time()
    with ThreadPoolExecutor(a.jobs) as ex:
        for i, msg in enumerate(ex.map(lambda b: one(b, variants), ids), 1):
            print(f"[{i}/{len(ids)} {(time.time() - t0) / 60:.1f} min] {msg}", flush=True)


if __name__ == "__main__":
    main()

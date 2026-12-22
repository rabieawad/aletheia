"""Run Aletheia (aletheia/tools, original code) on every bundler variant of build_all.py.

Per variant: out/<variant>/config.yaml (top-50's config-complete.yaml with input_type "bundles"), work dir
out/<variant>/work whose index/ is a link to projects/top-50/work-complete/index (read only: the index step is NOT
run, so nothing is downloaded or added to it). Steps: bundle (import), deps (ground truth from the source map),
detect (both modes; also writes the bundle units for JSNorm), evaluate.

  python projects/top-50-bundlers/run_aletheia.py [--variants a,b] [--parallel 2]
"""
import argparse
import fcntl
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
INDEX = REPO / "projects/top-50/work-complete/index"
VARIANTS = ["webpack-orig", "webpack-hoist", "webpack-nomin", "rollup-min", "rollup-nomin", "esbuild-min", "esbuild-nomin"]

CONFIG = """input_type: bundles
input_path: input
work_dir: work
k: 27
w: 15
modes:
- compartments
- no-compartments
workers: 2
preprocessor_port: {port}
preprocessor_load: 1.0
npm_registry: https://registry.npmjs.com
webpack_version: 5.99.5
webpack_cli_version: 6.0.1
deps_prefix: {repo}/.deps
define_wrapjson: true
query_transpile: false
max_versions_per_package: 0
keep_mirror: false
keep_compartments: false
units_files: aletheia
minify_units: false
"""


def one(job) -> str:
    v, port = job
    d = HERE / "out" / v
    (d / "work").mkdir(parents=True, exist_ok=True)
    lock = open(d / ".lock", "w")   # two runners never work on the same variant
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return f"{v}: running elsewhere, skipped"
    (d / "config.yaml").write_text(CONFIG.format(port=port, repo=REPO))
    link = d / "work" / "index"
    if not link.exists():
        link.symlink_to(INDEX)
    env = dict(os.environ, PATH=f"{REPO / '.deps/node/bin'}:{os.environ['PATH']}")
    with open(d / "aletheia.log", "a") as fh:
        # bundles + ground truth, detection, bundle units, scores (the old "batch --steps bundle,deps,detect,evaluate")
        for tool in (["dataset-constructor/top-packages/archive/make_bundle__archive.py"], ["aletheia/tools/detect.py"],
                     ["dataset-constructor/units/units.py", "bundles"], ["aletheia/tools/evaluate.py"]):
            r = subprocess.run([str(REPO / ".venv/bin/python"), str(REPO / tool[0]), *tool[1:], "--config", str(d / "config.yaml")],
                               cwd=REPO, env=env, stdout=fh, stderr=subprocess.STDOUT)
            if r.returncode != 0:
                break
    (d / "DONE").write_text(str(r.returncode)) if r.returncode == 0 else None
    return f"{v}: exit {r.returncode}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", default=",".join(VARIANTS))
    ap.add_argument("--parallel", type=int, default=2)
    a = ap.parse_args()
    jobs = [(v, 56000 + VARIANTS.index(v)) for v in a.variants.split(",")
            if not (HERE / "out" / v / "DONE").exists()]
    with ThreadPoolExecutor(a.parallel) as ex:
        for msg in ex.map(one, jobs):
            print(msg, flush=True)


if __name__ == "__main__":
    main()

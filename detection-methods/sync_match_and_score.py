"""Keep every copy identical: each method folder runs on its own, with its own copy of what it shares with others.

  python detection-methods/sync_match_and_score.py           copy, then check
  python detection-methods/sync_match_and_score.py --check   only check; exit 1 on any difference

Copied:
  - code: the master detection-methods/match-and-score/ -> jsnorm/run-jsnorm/match-and-score/, embeddings/run-embeddings/match-and-score/, embeddings/hpc-code/match-and-score/ (runs on Marvin), debun-graphs/debun-exact-graphs/match-and-score/, debun-graphs/debun-graph-similarity/match-and-score/
  - data (into the method's indexes/, not in git):
      Aletheia's detections (result.<mode>.json; the matched database and the head-to-head scores need them)
        aletheia/runs/<run>/detections -> <method>/indexes/<dataset>/aletheia-detections/<set>/   (jsnorm, embeddings, debun-graphs)
      the instance definition of the graphs (bundles, units, ground truth, version lists: JSNorm's similarity caches)
        jsnorm/indexes/<dataset>/similarity-cache/<set> -> debun-graphs/indexes/<dataset>/instances/<set>/

Edit the MASTER (detection-methods/match-and-score/), never a copy, then run this. The check also verifies:
  - match-and-score/aletheia-eval/ = Aletheia's original evaluation notebook and common.py, byte for byte
    (against detection-methods/aletheia/run-aletheia/original-files.sha256),
  - every function in match-and-score/aletheia_score.py = the same function in Aletheia's tools (aletheia_runner/evaluate.py,
    detect.py), so every method is scored exactly as Aletheia's own evaluate.py scores Aletheia,
  - unit_index.py's KINDS = embeddings/hpc-code/common/records.py's KINDS,
  - dataset-constructor/jsnorm/jsnorm.mjs = jsnorm/run-jsnorm/jsnorm.mjs (the constructor's copy of the normaliser).
"""
from __future__ import annotations

import ast
import filecmp
import hashlib
import shutil
import sys
from pathlib import Path

DM = Path(__file__).resolve().parent            # detection-methods/
MASTER = DM / "match-and-score"
TARGETS = [DM / "jsnorm/run-jsnorm/match-and-score", DM / "embeddings/run-embeddings/match-and-score", DM / "embeddings/hpc-code/match-and-score", DM / "debun-graphs/debun-exact-graphs/match-and-score", DM / "debun-graphs/debun-graph-similarity/match-and-score"]
EXTRA: list = []
V = ["esbuild-min", "esbuild-nomin", "rollup-min", "rollup-nomin", "webpack-hoist", "webpack-nomin", "webpack-orig"]
ALETHEIA_RUNS = [("top-50", "original", "top-50")] + [("top-50", v, f"top-50-{v}") for v in V] + [("debun", "original", "debun")]
DATA_DIRS = []   # (source dir, copy dir, glob)
for _m in ("jsnorm", "embeddings", "debun-graphs"):
    DATA_DIRS += [(DM / "aletheia/runs" / run / "detections", DM / _m / "indexes" / ds / "aletheia-detections" / st,
                   "*/result.*.json") for ds, st, run in ALETHEIA_RUNS]
DATA_DIRS += [(DM / "jsnorm/indexes/debun/similarity-cache/exp", DM / "debun-graphs/indexes/debun/instances/exp", "*")]
DATA_DIRS += [(DM / "jsnorm/indexes/top-50/similarity-cache" / st, DM / "debun-graphs/indexes/top-50/instances" / st, "*")
              for st in ["original"] + V]
SKIP = {"__pycache__"}
TOOLS = DM / "aletheia/run-aletheia"


def master_files() -> list[Path]:
    return sorted(p.relative_to(MASTER) for p in MASTER.rglob("*")
                  if p.is_file() and not (set(p.relative_to(MASTER).parts) & SKIP))


def pairs():
    for t in TARGETS:
        for rel in master_files():
            yield MASTER / rel, t / rel
    yield from EXTRA
    for src, dst, pat in DATA_DIRS:
        for f in sorted(src.glob(pat)):
            if f.is_file():
                yield f, dst / f.relative_to(src)


def funcs(path: Path) -> dict:
    src = path.read_text()
    return {n.name: ast.get_source_segment(src, n) for n in ast.parse(src).body
            if isinstance(n, (ast.FunctionDef, ast.ClassDef))}


def check() -> list[str]:
    bad = []
    for src, dst in pairs():
        if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
            bad.append(f"copy differs or missing: {dst.relative_to(DM)}")
    for t in TARGETS:   # files in a copy that the master does not have
        if t.exists():
            want = set(master_files()) | {d.relative_to(t) for _, d in EXTRA if d.parent == t}
            for p in t.rglob("*"):
                if p.is_file() and not (set(p.relative_to(t).parts) & SKIP) and p.relative_to(t) not in want:
                    bad.append(f"extra file in copy: {p.relative_to(DM)}")
    for src, dst, pat in DATA_DIRS:
        want = {f.relative_to(src) for f in src.glob(pat) if f.is_file()}
        if dst.exists():
            for p in dst.rglob("*"):
                if p.is_file() and p.relative_to(dst) not in want:
                    bad.append(f"extra file in copy: {p.relative_to(DM)}")
    sums = dict(reversed(line.split(None, 1)) for line in (TOOLS / "original-files.sha256").read_text().split("\n") if line)
    for name in ("real-aletheia.ipynb", "common.py"):
        h = hashlib.sha256((MASTER / "aletheia-eval" / name).read_bytes()).hexdigest()
        if sums.get(f"aletheia/aletheia-original-code/evaluation/{name}") != h:
            bad.append(f"aletheia-eval/{name} is not the original")
    ours = funcs(MASTER / "aletheia_score.py")
    theirs = funcs(TOOLS / "aletheia_runner/evaluate.py") | funcs(TOOLS / "aletheia_runner/detect.py")
    for name, src in ours.items():
        if theirs.get(name) != src:
            bad.append(f"aletheia_score.{name} differs from Aletheia's tools")
    rec = ast.parse((DM / "embeddings/hpc-code/common/records.py").read_text())
    kinds = [ast.unparse(n.value) for n in rec.body if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "KINDS"]
    mk = [ast.unparse(n.value) for n in ast.parse((MASTER / "unit_index.py").read_text()).body
          if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "KINDS"]
    if kinds != mk:
        bad.append("unit_index.KINDS differs from embeddings/hpc-code/common/records.KINDS")
    jsn = DM / "jsnorm/run-jsnorm/jsnorm.mjs"   # the dataset constructor's own copy of the normaliser
    if not filecmp.cmp(jsn, DM.parent / "dataset-constructor/jsnorm/jsnorm.mjs", shallow=False):
        bad.append("dataset-constructor/jsnorm/jsnorm.mjs differs from jsnorm/run-jsnorm/jsnorm.mjs")
    return bad


def main() -> int:
    if "--check" not in sys.argv:
        for t in TARGETS + [d for _, d, _ in DATA_DIRS]:
            if t.exists():
                shutil.rmtree(t)
        for src, dst in pairs():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    bad = check()
    for b in bad:
        print("[FAIL]", b)
    n = sum(1 for _ in pairs())
    print(f"[{'ok' if not bad else 'FAIL'}] {n} copied files ({len(TARGETS)} code copies, {len(DATA_DIRS)} data copies)"
          + ("" if bad else "; aletheia-eval original; aletheia_score = Aletheia's tools; KINDS equal"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

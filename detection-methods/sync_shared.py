"""Keep every copy identical: each method folder runs on its own, with its own copy of what it shares with others.

  python detection-methods/sync_shared.py           copy, then check
  python detection-methods/sync_shared.py --check   only check; exit 1 on any difference

Copied:
  - code: the master detection-methods/shared/ -> jsnorm/shared/, embed-detect/shared/, debun/version-detection/shared/
  - data (into the method's indexes/, not in git):
      Aletheia's detections (result.<mode>.json; the matched database and the head-to-head scores need them)
        aletheia/runs/<run>/detections -> <method>/indexes/<dataset>/aletheia-detections/<set>/   (jsnorm, embed-detect, debun)
      the instance definition of the graphs (bundles, units, ground truth, version lists: JSNorm's similarity caches)
        jsnorm/indexes/<dataset>/similarity-cache/<set> -> debun/indexes/<dataset>/instances/<set>/

Edit the MASTER (detection-methods/shared/), never a copy, then run this. The check also verifies:
  - shared/aletheia-eval/ = Aletheia's original evaluation notebook and common.py, byte for byte
    (against detection-methods/aletheia/tools/ORIGINALS.sha256),
  - every function in shared/aletheia_score.py = the same function in Aletheia's tools (aletheia_tools/evaluate.py,
    detect.py), so every method is scored exactly as Aletheia's own evaluate.py scores Aletheia,
  - match.py's KINDS = embed-detect/common/records.py's KINDS.
"""
from __future__ import annotations

import ast
import filecmp
import hashlib
import shutil
import sys
from pathlib import Path

DM = Path(__file__).resolve().parent            # detection-methods/
MASTER = DM / "shared"
TARGETS = [DM / "jsnorm/shared", DM / "embed-detect/shared", DM / "debun/version-detection/shared"]
EXTRA: list = []
V = ["esbuild-min", "esbuild-nomin", "rollup-min", "rollup-nomin", "webpack-hoist", "webpack-nomin", "webpack-orig"]
ALETHEIA_RUNS = [("top-50", "original", "top-50")] + [("top-50", v, f"top-50-{v}") for v in V] + [("debun", "original", "debun")]
DATA_DIRS = []   # (source dir, copy dir, glob)
for _m in ("jsnorm", "embed-detect", "debun"):
    DATA_DIRS += [(DM / "aletheia/runs" / run / "detections", DM / _m / "indexes" / ds / "aletheia-detections" / st,
                   "*/result.*.json") for ds, st, run in ALETHEIA_RUNS]
DATA_DIRS += [(DM / "jsnorm/indexes/debun/similarity-cache/exp", DM / "debun/indexes/debun/instances/exp", "*")]
DATA_DIRS += [(DM / "jsnorm/indexes/top-50/similarity-cache" / st, DM / "debun/indexes/top-50/instances" / st, "*")
              for st in ["original"] + V]
SKIP = {"__pycache__"}
TOOLS = DM / "aletheia/tools"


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
    sums = dict(reversed(line.split(None, 1)) for line in (TOOLS / "ORIGINALS.sha256").read_text().split("\n") if line)
    for name in ("real-aletheia.ipynb", "common.py"):
        h = hashlib.sha256((MASTER / "aletheia-eval" / name).read_bytes()).hexdigest()
        if sums.get(f"aletheia/aletheia-code/evaluation/{name}") != h:
            bad.append(f"aletheia-eval/{name} is not the original")
    ours = funcs(MASTER / "aletheia_score.py")
    theirs = funcs(TOOLS / "aletheia_tools/evaluate.py") | funcs(TOOLS / "aletheia_tools/detect.py")
    for name, src in ours.items():
        if theirs.get(name) != src:
            bad.append(f"aletheia_score.{name} differs from Aletheia's tools")
    rec = ast.parse((DM / "embed-detect/common/records.py").read_text())
    kinds = [ast.unparse(n.value) for n in rec.body if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "KINDS"]
    mk = [ast.unparse(n.value) for n in ast.parse((MASTER / "match.py").read_text()).body
          if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "KINDS"]
    if kinds != mk:
        bad.append("match.KINDS differs from embed-detect/common/records.KINDS")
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

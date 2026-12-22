#!/usr/bin/env python3
"""Smoke test of every detection method: each step runs a method for real, but only on a few bundles, reading the same
files the real runs read (dataset/, detection-methods/*/indexes/, runs/) and writing ONLY to a temporary folder.
Where a step yields numbers, they are compared with tests/smoke/golden.json (recorded with --record), so a step fails
both when it crashes and when it suddenly gives different results.

  .venv/bin/python tests/smoke/smoke.py              # all steps (a few minutes)
  .venv/bin/python tests/smoke/smoke.py --only jsnorm-eval,debun-eval
  .venv/bin/python tests/smoke/smoke.py --record     # (re)record golden.json after a deliberate change
  .venv/bin/python tests/smoke/smoke.py --list

Exit code 0 = every step passed. To see whether a file or folder is still needed: tests/smoke/without.sh <path>.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

R = Path(__file__).resolve().parents[2]
DM = R / "detection-methods"
PY = str(R / ".venv/bin/python")
NODE = str(R / ".deps/node/bin/node")
GOLDEN = Path(__file__).resolve().parent / "golden.json"
TIMEOUT = 900

# a few top-50 bundles present in every method's caches; two small Aletheia bundles with real dependencies
BUNDLES = ["@accessible360+accessible-slick@1.0.1", "ace-builds@1.45.2", "add-to-calendar-button@3.7.0"]
AL_BUNDLES = ["@blotoutio+providers-consentiq-sdk@1.78.0", "@accessible360+accessible-slick@1.0.1"]


class Fail(Exception):
    pass


def run(cmd, tmp, env=None, stdin=None):
    """Run a command (niced) from the repository root; return its output; Fail on a non-zero exit."""
    p = subprocess.run(["nice"] + [str(c) for c in cmd], cwd=R, capture_output=True, text=True, timeout=TIMEOUT,
                       env=dict(os.environ, PATH=f"{R / '.deps/node/bin'}:{os.environ['PATH']}", **(env or {})),
                       stdin=stdin)
    (tmp / "last.log").write_text(p.stdout + "\n--- stderr ---\n" + p.stderr)
    if p.returncode != 0:
        tail = "\n".join((p.stdout + p.stderr).strip().splitlines()[-12:])
        raise Fail(f"exit {p.returncode}: {' '.join(str(c) for c in cmd[:3])} ...\n{tail}")
    return p.stdout


def need(path):
    if not Path(path).exists():
        raise Fail(f"missing: {Path(path).relative_to(R) if str(path).startswith(str(R)) else path}")
    return Path(path)


def subset_root(tmp, run_root, link_name):
    """A copy of a run folder in <tmp>/root: every file of <run>/match/ linked (index, lineage, specificity), except the
    evaluations, and match/<link_name>/ holding links to the BUNDLES' cache files only (the scorers score what is there)."""
    src = need(Path(run_root) / "match")
    m = tmp / "root" / "match"
    m.mkdir(parents=True)
    for e in src.iterdir():
        if e.name != link_name and not e.name.startswith("eval"):
            os.symlink(e.resolve(), m / e.name)
    d = m / link_name
    d.mkdir()
    for b in BUNDLES:
        os.symlink(need(src / link_name / f"{b}.npz").resolve(), d / f"{b}.npz")
    return tmp / "root"


def summary_numbers(root):
    """{mode|method: [major, minor, patch, unique%]} from every summary.json under <root>/match/."""
    out = {}
    for f in sorted((root / "match").glob("eval*/summary.json")):
        s = json.loads(f.read_text())

        def walk(x, key):
            if isinstance(x, dict):
                if "correct_major_minor_patch" in x:
                    out[key] = x["correct_major_minor_patch"] + [x.get("correct_and_unique_pct")]
                    return
                for k, v in x.items():
                    walk(v, f"{key}|{k}" if key else k)
        walk(s, f.parent.name)
    if not out:
        raise Fail(f"no scores written under {root / 'match'}")
    return out


# ------------------------------------------------------------------------------------------------ steps
def step_integrity(tmp):
    """Aletheia's original code unchanged + run-aletheia/dolospy load; shared code copies identical."""
    run([PY, DM / "aletheia/run-aletheia/check_original_unchanged.py", "--config", R / "detection-methods/aletheia/configs/top-50/aletheia.yaml"], tmp)
    run([PY, DM / "sync_match_and_score.py", "--check"], tmp)
    return None


def step_unit_tests(tmp):
    """The existing unit tests: index merging (reindex.py)."""
    run([PY, "-m", "unittest", "discover", "-s", DM / "aletheia/run-aletheia/tests"], tmp)
    return None


def step_aletheia_detect(tmp):
    """Aletheia: dolospy detection of 2 small lab bundles against the top-50 fingerprint index, then its own scoring."""
    import yaml
    src = R / "detection-methods/aletheia/configs/top-50/aletheia.yaml"
    cfg = yaml.safe_load(src.read_text())
    for k in ("input_path", "bundles_path", "index_path", "units_path", "download_dir"):
        if cfg.get(k):
            cfg[k] = str((src.parent / cfg[k]).resolve())
    cfg |= {"work_dir": str(tmp / "work"), "detections_path": str(tmp / "detections"),
            "results_path": str(tmp / "results"), "pseudobundles_path": str(tmp / "pseudobundles"),
            "save_pseudobundles": False, "evaluate_every": 0}
    cfg_file = tmp / "aletheia.yaml"
    cfg_file.write_text(yaml.safe_dump(cfg))
    run([PY, DM / "aletheia/run-aletheia/detect.py", "--config", cfg_file, "--bundles", ",".join(AL_BUNDLES)], tmp)
    out = {}
    for b in AL_BUNDLES:
        for m in cfg["modes"]:
            r = json.loads(need(tmp / "detections" / b / f"result.{m}.json").read_text())
            best = {}
            for pkg, vs in sorted((r.get("similarities") or {}).items()):
                if vs:
                    top = max(vs.items(), key=lambda kv: (kv[1].get("covered", 0) / max(1, kv[1].get("leftTotal", 1)), kv[0]))
                    best[pkg] = top[0]
            out[f"{b}|{m}"] = best
    if not any(out.values()):
        raise Fail("Aletheia detected no package in any smoke bundle")
    return out


def step_jsnorm_normalise(tmp):
    """JSNorm: normalise 40 package units with jsnorm.mjs (node)."""
    units = need(R / "dataset/top-50/units/after-min/packages/flatpickr.units.jsonl")
    small = tmp / "units.jsonl"
    with open(units) as fi, open(small, "w") as fo:
        for i, line in zip(range(40), fi):
            fo.write(line)
    with open(small) as fi:
        out = run([NODE, DM / "jsnorm/run-jsnorm/jsnorm.mjs"], tmp, stdin=fi)
    rows = [json.loads(x) for x in out.splitlines() if x.strip()]
    if len(rows) != 40 or not all(r.get("norm") for r in rows):
        raise Fail(f"jsnorm.mjs: {len(rows)} rows, expected 40 with a norm")
    return {"ntok_sum": sum(r["ntok"] for r in rows)}


def step_jsnorm_eval(tmp):
    """JSNorm: version detection + Aletheia's scoring on 3 top-50 bundles (saved similarity caches)."""
    root = subset_root(tmp, DM / "jsnorm/runs/top-50", "simcache-units-complete")
    run([PY, DM / "jsnorm/run-jsnorm/match-and-score/eval_aletheia.py", "--root", root,
         "--aletheia", need(DM / "jsnorm/indexes/top-50/aletheia-detections/original"),
         "--matched", "--tokens", "20", "--tau", "0.8"], tmp)
    return summary_numbers(root)


def step_embed_eval(tmp):
    """Code embeddings: version detection + scoring on 3 top-50 bundles (saved embedding similarity caches)."""
    root = subset_root(tmp, DM / "embeddings/runs/top-50", "simcache-units")
    run([PY, DM / "embeddings/run-embeddings/match-and-score/eval_aletheia.py", "--root", root, "--pkg-prefix", "units",
         "--aletheia", need(DM / "embeddings/indexes/top-50/aletheia-detections/original"),
         "--matched", "--tokens", "20", "--tau", "0.8"], tmp)
    return summary_numbers(root)


def step_debun_graphs(tmp):
    """DEBUN graphs: property-order graphs + Weisfeiler-Lehman features of 40 units with DEBUN's own code (node)."""
    units = need(R / "dataset/top-50/units/after-min/packages/flatpickr.units.jsonl")
    small = tmp / "units.jsonl"
    with open(units) as fi, open(small, "w") as fo:
        for i, line in zip(range(40), fi):
            fo.write(line)
    with open(small) as fi:
        out = run([NODE, DM / "debun-graphs/debun-graph-similarity/helpers/pog_wl.mjs"], tmp, stdin=fi,
                  env={"NODE_PATH": str(DM / "debun-graphs/debun-graph-similarity/install/node_modules"), "NODE_NO_WARNINGS": "1"})
    rows = [json.loads(x) for x in out.splitlines() if x.strip()]
    graphs = [r for r in rows if r.get("hash")]
    if len(rows) != 40 or not graphs:
        raise Fail(f"pog_wl.mjs: {len(rows)} rows, {len(graphs)} graphs")
    return {"graphs": len(graphs), "wl": sum(1 for r in rows if "wl" in r)}


def step_debun_eval(tmp):
    """DEBUN graphs: DEBUN's own rules + graph intersection, scored on 3 top-50 bundles (saved graph caches)."""
    root = subset_root(tmp, DM / "debun-graphs/runs/top50-exp", "simcache-units")
    run([PY, DM / "debun-graphs/debun-exact-graphs/evaluate.py", "--root", root,
         "--aletheia", need(DM / "debun-graphs/indexes/top-50/aletheia-detections/original"),
         "--modes", "no-compartments,compartments"], tmp)
    return summary_numbers(root)


STEPS = {"integrity": step_integrity, "unit-tests": step_unit_tests, "aletheia-detect": step_aletheia_detect,
         "jsnorm-normalise": step_jsnorm_normalise, "jsnorm-eval": step_jsnorm_eval, "embed-eval": step_embed_eval,
         "debun-graphs": step_debun_graphs, "debun-eval": step_debun_eval}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="", help="comma-separated step names")
    ap.add_argument("--record", action="store_true", help="write the numbers of this run to golden.json")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--keep", action="store_true", help="keep the temporary folder")
    a = ap.parse_args()
    if a.list:
        for n, f in STEPS.items():
            print(f"{n:18s} {f.__doc__}")
        return 0
    names = [n.strip() for n in a.only.split(",") if n.strip()] or list(STEPS)
    golden = json.loads(GOLDEN.read_text()) if GOLDEN.exists() else {}
    base = Path(tempfile.mkdtemp(prefix="smoke-"))
    results, failed = {}, 0
    for n in names:
        tmp = base / n
        tmp.mkdir()
        t0 = time.time()
        try:
            got = STEPS[n](tmp)
            if got is not None:
                got = json.loads(json.dumps(got))
                if a.record:
                    golden[n] = got
                    status = "RECORDED"
                elif n not in golden:
                    status = "PASS (no golden numbers yet: run --record)"
                elif golden[n] != got:
                    raise Fail(f"numbers changed:\n  golden {json.dumps(golden[n])[:400]}\n  now    {json.dumps(got)[:400]}")
                else:
                    status = "PASS (numbers unchanged)"
            else:
                status = "PASS"
        except Fail as e:
            status, failed = f"FAIL  {e}", failed + 1
        except Exception as e:
            status, failed = f"FAIL  {type(e).__name__}: {e}", failed + 1
        results[n] = status
        print(f"{n:18s} {time.time() - t0:5.0f} s  {status}", flush=True)
    if a.record:
        GOLDEN.write_text(json.dumps(golden, indent=1, sort_keys=True) + "\n")
    if a.keep or failed:
        print(f"temporary folder kept: {base}")
    else:
        shutil.rmtree(base, ignore_errors=True)
    print(f"\n{len(names) - failed}/{len(names)} steps passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

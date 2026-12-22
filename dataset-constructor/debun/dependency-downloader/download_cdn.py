"""Download the cdnjs versions that npm lacks (plans/cdn-plan.json, from plan_downloads.py). Download ONLY: these are
not fingerprinted or unit-extracted for now (OPEN-ISSUES.md #1, #2).

Per version, the file list comes from the cdnjs API (https://api.cdnjs.com/libraries/<lib>/<version>?fields=files);
every .js / .mjs / .cjs file (DEBUN's rule for its library database) is fetched from
https://cdnjs.cloudflare.com/ajax/libs/<lib>/<version>/<file>.

Output, in ../cdn-download/:
  files/<lib>@<version>/<file>     the files (a version folder appears only when all its files arrived)
  state.jsonl                      one line per version attempt: {t, library, version, status, files, bytes, error}
  manifest/<lib>@<version>.json    {library, version, source, files: [{path, bytes, sha256}]}
  report.md / report.json          planned vs downloaded vs failed, per library
Resumable: a version with a manifest is not downloaded again. 3 attempts per file, with back-off.

Usage: python3 download_cdn.py [--workers 8]
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime
import hashlib
import json
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2] / "results/debun"
PLANS = Path(__file__).resolve().parent / "plans"  # the download plans and file selections (this folder)
OUT = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/cdn"
JS = re.compile(r"\.(m|c)?js$")


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def fetch(url: str, tries: int = 3) -> bytes:
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "aletheia-pipeline"})
            with urllib.request.urlopen(req, timeout=120) as fh:
                return fh.read()
        except Exception:  # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))
    raise RuntimeError("unreachable")


def one(lib: str, ver: str) -> dict:
    name = f"{lib}@{ver}"
    if (OUT / "manifest" / f"{name}.json").exists():
        return {"library": lib, "version": ver, "status": "ok", "reused": True}
    try:
        files = json.loads(fetch(f"https://api.cdnjs.com/libraries/{urllib.parse.quote(lib)}/{ver}?fields=files"))
        files = [f for f in files.get("files", []) if JS.search(f)]
        if not files:
            return {"library": lib, "version": ver, "status": "no_js_files", "files": 0}
        tmp = OUT / "tmp" / name
        shutil.rmtree(tmp, ignore_errors=True)
        recs = []
        for f in files:
            data = fetch(f"https://cdnjs.cloudflare.com/ajax/libs/{urllib.parse.quote(lib)}/{ver}/{urllib.parse.quote(f)}")
            dest = (tmp / f).resolve()
            if not str(dest).startswith(str(tmp.resolve())):
                raise ValueError(f"unsafe path {f}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            recs.append({"path": f, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
        final = OUT / "files" / name
        shutil.rmtree(final, ignore_errors=True)
        final.parent.mkdir(parents=True, exist_ok=True)
        tmp.rename(final)
        (OUT / "manifest").mkdir(parents=True, exist_ok=True)
        (OUT / "manifest" / f"{name}.json").write_text(json.dumps(
            {"library": lib, "version": ver, "source": f"https://cdnjs.cloudflare.com/ajax/libs/{lib}/{ver}/",
             "downloaded_at": now(), "files": recs}, indent=1))
        return {"library": lib, "version": ver, "status": "ok", "files": len(recs),
                "bytes": sum(r["bytes"] for r in recs)}
    except Exception as e:  # noqa: BLE001
        return {"library": lib, "version": ver, "status": "failed", "error": f"{type(e).__name__}: {e}"}


def main() -> int:
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 8
    plan = json.loads((PLANS / "cdn-plan.json").read_text())
    jobs = [(lib, v) for lib, d in plan["libraries"].items() for v in d["versions"]]
    OUT.mkdir(exist_ok=True)
    results = []
    with cf.ThreadPoolExecutor(workers) as ex, open(OUT / "state.jsonl", "a") as st:
        for r in ex.map(lambda j: one(*j), jobs):
            r["t"] = now()
            st.write(json.dumps(r) + "\n")
            st.flush()
            results.append(r)
            print(f"{r['library']}@{r['version']}: {r['status']}", flush=True)
    shutil.rmtree(OUT / "tmp", ignore_errors=True)
    per = {}
    for r in results:
        d = per.setdefault(r["library"], {"planned": 0, "ok": 0, "failed": {}})
        d["planned"] += 1
        if r["status"] == "ok":
            d["ok"] += 1
        else:
            d["failed"][r["version"]] = r.get("error", r["status"])
    tot = {"planned": len(jobs), "ok": sum(d["ok"] for d in per.values()),
           "failed": sum(len(d["failed"]) for d in per.values()), "plan_total": plan["versions"]}
    (OUT / "report.json").write_text(json.dumps({"at": now(), "totals": tot, "libraries": per}, indent=1))
    md = ["# cdnjs download (versions npm lacks; not fingerprinted)", "", f"- at: {now()}",
          f"- planned: {tot['planned']} (plans/cdn-plan.json says {tot['plan_total']})",
          f"- downloaded: {tot['ok']}", f"- not downloaded: {tot['failed']}", "",
          "| library | planned | downloaded | not downloaded (version: reason) |", "|---|---|---|---|"]
    for lib, d in sorted(per.items()):
        md.append(f"| {lib} | {d['planned']} | {d['ok']} | " +
                  "; ".join(f"{v}: {e}" for v, e in d["failed"].items()) + " |")
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print(json.dumps(tot))
    return 0 if not tot["failed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

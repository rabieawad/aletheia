"""Download the versions that exist ONLY as GitHub tags (plans/version-sources.csv, where == github_only), plus npm
versions whose npm tarball is gone (vue 0.8.6: http_404), from the tag's source archive.

Archive: https://codeload.github.com/<repo>/tar.gz/refs/tags/<tag> (no token). Unpacked with npm_mirror.py's rule:
only names ending in "js" or "json", the archive's top folder stripped. No build step is run: a tag holds whatever the
repository had committed at that release (often sources only, sometimes a built file as well).

Output, in ../github-download/:
  files/<library_cdnjs>@<version>/...   unpacked files (version = x.y.z as in version-sources.csv)
  manifest/<library_cdnjs>@<version>.json  {library, version, repo, tag, commit, archive_url, archive_sha256,
                                            archive_bytes, files: [{path, bytes, sha256}]}
  state.jsonl / report.md / report.json
Resumable: a version with a manifest is skipped.

Usage: python3 download_github.py [--workers 4]
"""
from __future__ import annotations

import concurrent.futures as cf
import csv
import datetime
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2] / "results/debun"
PLANS = Path(__file__).resolve().parent / "plans"  # the download plans and file selections (this folder)
OUT = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/github"
sys.path.insert(0, str(HERE))
from version_sources import REPOS  # noqa: E402

EXTRA = []  # vue 0.8.6 (npm tarball 404) is on cdnjs: repaired from there (scripts/bridge/select_repair.py)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def fetch(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "aletheia-pipeline"})
            with urllib.request.urlopen(req, timeout=600) as fh:
                return fh.read()
        except Exception:  # noqa: BLE001
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def commit_of(repo, tag):
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{repo}.git", f"refs/tags/{tag}", f"refs/tags/{tag}^{{}}"],
                       capture_output=True, text=True, timeout=120, env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin"})
    lines = [l.split()[0] for l in r.stdout.splitlines() if l.strip()]
    return lines[-1] if lines else None  # the peeled (^{}) commit of an annotated tag comes last


def one(job):
    lib, ver, repo, tag, why = job
    name = f"{lib}@{ver}"
    if (OUT / "manifest" / f"{name}.json").exists():
        return {"library": lib, "version": ver, "status": "ok", "reused": True}
    url = f"https://codeload.github.com/{repo}/tar.gz/refs/tags/{tag}"
    try:
        data = fetch(url)
        tmp = OUT / "tmp" / name
        shutil.rmtree(tmp, ignore_errors=True)
        recs = []
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
            for m in tf.getmembers():
                if not m.isfile() or not (m.name.endswith("js") or m.name.endswith("json")):
                    continue
                rel = m.name.split("/", 1)[1] if "/" in m.name else m.name
                dest = (tmp / rel).resolve()
                if not str(dest).startswith(str(tmp.resolve()) + "/"):
                    continue  # never outside the target
                dest.parent.mkdir(parents=True, exist_ok=True)
                b = tf.extractfile(m).read()
                dest.write_bytes(b)
                recs.append({"path": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
        if not recs:
            shutil.rmtree(tmp, ignore_errors=True)
            return {"library": lib, "version": ver, "status": "no_js_files", "tag": tag}
        final = OUT / "files" / name
        shutil.rmtree(final, ignore_errors=True)
        final.parent.mkdir(parents=True, exist_ok=True)
        tmp.rename(final)
        (OUT / "manifest").mkdir(parents=True, exist_ok=True)
        (OUT / "manifest" / f"{name}.json").write_text(json.dumps(
            {"library": lib, "version": ver, "repo": repo, "tag": tag, "commit": commit_of(repo, tag), "why": why,
             "archive_url": url, "archive_sha256": hashlib.sha256(data).hexdigest(), "archive_bytes": len(data),
             "downloaded_at": now(), "files": recs}, indent=1))
        return {"library": lib, "version": ver, "status": "ok", "tag": tag, "files": len(recs)}
    except Exception as e:  # noqa: BLE001
        return {"library": lib, "version": ver, "status": "failed", "tag": tag, "error": f"{type(e).__name__}: {e}"}


def main():
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 4
    rows = list(csv.DictReader(open(PLANS / "version-sources.csv")))
    jobs = [(r["library_cdnjs"], r["version"], None, r["github_tag"], "only a GitHub tag (not on npm or cdnjs)")
            for r in rows if r["where"] == "github_only"]
    for lib, ver, why in EXTRA:
        r = next((r for r in rows if r["library_cdnjs"] == lib and r["version"] == ver), None)
        if r and r["github_tag"]:
            jobs.append((lib, ver, None, r["github_tag"], why))
    # the repository that has the tag (vue: vuejs/vue or vuejs/core)
    tagged = {}
    for lib in {j[0] for j in jobs}:
        for repo in REPOS[lib]:
            r = subprocess.run(["git", "ls-remote", "--tags", f"https://github.com/{repo}.git"], capture_output=True,
                               text=True, timeout=300, env={"GIT_TERMINAL_PROMPT": "0", "PATH": "/usr/bin:/bin"})
            for l in r.stdout.splitlines():
                tagged.setdefault((lib, l.split("refs/tags/", 1)[-1].removesuffix("^{}")), repo)
    jobs = [(lib, v, tagged.get((lib, tag)), tag, why) for lib, v, _, tag, why in jobs]
    OUT.mkdir(exist_ok=True)
    (OUT / "plan.json").write_text(json.dumps([{"library": j[0], "version": j[1], "repo": j[2], "tag": j[3], "why": j[4]}
                                               for j in jobs], indent=1))
    res = []
    with cf.ThreadPoolExecutor(workers) as ex, open(OUT / "state.jsonl", "a") as st:
        for r in ex.map(one, jobs):
            r["t"] = now()
            st.write(json.dumps(r) + "\n")
            st.flush()
            res.append(r)
            print(f"{r['library']}@{r['version']}: {r['status']}", flush=True)
    shutil.rmtree(OUT / "tmp", ignore_errors=True)
    per = {}
    for r in res:
        d = per.setdefault(r["library"], {"planned": 0, "ok": 0, "not": {}})
        d["planned"] += 1
        if r["status"] == "ok":
            d["ok"] += 1
        else:
            d["not"][r["version"]] = r.get("error", r["status"])
    tot = {"planned": len(jobs), "ok": sum(d["ok"] for d in per.values()), "not": sum(len(d["not"]) for d in per.values())}
    (OUT / "report.json").write_text(json.dumps({"at": now(), "totals": tot, "libraries": per}, indent=1))
    md = ["# GitHub tag downloads (versions on neither npm nor cdnjs; vue 0.8.6: npm tarball gone)", "",
          f"- at: {now()}", f"- planned: {tot['planned']}", f"- downloaded: {tot['ok']}", f"- not downloaded: {tot['not']}",
          "", "| library | planned | downloaded | not downloaded |", "|---|---|---|---|"]
    md += [f"| {l} | {d['planned']} | {d['ok']} | " + "; ".join(f"{v}: {e}" for v, e in d["not"].items()) + " |"
           for l, d in sorted(per.items())]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print(json.dumps(tot))


if __name__ == "__main__":
    main()

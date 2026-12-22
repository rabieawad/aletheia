"""Repair the npm versions the standard run lost (OPEN-ISSUES.md #2), as far as possible:

  backbone 0.3.1, 0.3.2, 0.3.3  npm tarball's top folder is "backbone/", not "package/", so npm_mirror.py's unpack rule
                                (strip the first 8 characters) leaves no file. Bridged: the same tarball is unpacked
                                here with its real top folder stripped (only *js / *json, as npm_mirror.py). The
                                ORIGINAL fileSelector() then selects as usual (method "fileSelector", unpack bridged).
  vue 0.8.6                     npm tarball returns 404. Bridged: the cdnjs build of the same version (vue.js),
                                selected with rule cdn-main-v1 (select_cdn.py).
  riot 0.0.0, bootstrap 0.0.1, bootstrap 0.0.2
                                NOT repairable: the npm tarball holds no code at all (only package.json / bower.json;
                                bootstrap 0.0.x is a different project, a node-app bootstrapper by another author).
                                Recorded as "no_code"; they stay in work/index without fingerprints.

-> ../../repair-download/files/<pkg>@<version>/, ../../repair-download/manifest/*.json,
   ../plans/selection-repair.json (input of index-builders/index_debun_custom.py)
"""
import hashlib
import io
import json
import shutil
import tarfile
import urllib.request
from pathlib import Path

PROJ = (Path(__file__).resolve().parents[4] / "results/debun")
PLANS = Path(__file__).resolve().parents[1] / "plans"  # dependency-downloader/plans/
OUT = PROJ.parents[1] / "dataset/debun/dependencies-of-bundles-downloads/repair"


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "aletheia-pipeline"}), timeout=300) as fh:
        return fh.read()


def unpack_npm(pkg, ver):
    url = f"https://registry.npmjs.org/{pkg}/-/{pkg}-{ver}.tgz"
    data = fetch(url)
    dest = OUT / "files" / f"{pkg}@{ver}"
    shutil.rmtree(dest, ignore_errors=True)
    recs = []
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for m in tf.getmembers():
            if not m.isfile() or not (m.name.endswith("js") or m.name.endswith("json")) or "/._" in m.name:
                continue
            rel = m.name.split("/", 1)[1] if "/" in m.name else m.name  # strip the REAL top folder
            t = (dest / rel).resolve()
            if not str(t).startswith(str(dest.resolve()) + "/"):
                continue
            t.parent.mkdir(parents=True, exist_ok=True)
            b = tf.extractfile(m).read()
            t.write_bytes(b)
            recs.append({"path": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    return dest, {"source": "npm tarball, top folder stripped by name", "url": url,
                  "archive_sha256": hashlib.sha256(data).hexdigest(), "files": recs}


def fetch_cdn(lib, ver, files):
    dest = OUT / "files" / f"{lib}@{ver}"
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    recs = []
    for f in files:
        b = fetch(f"https://cdnjs.cloudflare.com/ajax/libs/{lib}/{ver}/{f}")
        (dest / f).write_bytes(b)
        recs.append({"path": f, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    return dest, {"source": "cdnjs", "url": f"https://cdnjs.cloudflare.com/ajax/libs/{lib}/{ver}/", "files": recs}


def main():
    (OUT / "manifest").mkdir(parents=True, exist_ok=True)
    sel = []
    for v in ("0.3.1", "0.3.2", "0.3.3"):
        d, man = unpack_npm("backbone", v)
        (OUT / "manifest" / f"backbone@{v}.json").write_text(json.dumps(man, indent=1))
        sel.append({"package": "backbone", "version": v, "source": "npm (repaired unpack)", "source_dir": str(d),
                    "source_version": v, "files": None, "use_file_selector": True, "method": "fileSelector",
                    "by": "original fileSelector(); unpack by scripts/bridge/select_repair.py", "rule": None,
                    "note": "npm tarball top folder 'backbone/' instead of 'package/'; npm_mirror.py's unpack left no file"})
    d, man = fetch_cdn("vue", "0.8.6", ["vue.js"])
    (OUT / "manifest" / "vue@0.8.6.json").write_text(json.dumps(man, indent=1))
    sel.append({"package": "vue", "version": "0.8.6", "source": "cdnjs (repair: npm tarball 404)", "source_dir": str(d),
                "source_version": "0.8.6", "files": ["vue.js"], "method": "agent-rule",
                "by": "Claude (agent), applied by scripts/bridge/select_repair.py", "rule": "cdn-main-v1",
                "note": "npm lists 0.8.6 but its tarball returns 404; cdnjs build used"})
    for pkg, v in (("riot", "0.0.0"), ("bootstrap", "0.0.1"), ("bootstrap", "0.0.2")):
        sel.append({"package": pkg, "version": v, "source": "npm", "source_dir": None, "source_version": v,
                    "files": [], "method": "none", "by": None, "rule": None, "status": "no_code",
                    "note": "npm tarball has no code (only package.json/bower.json); nothing to pseudo-bundle"})
    (PLANS / "selection-repair.json").write_text(json.dumps(sel, indent=1))
    print(f"{len(sel)} repair entries: {sum(1 for e in sel if e['files'] or e.get('use_file_selector'))} to index, "
          f"{sum(1 for e in sel if e.get('status') == 'no_code')} not repairable")


if __name__ == "__main__":
    main()

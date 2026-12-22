"""Download every version of every package the lab bundles need, into one folder (the mirror).

    export PATH=$PWD/.deps/node/bin:$PATH
    python dataset-constructor/top-packages/download_versions.py detection-methods/aletheia/configs/top-50/aletheia.yaml

Reads from the Aletheia config: bundles_path (the bundles), download_dir (output), npm_registry.
Writes <download_dir>/mirror/<name>@<version>/ with the package's .js and .json files, exactly as the authors'
npm_mirror.py lays them out, so Aletheia's index reads the folder as is.

1. Which packages: bundle_requirements(), the same function the index uses: each bundle's ground truth
   (meta.json) plus the packages Aletheia's compartment split finds in it.
2. Which versions: every plain x.y.z version the registry lists, as the authors' local_version_fetcher.py.
3. Each version: download the tarball (retried on 429 / 5xx / broken connection), check it against the
   registry's hash, unpack as npm_mirror.py does (files whose name ends in "js" or "json", "package/" stripped)
   into a temporary folder, then rename it: a half-written version is never left behind.
Versions already in the mirror are skipped, so the script can be rerun. Failures are printed and listed in
<download_dir>/missing.txt; a rerun tries them again.
"""
import base64
import hashlib
import io
import json
import os
import re
import shutil
import sys
import tarfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "detection-methods/aletheia/run-aletheia"))
from aletheia_runner.config import load_config  # noqa: E402
from aletheia_runner.index import bundle_requirements  # noqa: E402

PLAIN_VERSION = re.compile(r"^[0-9]+(\.[0-9]+)*$")  # as local_version_fetcher.py
WORKERS = 8
thread = threading.local()  # one connection per worker thread, reused for every request


def get(url):
    """The response body, or an error text. Busy server / broken connection: try again after 5, 10, 20 s."""
    for wait in (5, 10, 20, None):
        try:
            if not hasattr(thread, "session"):
                thread.session = requests.Session()
            r = thread.session.get(url, timeout=120)
            if r.status_code == 200:
                return r.content
            if r.status_code not in (408, 425, 429, 500, 502, 503, 504):
                return f"HTTP {r.status_code}"
            error = f"HTTP {r.status_code}"
        except (requests.RequestException, OSError) as e:
            error = type(e).__name__
        if wait:
            time.sleep(wait)
    return error


def hash_ok(data, dist):
    """True if the tarball matches the registry's hash (sha512 integrity, else sha1 shasum)."""
    for part in (dist.get("integrity") or "").split():
        algo, _, expected = part.partition("-")
        if algo in ("sha512", "sha384", "sha256"):
            return base64.b64encode(hashlib.new(algo, data).digest()).decode() == expected
    return not dist.get("shasum") or hashlib.sha1(data).hexdigest() == dist["shasum"]


def unpack(data, target):
    """npm_mirror.write_tarball_to_disk, writing below `target` (and never outside it)."""
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
        for ti in tf.getmembers():
            if ti.isfile() and (ti.name[-2:] == "js" or ti.name[-4:] == "json"):
                folder = target / os.path.dirname(ti.name[8:])
                if not os.path.realpath(folder).startswith(os.path.realpath(target)):
                    continue
                folder.mkdir(parents=True, exist_ok=True)
                (folder / ti.name.rsplit("/", 2)[-1]).write_bytes(tf.extractfile(ti).read())


def download_version(mirror, name, version, dist):
    """None when done, else what went wrong."""
    data = get(dist["tarball"])
    if isinstance(data, str):
        return data
    if not hash_ok(data, dist):
        return "hash mismatch"
    tmp = mirror / f".tmp-{name.replace('/', '+')}@{version}"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir()
    unpack(data, tmp)
    if any(tmp.iterdir()):  # npm_mirror.py makes no folder for a version without .js/.json files either
        tmp.rename(mirror / f"{name.replace('/', '+')}@{version}")
    else:
        tmp.rmdir()


def registry_versions(registry, name):
    """{version: dist} of every plain version, or an error text."""
    doc = get(f"{registry}/{name}")
    if isinstance(doc, str):
        return doc
    versions = json.loads(doc).get("versions") or {}
    return {v: d.get("dist") or {} for v, d in versions.items() if PLAIN_VERSION.match(v)}


def main(config_file):
    cfg = load_config(config_file)
    mirror, registry = cfg.download_root / "mirror", cfg.npm_registry.rstrip("/")
    mirror.mkdir(parents=True, exist_ok=True)
    packages = sorted(bundle_requirements(cfg))
    print(f"{len(packages)} packages")

    with ThreadPoolExecutor(WORKERS) as pool:
        docs = dict(zip(packages, pool.map(lambda p: registry_versions(registry, p), packages)))
        failed = [f"{p} {doc}" for p, doc in docs.items() if isinstance(doc, str)]
        todo = [(p, v, dist) for p, doc in docs.items() if not isinstance(doc, str) for v, dist in sorted(doc.items())
                if not (mirror / f"{p.replace('/', '+')}@{v}").is_dir()]
        print(f"{len(todo)} versions to download")
        for (p, v, _), error in zip(todo, pool.map(lambda t: download_version(mirror, *t), todo)):
            if error:
                failed.append(f"{p}@{v} {error}")
                print("FAILED", p, v, error)

    (mirror.parent / "missing.txt").write_text("".join(f + "\n" for f in failed))
    print(f"done, {len(failed)} failed")


if __name__ == "__main__":
    main(sys.argv[1])

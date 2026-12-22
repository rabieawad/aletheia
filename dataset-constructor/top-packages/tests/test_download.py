"""Tests of dataset-constructor/top-packages/archive/download__archive.py (the resumable mirror).

  .venv/bin/python -m unittest discover -s dataset-constructor/top-packages/tests -v
  ALETHEIA_NET_TESTS=1 ...   also downloads a small real package from npm
"""
import base64
import gzip
import hashlib
import io
import json
import os
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "archive"))
sys.path.insert(0, str(HERE.parents[2] / "detection-methods/aletheia/aletheia-original-code/scripts"))

from download__archive import Downloader, check_integrity, write_tarball  # noqa: E402
import npm_mirror  # noqa: E402  the ORIGINAL


def tarball(files: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for name, data in files.items():
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            tf.addfile(ti, io.BytesIO(data))
        d = tarfile.TarInfo("package/somedir")  # a directory entry, never written
        d.type = tarfile.DIRTYPE
        tf.addfile(d)
    return buf.getvalue()


def tree(root: Path) -> dict[str, bytes]:
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


FILES = {
    "package/package.json": b'{"name":"x","main":"index.js"}',
    "package/index.js": b"module.exports = 1",
    "package/dist/a.min.js": b"var a=1",
    "package/esm/b.mjs": b"export const b = 2",
    "package/cjs/c.cjs": b"exports.c = 3",
    "package/lib/deep/d.json": b"[1,2]",
    "package/views/page.ejs": b"<%= x %>",        # ends in "js": npm_mirror.py keeps it too
    "package/src/e.ts": b"export const e = 5",     # dropped
    "package/dist/a.min.js.map": b"{}",            # dropped
    "package/README.md": b"# x",                    # dropped
    "node/other.js": b"root is not package/",       # first 8 chars stripped whatever they are
}


def sri(data: bytes) -> str:
    return "sha512-" + base64.b64encode(hashlib.sha512(data).digest()).decode()


class Unpacking(unittest.TestCase):
    def test_same_files_as_original_npm_mirror(self):
        data = tarball(FILES)
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            cwd = os.getcwd()
            try:
                os.chdir(a)
                npm_mirror.write_tarball_to_disk(io.BytesIO(data), {"name": "x", "version": "1.0.0"})
            finally:
                os.chdir(cwd)
            n = write_tarball(data, Path(b) / "x@1.0.0")
            orig = tree(Path(a) / "x@1.0.0")
            self.assertEqual(tree(Path(b) / "x@1.0.0"), orig)
            self.assertEqual(n, len(orig))
            self.assertIn("views/page.ejs", orig)
            self.assertNotIn("src/e.ts", orig)

    def test_integrity(self):
        data = b"abc"
        self.assertIsNone(check_integrity(data, {"integrity": sri(data)}))
        self.assertIsNotNone(check_integrity(b"abd", {"integrity": sri(data)}))
        self.assertIsNone(check_integrity(data, {"shasum": hashlib.sha1(data).hexdigest()}))
        self.assertIsNotNone(check_integrity(data, {"shasum": "0" * 40}))
        self.assertIsNone(check_integrity(data, {}))


class FakeRegistry(Downloader):
    """Downloader whose HTTP goes to a dict instead of npm. fail: url -> statuses to answer first."""

    def __init__(self, root, docs, tarballs, fail=None, passes=1):
        super().__init__(root, registry="https://reg", workers=3, retries=0, passes=passes, pass_wait=0,
                         log=lambda *a: None)
        self.docs, self.tarballs, self.fail, self.calls = docs, tarballs, dict(fail or {}), []

    def get(self, url):
        self.calls.append(url)
        if self.fail.get(url):
            s = self.fail[url].pop(0)
            return s, f"HTTP {s}"
        if url.startswith("https://reg/"):
            pkg = url[len("https://reg/"):]
            return (200, json.dumps(self.docs[pkg]).encode()) if pkg in self.docs else (404, b"")
        return (200, self.tarballs[url]) if url in self.tarballs else (404, b"")


def doc(name, versions):
    return {"name": name, "versions": {v: {"name": name, "dist": d} for v, d in versions.items()}}


class Resume(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "dl"
        good = tarball({"package/package.json": b"{}", "package/index.js": b"1"})
        nojs = tarball({"package/README.md": b"x"})
        self.tarballs = {f"https://t/{n}.tgz": d for n, d in
                         [("a-1", good), ("a-2", good), ("a-3", good), ("b-1", nojs), ("c-1", good)]}
        bad_hash = {"tarball": "https://t/c-1.tgz", "integrity": sri(b"something else")}
        self.docs = {
            "a": doc("a", {"1.0.0": {"tarball": "https://t/a-1.tgz", "integrity": sri(good)},
                           "2.0.0": {"tarball": "https://t/a-2.tgz", "integrity": sri(good)},
                           "3.0.0": {"tarball": "https://t/a-3.tgz"},
                           "4.0.0-beta.1": {"tarball": "https://t/a-4b.tgz"},   # not plain: never planned
                           "5.0.0": {"tarball": "https://t/gone.tgz"}}),        # tarball 404
            "@s/b": doc("@s/b", {"1.0.0": {"tarball": "https://t/b-1.tgz"}}),
            "c": doc("c", {"1.0.0": bad_hash, "2.0.0": {}}),                    # bad hash, no tarball
        }

    def tearDown(self):
        self.tmp.cleanup()

    def test_resume_and_report(self):
        wanted = {"a": ["1.0.0", "2.0.0", "3.0.0", "5.0.0", "9.9.9"], "@s/b": None, "c": None, "nope": ["1.0.0"]}
        # run 1: a@2.0.0 gets 429, a@3.0.0 a broken connection
        d = FakeRegistry(self.root, self.docs, self.tarballs,
                         fail={"https://t/a-2.tgz": [429], "https://t/a-3.tgz": [None]})
        rep = d.run(wanted)
        miss = rep["packages"]["a"]["missing"]
        self.assertEqual(miss, {"http_429": ["2.0.0"], "connection_error": ["3.0.0"], "http_404": ["5.0.0"],
                                "not_in_registry": ["9.9.9"]})
        self.assertEqual(rep["packages"]["@s/b"], {"wanted": 1, "ok": 0, "no_js_files": 1, "missing": {}})
        self.assertEqual(rep["packages"]["c"]["missing"], {"integrity_error": ["1.0.0"], "no_tarball": ["2.0.0"]})
        self.assertIn("not in the registry", rep["packages"]["nope"]["error"])
        self.assertTrue((self.root / "mirror" / "a@1.0.0" / "index.js").exists())
        self.assertFalse((self.root / "mirror" / "@s+b@1.0.0").exists())   # no js: no folder, as npm_mirror.py
        self.assertFalse(list((self.root / "mirror").glob(".tmp-*")))
        self.assertTrue((self.root / "report.md").read_text().count("a |"))

        # run 2: only the retryable failures are fetched again, metadata comes from the cache
        d2 = FakeRegistry(self.root, self.docs, self.tarballs)
        rep2 = d2.run(wanted)
        self.assertEqual(sorted(d2.calls), ["https://t/a-2.tgz", "https://t/a-3.tgz", "https://t/c-1.tgz"])
        self.assertEqual(rep2["packages"]["a"]["missing"], {"http_404": ["5.0.0"], "not_in_registry": ["9.9.9"]})
        self.assertEqual(rep2["totals"]["ok"], 3)

        # run 3: nothing left to retry -> no download at all; --report-only gives the same report
        d3 = FakeRegistry(self.root, self.docs, self.tarballs)
        d3.run(wanted)
        self.assertEqual([c for c in d3.calls if "/t/" in c], ["https://t/c-1.tgz"])  # bad hash is retried
        self.assertEqual(d3.report()["totals"], rep2["totals"])

    def test_deleted_folder_is_downloaded_again(self):
        d = FakeRegistry(self.root, self.docs, self.tarballs)
        d.run({"a": ["1.0.0"]})
        import shutil
        shutil.rmtree(self.root / "mirror" / "a@1.0.0")
        self.assertEqual(d.report()["packages"]["a"]["missing"], {"folder_missing": ["1.0.0"]})
        d2 = FakeRegistry(self.root, self.docs, self.tarballs)
        self.assertEqual(d2.run({"a": ["1.0.0"]})["totals"]["ok"], 1)

    def test_metadata_failure_is_retried_next_run(self):
        d = FakeRegistry(self.root, self.docs, self.tarballs, fail={"https://reg/a": [503]})
        rep = d.run({"a": ["1.0.0"]})
        self.assertIn("metadata not fetched", rep["packages"]["a"]["error"])
        self.assertFalse((self.root / "meta" / "a.json.gz").exists())
        rep2 = FakeRegistry(self.root, self.docs, self.tarballs).run({"a": ["1.0.0"]})
        self.assertEqual(rep2["totals"]["ok"], 1)
        with gzip.open(self.root / "meta" / "a.json.gz") as f:
            self.assertIn("1.0.0", json.load(f)["versions"])


class RetryAndRepair(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "dl"
        self.good = tarball({"package/package.json": b"{}", "package/index.js": b"1", "package/lib/a.js": b"2"})
        self.tarballs = {"https://t/a-1.tgz": self.good, "https://t/a-2.tgz": self.good}
        self.docs = {"a": doc("a", {"1.0.0": {"tarball": "https://t/a-1.tgz", "integrity": sri(self.good)},
                                    "2.0.0": {"tarball": "https://t/a-2.tgz"},
                                    "3.0.0": {"tarball": "https://t/gone.tgz"}})}
        self.want = {"a": ["1.0.0", "2.0.0", "3.0.0"]}

    def tearDown(self):
        self.tmp.cleanup()

    def dl(self, **kw):
        return FakeRegistry(self.root, self.docs, self.tarballs, **kw)

    def test_retried_later_in_the_same_run(self):
        d = self.dl(fail={"https://t/a-2.tgz": [429, 503]}, passes=3)
        rep = d.run(self.want)
        self.assertEqual(rep["packages"]["a"]["ok"], 2)                       # 2.0.0 made it in round 3
        self.assertEqual(d.calls.count("https://t/a-2.tgz"), 3)
        self.assertEqual(d.calls.count("https://t/gone.tgz"), 1)              # 404: not retried
        self.assertEqual((self.root / "missing.txt").read_text(), "a@3.0.0 http_404\n")

    def test_not_downloaded_list_and_next_run(self):
        rep = self.dl(fail={"https://t/a-2.tgz": [429, 429]}, passes=2).run(self.want)
        self.assertEqual(rep["totals"]["missing"], 2)
        self.assertEqual(sorted((self.root / "missing.txt").read_text().splitlines()),
                         ["a@2.0.0 http_429", "a@3.0.0 http_404"])
        self.assertIn("NOT downloaded: 2", (self.root / "report.md").read_text())
        d2 = self.dl()
        rep2 = d2.run(self.want)                                               # next run: retries the 429 only
        self.assertEqual([c for c in d2.calls if "/t/" in c], ["https://t/a-2.tgz"])
        self.assertEqual((self.root / "missing.txt").read_text(), "a@3.0.0 http_404\n")
        d3 = self.dl()
        d3.run(self.want, retry_all=True)                                      # --retry-all: the 404 too
        self.assertEqual([c for c in d3.calls if "/t/" in c], ["https://t/gone.tgz"])

    def test_repair_local(self):
        self.dl().run(self.want)
        m = self.root / "mirror"
        (m / "a@1.0.0" / "index.js").write_bytes(b"changed")                   # changed file
        (m / "a@1.0.0" / "evil.js").write_bytes(b"x")                          # extra file
        import shutil
        shutil.rmtree(m / "a@2.0.0")                                           # deleted folder
        d = self.dl()
        rep = d.run(self.want, repair="local")
        lr = rep["last_repair"]
        self.assertEqual(sorted(lr["damaged"]), ["a@1.0.0", "a@2.0.0"])
        self.assertIn("changed index.js", lr["damaged"]["a@1.0.0"])
        self.assertIn("extra evil.js", lr["damaged"]["a@1.0.0"])
        self.assertEqual(sorted(c for c in d.calls if "/t/" in c), ["https://t/a-1.tgz", "https://t/a-2.tgz"])
        self.assertEqual((m / "a@1.0.0" / "index.js").read_bytes(), b"1")
        self.assertFalse((m / "a@1.0.0" / "evil.js").exists())
        self.assertEqual(rep["totals"]["ok"], 2)
        rep2 = self.dl().run(self.want, repair="local")                        # now all intact
        self.assertEqual((rep2["last_repair"]["intact"], len(rep2["last_repair"]["damaged"])), (2, 0))

    def test_repair_local_without_manifest_and_online(self):
        self.dl().run(self.want)
        m = self.root / "mirror"
        (self.root / "manifests" / "a@1.0.0.json").unlink()                    # downloaded before manifests
        (m / "a@1.0.0" / "lib" / "a.js").write_bytes(b"changed")
        rep = self.dl().run(self.want, repair="local")
        self.assertEqual(rep["last_repair"]["no_manifest"], ["a@1.0.0"])     # local cannot judge it
        self.assertEqual((m / "a@1.0.0" / "lib" / "a.js").read_bytes(), b"changed")
        d = self.dl()
        rep = d.run(self.want, repair="online")
        lr = rep["last_repair"]
        self.assertEqual(list(lr["damaged"]), ["a@1.0.0"])
        self.assertEqual(lr["intact"], 1)
        self.assertEqual((m / "a@1.0.0" / "lib" / "a.js").read_bytes(), b"2")
        self.assertTrue((self.root / "manifests" / "a@1.0.0.json").exists())

    def test_online_repair_that_cannot_download_keeps_the_folder(self):
        self.dl().run(self.want)
        rep = self.dl(fail={"https://t/a-1.tgz": [503]}).run(self.want, repair="online")
        self.assertEqual(rep["last_repair"]["not_verified"], ["a@1.0.0 http_503"])
        self.assertTrue((self.root / "mirror" / "a@1.0.0" / "index.js").exists())
        self.assertEqual(rep["totals"]["ok"], 2)                               # still counted as downloaded

    def test_unrecorded_folder_is_redone(self):
        (self.root / "mirror" / "a@1.0.0").mkdir(parents=True)                 # a stop right after unpacking
        (self.root / "mirror" / "a@1.0.0" / "half.js").write_bytes(b"?")
        rep = self.dl().run(self.want, repair="local")
        self.assertEqual(rep["last_repair"]["orphan_folders"], ["a@1.0.0"])
        self.assertFalse((self.root / "mirror" / "a@1.0.0" / "half.js").exists())
        self.assertTrue((self.root / "mirror" / "a@1.0.0" / "index.js").exists())


@unittest.skipUnless(os.getenv("ALETHEIA_NET_TESTS"), "network test: set ALETHEIA_NET_TESTS=1")
class RealNpm(unittest.TestCase):
    def test_htm_matches_original(self):
        """Two real versions of htm: same files as the original npm_mirror.py on the same tarballs."""
        import requests
        with tempfile.TemporaryDirectory() as t:
            d = Downloader(Path(t) / "dl", workers=2, log=lambda *a: None)
            rep = d.run({"htm": ["3.1.0", "3.1.1"]})
            self.assertEqual(rep["totals"]["ok"], 2)
            meta = json.load(gzip.open(Path(t) / "dl" / "meta" / "htm.json.gz"))
            for v in ("3.1.0", "3.1.1"):
                data = requests.get(meta["versions"][v]["dist"]["tarball"], timeout=60).content
                o = Path(t) / "orig"
                o.mkdir(exist_ok=True)
                cwd = os.getcwd()
                try:
                    os.chdir(o)
                    npm_mirror.write_tarball_to_disk(io.BytesIO(data), {"name": "htm", "version": v})
                finally:
                    os.chdir(cwd)
                self.assertEqual(tree(Path(t) / "dl" / "mirror" / f"htm@{v}"), tree(o / f"htm@{v}"))


if __name__ == "__main__":
    unittest.main()

"""Experimental-JSNorm dataset (dataset-constructor/jsnorm/jsnorm_dataset.py) -> Marvin input archives for embed.py / simcache.py.

  <out>/input/units-partNNN.tgz         units-partNNN/<pkg>.units.jsonl: one line per distinct normalised function
                                        {"id": "f" + sha256(text)[:20], "kind": "function", "name": "", "text", "versions"}
  <out>/input/bundle-units-part001.tgz  bundle-units-part001/<bundle>.bundle.jsonl: one line per bundle function
                                        {"id": "<bundle>#n", "index", "kind": "function", "text", "textId",
                                         "source": {"package", "version"} (per-function truth) or null}
                                        + <bundle>.summary.json {"groundTruth": ["pkg@version", ...]}
The text is the JSNorm text (what detection compares). The same text on both sides has the same key, so it is
embedded once.

  python dataset-constructor/contrastive/pack_jsnorm_dataset.py dataset/debun/jsnorm/dataset dataset/debun/jsnorm/marvin
  python dataset-constructor/contrastive/pack_jsnorm_dataset.py <bundles-only dataset> <marvin dir> bundle-units-webpack-hoist   # another bundling
"""
# compact JSON, fields in this order: match.build_index reads lines starting with '{"id":"' and the versions after
# ',"bytes":' without parsing the (possibly huge) line
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

PART_BYTES = 400_000_000   # uncompressed text per package archive


def key(text: str) -> str:
    return "f" + hashlib.sha256(text.encode("utf-8", "surrogatepass")).hexdigest()[:20]


def add(tf: tarfile.TarFile, name: str, data: bytes):
    ti = tarfile.TarInfo(name)
    ti.size = len(data)
    tf.addfile(ti, io.BytesIO(data))


def main():
    ds, out = Path(sys.argv[1]), Path(sys.argv[2]) / "input"
    bprefix = sys.argv[3] if len(sys.argv) > 3 else "bundle-units"   # another bundling: bundles only, own prefix
    out.mkdir(parents=True, exist_ok=True)   # the bundlings of one dataset share the folder; files are replaced
    pk = json.loads((ds / "packages.json").read_text()) if bprefix == "bundle-units" else {}
    bd = json.loads((ds / "bundles.json").read_text())

    part, size, tf, n_units = 0, 0, None, 0
    for name, p in sorted(pk.items()):
        stem = Path(p["file"]).name[: -len(".jsonl")]
        buf = io.StringIO()
        for line in open(ds / p["file"], encoding="utf-8"):
            r = json.loads(line)
            buf.write(json.dumps({"id": key(r["norm"]), "kind": "function", "name": "", "text": r["norm"],
                                  "bytes": len(r["norm"].encode("utf-8", "surrogatepass")), "versions": r["versions"]}, ensure_ascii=False, separators=(",", ":")) + "\n")
            n_units += 1
        data = buf.getvalue().encode("utf-8", "surrogatepass")
        if tf is None or size + len(data) > PART_BYTES:
            if tf:
                tf.close()
            part += 1
            size = 0
            tf = tarfile.open(out / f"units-part{part:03d}.tgz", "w:gz")
        add(tf, f"units-part{part:03d}/{stem}.units.jsonl", data)
        add(tf, f"units-part{part:03d}/{stem}.summary.json",
            json.dumps({"package": name, "versionList": p["versions"]}).encode())
        size += len(data)
    if tf:
        tf.close()

    n_b = 0
    with tarfile.open(out / f"{bprefix}-part001.tgz", "w:gz") as tb:
        for b, x in sorted(bd.items()):
            buf = io.StringIO()
            for i, line in enumerate(open(ds / x["file"], encoding="utf-8")):
                r = json.loads(line)
                src = {"package": r["truth_pkg"], "version": r["truth_ver"]} if r["truth_pkg"] else None
                buf.write(json.dumps({"id": r["id"], "index": i, "kind": "function", "name": "", "text": r["norm"],
                                      "textId": key(r["norm"]), "source": src, "original": None},
                                     ensure_ascii=False, separators=(",", ":")) + "\n")
                n_b += 1
            add(tb, f"{bprefix}-part001/{b}.bundle.jsonl", buf.getvalue().encode("utf-8", "surrogatepass"))
            add(tb, f"{bprefix}-part001/{b}.summary.json",
                json.dumps({"bundle": b, "groundTruth": [f"{p}@{v}" for p, v in x["truth"].items()]}).encode())
    print(f"{n_units:,} package functions in {part} archive(s), {n_b:,} bundle functions in {len(bd)} bundles -> {out}")


if __name__ == "__main__":
    main()

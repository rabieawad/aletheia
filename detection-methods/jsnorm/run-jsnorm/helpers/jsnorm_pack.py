"""Lossless compact storage of a JSNorm database (the texts detection matches on) with fast random access.

A JSNorm text is a list of tokens joined by single spaces (`textcache.grams` splits it the same way, so the
3-grams of the stored tokens are exactly the 3-grams detection uses). The pack stores:

  tokens.txt.xz   the dictionary: every distinct token, one per line, most frequent first (token i = line i)
  packages.json   per package: its version list, unit count and the blocks that hold its units
  blocks.bin      the units, in blocks of up to BLOCK units of one package, each block compressed with xz (lzma)
  blocks.npy      per block: byte offset and length in blocks.bin (uint64)

Per unit: id (kind letter + 20 hex), kind, ntok (JSNorm's token count), the versions that contain it (indexes into
the package's version list, delta-coded) and the token numbers. All integers are varints (LEB128: 7 bits per byte,
small numbers take one byte), so frequent tokens (small numbers) cost one byte. Retrieval of one unit = one block
read + decompress (~1 ms) + dictionary lookups.

  python detection-methods/jsnorm/run-jsnorm/helpers/jsnorm_pack.py build --norm <dir of <pkg>.norm.jsonl> --units <dir of <pkg>.units.jsonl> --out <dir>
  python detection-methods/jsnorm/run-jsnorm/helpers/jsnorm_pack.py verify --norm ... --units ... --out <dir>     # every unit decodes exactly
  python detection-methods/jsnorm/run-jsnorm/helpers/jsnorm_pack.py get --out <dir> <pkg> <i>                      # print unit i of a package

Python use: `p = Pack(dir); p.get("react", 0)` -> {"id", "kind", "ntok", "versions", "norm"}; `p.iter("react")`.
"""
import argparse
import collections
import json
import lzma
import struct
import sys
import time
from pathlib import Path

import numpy as np

BLOCK = 1000
KINDS = ["function", "object", "array", "regexp", "class", "exports"]   # extended on the fly if others appear
XZ = dict(format=lzma.FORMAT_XZ, preset=6)


# ---------------------------------------------------------------- varints (vectorised)
def venc(a) -> bytes:
    """Non-negative integers -> LEB128 bytes."""
    a = np.asarray(a, dtype=np.uint64)
    if a.size == 0:
        return b""
    nb = np.ones(a.size, np.int64)
    for k in range(1, 10):
        nb += a >= (np.uint64(1) << np.uint64(7 * k))
    out = np.empty(int(nb.sum()), np.uint8)
    pos = np.concatenate(([0], np.cumsum(nb)[:-1]))
    for k in range(int(nb.max())):
        m = nb > k
        byte = ((a[m] >> np.uint64(7 * k)) & np.uint64(127)).astype(np.uint8)
        byte |= np.where(nb[m] > k + 1, 128, 0).astype(np.uint8)
        out[pos[m] + k] = byte
    return out.tobytes()


def vdec(b: bytes, n: int, start: int = 0):
    """Read n varints from b at start -> (np.uint64 array, end offset)."""
    if n == 0:
        return np.zeros(0, np.uint64), start
    u = np.frombuffer(b, np.uint8)
    ends = np.flatnonzero(u[start:] < 128)[:n] + start       # last byte of each varint
    if ends.size < n:
        raise ValueError("truncated varint stream")
    end = int(ends[-1]) + 1
    seg = u[start:end].astype(np.uint64)
    starts = np.concatenate(([start], ends[:-1] + 1)) - start
    idx = np.repeat(np.arange(n), np.diff(np.concatenate((starts, [end - start]))))
    shift = (np.arange(end - start) - starts[idx]).astype(np.uint64) * np.uint64(7)
    vals = np.zeros(n, np.uint64)
    np.add.at(vals, idx, (seg & np.uint64(127)) << shift)
    return vals, end


# ---------------------------------------------------------------- input
def enc_tok(t: str) -> bytes:
    return t.encode("utf-8", "surrogatepass")


def read_units(norm_f: Path, units_f: Path):
    """Yield (id, kind, ntok, versions, tokens) in the order of the norm file."""
    meta = {}
    with open(units_f, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            meta[r["id"]] = (r["kind"], r["versions"])
    with open(norm_f, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            kind, vers = meta[r["id"]]
            yield r["id"], kind, int(r["ntok"]), vers, r["norm"].split(" ")


def packages(norm_dir: Path, units_dir: Path):
    for nf in sorted(norm_dir.glob("*.norm.jsonl")):
        stem = nf.name[: -len(".norm.jsonl")]
        yield stem, nf, units_dir / f"{stem}.units.jsonl"


# ---------------------------------------------------------------- build
def build(norm_dir: Path, units_dir: Path, out: Path):
    out.mkdir(parents=True, exist_ok=False)
    t0 = time.time()
    # pass 1: token frequencies -> dictionary, most frequent first
    freq = collections.Counter()
    for stem, nf, _ in packages(norm_dir, units_dir):
        with open(nf, encoding="utf-8") as fh:
            for line in fh:
                freq.update(json.loads(line)["norm"].split(" "))
    vocab = [t for t, _ in freq.most_common()]
    assert not any("\n" in t for t in vocab), "a token contains a newline"
    tid = {t: i for i, t in enumerate(vocab)}
    (out / "tokens.txt.xz").write_bytes(lzma.compress(b"\n".join(enc_tok(t) for t in vocab), **XZ))
    print(f"dictionary: {len(vocab):,} tokens, {sum(freq.values()):,} occurrences ({time.time() - t0:.0f} s)", flush=True)
    del freq

    # pass 2: blocks
    kinds = list(KINDS)
    pk = {}
    offsets = []
    with open(out / "blocks.bin", "wb") as bf:
        for stem, nf, uf in packages(norm_dir, units_dir):
            vlist, vidx, buf, n, first_block = [], {}, [], 0, len(offsets)

            def flush():
                if not buf:
                    return
                ids = b"".join(bytes([ord(u[0][0])]) + bytes.fromhex(u[0][1:]) for u in buf)
                for u in buf:
                    assert len(u[0]) == 21, u[0]
                kd = np.array([u[1] for u in buf])
                nt = np.array([u[2] for u in buf])
                vc = np.array([len(u[3]) for u in buf])
                vd = np.concatenate([np.diff(np.concatenate(([0], u[3]))) for u in buf]) if buf else []
                tc = np.array([len(u[4]) for u in buf])
                tk = np.concatenate([u[4] for u in buf])
                body = ids + venc(kd) + venc(nt) + venc(vc) + venc(vd) + venc(tc) + venc(tk)
                z = lzma.compress(struct.pack("<I", len(buf)) + body, **XZ)
                offsets.append((bf.tell(), len(z)))
                bf.write(z)
                buf.clear()

            for uid, kind, ntok, vers, toks in read_units(nf, uf):
                if kind not in kinds:
                    kinds.append(kind)
                vi = []
                for v in vers:
                    if v not in vidx:
                        vidx[v] = len(vlist)
                        vlist.append(v)
                    vi.append(vidx[v])
                vi.sort()
                buf.append((uid, kinds.index(kind), ntok, np.array(vi, np.int64),
                            np.fromiter((tid[t] for t in toks), np.int64, len(toks))))
                n += 1
                if len(buf) == BLOCK:
                    flush()
            flush()
            pk[stem] = {"versions": vlist, "units": n, "blocks": [first_block, len(offsets)]}
    np.save(out / "blocks.npy", np.array(offsets, np.uint64).reshape(-1, 2))
    (out / "packages.json").write_text(json.dumps({"format": "jsnorm-pack 1", "block": BLOCK, "kinds": kinds,
                                                   "packages": pk}))
    print(f"built: {len(pk)} packages, {sum(p['units'] for p in pk.values()):,} units, {len(offsets):,} blocks "
          f"({time.time() - t0:.0f} s)", flush=True)


# ---------------------------------------------------------------- read
class Pack:
    def __init__(self, d):
        d = Path(d)
        meta = json.loads((d / "packages.json").read_text())
        self.block, self.kinds, self.pk = meta["block"], meta["kinds"], meta["packages"]
        self.vocab = [b.decode("utf-8", "surrogatepass")
                      for b in lzma.decompress((d / "tokens.txt.xz").read_bytes()).split(b"\n")]
        self.offsets = np.load(d / "blocks.npy")
        self.bf = open(d / "blocks.bin", "rb")

    def _block(self, b: int):
        off, ln = (int(x) for x in self.offsets[b])
        self.bf.seek(off)
        raw = lzma.decompress(self.bf.read(ln))
        n = struct.unpack_from("<I", raw)[0]
        p = 4
        ids = [chr(raw[p + 11 * i]) + raw[p + 11 * i + 1: p + 11 * i + 11].hex() for i in range(n)]
        p += 11 * n
        kd, p = vdec(raw, n, p)
        nt, p = vdec(raw, n, p)
        vc, p = vdec(raw, n, p)
        vd, p = vdec(raw, int(vc.sum()), p)
        tc, p = vdec(raw, n, p)
        tk, p = vdec(raw, int(tc.sum()), p)
        return ids, kd, nt, vc, vd, tc, tk

    def _units(self, stem, b, only=None):
        vlist = self.pk[stem]["versions"]
        ids, kd, nt, vc, vd, tc, tk = self._block(b)
        vo = np.concatenate(([0], np.cumsum(vc))).astype(np.int64)
        to = np.concatenate(([0], np.cumsum(tc))).astype(np.int64)
        for i in (range(len(ids)) if only is None else [only]):
            vi = np.cumsum(vd[vo[i]:vo[i + 1]].astype(np.int64))
            yield {"id": ids[i], "kind": self.kinds[int(kd[i])], "ntok": int(nt[i]),
                   "versions": [vlist[j] for j in vi],
                   "norm": " ".join(self.vocab[j] for j in tk[to[i]:to[i + 1]])}

    def get(self, stem: str, i: int) -> dict:
        b0 = self.pk[stem]["blocks"][0]
        return next(self._units(stem, b0 + i // self.block, i % self.block))

    def iter(self, stem: str):
        b0, b1 = self.pk[stem]["blocks"]
        for b in range(b0, b1):
            yield from self._units(stem, b)


# ---------------------------------------------------------------- verify
def verify(norm_dir: Path, units_dir: Path, out: Path):
    p = Pack(out)
    t0, n = time.time(), 0
    for stem, nf, uf in packages(norm_dir, units_dir):
        got = p.iter(stem)
        for uid, kind, ntok, vers, toks in read_units(nf, uf):
            g = next(got)
            assert g["id"] == uid and g["kind"] == kind and g["ntok"] == ntok, (stem, uid)
            assert sorted(g["versions"]) == sorted(vers), (stem, uid, "versions")
            assert g["norm"] == " ".join(toks), (stem, uid, "text")
            n += 1
        assert next(got, None) is None, (stem, "extra units in pack")
    print(f"verified: {n:,} units identical (text, id, kind, ntok, versions) ({time.time() - t0:.0f} s)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "verify", "get"])
    ap.add_argument("--norm", type=Path)
    ap.add_argument("--units", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("rest", nargs="*")
    a = ap.parse_intermixed_args()
    if a.cmd == "build":
        build(a.norm, a.units, a.out)
    elif a.cmd == "verify":
        verify(a.norm, a.units, a.out)
    else:
        print(json.dumps(Pack(a.out).get(a.rest[0], int(a.rest[1])), indent=1))


if __name__ == "__main__":
    sys.exit(main())

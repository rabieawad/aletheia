"""Check a finished run: every embedded unit of every <pkg>.units.jsonl has exactly one vector, in file order,
unit length, and the same unit id always got the same vector.

  python check_outputs.py <folder with *.units.jsonl> <folder with the .npz files> [--kinds function,object,...]

The .npz folder is e.g. an unpacked <name>.embeddings.tgz (tar -xzf part1.embeddings.tgz).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

KINDS = ("function", "object", "array", "regex", "class", "exports")


def main(in_dir: str, run_dir: str, kinds: tuple[str, ...]) -> int:
    run = Path(run_dir)
    problems, files, vectors, by_id = 0, 0, 0, {}
    for f in sorted(p for p in Path(in_dir).rglob("*.jsonl") if p.name.endswith((".units.jsonl", ".bundle.jsonl", ".originals.jsonl"))):
        want = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
        want = [u for u in want if u.get("kind") in kinds and isinstance(u.get("text"), str) and u["text"].strip()]
        key_of = {u["id"]: u.get("textId") or u["id"] for u in want}  # bundle occurrences share the vector of their text
        want = [u["id"] for u in want]
        if not want:
            continue
        found = sorted(run.rglob(f"{f.name[:-len('.jsonl')]}.*.npz"))
        if len(found) != 1:
            print("MISSING" if not found else "SEVERAL OUTPUTS FOR", f.name); problems += 1; continue
        z = np.load(found[0])
        if list(z["id"]) != want:
            print("ID MISMATCH", found[0].name); problems += 1
        norms = np.linalg.norm(z["embedding"].astype(np.float32), axis=1)
        if len(norms) and (abs(norms - 1) > 1e-2).any():
            print("NOT NORMALISED", found[0].name); problems += 1
        for k, v in zip(z["id"], z["embedding"]):
            k = key_of.get(str(k), str(k))
            if k in by_id and not np.array_equal(by_id[k], v):
                print("DIFFERENT VECTORS FOR SAME UNIT", k); problems += 1
            by_id[k] = v
        files += 1
        vectors += len(z["id"])
    print(f"checked {files} files, {vectors} vectors, {len(by_id)} unique units, {problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("units_dir")
    ap.add_argument("npz_dir")
    ap.add_argument("--kinds", default=",".join(KINDS))
    a = ap.parse_args()
    sys.exit(main(a.units_dir, a.npz_dir, tuple(k for k in a.kinds.split(",") if k)))

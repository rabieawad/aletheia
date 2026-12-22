"""Pack the pipeline's units folder into input archives for the cluster (run on your machine).

  python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/packages  out/  [--part-mb 500] [--name units]
  python detection-methods/embeddings/prepare-marvin-data/pack_units.py dataset/top-50/units/after-min/bundles  out/  --name bundle-units   # bundles: their
                                       .bundle.jsonl, .originals.jsonl and .summary.json (ground truth) together

Writes out/<name>-part001.tgz, ... each holding whole *.units.jsonl / *.originals.jsonl files (and their
.summary.json) up to about --part-mb of uncompressed text. Copy them to <EMBED_ROOT>/input/ on Marvin.
"""
from __future__ import annotations

import argparse
import re
import tarfile
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("units_dir", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--part-mb", type=float, default=500)
    ap.add_argument("--name", default="units", help="archive name prefix")
    a = ap.parse_args()
    files = sorted(p for p in a.units_dir.glob("*.jsonl") if p.name.endswith((".units.jsonl", ".bundle.jsonl", ".originals.jsonl")))
    if not files:
        raise SystemExit(f"no *.units.jsonl / *.bundle.jsonl / *.originals.jsonl in {a.units_dir}")
    a.out_dir.mkdir(parents=True, exist_ok=True)
    parts, cur, size = [], [], 0
    for f in files:
        s = f.stat().st_size
        if cur and size + s > a.part_mb * 1e6:
            parts.append(cur)
            cur, size = [], 0
        cur.append(f)
        size += s
    parts.append(cur)
    for i, group in enumerate(parts, 1):
        name = f"{a.name}-part{i:03d}"
        dst = a.out_dir / f"{name}.tgz"
        with tarfile.open(dst, "w:gz") as tar:
            for f in group:
                tar.add(f, arcname=f"{name}/{f.name}")
                summary = f.with_name(re.sub(r"\.(units|bundle)\.jsonl$", ".summary.json", f.name))
                if summary != f and summary.exists():
                    tar.add(summary, arcname=f"{name}/{summary.name}")
        print(f"{dst}: {len(group)} files, {sum(f.stat().st_size for f in group) / 1e6:.0f} MB of units")


if __name__ == "__main__":
    main()

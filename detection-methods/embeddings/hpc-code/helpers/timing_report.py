"""Time report of one Marvin run: embedding (per archive) and similarities (per bundling).

  python timing_report.py --root ~/embed_runs_jsnorm_top50 [--logs ~/aletheia/embeddings]

Embedding: the shard logs (shard_<job>_<task>.log, written where the jobs were submitted) of this run (their line
">>> root=<root>") say per archive "<archive> done for shard i/n in X min". Per archive: GPU minutes = sum over its
shards, wall minutes = the slowest shard (the shards run in parallel).
Similarities: every match/simcache-*/ folder of the run: index build seconds, and per bundle its stored seconds and
number of bundle-function x package-function similarities (simcache.py).
"""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--root", type=Path, required=True)
ap.add_argument("--logs", type=Path, default=Path(__file__).resolve().parents[1])
a = ap.parse_args()
root = a.root.expanduser().resolve()

print(f"run {root}\n\nEMBEDDING (per archive: GPU minutes summed over shards / wall minutes of the slowest shard)")
mins = defaultdict(list)
for f in sorted(a.logs.expanduser().glob("shard_*.log")):
    text = f.read_text(errors="replace")
    m = re.search(r">>> root=(\S+)", text)
    if not m or Path(m.group(1)).expanduser().resolve() != root:
        continue
    for arc, x in re.findall(r"(\S+) done for shard \d+/\d+ in ([\d.]+) min", text):
        mins[arc].append(float(x))
tot = {"bundle": [0.0, 0.0], "package": [0.0, 0.0]}
for arc, xs in sorted(mins.items()):
    side = "bundle" if arc.startswith("bundle-units") else "package"
    tot[side][0] += sum(xs)
    tot[side][1] += max(xs)
    print(f"  {arc}: {sum(xs):.1f} GPU min, {max(xs):.1f} min wall ({len(xs)} shards)")
if not mins:
    print("  no shard logs of this run found in", a.logs)
for side, (g, w) in tot.items():
    print(f"  total {side} side: {g:.1f} GPU min ({g / 60:.2f} h), about {w:.1f} min wall")

print("\nSIMILARITIES (bundle functions x every function of their packages)")
ib = root / "match"
for d in sorted(ib.glob("simcache-*")):
    if not d.is_dir():
        continue
    n = secs = pairs = 0
    for f in d.glob("*.npz"):
        m = json.loads(str(np.load(f)["meta"]))
        if "seconds" in m:
            n += 1
            secs += m["seconds"]
            pairs += sum(m.get("pairs", {}).values())
    print(f"  {d.name}: {n} bundles, {pairs:,} similarities, {secs:.0f} s ({secs / 3600:.2f} h) summed over bundles")
for f in sorted(ib.glob("simcache-*/index_build.json")):
    print(f"  package index build: {json.loads(f.read_text())['seconds']} s ({f.parent.name})")

"""npm versions: Aletheia's original fileSelector() pick (work-original/selected-files) next to the per-version review
(hand/selection-explicit.json), folded into runs of versions with the same pair -> original/npm-compare.txt"""
import json, re, collections
from pathlib import Path
P = Path(__file__).resolve().parents[1]
key = lambda v: [int(x) for x in re.findall(r"\d+", v)[:3]]
hand = {(e["package"], e["version"]): e["files"] for e in json.load(open(P / "hand/selection-explicit.json"))}
rows = collections.defaultdict(list)
for e in json.load(open(P / "original/selection-original.json")):
    if not e["source"].startswith("npm"):
        continue
    rec = P / "work-original/selected-files" / e["package"] / f"{e['version']}.json"
    if not rec.exists():
        o = ["(none)"]; fb = "-"
    else:
        d = json.loads(rec.read_text()); o = [f["path"] for f in d["files"]]; fb = "FALLBACK " if d.get("fallback") else ""
    rows[e["package"]].append((e["version"], fb, o, hand.get((e["package"], e["version"]), [])))
def s(fs):
    return f"{len(fs)}f " + ";".join(fs[:4]) + (f" (+{len(fs)-4})" if len(fs) > 4 else "")
out = []
for p in sorted(rows):
    runs = []
    for v, fb, o, h in sorted(rows[p], key=lambda r: key(r[0])):
        sig = (fb, s(o), "same" if o == h else s(h))
        if runs and runs[-1][0] == sig: runs[-1][2] = v; runs[-1][3] += 1
        else: runs.append([sig, v, v, 1])
    out.append(f"## {p}")
    for (fb, o, h), a, b, n in runs:
        out.append(f"  {a}..{b} ({n}) {fb}orig: {o}\n      review: {h}")
(P / "original/npm-compare.txt").write_text("\n".join(out) + "\n")
print(sum(len(r) for r in rows.values()), "npm versions;", len(out), "lines")

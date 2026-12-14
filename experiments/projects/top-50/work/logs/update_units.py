"""Units for the completed index: which packages change, and a check of the result.

  python update_units.py select <work> [--pending]
                                         -> <work>/tmp/update/{packages,versions}.json (+ prints the list);
                                            --pending: leave out packages units-aletheia-update already has right
  python update_units.py check  <work>   -> every changed package has exactly the completed index's versions,
                                            and every version with fingerprints has units (exit 1 otherwise)
"""
import json
import sys
from pathlib import Path

work = Path(sys.argv[2])
man = json.loads((work / "index-complete" / "_manifest.json").read_text())["packages"]
up = work / "tmp" / "update"


def fs(p):
    return p.replace("/", "+")


def units_versions(d, p):
    """versions in the summary, and versions that really have at least one unit"""
    s = d / f"{fs(p)}.summary.json"
    if not s.exists():
        return None, set()
    listed = set(json.loads(s.read_text())["versionList"])
    have = set()
    with open(d / f"{fs(p)}.units.jsonl") as fh:
        for line in fh:
            have.update(json.loads(line)["versions"])
    return listed, have


def fingerprinted(p):
    """versions with at least one fingerprint in the completed index"""
    f = work / "index-complete" / man[p]["file"]
    d = json.loads(f.read_text())
    used = {i for _, g in d["index"] for i in g}
    return {n for n, i in d["identifiers"] if i in used}


if sys.argv[1] == "select":
    old = work / "units-aletheia-min"
    pkgs, vers = [], {}
    for p, e in sorted(man.items()):
        want = set(e.get("versions") or [])
        if not want:
            continue
        listed, have = units_versions(old, p)
        lacking = fingerprinted(p) - have          # fingerprints in the index, but no units
        if listed != want or lacking:
            if "--pending" in sys.argv:   # already extracted correctly by an earlier pass: not again
                l2, h2 = units_versions(work / "units-aletheia-update", p)
                if l2 == want and not (fingerprinted(p) - h2):
                    continue
            pkgs.append(p)
            vers[p] = sorted(want)
            print(f"{p}: index {len(want)} versions, units {len(listed or ())}, "
                  f"+{len(want - (listed or set()))} new, {len(lacking)} without units")
    up.mkdir(parents=True, exist_ok=True)
    (up / "packages.json").write_text(json.dumps(pkgs))
    (up / "versions.json").write_text(json.dumps(vers))
    print(f"{len(pkgs)} packages to extract again")
elif sys.argv[1] == "check":
    new = work / "units-aletheia-update"
    bad = 0
    for p in json.loads((up / "packages.json").read_text()):
        listed, have = units_versions(new, p)
        want = set(man[p]["versions"])
        lacking = fingerprinted(p) - have
        if listed != want or lacking:
            bad += 1
            print(f"PROBLEM {p}: index {len(want)}, units list {len(listed or ())}, "
                  f"fingerprinted without units: {sorted(lacking)[:10]}")
    print("check:", "OK" if not bad else f"{bad} packages with problems")
    sys.exit(1 if bad else 0)

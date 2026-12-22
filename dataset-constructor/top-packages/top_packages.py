"""The most used npm packages on jsDelivr, each pinned to its latest version: the input of the lab bundles.

    python dataset-constructor/top-packages/top_packages.py --out DIR --top 600 [--period month]

1. Ranking: jsDelivr's statistic of the npm packages most loaded from its CDN, in the chosen period
   (data.jsdelivr.com/v1/stats/packages), 100 per page, until --top names.
2. Version: for each name, the "latest" version on the npm registry.
3. Writes DIR/candidates.json (rank, name, hits, version) and DIR/packages.txt: one "name@version" per line,
   only plain x.y.z versions (the only ones the authors' scripts handle). packages.txt is make_bundles.py's input.

Run again with a larger --top: packages already in candidates.json keep their version, only new ones are added,
so the bundles already built stay valid.
"""
import argparse
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

PLAIN_VERSION = re.compile(r"^[0-9]+(\.[0-9]+)*$")


def get_json(url, params=None):
    """GET, retried after 1, 2, 4, 8 s when the server is busy (429 / 5xx) or the connection breaks."""
    for wait in (1, 2, 4, 8, None):
        try:
            r = requests.get(url, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code != 429 and r.status_code < 500:
                return None
        except requests.RequestException:
            pass
        if wait:
            time.sleep(wait)
    return None


def top_names(n, period):
    """[(name, hits)] of the top n npm packages on jsDelivr."""
    names, page = [], 1
    while len(names) < n:
        rows = get_json("https://data.jsdelivr.com/v1/stats/packages",
                        {"type": "npm", "period": period, "limit": 100, "page": page})
        if not rows:
            break
        names += [(row["name"], row.get("hits")) for row in rows]
        page += 1
    return names[:n]


def latest_version(name):
    doc = get_json(f"https://registry.npmjs.com/{name}/latest")
    return (doc or {}).get("version")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="folder for candidates.json and packages.txt")
    ap.add_argument("--top", type=int, required=True, help="how many packages of the ranking")
    ap.add_argument("--period", default="month", choices=("day", "week", "month", "quarter", "year"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    candidates_file = out / "candidates.json"
    candidates = json.loads(candidates_file.read_text()) if candidates_file.exists() else []
    known = {c["name"] for c in candidates}
    new = [(name, hits) for name, hits in top_names(a.top, a.period) if name not in known]
    with ThreadPoolExecutor(6) as pool:  # more parallel requests make the registry answer 429
        versions = list(pool.map(latest_version, [name for name, _ in new]))
    for (name, hits), version in zip(new, versions):
        candidates.append({"rank": len(candidates) + 1, "name": name, "hits": hits, "version": version})
    candidates_file.write_text(json.dumps(candidates, indent=1))

    queued = [c for c in candidates if c["version"] and PLAIN_VERSION.match(c["version"])]
    (out / "packages.txt").write_text(
        f"# jsDelivr npm packages ranked 1-{len(candidates)} ({a.period}), {len(queued)} queued\n"
        + "".join(f"{c['name']}@{c['version']}\n" for c in queued))
    print(f"{len(candidates)} candidates ({len(new)} new), {len(queued)} in {out / 'packages.txt'}")


if __name__ == "__main__":
    main()

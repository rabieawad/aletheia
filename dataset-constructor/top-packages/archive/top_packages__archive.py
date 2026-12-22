#!/usr/bin/env python3
"""ARCHIVE (replaced by ../top_packages.py). The top npm packages on jsDelivr, each pinned to its latest version: the input of the lab bundles.

  python dataset-constructor/top-packages/archive/top_packages__archive.py --out results/top-50 --top 600 [--period month] [--range 1-600]
                                              [--exclude a,b] [--registry https://registry.npmjs.com]

Writes <out>/candidates.json (rank, name, hits, pinned version, metadata) and <out>/packages.txt (name@version of
the candidates in the rank range that have a plain x.y.z version; the input of make_bundles.py). Run again with a larger
--top: existing candidates keep their pinned version, so the same bundles are built again.
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "detection-methods/aletheia/run-aletheia"))
from aletheia_runner.util import is_plain_version  # noqa: E402

JSDELIVR_TOP = "https://data.jsdelivr.com/v1/stats/packages"
PERIODS = ("day", "week", "month", "quarter", "year")
PAGE = 100  # jsDelivr maximum page size
MAX_TOP = 10_000  # jsDelivr serves at most 100 pages
META_WORKERS = 6  # parallel registry requests; more triggers HTTP 429 from registry.npmjs.com
RETRIES = 5


def fetch_top_names(n: int, period: str = "month") -> list[dict]:
    """Top n npm packages on jsDelivr by hits: [{rank, name, hits}]."""
    n = max(1, min(int(n), MAX_TOP))
    out = []
    page = 1
    while len(out) < n:
        r = _get(JSDELIVR_TOP, params={"type": "npm", "period": period, "limit": PAGE, "page": page})
        r.raise_for_status()
        rows = r.json()
        if not rows:
            break
        for row in rows:
            out.append({"rank": len(out) + 1, "name": row["name"], "hits": row.get("hits")})
        page += 1
    return out[:n]


def _get(url: str, **kw) -> requests.Response:
    """GET with backoff on rate limiting (429) and server errors, honouring Retry-After."""
    for attempt in range(RETRIES):
        try:
            r = requests.get(url, timeout=30, **kw)
        except requests.RequestException:
            if attempt == RETRIES - 1:
                raise
        else:
            if r.status_code != 429 and r.status_code < 500:
                return r
            if attempt == RETRIES - 1:
                return r
            ra = r.headers.get("Retry-After", "")
            if ra.isdigit():
                time.sleep(min(int(ra), 60))
                continue
        time.sleep(min(2 ** attempt, 30))
    raise AssertionError("unreachable")


def fetch_metadata(name: str, registry: str) -> dict:
    """Latest version + a few fields that help decide whether to process the package."""
    try:
        r = _get(f"{registry.rstrip('/')}/{name}/latest")
        if r.status_code != 200:
            return {"version": None, "meta_error": f"HTTP {r.status_code}"}
        j = r.json()
        ver = j.get("version")
        return {
            "version": ver,
            "supported": bool(ver) and is_plain_version(ver),
            "description": (j.get("description") or "")[:200],
            "license": j.get("license") if isinstance(j.get("license"), str) else None,
            "dependencies": len(j.get("dependencies") or {}),
            "unpacked_kb": round((j.get("dist") or {}).get("unpackedSize", 0) / 1024) or None,
            "deprecated": bool(j.get("deprecated")),
        }
    except (requests.RequestException, ValueError) as e:
        return {"version": None, "meta_error": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="folder for candidates.json and packages.txt")
    ap.add_argument("--top", type=int, required=True)
    ap.add_argument("--period", choices=PERIODS, default="month")
    ap.add_argument("--range", default="", help="ranks to put into packages.txt, e.g. 1-600 (default: all)")
    ap.add_argument("--exclude", default="", help="comma-separated names left out of packages.txt")
    ap.add_argument("--registry", default="https://registry.npmjs.com")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cf = out / "candidates.json"
    cands = json.loads(cf.read_text()) if cf.exists() else []
    have = {c["name"] for c in cands}
    new = [t for t in fetch_top_names(a.top, a.period) if t["name"] not in have]
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    with ThreadPoolExecutor(max_workers=META_WORKERS) as ex:
        for t, m in zip(new, ex.map(lambda t: fetch_metadata(t["name"], a.registry), new)):
            cands.append({"rank": len(cands) + 1, "name": t["name"], "hits": t["hits"], "jsdelivr_rank": t["rank"],
                          **m, "fetched": now})
    cf.write_text(json.dumps(cands, indent=1))
    lo, hi = (int(x) for x in a.range.split("-")) if a.range else (1, len(cands))
    excluded = {x.strip() for x in a.exclude.split(",") if x.strip()}
    q = [c for c in cands if lo <= c["rank"] <= hi and c.get("version") and c.get("supported") and c["name"] not in excluded]
    (out / "packages.txt").write_text(f"# jsDelivr npm packages ranked {lo}-{hi} ({a.period}), {len(q)} queued\n"
                                      + "".join(f"{c['name']}@{c['version']}\n" for c in q))
    print(f"{len(cands)} candidates ({len(new)} new), {len(q)} in {out / 'packages.txt'}")


if __name__ == "__main__":
    main()

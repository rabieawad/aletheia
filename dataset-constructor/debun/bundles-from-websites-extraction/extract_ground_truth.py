"""Turn DEBUN's evidence notes into the ground truth we evaluate on.

    python dataset-constructor/debun/bundles-from-websites-extraction/extract_ground_truth.py [--check-npm]

Input: dataset/debun/ground-truth-of-bundles/
  <site>.md         DEBUN's note per website (Zenodo 16992345). Each detected library is a small table, followed
                    by the code DEBUN found it in (the evidence):
                        Library | Version | File Name | Comment
                        --- | --- | --- | ---
                        core-js | 3.10.2 | `cdn.privacy-mgmt.com/unified/wrapperMessagingWithoutDetection.js`
                        ```js  ...evidence code...  ```
  ground-truth.csv  DEBUN's own per-site list (only used to say whether a row is also listed there)

Output, same folder:
  ground-truth-evidence.csv  every table row of every note, with what we found out about it
  ground-truth-clean.csv     the rows we use: a known version (x.y.z) that our manual check did not reject and that
                             occurs in the evidence code. Columns: site, library_cdnjs, npm_package, version, file,
                             note_line, source (debun_csv = also in DEBUN's csv, evidence_notes = only in the notes),
                             on_npm (with --check-npm: npm has exactly this version)
"""
import csv
import json
import re
import sys
import urllib.request
from pathlib import Path

GT = Path(__file__).resolve().parents[3] / "dataset/debun/ground-truth-of-bundles"

TABLE_HEADER = re.compile(r"^\|?\s*Library\s*\|\s*Version\s*\|\s*File Name\s*\|\s*Comment", re.I)
TABLE_LINE = re.compile(r"^\|?\s*-{3}")
PLAIN_VERSION = re.compile(r"^v?(\d+(?:\.\d+)*)$")

# the note's library name -> DEBUN's cdnjs name (as in ground-truth.csv), where they differ
CDNJS = {"jquery.ui": "jqueryui", "jquery-ui": "jqueryui", "lodash": "lodash.js", "moment": "moment.js",
         "underscore": "underscore.js", "requirejs": "require.js", "backbone": "backbone.js",
         "handlebars": "handlebars.js", "three": "three.js", "hammerjs": "hammer.js", "hammer": "hammer.js"}

# cdnjs name -> npm package, for every library of the clean ground truth
NPM = {"backbone.js": "backbone", "bootstrap": "bootstrap", "core-js": "core-js", "d3": "d3",
       "flexslider": "flexslider", "flot": "flot", "gsap": "gsap", "hammer.js": "hammerjs",
       "handlebars.js": "handlebars", "jquery": "jquery", "jqueryui": "jquery-ui", "knockout": "knockout",
       "leaflet": "leaflet", "lodash.js": "lodash", "modernizr": "modernizr", "moment-timezone": "moment-timezone",
       "moment.js": "moment", "preact": "preact", "react": "react", "require.js": "requirejs", "riot": "riot",
       "spf": "spf", "swfobject": "swfobject", "three.js": "three", "underscore.js": "underscore", "vue": "vue"}

# Our manual check (2026-12-12) of every versioned row against its evidence code: the rows where it found a problem
# or could not confirm the version. (site, library, version) -> (note, still usable for version scoring)
CHECKS = {
    ("mlb.com", "zepto", "2.3.0"): ("WRONG: 2.3.0 is the version of Adobe Target at.js (file .../target/2.3.0/at.js), "
                                    "which bundles Zepto; no Zepto 2.x exists (last release 1.2.0)", False),
    ("chase.com", "zepto", "2.10.0"): ("WRONG: no Zepto 2.x exists (last release 1.2.0); most likely the version of the "
                                       "Adobe Target at.js that bundles it, as on mlb.com", False),
    ("mcdonalds.com", "jquery", "3.6.0"): ("CONFLICT: the evidence code's banner says 'jQuery JavaScript Library v3.6.1'",
                                           False),
    ("github.com", "three.js", "r148"): ("three.js revision r148 = npm three@0.148.0", True),
    ("amazon.com", "jquery", "1.6.4"): ("version not shown in the note's code (cannot be confirmed from the note)", True),
    ("aldi.us", "modernizr", "3.6.0"): ("version not shown in the note's code (cannot be confirmed from the note)", True),
    ("rottentomatoes.com", "core-js", "3.6.4"): ("version not shown in the note's code (cannot be confirmed from the "
                                                 "note)", True),
    ("weather.com", "react", "18.3.1"): ("version not shown in the note's code (cannot be confirmed from the note)",
                                         True),
}


def rows_of(note):
    """The tables of one note: (line, library, version, file, comment, evidence code) per table."""
    lines = note.read_text(encoding="utf-8", errors="replace").splitlines()
    tables = [i for i, line in enumerate(lines) if TABLE_HEADER.match(line.strip())] + [len(lines)]
    for start, next_table in zip(tables, tables[1:]):
        row = start + 2 if start + 1 < len(lines) and TABLE_LINE.match(lines[start + 1].strip()) else start + 1
        cells = [c.strip() for c in (lines[row] if row < len(lines) else "").strip().strip("|").split("|")]
        cells += [""] * (4 - len(cells))
        yield (row + 1, cells[0].strip("` "), cells[1].strip("` "), cells[2].strip("` "), "|".join(cells[3:]).strip(),
               "\n".join(lines[row + 1:next_table]))


def debun_csv():
    """(site, cdnjs library) -> the versions DEBUN's ground-truth.csv lists ("" = listed without a version)."""
    listed = {}
    for r in csv.DictReader(open(GT / "ground-truth.csv", newline="")):
        for entry in filter(None, (e.strip() for e in (r["ground truth"] or "").split(","))):
            lib, version = entry.rsplit("@", 1) if "@" in entry[1:] else (entry, "")
            listed.setdefault((r["url"], lib.strip()), set()).add(version.strip())
    return listed


def in_debun_csv(listed, plain):
    if listed is None:
        return "not_listed"  # the 3 sites with a note but no csv line: aldi.us, github.com, nps.gov
    if plain and plain in listed:
        return "same_version"
    if listed == {""}:
        return "no_version"
    if plain:
        return "other_version"
    return "listed" if "" in listed else "listed_with_version"


def npm_versions(package):
    """Every version npm has of a package, None if the registry does not answer."""
    request = urllib.request.Request("https://registry.npmjs.org/" + package.replace("/", "%2F"),
                                     headers={"Accept": "application/vnd.npm.install-v1+json",
                                              "User-Agent": "aletheia-pipeline"})
    try:
        with urllib.request.urlopen(request, timeout=60) as f:
            return set(json.load(f).get("versions", {}))
    except Exception:  # noqa: BLE001
        return None


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    # 1. every table row of every note
    listed = debun_csv()
    rows = []
    for note in sorted(GT.glob("*.md")):
        site = note.stem
        for line, lib, version, file, comment, evidence in rows_of(note):
            cdnjs = CDNJS.get(lib.lower(), lib.lower())
            plain = PLAIN_VERSION.match(version).group(1) if PLAIN_VERSION.match(version) else ""
            revision = re.fullmatch(r"r(\d+)", version)  # three.js r148 = npm three@0.148.0
            npm_version = plain or (f"0.{revision.group(1)}.0" if revision and cdnjs == "three.js" else "")
            check, usable = CHECKS.get((site, lib.lower(), version), ("", True))
            rows.append({"site": site, "library": lib, "library_cdnjs": cdnjs, "version": version,
                         "version_plain": plain, "file": file, "comment": comment, "note_line": line,
                         "version_in_evidence": bool(version) and (plain or version) in evidence,
                         "official_csv": in_debun_csv(listed.get((site, cdnjs)), plain),
                         "version_npm": npm_version, "check": check, "use_version": bool(npm_version) and usable})
    write_csv(GT / "ground-truth-evidence.csv", rows)
    print(f"{len(rows)} rows from {len({r['site'] for r in rows})} notes -> {GT / 'ground-truth-evidence.csv'}")

    # 2. the clean ground truth: a usable version that is in the evidence code
    clean = [r for r in rows if r["use_version"] and r["version_in_evidence"]]
    on_npm = {}
    if "--check-npm" in sys.argv:
        on_npm = {p: npm_versions(p) for p in sorted({NPM[r["library_cdnjs"]] for r in clean})}
    out = []
    for r in clean:
        package = NPM[r["library_cdnjs"]]
        out.append({"site": r["site"], "library_cdnjs": r["library_cdnjs"], "npm_package": package,
                    "version": r["version_npm"], "file": r["file"], "note_line": r["note_line"],
                    "source": "debun_csv" if r["official_csv"] == "same_version" else "evidence_notes",
                    "on_npm": "" if on_npm.get(package) is None else r["version_npm"] in on_npm[package]})
    out.sort(key=lambda r: (r["site"], r["library_cdnjs"], r["version"]))
    write_csv(GT / "ground-truth-clean.csv", out)
    print(f"{len(out)} clean rows (known and confirmed version) on {len({r['site'] for r in out})} sites -> {GT / 'ground-truth-clean.csv'}")


if __name__ == "__main__":
    main()

"""ARCHIVE (replaced by ../extract_ground_truth.py). Extract the ground truth from DEBUN's evidence notes into one CSV.

Source: ground-truth-evidence.tar.gz of the DEBUN dataset (Zenodo 16992345), unpacked in dataset/debun/ground-truth-of-bundles/<site>.md.
Every note is a list of tables, one per detected library, each followed by the code that shows it:

    Library | Version | File Name | Comment
    --- | --- | --- | ---
    core-js | 3.10.2 | `cdn.privacy-mgmt.com/unified/wrapperMessagingWithoutDetection.js`
    ```js
    ...evidence code...
    ```

Writes dataset/debun/ground-truth-of-bundles/ground-truth-evidence.csv, one line per table row:

    site, library (as written in the note), library_cdnjs (DEBUN's cdnjs name, as used in ground-truth.csv),
    version (as written), version_plain (x.y.z, else empty), file, comment, note_line,
    version_in_evidence (the version string occurs in the evidence code under the row),
    official_csv (how DEBUN's ground-truth.csv lists it: same_version / no_version / other_version / not_listed;
                  not_listed rows are the 3 sites with a note but no line in the CSV: aldi.us, github.com, nps.gov),
    version_npm (the version as npm names it: version_plain, three.js "rNNN" -> "0.NNN.0"),
    check (manual check of the row against its evidence code, 2026-12-12; empty = nothing found against it),
    use_version (true: a plain version that the manual check did not reject -> use it for version scoring)

Also writes dataset/debun/ground-truth-of-bundles/ground-truth-clean.csv: the clean ground truth for version detection, only rows whose
version is known and confirmed (use_version true AND the version string occurs in the evidence code):

    site, library_cdnjs, npm_package (../npm-mapping.json), version (npm form), file, note_line,
    source (debun_csv: also in DEBUN's ground-truth.csv with this version; evidence_notes: only in the notes),
    on_npm (with --check-npm: whether npm has exactly this version; else empty)

Usage: python3 extract_ground_truth.py [--check-npm]   (from anywhere; paths are relative to this file)
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
GT = (HERE.parents[3] / "results/debun").parents[1] / "dataset/debun/ground-truth-of-bundles"
OUT = GT / "ground-truth-evidence.csv"
CLEAN = GT / "ground-truth-clean.csv"
MAPPING = (HERE.parents[3] / "results/debun") / "npm-mapping.json"

HEADER = re.compile(r"^\|?\s*Library\s*\|\s*Version\s*\|\s*File Name\s*\|\s*Comment", re.I)
SEP = re.compile(r"^\|?\s*-{3}")
PLAIN = re.compile(r"^v?(\d+(?:\.\d+)*)$")

# note spelling -> cdnjs name used in ground-truth.csv (only where they differ)
CDNJS = {"jquery.ui": "jqueryui", "jquery-ui": "jqueryui", "lodash": "lodash.js", "moment": "moment.js",
         "underscore": "underscore.js", "requirejs": "require.js", "backbone": "backbone.js",
         "handlebars": "handlebars.js", "three": "three.js", "hammerjs": "hammer.js", "hammer": "hammer.js"}


# Manual check (2026-12-12): every versioned row's evidence code was searched for its version; the rows below are the
# ones where that check found a problem or could not confirm the version. (site, library lowercase, version) -> (note,
# usable for version scoring)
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


def official() -> dict[tuple[str, str], set[str]]:
    """(site, cdnjs library) -> versions listed in DEBUN's ground-truth.csv ("" = listed without version)."""
    out: dict[tuple[str, str], set[str]] = {}
    with open(GT / "ground-truth.csv", newline="") as fh:
        for r in csv.DictReader(fh):
            for e in (r["ground truth"] or "").split(","):
                e = e.strip()
                if not e:
                    continue
                lib, ver = (e.rsplit("@", 1) if "@" in e[1:] else (e, ""))
                out.setdefault((r["url"], lib.strip()), set()).add(ver.strip())
    return out


def rows_of(note: Path):
    lines = note.read_text(encoding="utf-8", errors="replace").splitlines()
    i = 0
    while i < len(lines):
        if HEADER.match(lines[i].strip()):
            j = i + 1
            if j < len(lines) and SEP.match(lines[j].strip()):
                j += 1
            row = lines[j] if j < len(lines) else ""
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            cells += [""] * (4 - len(cells))
            # evidence = everything up to the next table header
            k = j + 1
            while k < len(lines) and not HEADER.match(lines[k].strip()):
                k += 1
            yield j + 1, cells[0].strip("` "), cells[1].strip("` "), cells[2].strip("` "), "|".join(cells[3:]).strip(), \
                "\n".join(lines[j + 1:k])
            i = k
        else:
            i += 1


def main() -> int:
    off = official()
    out = []
    for note in sorted(GT.glob("*.md")):
        site = note.stem
        for line, lib, ver, file, comment, evidence in rows_of(note):
            libc = CDNJS.get(lib.lower(), lib.lower())
            m = PLAIN.match(ver)
            plain = m.group(1) if m else ""
            listed = off.get((site, libc))
            if listed is None:
                status = "not_listed"
            elif plain and plain in listed:
                status = "same_version"
            elif listed == {""}:
                status = "no_version"
            elif plain:
                status = "other_version"
            else:
                status = "listed" if "" in listed else "listed_with_version"
            rnum = re.fullmatch(r"r(\d+)", ver)
            npm_ver = plain or (f"0.{rnum.group(1)}.0" if rnum and libc == "three.js" else "")
            note, usable = CHECKS.get((site, lib.lower(), ver), ("", True))
            out.append({"site": site, "library": lib, "library_cdnjs": libc, "version": ver, "version_plain": plain,
                        "file": file, "comment": comment, "note_line": line,
                        "version_in_evidence": bool(ver) and (plain or ver) in evidence, "official_csv": status,
                        "version_npm": npm_ver, "check": note, "use_version": bool(npm_ver) and usable})
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(f"{len(out)} rows from {len({r['site'] for r in out})} notes -> {OUT}")

    import json
    import sys
    npm_of = {k: v["npm"] for k, v in json.loads(MAPPING.read_text())["libraries"].items()}
    clean = [r for r in out if r["use_version"] and r["version_in_evidence"]]
    have: dict[str, set[str] | None] = {}
    if "--check-npm" in sys.argv:
        import urllib.request
        for pkg in sorted({npm_of.get(r["library_cdnjs"], "") for r in clean} - {""}):
            req = urllib.request.Request("https://registry.npmjs.org/" + pkg.replace("/", "%2F"),
                                         headers={"Accept": "application/vnd.npm.install-v1+json",
                                                  "User-Agent": "aletheia-pipeline"})
            try:
                with urllib.request.urlopen(req, timeout=60) as fh:
                    have[pkg] = set(json.load(fh).get("versions", {}))
            except Exception:  # noqa: BLE001
                have[pkg] = None
    rows = []
    for r in clean:
        pkg = npm_of.get(r["library_cdnjs"], "")
        on = "" if pkg not in have or have[pkg] is None else r["version_npm"] in have[pkg]
        rows.append({"site": r["site"], "library_cdnjs": r["library_cdnjs"], "npm_package": pkg,
                     "version": r["version_npm"], "file": r["file"], "note_line": r["note_line"],
                     "source": "debun_csv" if r["official_csv"] == "same_version" else "evidence_notes", "on_npm": on})
    rows.sort(key=lambda r: (r["site"], r["library_cdnjs"], r["version"]))
    with open(CLEAN, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} clean rows (known and confirmed version) on {len({r['site'] for r in rows})} sites -> {CLEAN}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""The ground truth exactly as DEBUN recorded it: every row of the notes whose version is major.minor.patch.

    python dataset-constructor/debun/bundles-from-websites-extraction/extract_full_versions.py

Standalone, pure pattern matching. Each note dataset/debun/ground-truth-of-bundles/<site>.md lists every detected
library as a small table:
    Library | Version | File Name | Comment
    --- | --- | --- | ---
    core-js | 3.10.2 | `cdn.privacy-mgmt.com/unified/wrapperMessagingWithoutDetection.js`
A row is kept if and only if its version matches major.minor.patch. Library, version and file are written exactly
as the note has them: no name lists, no manual corrections, no evidence filter.
-> dataset/debun/ground-truth-of-bundles/ground-truth-full-versions.csv, and prints how it differs from
   ground-truth-clean.csv.
"""
import csv
import re
from pathlib import Path

GT = Path(__file__).resolve().parents[3] / "dataset/debun/ground-truth-of-bundles"
TABLE_HEADER = re.compile(r"^\|?\s*Library\s*\|\s*Version\s*\|\s*File Name\s*\|\s*Comment", re.I)
TABLE_LINE = re.compile(r"^\|?\s*-{3}")
FULL_VERSION = re.compile(r"\d+\.\d+\.\d+")


def table_rows(note):
    """(line number, library, version, file) of every table in one note."""
    lines = note.read_text(encoding="utf-8", errors="replace").splitlines()
    for i, line in enumerate(lines):
        if TABLE_HEADER.match(line.strip()):
            row = i + 2 if i + 1 < len(lines) and TABLE_LINE.match(lines[i + 1].strip()) else i + 1
            cells = [c.strip().strip("` ") for c in lines[row].strip().strip("|").split("|")] + ["", "", ""]
            yield row + 1, cells[0], cells[1], cells[2]


def main():
    rows = []
    for note in sorted(GT.glob("*.md")):
        for line, lib, version, file in table_rows(note):
            if FULL_VERSION.fullmatch(version):
                rows.append({"site": note.stem, "library": lib, "version": version, "file": file, "note_line": line})
    with open(GT / "ground-truth-full-versions.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows with a major.minor.patch version -> {GT / 'ground-truth-full-versions.csv'}")

    # how it differs from the clean ground truth (a row = site + its line in the note)
    clean = {(r["site"], r["note_line"]): r for r in csv.DictReader(open(GT / "ground-truth-clean.csv"))}
    full = {(r["site"], str(r["note_line"])): r for r in rows}
    for key in sorted(full.keys() - clean.keys()):
        print(f"  only here:          {key[0]:20} {full[key]['library']:15} {full[key]['version']}")
    for key in sorted(clean.keys() - full.keys()):
        print(f"  only in clean:      {key[0]:20} {clean[key]['library_cdnjs']:15} {clean[key]['version']}")
    for key in sorted(full.keys() & clean.keys()):
        if full[key]["version"] != clean[key]["version"]:
            print(f"  different version:  {key[0]:20} {full[key]['library']:15} "
                  f"{clean[key]['version']} -> {full[key]['version']}")


if __name__ == "__main__":
    main()

"""ARCHIVE (replaced by ../check_evidence.py). Check that DEBUN's evidence for every clean ground-truth row is really in the crawled file it names.

Evidence = the code block under the row in DEBUN's note dataset/debun/ground-truth-of-bundles/<site>.md. DEBUN pretty-printed it
and its short local names (e, t, n) differ from the minified file, so the check looks for the evidence's
distinctive words: names and strings of at least 5 characters that are not JavaScript keywords
(asMilliseconds, $$typeof, "hammer_", ...).

The files: dataset/debun/bundles-from-websites/ (made by ground_truth_files.py).
Per row (written to dataset/debun/bundles-from-websites/evidence-check.csv):
  version_in_file   the version string occurs in the file (three.js writes 0.148.0 as "148")
  words_found       share of the evidence's distinctive words that occur in the file (1.0 = all)

  python dataset-constructor/debun/bundles-from-websites-extraction/check_evidence.py
"""
import csv
import json
import re
from pathlib import Path

from extract_ground_truth__archive import rows_of  # DEBUN's notes, read with the function that built the ground truth

REPO = Path(__file__).resolve().parents[4]

NOTES = REPO / "dataset/debun/ground-truth-of-bundles"
FILES = REPO / "dataset/debun/bundles-from-websites"
KEYWORDS = {"function", "return", "typeof", "undefined", "arguments", "prototype", "length", "while", "break",
            "throw", "catch", "finally", "switch", "continue", "delete", "instanceof", "false", "null", "this",
            "const", "class", "extends", "super", "yield", "async", "await", "default", "export", "import"}


def distinctive_words(code):
    return {w for w in re.findall(r"[A-Za-z_$][A-Za-z0-9_$]{4,}", code) if w not in KEYWORDS}


def main():
    files = {}  # (site, file) -> its folder
    for meta in FILES.glob("*/*/meta.json"):
        m = json.loads(meta.read_text())
        files[(m["site"], m["file"])] = meta.parent
    evidence = {(note.stem, str(line)): code
                for note in NOTES.glob("*.md") for line, _lib, _ver, _file, _comment, code in rows_of(note)}

    rows = []
    for r in csv.DictReader(open(NOTES / "ground-truth-clean.csv")):
        folder = files.get((r["site"], r["file"]))
        if folder is None:
            continue
        text = (folder / "bundle.js").read_text(errors="replace")
        words = distinctive_words(evidence[(r["site"], r["note_line"])])
        found = sum(w in text for w in words) / len(words) if words else 1.0
        version = r["version"].split(".")[1] if r["npm_package"] == "three" else r["version"]
        rows.append({"site": r["site"], "library": r["npm_package"], "version": r["version"],
                     "folder": folder.parent.name, "version_in_file": version in text,
                     "evidence_words": len(words), "words_found": round(found, 3), "file": r["file"]})

    with open(FILES / "evidence-check.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    ok = [r for r in rows if r["version_in_file"] and r["words_found"] >= 0.9]
    print(f"{len(rows)} rows: version in file {sum(r['version_in_file'] for r in rows)}, "
          f">= 90% of the evidence words in file {sum(r['words_found'] >= 0.9 for r in rows)}, both {len(ok)}")
    for r in rows:
        if r not in ok:
            print(f"  CHECK {r['site']:20} {r['library']:15} {r['version']:8} version_in_file={r['version_in_file']}"
                  f"  words_found={r['words_found']}  {r['file'][:60]}")


if __name__ == "__main__":
    main()

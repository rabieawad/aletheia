"""Check that each clean ground-truth row is backed by the crawled file it names.

    python dataset-constructor/debun/bundles-from-websites-extraction/check_evidence.py

For every row of ground-truth-clean.csv, in its file in dataset/debun/bundles-from-websites/:
  version_in_file  the version string is in the file (three.js writes 0.148.0 as "148")
  words_found      share of the evidence code's distinctive words that are in the file. DEBUN pretty-printed the
                   evidence and its short local names (e, t, n) differ from the minified file, so only names and
                   strings of 5+ characters that are not JavaScript keywords count (asMilliseconds, $$typeof, ...).
-> dataset/debun/bundles-from-websites/evidence-check.csv; a row passes with the version and >= 90 % of the words.
"""
import csv
import json
import re
from pathlib import Path

from extract_ground_truth import rows_of  # reads DEBUN's notes exactly as the ground truth was built

REPO = Path(__file__).resolve().parents[3]
NOTES = REPO / "dataset/debun/ground-truth-of-bundles"
FILES = REPO / "dataset/debun/bundles-from-websites"
KEYWORDS = {"function", "return", "typeof", "undefined", "arguments", "prototype", "length", "while", "break",
            "throw", "catch", "finally", "switch", "continue", "delete", "instanceof", "false", "null", "this",
            "const", "class", "extends", "super", "yield", "async", "await", "default", "export", "import"}


def distinctive_words(code):
    return {w for w in re.findall(r"[A-Za-z_$][A-Za-z0-9_$]{4,}", code) if w not in KEYWORDS}


def main():
    folder_of = {}  # (site, file) -> its folder
    for meta in FILES.glob("*/*/meta.json"):
        m = json.loads(meta.read_text())
        folder_of[(m["site"], m["file"])] = meta.parent
    evidence = {(note.stem, str(line)): code
                for note in NOTES.glob("*.md") for line, *_, code in rows_of(note)}

    rows = []
    for r in csv.DictReader(open(NOTES / "ground-truth-clean.csv")):
        folder = folder_of.get((r["site"], r["file"]))
        if folder is None:
            continue
        text = (folder / "bundle.js").read_text(errors="replace")
        words = distinctive_words(evidence[(r["site"], r["note_line"])])
        version = r["version"].split(".")[1] if r["npm_package"] == "three" else r["version"]
        rows.append({"site": r["site"], "library": r["npm_package"], "version": r["version"],
                     "folder": folder.parent.name, "version_in_file": version in text,
                     "evidence_words": len(words),
                     "words_found": round(sum(w in text for w in words) / len(words), 3) if words else 1.0,
                     "file": r["file"]})

    with open(FILES / "evidence-check.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    failed = [r for r in rows if not (r["version_in_file"] and r["words_found"] >= 0.9)]
    print(f"{len(rows)} rows: version in file {sum(r['version_in_file'] for r in rows)}, "
          f">= 90% of the evidence words in file {sum(r['words_found'] >= 0.9 for r in rows)}, "
          f"both {len(rows) - len(failed)}")
    for r in failed:
        print(f"  CHECK {r['site']:20} {r['library']:15} {r['version']:8} version_in_file={r['version_in_file']}"
              f"  words_found={r['words_found']}  {r['file'][:60]}")


if __name__ == "__main__":
    main()

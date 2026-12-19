"""Upload set for Marvin with the hand-picked database, to replace marvin-upload/ (same file names, so the Marvin
scripts are unchanged):
  units-partNNN.tgz         package units of work-units-hand (minified copy, functions only, unified across
                            npm/cdnjs/GitHub/repairs; react 15+ includes react-dom)
  bundle-units-partNNN.tgz  the site bundle units: unchanged (the crawled files did not change), copied from marvin-upload/
  aletheia-debun.tgz        Aletheia's no-compartments results on the same bundles, from the NEW database (work-react-dom)
-> results/debun/marvin-upload-hand/
Usage (repository root): .venv/bin/python dataset-constructor/debun/hand/prepare_marvin_hand.py
"""
import shutil, sys, tarfile
from pathlib import Path
PROJ = (Path(__file__).resolve().parents[3] / "results/debun")
REPO = PROJ.parents[1]
OUT = PROJ / "marvin-upload-hand"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    sys.path.insert(0, str(REPO / "detection-methods/shared"))   # simcache.py, match.py (master copy of the shared code)
    from delta_units import pack
    pack(sorted((PROJ / "work-units-hand/dataset/after-min/packages").glob("*.units.jsonl")), "units", OUT, 500)
    for f in sorted((PROJ / "marvin-upload").glob("bundle-units-part*.tgz")):
        shutil.copy2(f, OUT / f.name)
    with tarfile.open(OUT / "aletheia-debun.tgz", "w:gz") as t:
        for f in sorted((PROJ / "work-react-dom/detect/bundles").glob("*/result.no-compartments.json")):
            t.add(f, arcname=f"aletheia-debun/{f.parent.name}/{f.name}")
    for f in sorted(OUT.iterdir()):
        print(f"{f.name}\t{f.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()

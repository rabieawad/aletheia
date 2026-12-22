#!/usr/bin/env python3
"""Check that the authors' code is unchanged and the tools can run.

  python detection-methods/aletheia/run-aletheia/check_original_unchanged.py [--config detection-methods/aletheia/configs/top-50/aletheia.yaml]    (dolospy is loaded with the config's deps_prefix)
  python detection-methods/aletheia/run-aletheia/check_original_unchanged.py --record                                  (record the checksums again; only after a deliberate change)

Checks: every file of detection-methods/aletheia/aletheia-original-code/ against original-files.sha256; the two functions copied from identify.mjs
into dataset-constructor/top-packages/extract_deps.mjs; the copy dataset-constructor/top-packages/generate_bundles.py; node, pnpm, node_modules and dolospy.
"""
import argparse
import hashlib
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aletheia_runner.config import DATASET_DIR, ORIG_DIR, ROOT_DIR, TOOLS_DIR, Config, load_config  # noqa: E402

CHECKSUMS = TOOLS_DIR / "original-files.sha256"
EXTRACT_DEPS = DATASET_DIR / "top-packages/extract_deps.mjs"
GENERATE_COPY = DATASET_DIR / "top-packages/generate_bundles.py"


def originals_checksums() -> dict:
    out = {}
    for p in sorted(ORIG_DIR.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            out[p.relative_to(ORIG_DIR.parents[1]).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def cmd_verify(_args) -> int:
    ok = True
    # 1) originals unchanged
    if CHECKSUMS.exists():
        recorded = dict(line.split("  ", 1)[::-1] for line in CHECKSUMS.read_text().splitlines() if line)
        current = originals_checksums()
        changed = [f for f in recorded if current.get(f) != recorded[f]]
        added = [f for f in current if f not in recorded]
        print(f"[{'ok' if not changed and not added else 'FAIL'}] original files: {len(recorded)} checked, "
              f"{len(changed)} changed, {len(added)} added")
        for f in changed + added:
            print("   ", f)
        ok &= not changed and not added
    # 2) copied JS functions still identical to the original identify.mjs
    orig = (ORIG_DIR / "scripts/identification/identify.mjs").read_text()
    copy = EXTRACT_DEPS.read_text()
    for name in ("fetchPnpmVersions", "fetchNpmLibraries"):
        body = re.search(rf"// --- BEGIN COPY {name} ---\n(.*?)// --- END COPY", copy, re.S).group(1).strip()
        same = body in orig
        ok &= same
        print(f"[{'ok' if same else 'FAIL'}] {name} copy matches identify.mjs")
    # 2b) copied generate_bundles.py byte-for-byte identical to the original
    same = GENERATE_COPY.exists() and GENERATE_COPY.read_bytes() == (ORIG_DIR / "scripts/generate_bundles.py").read_bytes()
    ok &= same
    print(f"[{'ok' if same else 'FAIL'}] generate_bundles.py copy matches the original")
    # 3) toolchain
    for tool in ("node", "pnpm"):
        found = shutil.which(tool) is not None
        ok &= found
        print(f"[{'ok' if found else 'FAIL'}] {tool} on PATH")
    nm = (ROOT_DIR / "node_modules/@swc/core").exists() and (ROOT_DIR / "node_modules/workerpool").exists()
    ok &= nm
    print(f"[{'ok' if nm else 'FAIL'}] node_modules installed at project root")
    try:
        cfg = load_config(_args.config) if _args.config else Config()
        from aletheia_runner.util import load_dolospy
        load_dolospy(cfg)
        print("[ok] dolospy importable")
    except Exception as e:
        ok = False
        print(f"[FAIL] dolospy: {e}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=None)
    ap.add_argument("--record", action="store_true", help="write original-files.sha256 from the current files")
    a = ap.parse_args()
    if a.record:
        CHECKSUMS.write_text("".join(f"{h}  {f}\n" for f, h in originals_checksums().items()))
        print(f"Wrote {CHECKSUMS}")
        return
    sys.exit(cmd_verify(a))


if __name__ == "__main__":
    main()

"""Add a new set of units (e.g. re-extracted with Aletheia's file selection) to an EXISTING embedding run, embedding
only the texts that were never embedded before (run on your machine, then copy the archives to Marvin).

  python detection-methods/embeddings/prepare-marvin-data/delta_units.py --tag af --out embed_input_af \\
      --new      dataset/top-50/units/after-min/packages dataset/top-50/units/before-min/bundles \\
      --embedded embed_input_af/*.tgz

--embedded: what the existing run has already embedded: the folders (or the .tgz archives) it was given. A vector is
keyed by the text's "textId" (kind letter + sha256 of the minified text), so an identical text anywhere, in any
package or bundle, old or new, is the same vector.

Writes to --out (for <EMBED_ROOT>/input/ on Marvin):
  delta-<tag>-partNNN.tgz         ONLY the lines whose text was never embedded (each new text once): the only thing
                                  the GPUs embed (slurm/run_delta.sh)
  units-<tag>-partNNN.tgz         every *.units.jsonl of --new (+ .summary.json), WITHOUT text: "text": null,
  bundle-units-<tag>-partNNN.tgz  "textCached": true. Their vectors are read from the run's cache, so embed.py writes
                                  their outputs without a GPU; matching uses them with
                                  --pkg-prefix units-<tag> --bundle-prefix bundle-units-<tag>
  delta-<tag>.json                counts
The existing archives (units-partNNN.tgz, bundle-units-partNNN.tgz) and their outputs stay as they are.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import shutil
import tarfile
import time
from pathlib import Path

SUFFIXES = (".units.jsonl", ".bundle.jsonl", ".originals.jsonl")
TEXT_ID = '"textId":"'


def key_of_line(line: str) -> str | None:
    """The cache key of a unit line (its "textId", else its "id") without parsing its (possibly huge) text.
    Inside the JSON-escaped text a quote is \\", so '"textId":"' only matches the field itself."""
    i = line.rfind(TEXT_ID)
    if i >= 0:
        return line[i + len(TEXT_ID):line.index('"', i + len(TEXT_ID))]
    try:
        return json.loads(line).get("id")
    except json.JSONDecodeError:
        return None


def unit_files(folder: Path) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.is_file() and p.name.endswith(SUFFIXES))


def embedded_keys(sources: list[Path]) -> set[str]:
    keys: set[str] = set()
    for src in sources:
        n0 = len(keys)
        if src.is_dir():
            for f in unit_files(src):
                with open(f, encoding="utf-8") as fh:
                    keys.update(k for k in map(key_of_line, fh) if k)
        elif src.name.endswith((".tgz", ".tar.gz", ".tar")):
            with tarfile.open(src) as tar:
                for m in tar:
                    if m.isfile() and m.name.endswith(SUFFIXES):
                        with tar.extractfile(m) as fh:
                            keys.update(k for k in (key_of_line(b.decode("utf-8")) for b in fh) if k)
        elif src.name.endswith((".txt", ".txt.gz")):  # one key per line
            op = gzip.open if src.name.endswith(".gz") else open
            with op(src, "rt", encoding="utf-8") as fh:
                keys.update(line.strip() for line in fh if line.strip())
        else:
            raise SystemExit(f"--embedded {src}: not a folder, .tgz archive or .txt key list")
        print(f"embedded: {src}: {len(keys) - n0:,} keys ({len(keys):,} in all)", flush=True)
    return keys


def pack(files: list[Path], name: str, out: Path, part_mb: float) -> list[Path]:
    """<name>-partNNN.tgz with whole files (and their .summary.json) up to about part_mb uncompressed."""
    parts, cur, size = [], [], 0
    for f in files:
        s = f.stat().st_size
        if cur and size + s > part_mb * 1e6:
            parts.append(cur)
            cur, size = [], 0
        cur.append(f)
        size += s
    if cur:
        parts.append(cur)
    written = []
    for i, group in enumerate(parts, 1):
        stem = f"{name}-part{i:03d}"
        dst = out / f"{stem}.tgz"
        tmp = dst.with_suffix(".tmp")
        with tarfile.open(tmp, "w:gz") as tar:
            for f in group:
                tar.add(f, arcname=f"{stem}/{f.name}")
                summary = f.with_name(re.sub(r"\.(units|bundle)\.jsonl$", ".summary.json", f.name))
                if summary != f and summary.exists():
                    tar.add(summary, arcname=f"{stem}/{summary.name}")
        tmp.rename(dst)
        written.append(dst)
        print(f"{dst}: {len(group)} files, {sum(f.stat().st_size for f in group) / 1e6:.0f} MB", flush=True)
    return written


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--new", type=Path, nargs="+", required=True, help="folders of the new (minified) unit files")
    ap.add_argument("--embedded", type=Path, nargs="+", required=True,
                    help="what the run already embedded: unit folders, input .tgz archives or .txt(.gz) key lists")
    ap.add_argument("--tag", required=True, help="short name of the new set, e.g. af (archives units-af-partNNN.tgz)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--part-mb", type=float, default=500)
    a = ap.parse_args(argv)
    if not re.fullmatch(r"[a-z][a-z0-9]*", a.tag):
        raise SystemExit("--tag: lowercase letters and digits, starting with a letter")
    t0 = time.time()
    done = embedded_keys(a.embedded)

    a.out.mkdir(parents=True, exist_ok=True)
    stage = a.out / f"_staging-{a.tag}"
    if stage.exists():
        shutil.rmtree(stage)
    dirs = {k: stage / k for k in ("delta", "units", "bundle")}
    for d in dirs.values():
        d.mkdir(parents=True)

    new_keys: set[str] = set()
    st = {"files": 0, "lines": 0, "lines_with_text": 0, "unique_texts": 0, "already_embedded": 0,
          "new_texts": 0, "new_text_bytes": 0}
    seen: set[str] = set()
    for folder in a.new:
        for f in unit_files(folder):
            st["files"] += 1
            light_dir = dirs["units"] if f.name.endswith(".units.jsonl") else dirs["bundle"]
            delta_lines = []
            with open(f, encoding="utf-8") as fh, open(light_dir / f.name, "w", encoding="utf-8") as light:
                for line in fh:
                    if not line.strip():
                        continue
                    st["lines"] += 1
                    rec = json.loads(line)
                    key = rec.get("textId") or rec.get("id")
                    if not isinstance(rec.get("text"), str) or not rec["text"].strip() or not key:
                        light.write(line if line.endswith("\n") else line + "\n")  # not embedded either way
                        continue
                    st["lines_with_text"] += 1
                    if key not in seen:
                        seen.add(key)
                        if key in done:
                            st["already_embedded"] += 1
                        else:
                            new_keys.add(key)
                            st["new_texts"] += 1
                            st["new_text_bytes"] += len(rec["text"].encode("utf-8"))
                            delta_lines.append(line if line.endswith("\n") else line + "\n")
                    rec["textId"] = key
                    rec["text"] = None          # same position: "bytes" stays before "versions" (match.py)
                    rec["textCached"] = True
                    light.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")
            if delta_lines:
                with open(dirs["delta"] / f.name, "w", encoding="utf-8") as fh:
                    fh.writelines(delta_lines)
            for s in (f.with_name(re.sub(r"\.(units|bundle)\.jsonl$", ".summary.json", f.name)),):
                if s != f and s.exists():
                    shutil.copy2(s, light_dir / s.name)
        print(f"new: {folder}: {st['files']} files so far, {st['new_texts']:,} new texts", flush=True)
    st["unique_texts"] = len(seen)

    archives = {}
    for kind, name in (("delta", f"delta-{a.tag}"), ("units", f"units-{a.tag}"), ("bundle", f"bundle-units-{a.tag}")):
        files = sorted(p for p in dirs[kind].iterdir() if p.name.endswith(SUFFIXES))
        archives[name] = [p.name for p in pack(files, name, a.out, a.part_mb)] if files else []
    shutil.rmtree(stage)
    report = {"tag": a.tag, "created": time.strftime("%Y-%m-%dT%H:%M:%S"), "new": [str(p) for p in a.new],
              "embedded": [str(p) for p in a.embedded], "embedded_keys": len(done), **st, "archives": archives,
              "seconds": round(time.time() - t0)}
    (a.out / f"delta-{a.tag}.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({k: v for k, v in report.items() if k != "archives"}, indent=1))
    print(f"-> copy {a.out}/*.tgz to <EMBED_ROOT>/input/ on Marvin, then: TAG={a.tag} bash slurm/run_delta.sh")


if __name__ == "__main__":
    main()

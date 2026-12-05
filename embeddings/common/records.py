"""Read <pkg>.units.jsonl files (pipeline/js/extract_units.mjs), <bundle>.bundle.jsonl and <bundle>.originals.jsonl
files (pipeline/js/extract_bundle_units.mjs) and collect the unique unit texts to embed.

One line per unit of a package, already unique within that package:
  {"id": "f244d3…", "kind": "function", "name": "…", "text": "…", "versions": [...], "where": [...]}
The unit id (kind letter + 20 hex chars of sha256(text)) is the key of its vector, so every vector traces back
to its unit line, and through "where" to every version, file, line and enclosing function it occurs in.
The same text in two packages has the same id and is embedded once.

A <bundle>.bundle.jsonl has one line per OCCURRENCE (no deduplication), id "<bundle>#<n>", and "textId": the id a
package unit with that exact text would have. Its vector is looked up by textId (each text is embedded once), and
its output row keeps the occurrence id.
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path

log = logging.getLogger(__name__)

KINDS = ("function", "object", "array", "regex", "class", "exports")


@dataclass
class FileFunctions:
    """The units of one input file, in file order (name kept from the original code)."""
    path: Path
    keys: list[str] = field(default_factory=list)    # cache keys: unit id, or textId for bundle occurrences
    ids: list[str] = field(default_factory=list)     # output row ids: unit id, or "<bundle>#<n>"
    kinds: list[str] = field(default_factory=list)
    skipped: int = 0  # units without text or of a kind not selected


@dataclass
class Corpus:
    files: list[FileFunctions]
    texts: dict[str, str]          # unit id -> text
    bad_files: dict[str, str]      # file name -> reason it was skipped
    total_functions: int           # all units read


def load_corpus(paths: list[Path], kinds: tuple[str, ...] = KINDS) -> Corpus:
    files, texts, bad = [], {}, {}
    total = 0
    wanted = set(kinds)
    for p in paths:
        ff = FileFunctions(path=p)
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    rec = json.loads(line)
                    total += 1
                    text = rec.get("text")
                    if rec.get("kind") not in wanted or not isinstance(text, str) or not text.strip():
                        ff.skipped += 1
                        continue
                    key = rec.get("textId") or rec["id"]
                    old = texts.setdefault(key, text)
                    if old != text:
                        raise ValueError(f"unit id {key} has two different texts")
                    ff.keys.append(key)
                    ff.ids.append(rec["id"])
                    ff.kinds.append(rec["kind"])
        except Exception as e:  # empty or broken file: report it and go on
            bad[p.name] = f"{type(e).__name__}: {e}"[:200]
            continue
        if not ff.keys:
            bad[p.name] = "no units"
            continue
        files.append(ff)
    log.info("read %d files (%d skipped), %d units, %d unique texts", len(files), len(bad), total, len(texts))
    return Corpus(files=files, texts=texts, bad_files=bad, total_functions=total)

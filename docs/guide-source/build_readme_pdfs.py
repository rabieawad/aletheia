"""Writes a README.pdf next to every README.md of the project (easier to read than the Markdown).

  .venv/bin/python docs/guide-source/build_readme_pdfs.py            (needs: pip install markdown; Google Chrome)

Skipped: the original authors' code (*-original-code/), results-old/, "repication code/", node_modules/, .venv/.
Links to another README.md become links to its README.pdf. Rebuild after editing a README.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

REPO = Path(__file__).resolve().parents[2]
SKIP = ("node_modules", ".venv", ".deps", "results-old", "repication code", "-original-code", "/work/")
CHROME = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")

CSS = """
@page { size: A4; margin: 20mm 20mm 18mm; }
body { font-family: "Source Serif 4", "Noto Serif", "DejaVu Serif", Georgia, serif; font-size: 11.5pt; line-height: 1.6;
       color: #111; max-width: 165mm; }
.where { color: #888; font-size: 9pt; margin-bottom: 6mm; font-family: "DejaVu Sans Mono", monospace; }
h1, h2, h3 { font-family: "Noto Sans", "DejaVu Sans", Arial, sans-serif; color: #111; }
h1 { font-size: 22pt; margin: 0 0 5mm; }
h2 { font-size: 15pt; margin: 9mm 0 3mm; }
h3 { font-size: 12.5pt; margin: 7mm 0 2mm; }
h2, h3 { break-after: avoid; }
p { margin: 0 0 3mm; }
p, li { orphans: 2; widows: 2; }
li { margin: 1mm 0; }
ul ul { margin-top: 1mm; }
a { color: #0b57a4; text-decoration: none; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 9.6pt; color: #0d3b66; }
pre { margin: 1.5mm 0 3mm 0; padding: 1.5mm 0 1.5mm 4mm; border-left: 2.5px solid #9ab; white-space: pre-wrap;
      word-break: break-word; font-size: 8.7pt; line-height: 1.55; break-inside: avoid; }
p:has(> strong:first-child) { margin-top: 6mm; }
pre + table { margin-top: 1mm; font-size: 10pt; }
pre + table th { display: none; }
pre + table td:first-child { white-space: nowrap; width: 1%; padding-right: 5mm; }
pre + table td:first-child code { white-space: nowrap; word-break: normal; }
pre code { color: #222; font-size: inherit; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 5mm; font-size: 10.5pt; line-height: 1.45; }
th, td { border: none; border-bottom: 1px solid #e3e3e3; padding: 2mm 3mm 2mm 0; vertical-align: top; text-align: left; }
th { border-bottom: 1.5px solid #555; font-family: "Noto Sans", "DejaVu Sans", sans-serif; font-size: 10pt; }
tr { break-inside: avoid; }
td code, th code { word-break: break-word; }
td code.nb { white-space: nowrap; word-break: normal; }
td code.path { word-break: normal; }
blockquote { margin: 3mm 0; padding: 0 0 0 4mm; border-left: 2px solid #bbb; color: #333; }
"""


def readmes() -> list[Path]:
    out = []
    for p in sorted(REPO.rglob("README.md")):
        rel = "/" + p.relative_to(REPO).as_posix()
        if not any(s in rel for s in SKIP):
            out.append(p)
    return out


def to_html(md_file: Path) -> str:
    text = md_file.read_text(encoding="utf-8")
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    # a link to another README.md (or a folder holding one) -> its README.pdf
    body = re.sub(r'href="([^":#]*?)README\.md(#[^"]*)?"', r'href="\1README.pdf"', body)
    # inside tables: short names stay on one line; long paths may break only after a "/"
    def cell_code(m):
        t = m.group(1)
        if len(html.unescape(t)) <= 28:
            return f'<code class="nb">{t}</code>'
        return '<code class="path">' + t.replace("/", "/<wbr>") + "</code>"
    body = re.sub(r"<table>.*?</table>", lambda t: re.sub(r"<code>(.*?)</code>", cell_code, t.group(0), flags=re.S),
                  body, flags=re.S)
    rel = md_file.parent.relative_to(REPO).as_posix() or "."
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='where'>{html.escape(rel)}/README</div>{body}</body></html>")


def main():
    if not CHROME:
        sys.exit("needs Google Chrome or Chromium on PATH")
    files = readmes()
    with tempfile.TemporaryDirectory() as tmp:
        for i, md in enumerate(files, 1):
            page = Path(tmp) / f"r{i}.html"
            page.write_text(to_html(md), encoding="utf-8")
            pdf = md.with_suffix(".pdf")
            r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                                f"--user-data-dir={tmp}/profile", f"--print-to-pdf={pdf}", page.as_uri()],
                               capture_output=True, text=True, timeout=120)
            ok = r.returncode == 0 and pdf.exists()
            print(("built " if ok else "FAILED ") + str(pdf.relative_to(REPO)))
            if not ok:
                print(r.stderr[-1500:])


if __name__ == "__main__":
    main()

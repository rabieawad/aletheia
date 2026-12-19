# What was installed for writing LaTeX (19 December 2026), and how to remove it

## Installed

| What | Where | Size |
|---|---|---|
| TeX Live (LaTeX): `texlive-latex-extra`, `texlive-fonts-extra`, `texlive-science`, `texlive-bibtex-extra`, `biber`, `latexmk`, plus the packages apt pulled in with them (`texlive-base`, `texlive-latex-base`, ...) | `/usr/share/texlive`, `/usr/share/texmf` | ~2.6 GB |
| VS Code (`code`, Microsoft's .deb) | `/usr/share/code` | ~1 GB |
| VS Code extension LaTeX Workshop (`james-yu.latex-workshop`) | `~/.vscode/extensions/` | ~30 MB |
| VS Code user settings (build on save, PDF in a tab, auto-save) | `~/.config/Code/User/settings.json` | tiny |
| Project settings (PDF goes to `build/`; big folders not scanned) | `.vscode/settings.json` (project root) and `thesis/.vscode/settings.json` | tiny |
| Build output (PDF and LaTeX leftovers) | `thesis/build/` | small |

Already removed earlier the same day: a portable VSCodium and Tectonic in `.deps/`, and `~/.cache/tectonic`.

## Remove

Each command is separate; run the ones you want.

LaTeX (the `autoremove` also removes the packages apt pulled in with it):

```bash
sudo apt remove --purge -y texlive-latex-extra texlive-fonts-extra texlive-science texlive-bibtex-extra biber latexmk
```

```bash
sudo apt autoremove --purge -y
```

VS Code, its extensions and its settings:

```bash
sudo apt remove --purge -y code
```

```bash
rm -r ~/.vscode ~/.config/Code
```

Project-side files (keeps the thesis sources):

```bash
rm -r /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/.vscode /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/thesis/.vscode /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/thesis/build
```

Check nothing is left:

```bash
dpkg -l | grep -E "texlive|latexmk|biber|^ii  code "
```

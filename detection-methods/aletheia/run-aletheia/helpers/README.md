# helpers

Small programs that start the authors' scripts **unchanged** and record what they do. Nothing in
`aletheia-original-code/` is edited; where the original needs a fix, it is done from here.

| File | What it does |
|---|---|
| `run-preprocessor.mjs` | starts the authors' preprocessor server (it still expects its old file name) |
| `alias-hook.mjs`, `alias-loader.mjs` | redirect a few imports of the original code to the files below, without touching it |
| `file-selector-capture.mjs` | runs the original file selection and records which files were chosen |
| `bun-serve-capture.mjs` | runs the original server code and saves each pseudo-bundle it builds |
| `compartments.mjs` | splits a bundle into its modules with the original code (compartments mode) |
| `transpile.mjs` | optional: applies the original swc step to the bundle too, as in the paper |
| `run_with_registry.py` | runs the original version fetcher with another npm registry address if needed |

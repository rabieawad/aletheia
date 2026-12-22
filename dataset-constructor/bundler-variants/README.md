# dataset-constructor/bundler-variants

Rebuilds every top-50 lab bundle's package with **other bundlers and settings**, to test whether a method depends
on how the code was bundled.

| File | What it does | Input | Output |
|---|---|---|---|
| `build_all.py` | for every lab bundle: installs its package with pnpm, then builds it once per variant | `dataset/top-50/bundles-bundler-variants/original-aletheia-lab-settings/` | `dataset/top-50/bundles-bundler-variants/<variant>/<id>.js` + `.js.map` |
| `tools/build.mjs` | builds one package with one variant (called by `build_all.py`) | a package folder | `bundle.js` + source map |
| `tools/package.json`, `pnpm-lock.yaml` | the exact bundler versions used | | |

Variants: `webpack-orig` (Aletheia's lab setting), `webpack-hoist`, `webpack-nomin`, `rollup-min`, `rollup-nomin`,
`esbuild-min`, `esbuild-nomin`, `webpack-aggressive`. Each is one file with a source map, browser target, every
module of the package included.

```bash
python dataset-constructor/bundler-variants/build_all.py --jobs 4 [--variants a,b] [--only id,id]
```

Resumable: a bundle that exists is not built again. Scratch files go to `work/top-50-bundlers-tmp/`.

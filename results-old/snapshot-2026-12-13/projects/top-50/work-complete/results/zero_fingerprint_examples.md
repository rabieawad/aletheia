# Pseudo-bundles of versions with zero fingerprints

Built here with Aletheia's ORIGINAL code: `fileSelector()` picks the files, then `readDirOrFile()` packs and swc-minifies them (`aletheia-preprocessor.mjs`, unchanged). dolospy fingerprints windows of k = 27 tokens, so a pseudo-bundle with fewer tokens gets no fingerprints at all.

## @types/react@16.8.10

- Files in the downloaded package: 1 (e.g. package.json)
- Selected by fileSelector: nothing (fallback)
- **Pseudo-bundle (11 chars):**

```js
module([]);
```

Why: Types-only package: it ships only `.d.ts` files. The original unpacking keeps only files ending in `js`/`json`, so only `package.json` is left. The file selection falls back to nothing, so the pseudo-bundle is empty.

## @algolia/requester-browser-xhr@5.65.1

- Files in the downloaded package: 3 (e.g. dist/requester.xhr.js, index.js, package.json)
- Selected by fileSelector: `dist/requester.xhr.js` (957 B)
- **Pseudo-bundle (28 chars):**

```js
module([function(_$__e){}]);
```

Why: The selected file is a 957-byte ES module whose functions are only reachable through `export {…}`. `rewriteImports()` removes the export, so swc's minifier (compress, `unused`) sees dead code and deletes all of it. The bundle is an empty function.

## @babel/runtime@7.5.4

- Files in the downloaded package: 144 (e.g. helpers/AsyncGenerator.js, helpers/AwaitValue.js, helpers/applyDecoratedDescriptor.js, helpers/arrayWithHoles.js, helpers/arrayWithoutHoles.js)
- Selected by fileSelector: `regenerator/index.js` (49 B)
- **Pseudo-bundle (73 chars):**

```js
module([function(_$__e){module.exports=require("regenerator-runtime")}]);
```

Why: The selected file is a one-line re-export to another package, `module.exports=require("regenerator-runtime")`: fewer than k = 27 tokens.

## mermaid@10.9.4

- Files in the downloaded package: 125 (e.g. dist/Tableau10-31042135.js, dist/Tableau10-558cc280.js, dist/arc-c792aff8.js, dist/arc-dd975067.js, dist/array-2ff2c7a6.js)
- Selected by fileSelector: `dist/mermaid.core.mjs` (298 B)
- **Pseudo-bundle (62 chars):**

```js
module([function(_$__e){require("./mermaid-ad1dc92f.js").N}]);
```

Why: The entry `dist/mermaid.core.mjs` only imports a chunk (`./mermaid-ad1dc92f.js`) and re-exports it. The chunk is not followed, so one `require(...)` is left: fewer than k = 27 tokens.

## @trendyol/baklava-icons@1.4.0

- Files in the downloaded package: 2 (e.g. index.js, package.json)
- Selected by fileSelector: `index.js` (10611 B)
- **Pseudo-bundle (28 chars):**

```js
module([function(_$__e){}]);
```

Why: A 10.6 KB ES module that is only `export const iconList = [...]`. With `export` removed the constant is unused, and swc deletes it. The bundle is an empty function.

## @scandit/web-datacapture-barcode@7.0.0

- Files in the downloaded package: 224 (e.g. build/js/Barcode.js, build/js/BarcodeBatch.js, build/js/BarcodeBatchAdvancedOverlay.js, build/js/BarcodeBatchBasicOverlay.js, build/js/BarcodeBatchSession.js)
- Selected by fileSelector: `build/js/index.js` (3009 B)
- **Pseudo-bundle (28 chars):**

```js
module([function(_$__e){}]);
```

Why: The entry file is only re-exports (`export { a as SparkScanView } from './chunks/…'`). `rewriteImports()` removes them, and the chunk files are not followed. The bundle is an empty function, although the package has 224 files.

## lit-html@0.2.0

- Files in the downloaded package: 2 (e.g. package.json, tsconfig.json)
- Selected by fileSelector: nothing (fallback)
- **Pseudo-bundle (11 chars):**

```js
module([]);
```

Why: This early version was published as TypeScript sources (`.ts`) only, so no JavaScript is unpacked. The bundle is empty.

## add-to-calendar-button@1.4.0

- Files in the downloaded package: 2 (e.g. npm_dist/atcb_npm.js, package.json)
- Selected by fileSelector: `npm_dist/atcb_npm.js` (31574 B)
- **Pseudo-bundle (28 chars):**

```js
module([function(_$__e){}]);
```

Why: A 31 KB ES module (`npm_dist/atcb_npm.js`) whose code is only reachable through exports. With the exports removed, swc eliminates everything as dead code. The bundle is an empty function.

## zod@1.0.1

- Files in the downloaded package: 2 (e.g. package.json, tsconfig.json)
- Selected by fileSelector: nothing (fallback)
- **Pseudo-bundle (11 chars):**

```js
module([]);
```

Why: `main` points to `index.ts`: TypeScript only, so no JavaScript is unpacked. The bundle is empty.

## dayjs@1.0.0

- Files in the downloaded package: 1 (e.g. package.json)
- Selected by fileSelector: nothing (fallback)
- **Pseudo-bundle (11 chars):**

```js
module([]);
```

Why: The tarball has no JavaScript at all, only `package.json`. The bundle is empty.

## Summary

| Cause | Examples |
|---|---|
| No JavaScript in the npm package: types-only, TypeScript sources, or empty | @types/react, lit-html 0.2.0, zod 1.0.1, dayjs 1.0.0 |
| ES-module code deleted as dead code: `rewriteImports()` strips `export`, then swc's minifier removes the now-unused code | @algolia/requester-browser-xhr, @trendyol/baklava-icons, add-to-calendar-button |
| Entry file only re-exports chunks, which are not followed | @scandit/web-datacapture-barcode, mermaid 10.9.4 |
| Entry is a one-line re-export to another package | @babel/runtime 7.5.4 |

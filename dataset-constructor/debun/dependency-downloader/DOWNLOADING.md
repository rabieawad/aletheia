# How the DEBUN library versions were downloaded

To detect the version of a library on a website, every method needs a database with **every released version** of
that library. For DEBUN these are the 26 libraries of the clean ground truth (jQuery, React, core-js, lodash, ...). This
folder builds that collection. Its only input is the list of libraries; everything else is looked up on the web.

## The idea in one paragraph

npm is the main source, because Aletheia itself reads npm packages. But npm does not have every release: some old
versions were only ever published on the cdnjs CDN, and some only exist as release tags in the library's GitHub
repository. So the versions come from three places, in a fixed order of preference: **npm first, then cdnjs for what
npm lacks, then GitHub for what neither has.** A version is downloaded from exactly one source.

## Step by step

**1. Which libraries.** The libraries of `ground-truth-clean.csv` (26), each with its npm package name
(`npm-mapping.json`, e.g. `lodash.js` → `lodash`).

**2. Which versions exist where** (`plan_downloads.py`, `version_sources.py`). For each library:
- npm: every version the npm registry lists;
- cdnjs: every version the cdnjs API lists;
- GitHub: every release tag of the library's repository (`github-repos.csv`), read with `git ls-remote --tags`
  (no API, no token). A tag becomes a version by dropping prefixes such as `v`, `release-` or the library name.

Only plain versions count: numbers separated by dots (`3.6.0`, `1.7`). Pre-releases (`3.0.0-beta.1`) are left out,
as Aletheia's own version fetcher does. To compare sources, a version is written as x.y.z: `1.7` = `1.7.0`, and
three.js revision `148` = `0.148.0` (npm's name for it).

**3. Plan.** Every version gets exactly one source:

| Where the version exists | Downloaded from |
|---|---|
| on npm | npm |
| not on npm, on cdnjs | cdnjs |
| on neither, only as a GitHub tag | GitHub |

One exception: npm's `modernizr` package is the Modernizr build tool, not the library, so all Modernizr versions come
from cdnjs. Result: `plans/npm-plan.json`, `plans/cdn-plan.json`, and `plans/version-sources.csv` (every version, where
it exists, its name in each source, and what happened to it).

**4. Download.**
- **npm** (`download_npm.py`): each version's package from the npm registry, checked against the registry's hash;
  only `.js` and `.json` files are kept, as Aletheia does.
- **cdnjs** (`download_cdn.py`): the version's file list from the cdnjs API, then every `.js` / `.mjs` / `.cjs` file.
- **GitHub** (`download_github.py`): the source archive of the release tag; only `.js` and `.json` files are kept.
  No build is run, so a tag holds whatever the repository had committed at that release.

All three are resumable (a version already downloaded is skipped) and record a hash of every file.

**5. Repair.** Two kinds of npm version did not survive step 4 (`bridge/select_repair.py`): backbone 0.3.1–0.3.3,
whose package uses an unusual top folder (re-unpacked), and vue 0.8.6, whose npm package is gone (taken from cdnjs).

**6. Choose the files to fingerprint.** A version folder holds many files (sources, builds, tests). Aletheia's own
`fileSelector()` chooses them for npm versions, by following `package.json`. For the other sources it cannot run (cdnjs
has no `package.json`) or chooses badly, so the agent (Claude) set rules, applied by scripts:
- **npm:** Aletheia's original `fileSelector()`, unchanged.
- **cdnjs** (`bridge/select_cdn.py`): the library's main browser build, the first of a fixed list of file names
  (e.g. `jquery.js`, then `jquery.min.js`). Two versions are picked by hand (three.js r41, Modernizr 1.7).
- **GitHub** (`bridge/select_github.py`): Aletheia's `fileSelector()` where it was checked to pick the library itself;
  otherwise the committed build file; otherwise the library's source files. Tags with no library code are skipped.

Result: `plans/selection-*.json`, the input of the indexing (`index_debun_npm.py`, `index_debun_custom.py`).

## What came out (12 December 2026)

| Source | Planned | Downloaded | Not usable |
|---|---|---|---|
| npm (25 packages) | 2,537 | 2,533 | vue 0.8.6 (package gone), backbone 0.3.1–0.3.3 (unpacking): repaired in step 5 |
| cdnjs (versions npm lacks) | 269 | 256 | 13 Modernizr versions: cdnjs has no JavaScript file for them |
| GitHub (tags only) | 207 | 207 | 6 tags without library code (React DevTools tag, CSS-only Bootstrap releases) |

All versions of the 26 libraries: 3,011. In the final DEBUN index: 2,989.

## Checked

Recreated on 22 December 2026 with the same scripts (`plans-recreated/COMPARISON.md`): the file selections, the GitHub
plan and the npm package list are identical; the npm and cdnjs plans differ only by 4 versions released since.

## Run it

```bash
python dataset-constructor/debun/dependency-downloader/plan_downloads.py
python dataset-constructor/debun/dependency-downloader/download_npm.py
python dataset-constructor/debun/dependency-downloader/download_cdn.py
python dataset-constructor/debun/dependency-downloader/version_sources.py
python dataset-constructor/debun/dependency-downloader/download_github.py
python dataset-constructor/debun/dependency-downloader/bridge/select_cdn.py
node dataset-constructor/debun/dependency-downloader/bridge/probe_selector.mjs <github files> <probe.json>
python dataset-constructor/debun/dependency-downloader/bridge/select_github.py <probe.json>
python dataset-constructor/debun/dependency-downloader/bridge/select_repair.py
```

The scripts still name the earlier results folder `results/debun` for `npm-mapping.json` and the run folders (now in
`results-old/debun/`); this has to be adjusted before a full rerun.

# dataset-constructor/debun

Turns **DEBUN** (real websites, Zenodo record 16992345) into a version-detection dataset: which library versions
each website file contains, the files themselves, and every version of those libraries to search in.

| Step | Folder / file | What it does |
|---|---|---|
| 1 | `download_zenodo.sh` | downloads DEBUN-Data into `dataset/debun/zenodo/download/` and checks the MD5 sums |
| 2 | `bundles-from-websites-extraction/` | the ground truth from DEBUN's notes, and the website files it names |
| 3 | `dependency-downloader/` | every version of the ground truth's libraries, from npm, cdnjs and GitHub, and which files of each to fingerprint |
| 4 | `units-builder/` | the functions of every version, all sources together |
| - | `agentic-indexing/` | an experiment: file picks made by hand (by Claude) per version, and the units of that database |

Between steps 3 and 4 the versions are indexed by Aletheia
(`detection-methods/aletheia/run-aletheia/index-builders/index_debun_npm.py`, `index_debun_custom.py`).
Each folder has its own README.

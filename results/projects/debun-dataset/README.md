# debun-dataset

The dataset of the DEBUN study, downloaded as is (archives not extracted, nothing processed yet).

- Paper: S. Kim, S. Park, J. Park, "Debun: Detecting Bundled JavaScript Libraries on Web using Property-Order
  Graphs", ASE 2025.
- Data: Zenodo record 16992345, "DEBUN-Data", licence CC-BY-4.0 — https://zenodo.org/records/16992345
- Code (not downloaded): https://github.com/ku-plrg/debun-ase25 (archived artifact). The ground truth of the website
  evaluation, `src/ground/ground-truth.csv`, is in that repository, not on Zenodo.
- Downloaded: 2026-12-12, with `./download.sh` (resumable; checks the MD5 sums Zenodo publishes; log in `download.log`).

| File | Size | Content (per the artifact README) |
|---|---|---|
| cdn-libs.tar.gz | 6.46 GB | library files taken from the CDN, all versions (DEBUN's library database source, `data/cdn`) |
| website-crawled-code.tar.gz | 0.30 GB | JavaScript crawled from the evaluated websites (RQ3) |
| website-all-hashes.tar.gz | 0.03 GB | fingerprints of the websites (RQ1/RQ2, top-100 sites, snapshot 2025-02-27) |
| rq3-original.tar.gz | 0.03 GB | RQ3 ablation: original builds |
| rq3-swc.tar.gz | 0.02 GB | RQ3 ablation: swc-minified builds |
| rq3-terser.tar.gz | 0.02 GB | RQ3 ablation: terser-minified builds |
| debun-hashes.tar.gz | 0.01 GB | DEBUN's library fingerprint database |
| ground-truth-evidence.tar.gz | < 0.01 GB | evidence for the ground truth |

`download/files.tsv` lists name, size, checksum and URL; `download/zenodo-record.json` is the record's metadata.

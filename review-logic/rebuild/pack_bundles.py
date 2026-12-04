"""REBUILT — packs lab bundles into the dataset format the authors' drivers read.

The lab notebook runs
    python pack_bundles.py --v2 -i <bundles dir> -o lab-bundles-one-for-each.bson -m lab-bundles-meta.csv \
                           -s lab-bundles-object-storage.tar
but the published pack_bundles.py has no --v2 or -s option and writes an older format, which the drivers reject
("Unsupported V1 document"). This file writes the format of the authors' crawl ("V2"), so the lab bundles go
through exactly the same drivers, server and notebooks as the real-world bundles:

  - <output>.bson: one document per lab bundle, like a crawled domain:
        {"domain": "lab.generated/<metadata row>", "time": <now>,
         "meta": [{"type": "js", "url", "status": 200, "source": <sha1>, "sourceMapUrl", "sourceMap": <sha1>}]}
  - <storage>.tar: every file lzma-compressed and named by the sha1 of its content, as the ORIGINAL crawler
    stores objects (crawler/separating-collector + crawler/object-storage).

The domain name and file grouping are taken from the published pack_bundles.py.
Nothing here changes a bundle; it only repackages the output of the ORIGINAL generate_bundles.py.
"""
import argparse
import csv
import datetime
import hashlib
import io
import lzma
import os
import tarfile

import bson

parser = argparse.ArgumentParser()
parser.add_argument("--v2", action="store_true", help="accepted for the notebook's command; V2 is the only format")
parser.add_argument("-i", "--input", required=True, help="output folder of generate_bundles.py")
parser.add_argument("-m", "--metafile", required=True, help="lab-bundles-meta.csv of generate_bundles.py")
parser.add_argument("-o", "--output", required=True, help="dataset file (.bson)")
parser.add_argument("-s", "--object-storage", required=True, help="object storage (.tar)")
args = parser.parse_args()

with open(args.metafile) as f:
    meta = list(csv.reader(f))

stored = set()
with open(args.output, "wb") as out, tarfile.open(args.object_storage, "w") as storage:

    def store(content: bytes) -> str:
        key = hashlib.sha1(content).hexdigest()
        if key not in stored:
            stored.add(key)
            data = lzma.compress(content)
            info = tarfile.TarInfo(key)
            info.size = len(data)
            storage.addfile(info, io.BytesIO(data))
        return key

    for name in sorted(os.listdir(args.input)):
        if not (name.startswith("bundle-") and name.endswith(".js")):
            continue
        with open(os.path.join(args.input, name), "rb") as f:
            source = f.read()
        if not source:
            continue  # empty placeholder: generate_bundles.py could not bundle this package
        map_path = os.path.join(args.input, name + ".map")
        source_map = open(map_path, "rb").read() if os.path.exists(map_path) else None

        num = int(name.split(".")[0].split("-")[-1], 10)
        out.write(bson.encode({
            "domain": f"lab.generated/{meta[num]}",
            "time": datetime.datetime.now(),
            "meta": [{
                "type": "js",
                "url": f"local://{name}",
                "status": 200,
                "source": store(source),
                "sourceMapUrl": f"local://{name}.map" if source_map else None,
                "sourceMap": store(source_map) if source_map else None,
            }],
        }))

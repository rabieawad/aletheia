#!/bin/bash
# Downloads DEBUN-Data (Zenodo record 16992345, CC-BY-4.0) into download/, resumable, then checks the MD5 sums.
# Target: dataset/debun/zenodo/download/ (files.tsv there lists the files, sizes, checksums and URLs).
mkdir -p "$(dirname "$0")/../../dataset/debun/zenodo/download" && cd "$(dirname "$0")/../../dataset/debun/zenodo/download" || exit 1
while IFS=$'\t' read -r name size checksum url; do
  for try in 1 2 3 4 5; do
    have=$(stat -c %s "$name" 2>/dev/null || echo 0)
    [ "$have" = "$size" ] && break
    echo "$(date '+%F %T') downloading $name (try $try, have $have of $size bytes)"
    curl -sS -L -C - --retry 5 --retry-delay 10 -o "$name" "$url"
  done
  sum=$(md5sum "$name" | cut -d' ' -f1)
  if [ "md5:$sum" = "$checksum" ]; then echo "$(date '+%F %T') OK $name"; else echo "$(date '+%F %T') CHECKSUM MISMATCH $name ($sum vs $checksum)"; fi
done < files.tsv
echo "$(date '+%F %T') done"

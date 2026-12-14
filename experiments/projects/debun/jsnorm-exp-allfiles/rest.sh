set -e
cd /media/rabie/f8a06fed-91e0-47fb-93be-eac5d3ab36fc/aletheia/projects/debun/jsnorm-exp-allfiles
export PATH=../../../.deps/node/bin:$PATH
echo '["underscore","vue"]' > packages-rest.json
nice node --max-old-space-size=8000 --stack-size=20000 ../../top-50-allfiles/extract_all.mjs --mirror mirror --out units --packages packages-rest.json --versions versions.json >> extract.log 2>&1
nice node --max-old-space-size=8000 --stack-size=20000 extract_three.mjs mirror units versions.json >> extract.log 2>&1
tail -3 extract.log
bash after_extract.sh

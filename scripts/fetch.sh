#!/bin/sh
# Download the Retraction Watch database (Crossref, about 70 MB, updated every working day) into raw/ (not committed).
set -e
cd "$(dirname "$0")/.."
mkdir -p raw
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv -o raw/retraction_watch.csv
curl -fsSL -A "$ua" https://gitlab.com/crossref/retraction-watch-data/-/raw/main/README.md -o archive/crossref-readme.md
head -1 raw/retraction_watch.csv | grep -q '^Record ID,Title,Subject,' || { echo "unexpected file" >&2; exit 1; }

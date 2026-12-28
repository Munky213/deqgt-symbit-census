#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.py *.sha256 fetch.sh "$work/"
if [ "$#" -eq 1 ]; then
    cp "$1"/*.html "$work/"
else
    (cd "$work" && sh fetch.sh)
fi
cd "$work"
sha256sum -c sources.sha256
unset PYTHONOPTIMIZE
python3 build_calendar.py
sha256sum -c calendar.sha256
python3 replay_catalog.py
sha256sum -c pairs.sha256
python3 sensitivity.py
cut -f1,8 pairs.tsv > residuals.tsv
sha256sum -c residuals.sha256

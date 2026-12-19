#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
origin="$PWD"
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
mkdir "$tmp/src"
cp ../Wanfo_A04_R02.blend "$tmp"/
cp -r ../refs "$tmp"/
cp R01*.json stock.json stock_check.json *.py viewer.tpl "$tmp"/src/
cd "$tmp/src"
python measure.py
python north.py
python shape19.py
python assemble.py pilot
python order.py pilot.json
python verify.py pilot
python assemble.py full
cmp stock.json "$origin/stock.json"
python order.py stock.json
python verify.py stock
python variants.py
blender -b ../Wanfo_A04_R02.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check
cmp reopen.json "$origin/reopen.json"
python order.py reopen.json
python verify.py reopen
python match.py
python seating.py
python outline.py
python viewer.py
python export.py
for x in north_dou contacts parts delta_contacts; do cmp "../$x.csv" "$origin/../$x.csv";done
for f in pilot_verified.json stock_verified.json pilot_excluded.json seating.json north_check.json measurements.json delta.json return_profile.json countertests.json reopen_verified.json projections.json outline_check.json; do cmp "$f" "$origin/$f";done
cmp ../Wanfo_A04_R02_View.html "$origin/../Wanfo_A04_R02_View.html"
echo "R02_RETEST_PASS"

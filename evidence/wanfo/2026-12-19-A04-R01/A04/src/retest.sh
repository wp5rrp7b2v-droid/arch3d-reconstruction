#!/bin/bash
set -eu
cd "$(dirname "$0")"
fromdir="$PWD"
dir="$(mktemp -d)"
trap 'rm -rf -- "$dir"' EXIT
mkdir "$dir/src"
cp ../Wanfo_A04.blend "$dir"/
cp -r ../refs "$dir"/
cp stock.json stock_check.json A03.json order.py open_render.py check.py drawings.py pick.json outline.py "$dir"/src/
cd "$dir/src"
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
blender -b ../Wanfo_A04.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check
cmp reopen.json "$fromdir/reopen.json"
python order.py reopen.json
python check.py reopen
python drawings.py
python outline.py
for f in reopen_verified.json drawing_check.json outline_check.json; do cmp "$f" "$fromdir/$f"; done
echo "A04 readback, contact graph, west and east purlin positions and side silhouette reproduced."

#!/bin/bash
# In a separate temporary tree, read the actual Blender file afresh and compare every triangle.
set -eu
cd "$(dirname "$0")"
fromdir="$PWD"
dir="$(mktemp -d)"
trap 'rm -rf -- "$dir"' EXIT
mkdir "$dir/src"
cp ../Wanfo_A03.blend "$dir"/
cp -r ../refs "$dir"/
cp stock.json stock_check.json A02.json order.py open_render.py verify.py drawings.py "$dir"/src/
cd "$dir/src"
export OPENBLAS_NUM_THREADS=1
blender -b ../Wanfo_A03.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check
cmp reopen.json "$fromdir/reopen.json"
python order.py reopen.json
python verify.py
python drawings.py
cmp verified.json "$fromdir/verified.json"
echo "Readback, contacts, paths and key dimensions reproduced."

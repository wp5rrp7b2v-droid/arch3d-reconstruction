#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
blender -b -t 8 -noaudio --factory-startup --python-exit-code 1 -P atelier.py
blender -b ../Wanfo_A04_R02.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check
python order.py reopen.json
python verify.py reopen
python outline.py

#!/bin/bash
# From a freshly extracted copy, in src. Only derived files in the copy are regenerated.
set -eu
python verify.py
python restore_refs.py
blender -b ../Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check
python order.py reopen.json > recheck.log
python trace.py > trace.log
python compare.py > comparison.log
python shoulder.py
python trials.py > trials.log
blender -b ../Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P calibration_check.py
python viewer.py
python verify.py

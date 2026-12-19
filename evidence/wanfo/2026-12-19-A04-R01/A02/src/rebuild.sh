#!/bin/bash
# Replay on a local working copy. Overwrites derived files in that copy.
set -eu
unset WANFO_TRIAL WANFO_OLD_SHOULDER
python restore_refs.py
bash build.sh
cp Wanfo_A02.blend ../Wanfo_A02.blend
python compare.py
python shoulder.py
python trials.py
blender -b Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P calibration_check.py
bash renders.sh
bash baseline_render.sh
bash explode.sh
python viewer.py
python report.py
python verify.py

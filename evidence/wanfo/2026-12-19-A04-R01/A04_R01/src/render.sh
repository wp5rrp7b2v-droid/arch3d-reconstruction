#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p ../renders
export OIDN_PY="$(command -v python)"
python geometry.py
blender -b ../Wanfo_A04_R01.blend -t 8 -noaudio --python-exit-code 1 -P views.py -- "$@"

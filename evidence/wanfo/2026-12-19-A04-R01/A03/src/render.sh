#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p ../renders
export OIDN_PY="$(which python)"
blender -b ../Wanfo_A03.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- "$@"

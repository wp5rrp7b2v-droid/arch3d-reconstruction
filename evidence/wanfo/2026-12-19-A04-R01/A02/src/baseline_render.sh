set -eu
mkdir -p ../renders
export OIDN_PY="$(which python)"
blender -b Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P baseline_render.py -- 07:../renders/A01Matched:1357:780:52

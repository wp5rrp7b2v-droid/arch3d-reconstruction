set -eu
mkdir -p ../renders
export OIDN_PY="$(which python)"
blender -b Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P exploded.py -- 10:../renders/Exploded:1000:1400:32

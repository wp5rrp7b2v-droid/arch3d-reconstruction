set -e
export OIDN_PY="$(which python)"
blender -b Wanfo_A01.blend -t 8 -noaudio --python-exit-code 1 -P exploded.py -- 07:Exploded:1000:1400:36

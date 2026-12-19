set -eu
mkdir -p ../renders
export OIDN_PY="$(which python)"
blender -b Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- 07:../renders/Matched:1357:780:52 01:../Wanfo_A02:1888:1600:44 08:../renders/Assembly:1320:1000:36 03:../renders/Side:1296:1200:32 02:../renders/Front:1100:1100:32 09:../renders/Upper:1180:1000:30

set -e
export OIDN_PY="$(which python)"
blender -b Wanfo_A01.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check 01:Wanfo_A01:1888:1600:52 03:Side:1296:1200:36 06:Joint:1320:1000:40 05:Detail:1360:1000:40 02:Front:1100:1100:32 04:Rear:1180:1000:32
python order.py reopen.json

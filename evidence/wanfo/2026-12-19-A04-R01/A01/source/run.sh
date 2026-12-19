set -e
blender -b -t 8 -noaudio --factory-startup --python-exit-code 1 -P atelier.py >build.log 2>&1 || { tail -30 build.log; exit 1; }
blender -b Wanfo_A01.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check "$@" >render.log 2>&1 || { tail -30 render.log; exit 1; }
tail -8 render.log

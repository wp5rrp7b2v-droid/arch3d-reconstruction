set -eu
python trace.py >trace.log
python prepare.py
python order.py stock.json >preflight.log
python camera.py >pose.log
blender -b -t 8 -noaudio --factory-startup --python-exit-code 1 -P atelier.py >build.log 2>&1
blender -b Wanfo_A02.blend -t 8 -noaudio --python-exit-code 1 -P open_render.py -- check >read.log 2>&1
python order.py reopen.json >recheck.log
python - <<'PY'
import json
for f in ['stock_check','reopen_check']:
 J=json.load(open(f+'.json'));print(f,J['objects'],J['requested'],J['missing'],J['contact_count_ge100'],J['blocked'],J['vol_mm3'])
 assert not J['missing'] and not J['blocked'] and J['reachable']==J['objects']==70 and J['requested']==121
PY

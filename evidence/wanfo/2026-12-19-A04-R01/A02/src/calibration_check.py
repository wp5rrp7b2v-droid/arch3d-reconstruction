"""Verify the independently fitted camera after opening the saved Blender file."""
import bpy,json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
scene=bpy.context.scene
scene.camera=cam=next(o for o in scene.objects if o.type=='CAMERA' and o.name.startswith('07'))
w,h=1357,780
scene.render.resolution_x=w;scene.render.resolution_y=h;scene.render.resolution_percentage=100
bpy.context.view_layer.update()
marks=json.load(open('camera.json'))['marks'];r=json.load(open('trials.json'))['camera']
samples=[(p[0],p[1],b['pred'])for p,b in zip(marks,r['fit_landmarks'])]
samples.extend((u['part'],u['feature'],u['pred'])for u in r['A02']['other_landmarks'])
log=[]
for k,p,v in samples:
 q=world_to_camera_view(scene,cam,Vector(p));x=q.x*w;y=(1-q.y)*h
 e=((v[0]-x)**2+(v[1]-y)**2)**.5
 log.append(dict(key=k,Blender_xy=[x,y],projection_xy=v,discrepancy_px=e))
assert max(row['discrepancy_px']for row in log)<.01
print(max(row['discrepancy_px']for row in log))
Path('projection_check.json').write_text(json.dumps(log,ensure_ascii=False,indent=1))

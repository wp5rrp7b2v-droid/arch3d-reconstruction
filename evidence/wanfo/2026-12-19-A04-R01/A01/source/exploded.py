"""Open the saved scene and separate the first six bodies vertically only. No scene file is saved."""
import bpy,sys,json
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
keep={'P01':0,'P02':23,'P03':39,'D00':60,'G01':98,'H01':150}
ob={o['ID']:o for o in s.objects if o.type=='MESH'}
for k,o in ob.items():
 o.hide_render=k not in keep
 if k in keep:o.location.z+=keep[k]
bpy.context.view_layer.update()
c=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('06'))
c.name='07  拆看'
v=Vector((.69,-1,.57)).normalized()
r=(-v).to_track_quat('-Z','Y');c.rotation_euler=r.to_euler()
pts=[r.inverted()@(ob[k].matrix_world@p.co) for k in keep for p in ob[k].data.vertices]
lo=Vector([min(p[j]for p in pts)for j in range(3)])
hi=Vector([max(p[j]for p in pts)for j in range(3)])
ctr=(lo+hi)/2
c.location=(r@ctr)+v*770
c.data.ortho_scale=max((hi-lo).x*1.4,(hi-lo).y)*1.095
c.data.sensor_fit='AUTO'
exec(Path('open_render.py').read_text().replace("for k,o in ob.items():o.hide_render=idx=='06' and o['序号']>18",""),{})

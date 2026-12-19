"""Substitute A01 triangles in memory only. Share lighting, shader setup, object names and camera with A02."""
from math import radians
from pathlib import Path
import bpy,json
s=bpy.context.scene
o={v['ID']:v for v in s.objects if v.type=='MESH'}
for k,row in json.loads(Path('baseline.json').read_text()).items():
 obj=o[k];vs=row['v'];fs=row['f']
 center=tuple(round((max(t[j] for t in vs)+min(t[j] for t in vs))*.5) for j in range(3))
 mesh=bpy.data.meshes.new(k+' | baseline')
 mesh.from_pydata([tuple(x[j]-center[j] for j in range(3))for x in vs],[],fs)
 if mesh.validate(verbose=True):raise RuntimeError('invalid '+k)
 mesh.update();mesh.set_sharp_from_angle(angle=radians(26))
 for pol in mesh.polygons:pol.use_smooth=True
 for mat in obj.data.materials:mesh.materials.append(mat)
 if row['paint'] in ('gong','hua','ang','beam'):
  for p in mesh.polygons:
   if p.normal.z<-.25 and (row['paint']=='gong' or (row['paint']=='hua' and k.startswith('H')) or (row['paint']=='ang' and p.center.y+center[1]<-72)):
    p.material_index=1
 obj.location=center;obj.data=mesh
bpy.context.view_layer.update()
exec(Path('open_render.py').read_text(),{})

import bpy,sys,json,os,subprocess,numpy as np
from pathlib import Path
from mathutils import Vector
from math import radians
s=bpy.context.scene
if bpy.context.window:bpy.context.window.view_layer=s.view_layers[0]
s.view_layers[0].update()
bpy.context.view_layer.update()
args=sys.argv[sys.argv.index('--')+1:]
model=json.loads(Path('display.json').read_text())
ob={o['ID']:o for o in s.objects if o.type=='MESH'}
palette={'jade':['0d3938','156f69','4f9d8d'],'gold':['75401d','bc7641','db9d54']}
def rgb(h):return tuple(pow((v/255+.055)/1.055,2.4) for v in bytes.fromhex(h))+(1,)
def stain(src,kind):
 m=src.copy()
 for n in m.node_tree.nodes:
  if n.type=='VALTORGB':
   for e,h in zip(n.color_ramp.elements,palette[kind]):e.color=rgb(h)
 return m
green=stain(ob['NI_D5C'].data.materials[0],'jade')
warm=stain(ob['X_NF06'].data.materials[0],'gold')
mats={k:list(o.data.materials)for k,o in ob.items() if k in model['assembly']}
def view(typ,name,pos,spread,W,H,samples,ratio):
 placed=[]
 for k,o in ob.items():
  row=model[typ].get(k);o.hide_render=not row
  if not row:continue
  mesh=bpy.data.meshes.new(k+'_view')
  vs=[(x,y,z+row['lift']*spread)for x,y,z in row['v']]
  placed+=vs
  mesh.from_pydata(vs,[],row['f']);mesh.update();mesh.set_sharp_from_angle(angle=radians(26))
  o.data=mesh;o.location=(0,0,0)
  for m in mats[k]:mesh.materials.append(m)
  if row['new']:mesh.materials[0]=green
  if row['rail']:mesh.materials[0]=warm
  for f in mesh.polygons:
   f.use_smooth=True
   if len(mats[k])>1 and f.normal.z<-.25 and k in ['NI_L','NI_G','NI_H1','NI_H2']:f.material_index=1
 # Orthographic framing from actual vertices, including exploded translations.
 b=Vector(pos).normalized();Q=(-b).to_track_quat('-Z','Y');coords=np.array([tuple(Q.inverted()@Vector(v)) for v in placed]);sz=coords.max(0)-coords.min(0);center=Vector((coords.max(0)+coords.min(0))*.5)
 cam=s.camera;cam.rotation_euler=Q.to_euler();cam.location=Q@center+b*560;cam.data.ortho_scale=max(sz[0],sz[1]*W/H)*ratio*max(1,H/W)
 s.render.resolution_x=W;s.render.resolution_y=H;s.cycles.samples=samples
 s.view_settings.exposure=.25
 s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.filepath=str(Path('stage.exr').resolve())
 bpy.ops.render.render(write_still=True)
 img=bpy.data.images.load(s.render.filepath,check_existing=False)
 ww,hh=img.size;buf=np.empty((hh,ww,4),np.float32);img.pixels.foreach_get(buf.ravel())
 np.save('raw.npy',buf);subprocess.run([os.environ['OIDN_PY'],'clean.py'],check=True)
 buf[:,:,:3]=np.load('smooth.npy');img.pixels.foreach_set(buf.ravel());img.update()
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
 img.save_render(str(Path('../renders/'+name+'.png').resolve()),scene=s);bpy.data.images.remove(img)
 for fn in ('stage.exr','raw.npy','smooth.npy'):Path(fn).unlink(missing_ok=True)
for entry in args:
 name,w,h,n=entry.split(':')
 kind,d,sp,z={'Exploded':('stack',(.30,-1,-.31),9.8,1.11),'Stack':('stack',(.36,-1,.27),0,1.095),'All':('assembly',(.68,-1,-.34),0,1.08),'Study':('plate',(.55,-1,-.32),0,1.105),'Face':('plate',(0,-1,0),0,1.09),'Before':('previous',(0,-1,0),0,1.09),'Inner':('assembly',(-.48,1,-.30),0,1.08)}[name]
 view(kind,name,d,sp,int(w),int(h),int(n),z)

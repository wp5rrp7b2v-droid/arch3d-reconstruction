"""Views of the reopened bay, including the full-length northern members. All edits are display only."""
import bpy,os,sys,subprocess,numpy as np
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
if bpy.context.window:bpy.context.window.view_layer=s.view_layers[0]
s.view_layers[0].update()
D={o['ID']:o for o in s.objects if o.type=='MESH'}
assert len(D)==727
hi={'NI_D4LW','NI_D4LE','NI_D5W','NI_D5E'}
def rgb(h):return tuple(pow((v/255+.055)/1.055,2.4)for v in bytes.fromhex(h))+(1,)
m=D['NI_D5C'].data.materials[0].copy()
for n in m.node_tree.nodes:
 if n.type=='VALTORGB':
  for e,h in zip(n.color_ramp.elements,['0d3938','156f69','4f9d8d']):e.color=rgb(h)
for k in hi:D[k].data.materials[0]=m
def render(n,w,h,samp,pos=None,target=None,width=0,clip=0):
 cam=next(x for x in s.objects if x.type=='CAMERA'and x.name.startswith('13'))
 if pos:
  v=Vector(pos).normalized()
  cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
  cam.location=Vector(target)+v*1300
  cam.data.ortho_scale=width
  cam.data.clip_end=clip or 5000
 s.camera=cam
 s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=samp
 s.view_settings.exposure=.55
 s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32'
 s.render.filepath=str(Path('context.exr').resolve())
 bpy.ops.render.render(write_still=True)
 img=bpy.data.images.load(s.render.filepath,check_existing=False)
 buf=np.empty((h,w,4),np.float32);img.pixels.foreach_get(buf.ravel())
 np.save('raw.npy',buf);subprocess.run([os.environ['OIDN_PY'],'clean.py'],check=True)
 buf[:,:,:3]=np.load('smooth.npy');img.pixels.foreach_set(buf.ravel());img.update()
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
 img.save_render(str(Path('../renders/'+n+'.png').resolve()),scene=s);bpy.data.images.remove(img)
 for f in ('context.exr','raw.npy','smooth.npy'):Path(f).unlink(missing_ok=True)
if '--' in sys.argv and len(sys.argv)>sys.argv.index('--')+1:
 items=sys.argv[sys.argv.index('--')+1:]
else:items=['North','Hall','Reveal']
if 'North'in items:render('North',1920,904,18,(0,1,-.26),(0,700,69),431)
if 'Hall'in items:
 # Fit all objects to an orthographic view from the north-west.
 a=Vector((-.66,1,.44)).normalized()
 q=(-a).to_track_quat('-Z','Y')
 p=np.array([tuple(q.inverted()@(o.matrix_world@Vector(v))) for o in D.values() for v in o.bound_box])
 size=np.ptp(p,0);cen=q@Vector((p.max(0)+p.min(0))*.5)
 render('Hall',1600,1180,14,tuple(a),tuple(cen),max(size[0],size[1]*1600/1180)*1.03)
if 'Reveal' in items:
 # Same camera, isolated for review. Keep the same viewing angle and all other parts.
 for k,o in D.items():
  if k in ('X_NT02','X_NF07','X_NF04','NI_D4A') or k.startswith(('NR','NE','NS','NW')):o.hide_render=True
 render('Reveal',1920,904,20,(0,1,-.26),(0,700,69),431)

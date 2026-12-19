import bpy,json,sys
from pathlib import Path
s=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:]
if bpy.context.window:bpy.context.window.view_layer=s.view_layers[0]
s.view_layers[0].update()
bpy.context.view_layer.update()
ob={o['ID']:o for o in s.objects if o.type=='MESH'}
if 'check' in args:
 orig=json.loads(Path('stock.json').read_text())
 assert set(orig)==set(ob) and len(ob)==727
 north_ids={k for k in ob if k.startswith('NI_')} | {'X_NF%02d'%j for j in range(1,9)} | {'X_NP02'}
 assert len(north_ids)==40
 assert {o['ID'] for o in s.view_layers[1].objects if o.type=='MESH'}==north_ids
 assert {o['ID'] for o in s.view_layers[0].objects if o.type=='MESH'}==set(orig)
 assert {k for k,o in ob.items() if 'R02' in o}=={'NI_D4LW','NI_D4LE','NI_D5W','NI_D5E','X_NF03','X_NF06','X_NF08'}
 print('BLENDER_LAYER_CHECK_PASS',len(ob),len(north_ids))
 for k,o in ob.items():
    assert len(o.modifiers)==0 and all(len(p.vertices)==3 for p in o.data.polygons)
    orig[k]['v']=[list(o.matrix_world@v.co)for v in o.data.vertices]
    orig[k]['f']=[list(p.vertices)for p in o.data.polygons]
 original_input=json.loads(Path('stock.json').read_text())
 for key in orig:
    assert max(abs(v-w)for a,b in zip(orig[key]["v"],original_input[key]["v"])for v,w in zip(a,b))<.003/15.3,key
 Path('reopen.json').write_text(json.dumps(orig,ensure_ascii=False))
for a in args:
 if a=='check':continue
 idx,out,w,h,smp=a.split(':')
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(idx))
 parts=json.loads(Path('stock.json').read_text())
 for k,o in ob.items():
  t=parts[k]['tier']
  if idx in ('06','07','08'):o.hide_render=t>=15
  elif idx in ('02','05'):o.hide_render=t>8 or k.startswith(('NI_','X_N','E_N','W_N'))
  elif idx in ('03','04','09'):o.hide_render=not (k.startswith('I_') or k in ['X_F01','X_F05','X_F02','X_F03','X_F04','X_F06','X_F08','X_P02','X_F07'])
  elif idx in ('10','12'):o.hide_render=not(k.startswith('NI_') or k.startswith('X_NF0') or k=='X_NP02')
  elif idx=='11':o.hide_render=not(k.startswith(('NI_','E_N','W_N','X_N')) and t<=8 and not k.endswith('P01'))
  else:o.hide_render=False
 s.render.resolution_x=int(w);s.render.resolution_y=int(h)
 s.cycles.samples=int(smp);s.render.filepath=str(Path(out+'.png').resolve())
 import os
 if os.getenv('OIDN_PY'):
    import subprocess,numpy as np
    s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_depth='32';s.render.filepath=str(Path('stage.exr').resolve())
    bpy.ops.render.render(write_still=True)
    img=bpy.data.images.load(s.render.filepath,check_existing=False)
    W,H=img.size;buf=np.empty((H,W,4),np.float32);img.pixels.foreach_get(buf.ravel())
    np.save('raw.npy',buf)
    subprocess.run([os.environ['OIDN_PY'],'clean.py'],check=True)
    buf[:,:,:3]=np.load('smooth.npy');img.pixels.foreach_set(buf.ravel());img.update()
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
    img.save_render(str(Path(out+'.png').resolve()),scene=s);bpy.data.images.remove(img)
    for fn in ('stage.exr','raw.npy','smooth.npy'):Path(fn).unlink(missing_ok=True)
 else:
    bpy.ops.render.render(write_still=True)

"""Pack north infill in R01 and R02, both read back from Blender, with common display cuts."""
from geometry import *
def mesh(b):
 g=b.to_mesh64();return [g.vert_properties[:,:3].round(6).tolist(),g.tri_verts.tolist(),[]]
def deck(q):
 t=read(q);j=read(q+'_check');cs=edges(j)
 def member(k):
  d=t[k];b=orient(solid(d));full=show(b,k,'assembly');plate=show(b,k,'plate')
  g={0:mesh(full),1:None if plate is None else mesh(plate)}
  if k in rails:g[2]=mesh(b)
  r={i:d[i]for i in ('name','paint','note','ref')};r['id']=k;r['geo']=g
  r['lower']=[a for a,h in cs if h==k and local(a)];r['upper']=[h for a,h in cs if a==k and local(h)]
  r.update(new=k in add,changed=k in edits and q!='R01_back',lvl=levels.get(k,-1),z=float(dims(d)[0,2]))
  if k.startswith('NI_D'):
   x,y,z0=[round(v) for v in [*centre(d)[:2],r['z']]]
   r['position']=f'X {x:+d}　Y {y:d}　斗底 {z0} 分'.replace('+0','0')
  return r
 return [member(k)for k in j['order']if local(k)]
out=Path('../Wanfo_A04_R02_View.html')
out.write_text(Path('viewer.tpl').read_text().replace('__DATA__',json.dumps([deck('R01_back'),deck('reopen')],ensure_ascii=False,separators=(',',':'))))
print(out.stat().st_size)

"""Offline interactive viewer. Cut nets built from Blender-readback triangles, no CDN."""
import numpy as np,manifold3d as m,json
from pathlib import Path
J=json.load(open('reopen_check.json'))
T=json.load(open('reopen.json'))
sets=[[(-1,-120),(2,-38)],[(1,580),(2,-38)],[(3,-62),(-3,-62),(1,-77),(-1,-73)],[(3,-209),(-3,81)]]
def trim(M,t,q):
 v=[0,0,0];v[abs(t)%3]=1 if t>0 else -1
 return M.trim_by_plane(v,q)
def mesh(M,cut=False,cx=.05):
 g=M.to_mesh64()
 a=g.vert_properties[:,:3]
 t=g.tri_verts
 return [a.round(5).tolist(),t.tolist(),np.flatnonzero((abs(a[t,0]-cx)<.000002).all(axis=1)).tolist() if cut else []]
def payload(k):
 d=T[k];v=np.array(d['v']);f=np.array(d['f'],np.uint64)
 b=m.Manifold(m.Mesh64(v,f));r={i:d[i]for i in d if i not in ('v','f')};r['id']=k;r['geo']={'0':mesh(b)}
 r['lower']=[a for a,s,x,g,l in J['contacts'] if s==k and x>=100];r['upper']=[s for a,s,x,g,l in J['contacts'] if a==k and x>=100]
 cache={}
 for i,cutset in enumerate([[],*sets]):
  if (i==3 and not (k.startswith('I_') or k in ('X_P02','X_F01','X_F02','X_F03','X_F04','X_F05','X_F06','X_F07','X_F08'))) or (i in [1,2] and d['tier']>8) or (i==4 and d['tier']>=15):
   r['geo'][i]=None
   continue
  cx=-144.95 if i==4 else .05
  cache[i]=b;changed=False
  for ax,q in cutset:
   vals=v[:,abs(ax)%3]*(1 if ax>0 else -1)
   if np.max(vals)<=q+.0001:cache[i]=None;break
   if np.min(vals)<q-.0001:
    cache[i]=trim(cache[i],ax,q)
    if cache[i].is_empty():cache[i]=None;break
    changed=True
  if cache[i] is None:
   r['geo'][i]=None;continue
  if changed:r['geo'][i]=mesh(cache[i])
  elif i and i!=4:continue
  if min(v[:,0])>cx:r['geo'][i+5]=None
  elif max(v[:,0])>cx:
   c=cache[i].trim_by_plane((-1,0,0),-cx)
   r['geo'][i+5]=None if c.is_empty() else mesh(c,True,cx)
 return r
data=[payload(k)for k in J['order']]
out=Path('../Wanfo_A04_View.html');out.write_text(Path('viewer.tpl').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
print('offline',out.stat().st_size)

"""Offline interactive viewer. Cut nets built from Blender-readback triangles, no CDN."""
import numpy as np,manifold3d as m,json
from pathlib import Path
J=json.load(open('reopen_check.json'))
T=json.load(open('reopen.json'))
sets=[[(-1,-172),(2,-42)],[(1,528),(2,-42)],[(1,0),(-1,-172),(2,112)],[(1,195),(-1,-505),(2,170)]]
def trim(M,t,q):
 v=[0,0,0];v[abs(t)]=1 if t>0 else -1
 return M.trim_by_plane(v,q)
def mesh(M,cut=False):
 g=M.to_mesh64()
 a=g.vert_properties[:,:3]
 t=g.tri_verts
 return [a.round(5).tolist(),t.tolist(),np.flatnonzero((abs(a[t,0]-.05)<.000002).all(axis=1)).tolist() if cut else []]
def payload(k):
 d=T[k];v=np.array(d['v']);f=np.array(d['f'],np.uint64)
 b=m.Manifold(m.Mesh64(v,f));r={i:d[i]for i in d if i not in ('v','f')};r['id']=k;r['geo']={'0':mesh(b)}
 r['lower']=[a for a,s,x,g,l in J['contacts'] if s==k and x>=100];r['upper']=[s for a,s,x,g,l in J['contacts'] if a==k and x>=100]
 cache={}
 for i,cutset in enumerate([[],*sets]):
  cache[i]=b;changed=False
  for ax,q in cutset:
   vals=v[:,abs(ax)]*(1 if ax>0 else -1)
   if np.max(vals)<=q+.0001:cache[i]=None;break
   if np.min(vals)<q-.0001:
    cache[i]=trim(cache[i],ax,q)
    if cache[i].is_empty():cache[i]=None;break
    changed=True
  if cache[i] is None:
   r['geo'][i]=None;continue
  if changed:r['geo'][i]=mesh(cache[i])
  elif i:continue
  if min(v[:,0])>.05:r['geo'][i+5]=None
  elif max(v[:,0])>.05:
   c=cache[i].trim_by_plane((-1,0,0),-.05)
   r['geo'][i+5]=None if c.is_empty() else mesh(c,True)
 return r
data=[payload(k)for k in J['order']]
out=Path('../Wanfo_A03_View.html');out.write_text(Path('viewer.tpl').read_text().replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
print('offline',out.stat().st_size)

import json,numpy as np,hashlib,manifold3d as m
from pathlib import Path
def read(k):return json.loads(Path(k+'.json').read_text())
def output(k,data,compact=False):
 Path(k+'.json').write_text(json.dumps(data,ensure_ascii=False,indent=None if compact else 2,separators=(',',':') if compact else None))
def solid(d):return m.Manifold(m.Mesh64(np.array(d['v'],float),np.array(d['f'],np.uint64)))
def save(d,b):
 b=b.simplify(.000006)
 assert b.status()==m.Error.NoError and len(b.decompose())==1 and b.volume()>0
 t=b.to_mesh64();d.update(v=t.vert_properties[:,:3].tolist(),f=t.tri_verts.tolist())
def dims(d):
 v=np.array(d['v']);return np.array([v.min(0),v.max(0)])
def centre(d):return dims(d).mean(0)
def checksum(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def local(k):return k.startswith('NI_') or k in rails
rails=['X_NP02']+['X_NF0'+str(j)for j in range(1,9)]
edits=['X_NF03','X_NF06','X_NF08']
add=['NI_D4LW','NI_D4LE','NI_D5W','NI_D5E']
def edges(C):return {(a,b):[ar,g]for a,b,ar,g,r in C['contacts'] if ar>=100}
def proj(d,axis):return [int(round(centre(d)[i])) for i in axis]
def locs(A):
 t={}
 for k,d in A.items():
  if k.startswith('NI_D'):
   z=round(dims(d)[0,2]);t.setdefault(z,[]).append((round(centre(d)[0]),700-round(centre(d)[1])))
 return {h:sorted(t[h]) for h in sorted(t)}

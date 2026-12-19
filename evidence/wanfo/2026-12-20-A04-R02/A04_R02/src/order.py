"""Independent checks on triangle coordinates. Run on stock.json and then on Blender re-export.
Shapely overlay in plan + affine separation, no voxel grid. Native units are fen.
"""
import numpy as np, shapely as sh, json, itertools,sys,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
from graphlib import TopologicalSorter,CycleError
import manifold3d as m
F=15.3
p=Path(sys.argv[1] if len(sys.argv)>1 else 'stock.json')
out=p.stem
T=json.loads(p.read_text())
keys=list(T)
required={(j,k)for k in keys for j in T[k]['parents']}
up={};down={};bounds={};solid={}
def prep(k):
 d=T[k];v=np.array(d['v']);f=np.array(d['f'],int)
 assert np.isfinite(v).all()
 a=m.Manifold(m.Mesh64(np.array(v,float,order='C'),np.array(f,np.uint64,order='C')))
 assert a.status()==m.Error.NoError and len(a.decompose())==1 and a.volume()>0,k
 solid[k]=a
 edge=Counter((i,j) for u in f for i,j in zip(u,np.roll(u,-1)))
 assert all(x==1 and edge[(j,i)]==1 for (i,j),x in edge.items()),k
 bounds[k]=np.array([v.min(axis=0),v.max(axis=0)])
 t=v[f]
 n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
 assert np.linalg.norm(n,axis=1).min()>1.e-7,k
 for di,D in [(1,up),(-1,down)]:
    ok=n[:,2]*di>1.e-8
    pl=sh.polygons(t[ok,:,:2])
    co=np.column_stack((-n[ok,:2],(n[ok]*t[ok,0,:]).sum(axis=1)))/n[ok,2,None]
    D[k]=(pl,sh.STRtree(pl),co)
for k in keys:prep(k)
dependencies={k:set()for k in T};contacts=[];fail=[];overlaps=[];paircount=0;maxvol=0
# Given projections with nonzero area, a falling object must be above every lower object.
# At each common footprint vertex, compare all bottom faces of the upper to top faces of lower.
# Gap is affine on each triangle intersection and reaches its extrema at vertices.
def direct(lo,hi):
 p,tree,P=up[lo];q,_,Q=down[hi]
 j,i=tree.query(q)
 if not len(j):return None
 cells=sh.intersection(p[i],q[j])
 ar=sh.area(cells)
 ok=ar>1.e-7 # fen²
 if not np.any(ok):return None
 ar=ar[ok];xy,ix=sh.get_coordinates(cells[ok],return_index=True)
 D=(Q[j[ok]]-P[i[ok]])[ix]
 dz=(D[:,2]+np.sum(D[:,:2]*xy,axis=1))*F
 peak=np.zeros(len(ar));np.maximum.at(peak,ix,abs(dz))
 ct=ar[peak<.003].sum()*F**2
 return float(dz.min()),float(ct),float(ar.sum()*F**2)
for a,b in itertools.combinations(keys,2):
 A,B=bounds[a],bounds[b]
 if np.any(np.minimum(A[1],B[1])[:2]-np.maximum(A[0],B[0])[:2]<-1e-6):continue
 ab=direct(a,b)
 if ab is None:continue
 ba=direct(b,a)
 if ba is None: raise AssertionError((a,b))
 paircount+=1
 if min(A[1,2],B[1,2])>=max(A[0,2],B[0,2])-1.e-5:
    v=(solid[a]^solid[b]).volume()*F**3
    maxvol=max(v,maxvol)
    if v>0.01:overlaps.append([a,b,round(v,6)])
 if max(ab[0],ba[0])<-.003:
    fail.append((a,b,ab,ba));continue
 l,h,u=(a,b,ab) if ab[0]>=ba[0] else (b,a,ba)
 dependencies[h].add(l)
 if u[1]>.1:contacts.append([l,h,round(u[1],3),round(u[0],6),'design' if (l,h) in required else 'extra'])
D={(a,b)for a,b,ar,g,r in contacts if ar>=100}
miss=required-D
print('paircount',paircount,'hits',len(D),'missing',miss,'extra',len(D-required),'maxV mm3',round(maxvol,6),overlaps[:4],'failed',len(fail),fail[:3])
order=list(TopologicalSorter(dependencies).static_order())
walk={'E_P01','W_P01','E_NP01','W_NP01'} & set(keys);paths={}
if out=='pilot': walk={'X_NP02'}
for k in order:
 for a,b in D:
    if a==k and a in walk:
       walk.add(b);paths[b]=a
print('reachable',len(walk),'not reached',sorted(set(keys)-walk)[:8])
print('min required mm2',min(c[2]for c in contacts if c[4]=='design'))
data=dict(source=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),objects=len(keys),pairs=len(keys)*(len(keys)-1)//2,common_xy=paircount,requested=len(required),missing=list(miss),blocked=fail,contact_count_ge100=len(D),reachable=len(walk),order=order,contacts=contacts,vol_mm3=maxvol,above_0_01mm3=overlaps)
Path(out+'_check.json').write_text(json.dumps(data,indent=1,ensure_ascii=False))
print('order',len(order))

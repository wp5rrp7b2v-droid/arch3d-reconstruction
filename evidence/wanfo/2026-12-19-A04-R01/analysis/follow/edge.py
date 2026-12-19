from summary import *
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from indep import span
from functools import lru_cache
@lru_cache(None)
def eq(n):
 pts=np.unique(box(n),axis=0);h=ConvexHull(pts)
 return np.unique(np.round(h.equations,11),axis=0)
p=set(tuple(sorted(x[:2])) for x in rr+json.load(open('follow/added.json')))
adj=[(names[i],names[j]) for i,j in zip(*np.where(np.triu((mm>0)&(pairs[:,:,2]>1)&(pairs[:,:,:2].min(axis=2)>0),1))) if C02 not in (names[i],names[j]) and tuple(sorted([names[i],names[j]])) not in p]
extra=[];unsure=[];tiny=[]
for a,b in adj:
 eqs=np.vstack((eq(a),eq(b)));v=eqs[:,:3];w=-eqs[:,3]
 mat=np.c_[v,np.maximum(v[:,2],0)]
 sol=linprog([0,0,0,-1],A_ub=mat,b_ub=w,bounds=[(None,None)]*3+[(0,None)])
 if not sol.success or sol.x[3]<1.0001:continue
 # widest horizontal margin subject to vertical length
 target=1.+(sol.x[3]-1)*.35
 alt=linprog([0,0,0,-1],A_ub=np.c_[v,np.linalg.norm(v[:,:2],axis=1)],b_ub=w-target*mat[:,3],bounds=[(None,None)]*3+[(0,None)])
 if not alt.success or alt.x[3]<.0001:
  tiny.append((a,b));continue
 x,y,z,r=alt.x
 for dx,dy in [(.037,.086),(-.243,.046),(.34,-.25),(-.48,-.4),(.01,.564)]:
    xx,yy=x+dx*r,y+dy*r
    s1,s2=span(a,xx,yy),span(b,xx,yy)
    if len(s1)!=2 or len(s2)!=2:continue
    if not all(len(zcuts(n,xx,yy))==2 and np.allclose(s,zcuts(n,xx,yy),atol=.003,rtol=0) for n,s in [(a,s1),(b,s2)]): continue
    d=min(s1[1],s2[1])-max(s1[0],s2[0])
    if d<=1.0:continue
    extra.append([a,b,float(xx),float(yy),float(d),list(np.round(s1,4)),list(np.round(s2,4))])
    break
 else:unsure.append((a,b))
print('extended',len(extra),Counter((kind(r[0]),kind(r[1])) for r in extra))
print('tiny',len(tiny),Counter((kind(r[0]),kind(r[1])) for r in tiny))
print('uncertain',len(unsure),Counter((kind(r[0]),kind(r[1])) for r in unsure))
Path('follow/edges.json').write_text(json.dumps(extra))

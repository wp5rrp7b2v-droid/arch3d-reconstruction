from check_joint import *
from itertools import combinations
def cross2(a,b):return a[0]*b[1]-a[1]*b[0]
def clip(poly,a,b):
    r=[]
    if len(poly)==0:return []
    side=b-a
    p=poly[-1];c=cross2(side,p-a)
    for q in poly:
        d=cross2(side,q-a)
        if (c>=0)!=(d>=0):
            r.append(p+(q-p)*(c/(c-d)))
        if d>=0:r.append(q)
        p=q;c=d
    return r
def face(tris):
    norm=np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
    tris=tris[abs(norm[:,2])>1e-7].copy()
    for t in tris:
        if cross2(t[1,:2]-t[0,:2],t[2,:2]-t[0,:2])<0:t[[1,2]]=t[[2,1]]
    return tris[:,:,:2],np.array([np.linalg.solve(np.c_[t[:,:2],np.ones(3)],t[:,2]) for t in tris])
def lower_gap(a,b):
    s,t=face(M[a]);u,v=face(M[b])
    mn=u.min(axis=1);mx=u.max(axis=1); zmin=1e6;contact=0; test=[];over=0
    for i,w in enumerate(s):
        for j in np.nonzero(((mx>w.min(axis=0))&(mn<w.max(axis=0))).all(axis=1))[0]:
            p=w.copy()
            for k in range(3):p=clip(p,u[j,k-1],u[j,k])
            if len(p)<3:continue
            ar=abs(sum(cross2(p[k-1]-p[0],p[k]-p[0]) for k in range(2,len(p))))*.5
            if ar<1e-7:continue
            gap=np.c_[np.array(p),np.ones(len(p))]@(v[j]-t[i])
            if gap.min()<zmin:zmin=gap.min();test=np.array(p)[gap.argmin()]
            if abs(gap).max()<.001: contact+=ar
            if gap.min()<-.001:over+=ar
    return float(zmin),round(float(contact),3),test,over
if __name__=='__main__':
 for direction in ['east','west']:
    for order in ['FRONT','REAR']:
        names=[direction+':'+r+'_'+order for r in ['LUDOU','HUAGONG','LINGGONG','CENTRE_DOU']]
        print(direction,order)
        for a,b in combinations(names,2):
            g,s,p,o=lower_gap(a,b)
            print(' ',a,b,'min dz',round(g,6),'contact',s,'worst xy',p if g<-.001 else '')

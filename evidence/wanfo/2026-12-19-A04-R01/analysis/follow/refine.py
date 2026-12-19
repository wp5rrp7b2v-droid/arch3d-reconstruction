from summary import *
from grid import pdata
from indep import span
from itertools import product
def multi(n,xy):
 u,v,w,det=pdata[n]
 dx=xy[:,0,None]-u[:,0];dy=xy[:,1,None]-u[:,1]
 alpha=(dx*w[:,1]-dy*w[:,0])/det
 beta=(dy*v[:,0]-dx*v[:,1])/det
 inside=(alpha>1e-10)&(beta>1e-10)&(alpha+beta<1.-1e-10)
 i,j=np.where(inside)
 z=u[j,2]+alpha[i,j]*v[j,2]+beta[i,j]*w[j,2]
 cnt=inside.sum(axis=1); cntmax=int(cnt.max());zz=np.full((len(xy),cntmax),np.inf)
 zz[i,np.arange(len(i))-(cnt.cumsum()-cnt)[i]]=z;zz.sort(axis=1)
 zz[cnt%2==1,:]=np.inf
 return zz
def sample(i,j,N=61):
 a,b=names[i],names[j];p=np.maximum(A[i],A[j]);q=np.minimum(B[i],B[j])
 uv=np.array(np.meshgrid((np.arange(N)+.497)/N,(np.arange(N)+.506)/N)).reshape(2,-1).T
 pts=p[:2]+(q-p)[:2]*uv
 maxd=1;row=None
 for start in range(0,len(pts),512):
    xy=pts[start:start+512];one=multi(a,xy);two=multi(b,xy)
    for m,l in product(range(0,one.shape[1]-1,2),range(0,two.shape[1]-1,2)):
        with np.errstate(invalid='ignore'):
           diff=np.minimum(one[:,m+1],two[:,l+1])-np.maximum(one[:,m],two[:,l]);diff[~np.isfinite(diff)]=0
        r=diff.argmax()
        if diff[r]<=maxd:continue
        x,y=xy[r]
        s1,s2=span(a,x,y),span(b,x,y)
        if len(s1)%2 or len(s2)%2:continue
        if not (np.allclose(s1,zcuts(a,x,y),atol=.003,rtol=0) and np.allclose(s2,zcuts(b,x,y),atol=.003,rtol=0)): continue
        e=s1[m:m+2];f=s2[l:l+2]
        d=min(e[1],f[1])-max(e[0],f[0])
        if d<=maxd:continue
        maxd=d
        row=[a,b,float(x),float(y),float(d),list(np.round(e,4)),list(np.round(f,4))]
 return row
p=set(tuple(sorted(x[:2])) for x in rr)
cand=[(i,j) for i,j in zip(*np.where(np.triu((mm>0)&(pairs[:,:,2]>1)&(pairs[:,:,:2].min(axis=2)>0.001),1))) if C02 not in (names[i],names[j]) and tuple(sorted([names[i],names[j]])) not in p]
extra=[]
for i,j in cand:
 r=sample(i,j)
 if r:extra.append(r)
print(len(extra),len(extra)+len(rr),Counter((kind(r[0]),kind(r[1])) for r in extra))
print('retained',[(a,b,d)for a,b,x,y,d,_,_ in extra if D[a].get('approval') or D[b].get('approval')][:14])
Path('follow/added.json').write_text(json.dumps(extra))

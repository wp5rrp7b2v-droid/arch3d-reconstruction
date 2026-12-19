from first import *
mat=np.load("audit/near_0.01.npy")
def prepare(n):
 t=M[n]
 u,v,w=t[:,0,:], t[:,1,:]-t[:,0,:], t[:,2,:]-t[:,0,:]
 det=v[:,0]*w[:,1]-w[:,0]*v[:,1];ok=np.abs(det)>1e-7
 return u[ok],v[ok],w[ok],det[ok]
pdata={n:prepare(n)for n in M}
def segments(n,xy):
 u,v,w,det=pdata[n]
 dx=xy[:,0,None]-u[:,0];dy=xy[:,1,None]-u[:,1]
 alpha=(dx*w[:,1]-dy*w[:,0])/det
 beta=(dy*v[:,0]-dx*v[:,1])/det
 inside=(alpha>1e-9)&(beta>1e-9)&(alpha+beta<1.-1e-9)
 z=u[:,2]+alpha*v[:,2]+beta*w[:,2]
 cnt=inside.sum(axis=1);indices=np.where(cnt==2)[0]
 z=np.where(inside,z,np.inf)
 z=np.sort(z[indices])[:,:2]
 return indices,z
def sample(i,j,N=11):
 a,b=names[i],names[j];p=np.maximum(A[i],A[j]);q=np.minimum(B[i],B[j])
 if min(q-p)<=1.:return
 uv=np.array(np.meshgrid((np.arange(N)+.487)/N,(np.arange(N)+.576)/N)).reshape(2,-1).T
 xy=p[:2]+(q-p)[:2]*uv
 one,seg1=segments(a,xy);two,seg2=segments(b,xy)
 both,ix,jx=np.intersect1d(one,two,return_indices=True)
 if len(both)==0:return
 interval=np.c_[np.maximum(seg1[ix,0],seg2[jx,0]),np.minimum(seg1[ix,1],seg2[jx,1])]
 diff=interval[:,1]-interval[:,0]; r=diff.argmax()
 if diff[r]<=1.0:return
 x,y=xy[both[r]];p1=zcuts(a,x,y);p2=zcuts(b,x,y)
 if len(p1)!=2 or len(p2)!=2: return
 dist=min(p1[1],p2[1])-max(p1[0],p2[0])
 if dist<=1:return
 return [a,b,float(x),float(y),float(dist),[float(v) for v in p1],[float(v) for v in p2]]
if __name__=='__main__':
 rows=[]
 for i,j in zip(*np.where(np.triu(mat,1))):
    if C02 in (names[i],names[j]):continue
    z=sample(i,j)
    if z:rows.append(z)
 print('N',len(rows))
 Path('audit/overlaps.json').write_text(json.dumps(rows))
 print(Counter(tuple(sorted([kind(r[0]),kind(r[1])])) for r in rows).most_common(48))
 print('local only', [(r[0],r[1],round(r[4],3)) for r in rows if D[r[0]].get('approval')==D[r[1]].get('approval')=='D-285'])
 print('Rafters',len(set(n for r in rows if any(n.startswith('V003_PURLIN_') for n in r[:2]) for n in r[:2] if n.startswith('V003_RAFTER_'))))

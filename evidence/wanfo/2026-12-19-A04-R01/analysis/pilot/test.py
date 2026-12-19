import sys, numpy as np,json, pathlib
sys.path.insert(0,'check')
from geom import M
S=np.load('pilot/axes.npy')
a=np.array([[-1,0,1],[1,0,1]])
points=json.loads(pathlib.Path('pilot/observations.json').read_text())
def section(axes,x):
  f=(x-axes[:,0,0])/(axes[:,1,0]-axes[:,0,0]);assert np.min(f)>=-1.e-5 and np.max(f)<=1.00001
  p=axes[:,0]+f[:,None]*(axes[:,1]-axes[:,0])
  return np.c_[p[:,1],p[3,2]-p[:,2]]
C=[]
for j in range(7):
    tri=M['V003_PURLIN_%02d'%j]
    mn=tri.min((0,1));mx=tri.max((0,1));cy=(mn[1]+mx[1])*.5
    C.append([[mn[0],cy,mx[2]],[mx[0],cy,mx[2]]])
C=np.array(C)
print('C02 (Y, relative drop)',section(C,2218.5).round(1))
threshold=10710*.005
def calc(x,shift=0.,noise=0.,N=1):
    vals=points[str(x)]
    c=np.array(vals['c']);lr=np.array(vals['lr'],float)
    a=lr[1]-lr[0];scale=np.linalg.norm(a)/10710;e=a/np.linalg.norm(a);R=np.array([e,[-e[1],e[0]]]).T
    mid=lr.mean(0)
    # Align front/back post centres in plan. Use the observed ridge top for the Z origin only.
    t=(c[:,:2]-mid)@R
    t[:,1]-=c[:,2]
    base=t[3,1];t[:,1]-=base
    p0=mid+R[:,1]*base
    obs=t/scale
    return {'origin':p0,'scale':scale,'R':R,'obs':obs}
def run():
    out={}
    for pg,x in [(11,2218.5),(12,-2218.5)]:
        d=calc(pg);obs=d['obs']
        print('sheet',pg, 'mm/pixel',1/d['scale'],'observed',obs.round(1))
        for name,axes in [('new',S),('C02',C)]:
            pred=section(axes,x); err=(pred-obs)
            vec=np.linalg.norm(err,axis=1)
            idx=np.array([0,1,2,4,5,6])
            print(pg,name, 'err (horizontal,vertical,radial)',np.c_[err,vec].round(1), 'passed',sum(vec[idx]<=threshold), 'max',max(vec[idx]), 'min',min(vec[idx]))
            d[name]=pred;d[name+'_err']=vec
        out[pg]={k:np.asarray(v).tolist() for k,v in d.items()}
    print('T2-51: sheet 10 offsets from post -> lower / lower -> upper / upper -> ridge')
    table=np.array([[1722,1774,np.nan],[1721,np.nan,1849],[1765,1776,1833],[1744,1745,np.nan]])
    for axes in (S,C):
        y=section(axes,2218.5)[:,0]; y=np.array([5355.-y[5],y[5]-y[4],y[4]])
        print(y,(y-table).round(1),np.nanmax(abs(y-table)))
    pathlib.Path('pilot/results.json').write_text(json.dumps(out))
if __name__=='__main__':run()

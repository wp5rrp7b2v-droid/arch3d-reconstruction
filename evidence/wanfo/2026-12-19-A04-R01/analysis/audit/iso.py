from summary import *
from PIL import Image
from scipy.ndimage import maximum_filter
def norm(v):return np.array(v)/np.linalg.norm(v)
view=norm([.49,-1.36,.43]);right=norm(np.cross([0,0,1],view));up=norm(np.cross(view,right))
R=np.array([right,-up,view])
cols=[[32,126,128],[54,87,132],[210,77,35],[191,38,65]]
def render():
    mesh=[]
    for j,n in enumerate(names):
        if n.startswith('TMP_') and 'COLUMN_' not in n:continue
        if n.startswith('C02_HIP_') or n.startswith('C02_EAVE_EDGE'):continue
        i=0 if U[j]==0 else 1 if U[j]==1 else 2 if U[j]<8 else 3
        tris=M[n]
        mesh.append((i,tris@R.T))
    p=np.concatenate([m[1]for m in mesh])
    pmin=p.min((0,1));pmax=p.max((0,1));scale=.126
    W,H=np.ceil((pmax-pmin)[:2]*scale+12).astype(int)
    depth=np.full((H,W),-1e8,dtype='float32'); colors=np.zeros((H,W,4),dtype='uint8')
    ids=np.full((H,W),0,dtype='int32')
    normalbuffer=np.zeros((H,W,3),dtype='float32')
    for ix,(j,tris) in enumerate(mesh):
        for t in tris:
            a,b,c=(t-pmin)*scale+6
            d,e=b-a,c-a
            normal=-norm(np.cross(d,e))
            if normal[2]<1e-6:continue
            normal3d=normal@R
            k=.73+.37*max(0.,normal3d@norm([.71,-.3,1]))+.04*normal[2]
            col=np.array(cols[j])*k+max(0.,normal3d[2])*np.array([20,20,23])
            mn=np.floor(np.minimum(np.minimum(a,b),c)).astype(int)
            mx=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)
            s=np.s_[mn[1]:mx[1]+1,mn[0]:mx[0]+1]
            y,x=np.mgrid[mn[1]:mx[1]+1,mn[0]:mx[0]+1];x=x-a[0];y=y-a[1]
            det=d[0]*e[1]-d[1]*e[0]
            u=(x*e[1]-y*e[0])/det;v=(y*d[0]-x*d[1])/det
            z=a[2]+d[2]*u+e[2]*v
            mask=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)&(z>depth[s])
            depth[s][mask]=z[mask];colors[s][mask]=[*np.clip(col,0,255),255];normalbuffer[s][mask]=normal;ids[s][mask]=ix+1
    edge=np.zeros((H,W),bool)
    for axis in (0,1):
        dn=(normalbuffer*np.roll(normalbuffer,1,axis)).sum(axis=2)
        edge|=(dn<.9)|(np.roll(ids,1,axis)!=ids)
    edge=maximum_filter(edge,2)&(ids!=0);colors[edge,:3]=(colors[edge,:3].astype(float)*.69).astype('uint8')
    Image.fromarray(colors).save('audit/iso.png');print(W,H,W/H)
render()

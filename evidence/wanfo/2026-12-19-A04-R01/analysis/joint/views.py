from geom import *
from PIL import Image
from scipy.ndimage import maximum_filter
def norm(v):
    return np.array(v)/np.linalg.norm(v)
view=norm([.94,-1.17,.84])
right=norm(np.cross([0,0,1],view)); up=norm(np.cross(view,right))
R=np.array([right,-up,view])
keys=['LUDOU','HUAGONG','LINGGONG','CENTRE_DOU']
names=['east:'+r+'_FRONT' for r in keys]
cols=[[150,148,136],[36,142,137],[222,140,58],[150,148,136]]
centre=[2218.5,1836,4135.8]
def render(f,shifts,show=False):
    mesh=[]
    for j,name in enumerate(names):
        tris=M[name]-centre+np.array([0,0,shifts[j]])
        mesh.append(tris@R.T)
    p=np.concatenate(mesh)
    pmin=p.min((0,1));pmax=p.max((0,1))
    scale=1.9
    W,H=np.ceil((pmax-pmin)[:2]*scale+12).astype(int)
    depth=np.full((H,W),-1e8,dtype='float32'); colors=np.zeros((H,W,4),dtype='uint8')
    ids=np.full((H,W),0,dtype='uint8')
    normalbuffer=np.zeros((H,W,3),dtype='float32')
    for j,tris in enumerate(mesh):
        for t in tris:
            a,b,c=(t-pmin)*scale+6
            d,e=b-a,c-a
            normal=-norm(np.cross(d,e))
            if normal[2]<1e-8:continue
            normal3d=normal@R
            k=.708+.35*max(0.,normal3d@norm([.61,-.18,1]))+.045*normal[2]
            col=np.array(cols[j])*k+max(0.,normal3d[2])*np.array([12,11,10])
            if j==1 and abs(normal3d[2]-1)<.001 and abs((t@R)[0,2]-shifts[1])<.01:col=[115,208,185]
            mn=np.floor(np.minimum(np.minimum(a,b),c)).astype(int)
            mx=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)
            s=np.s_[mn[1]:mx[1]+1,mn[0]:mx[0]+1]
            y,x=np.mgrid[mn[1]:mx[1]+1,mn[0]:mx[0]+1];x=x-a[0];y=y-a[1]
            det=d[0]*e[1]-d[1]*e[0]
            u=(x*e[1]-y*e[0])/det;v=(y*d[0]-x*d[1])/det
            z=a[2]+d[2]*u+e[2]*v
            mask=(u>=-1e-7)&(v>=-1e-7)&(u+v<=1+1e-7)&(z>depth[s])
            depth[s][mask]=z[mask]
            colors[s][mask]=[*np.clip(col,0,255),255]
            normalbuffer[s][mask]=normal
            ids[s][mask]=j+1
    edge=np.zeros((H,W),bool)
    for axis in (0,1):
        dn=(normalbuffer*np.roll(normalbuffer,1,axis)).sum(axis=2)
        edge |= (dn<.9)|(abs(depth-np.roll(depth,1,axis))>9)
    edge=maximum_filter(edge,3)&(ids!=0)
    colors[edge,:3]=(colors[edge,:3].astype(float)*.69).astype('uint8')
    Image.fromarray(colors).save('joint/'+f+'.png')
    print(f,W,H,W/H)
    for dz in shifts:
        pos=(((R@[0,0,dz])-pmin)[:2]*scale+6)/[W,H]
        print(pos.round(3))
if __name__=='__main__':
    render('explode',[-352,0,524,870]);render('fitted',[0,0,0,0])

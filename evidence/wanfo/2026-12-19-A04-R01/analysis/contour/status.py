from geom import *
from pathlib import Path
from scipy.spatial import cKDTree
A=json.loads(Path('contour/data.json').read_text())
a,b=A["ANG"]["canonical_bodies"]
def rigid(n,body):
    # Recover a rigid rotation independently by matching rounded model points to the source, using column-to-eave direction.
    v=np.array(body['geometry_vertices_mm'])
    p=M[n]
    sig=D[n]['v003_master_signature']
    assert sig==body['semantic_geometry_signature']
    ix,iy,dx,dy=map(int,n.split('_')[-4:])
    cc=M[f'TMP_COLUMN_{ix}_{iy}'].reshape(-1,3)
    base=(cc.min(0)+cc.max(0))/2
    f=np.array([dx,dy,0.])
    assert f @ base>0 and np.linalg.norm(f)==1 and np.min(p@f)>base@f
    origin=base+f*(550. if body==a else 690.)
    origin[2]=3534.3+293.8+153.+110.+153.+(195 if body==a else 345)
    yaw=np.arctan2(dy,dx)
    mat=Rotation.from_euler("xyz",[0,-np.radians(24.0755),yaw]).as_matrix()
    target=v@mat.T+origin
    rawp=np.unique(p.reshape(-1,3),axis=0)
    dif,idx=cKDTree(rawp).query(target)
    assert dif.max()<.001 and len(np.unique(idx))==len(v)==len(rawp),(n,dif.max())
    # Check the actual model end centres in global coordinates. Its local +X end is farther outside the building.
    measured=rawp[idx]
    inner=measured[v[:,0]==v[:,0].min()].mean(axis=0)
    outer=measured[v[:,0]==v[:,0].max()].mean(axis=0)
    assert np.dot(outer-inner,f)>0.
    dz=outer[2]-inner[2]
    # Experimental reversal of pitch, about the body's original local origin.
    trial=Rotation.from_euler("xyz",[0,np.radians(24.0755),yaw]).as_matrix()
    m=(p-origin)@mat@trial.T+origin
    return float(dz),float(np.dot(outer-inner,f)),m,inner,outer,float(dif.max())
stats=[];locs={}
for k,body in [("V003_TOU_ANG_",a),("V003_ER_ANG_",b)]:
    for n in list(M):
        if n.startswith(k):
            dz,run,temp,inner,outer,dif=rigid(n,body)
            stats.append([dz,run,dif])
            locs[n]=[inner,outer]
            M['test_'+n]=temp
assert len(stats)==32
for n in [n for n in M if n.startswith('V003_COLUMN_DOU_')]:
    p=np.unique(M[n].reshape(-1,3),axis=0)
    assert len(p)==8 and len(np.unique(p[:,2]))==2
    dp=A['DOU']['resolved_parameters']
    assert np.allclose(np.ptp(p,axis=0),[dp['top_width_mm'],dp['top_depth_mm'],dp['total_height_mm']],rtol=0,atol=.001)
    assert D[n]['v003_master_signature']==A['DOU']['semantic_geometry_signature']
    assert np.allclose(np.ptp(p[p[:,2]==p[:,2].min()],axis=0)[:2],[dp['bottom_width_mm'],dp['bottom_depth_mm']],rtol=0,atol=.001)
f1="V003_TOU_ANG_2_0_0_-1";f2="V003_ER_ANG_2_0_0_-1"; H='V003_HUA2_2_0_0_-1'
def over(p,q):
 return max(0,min(p[-1],q[-1])-max(p[0],q[0])) if len(p) and len(q) else 0.
if __name__=='__main__':
    print('dz,run,sim error range',np.min(stats,axis=0),np.max(stats,axis=0),len(stats),len([n for n in M if n.startswith('V003_COLUMN_DOU_')]))
    print(locs[f1],locs[f2])
    for x in [2218.5]:
      for y in [-5700,-5850,-5990,-6000,-6050,-6100,-6150,-6200,-6250,-6290]:
        print('y',y)
        for pr in ['','test_']:
          a0,b0,c0=[zcuts(n,x,y) for n in [pr+f1,pr+f2,H]]
          print(pr,'head',np.round(a0,1),'second',np.round(b0,1),'over head-second',round(over(a0,b0),2),'head-hua2',round(over(a0,c0),2))

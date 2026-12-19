import numpy as np,struct,json,os,glob,hashlib,math
from scipy.spatial.transform import Rotation
data=open(glob.glob('sources/*/*.glb')[0],'rb').read()
assert hashlib.sha256(data).hexdigest()=='bbeb4890950d498b2bd1178534d730c8547829343d26c99ccb95db511d39ccb6'
length=struct.unpack('<I',data[12:16])[0]
g=json.loads(data[20:20+length]); raw=data[28+length:]
M={}; D={}
def acc(k):
    a=g['accessors'][k];b=g['bufferViews'][a['bufferView']];dtype=np.dtype({5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']])
    length={'SCALAR':1,'VEC3':3,'VEC2':2}[a['type']]
    return np.ndarray(shape=(a['count'],length),buffer=raw,dtype=dtype,offset=b.get('byteOffset',0)+a.get('byteOffset',0),strides=(b.get('byteStride',dtype.itemsize*length),dtype.itemsize))
for node in g['nodes']:
    assert not set(node).intersection(['children','matrix'])
    name=node['name']; D[name]=node.get("extras",{})
    meshes=[]
    for m in g['meshes'][node['mesh']]['primitives']:
        v=acc(m['attributes']['POSITION']).astype('float64')
        v=Rotation.from_quat(node.get('rotation',[0,0,0,1])).apply(v*node.get('scale',[1,1,1]))+node.get('translation',[0,0,0])
        v=v[:,[0,2,1]]*[1,-1,1]
        faces=acc(m['indices']).reshape(-1,3)
        meshes.append(v[faces])
    M[name]=np.concatenate(meshes)
assert len(M)==595
def zcuts(n,x,y):
    tri=M[n]
    a=tri[:,0,:]; b=tri[:,1,:]-a; c=tri[:,2,:]-a
    dx=x-a[:,0];dy=y-a[:,1]
    det=b[:,0]*c[:,1]-c[:,0]*b[:,1]
    with np.errstate(divide='ignore',invalid='ignore'):
        u=(dx*c[:,1]-dy*c[:,0])/det
        v=(dy*b[:,0]-dx*b[:,1])/det
        ok=(abs(det)>1e-7)&(u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)
        hits=(a[:,2]+u*b[:,2]+v*c[:,2])[ok]
    return sorted(set(round(h,3) for h in hits))
def meshsection(n,x):
    tri=M[n]; pts=[]
    for j in range(3):
        a,b=tri[:,j],tri[:,(j+1)%3]
        yes=(a[:,0]>x)!=(b[:,0]>x)
        ids=np.nonzero(yes)[0]
        a,b=a[ids],b[ids]
        f=(x-a[:,0])/(b[:,0]-a[:,0]);p=a[:,1:]+(b[:,1:]-a[:,1:])*f[:,None]
        pts.extend((ii,pp) for ii,pp in zip(ids,p))
    table={}
    for ii,p in pts:table.setdefault(ii,[]).append(tuple(np.round(p,3)))
    segs=[tuple(v) for v in table.values() if len(v)==2 and v[0]!=v[1]]
    rings=[]
    while segs:
        path=list(segs.pop())
        while path[-1]!=path[0]:
            found=False
            for u,(a,b) in enumerate(segs):
                if path[-1] in (a,b):
                    path.append(b if path[-1]==a else a);segs.pop(u);found=True;break
            if not found:break
        if len(path)>3:rings.append(path)
    return rings
if __name__=='__main__':
    print('Local modules:',sum(d.get('approval')=='D-285' for d in D.values()))
    for n in M:
        if n.startswith('V003_PURLIN_') or n in ['UPPER_PURLIN_FRONT','UPPER_PURLIN_REAR','RIDGE_PURLIN']:
            print(n, (M[n].min((0,1))+M[n].max((0,1)))/2, D[n].get('v003_role'))
    for bent,side,x in [('east','E',2218.5),('west','W',-2218.5)]:
        for n1,n2 in [(bent+':PINGLIANG','C02_BENT_'+side+'_UPPER_SIX_CHUANFU'),('RIDGE_PURLIN','C02_BENT_'+side+'_FOUR_CHUANFU')]:
            print(n1,n2)
            for dx,dy in [(0,0),(11,21),(-30,-30),(40,-10)]:
                p=zcuts(n1,x+dx,dy);q=zcuts(n2,x+dx,dy);assert len(p)==len(q)==2
                print(x+dx,dy,p,q,round(min(p[1],q[1])-max(p[0],q[0]),1))
            for n in [n1,n2]:
                print(n,len(meshsection(n,x)),[len(a) for a in meshsection(n,x)])
    for n in ['C02_BENT_E_FOUR_CHUANFU','C02_E_PING_SUPPORT_1','C02_BENT_E_PINGLIANG']:
        print(n,zcuts(n,2218.5,1320))
    for n in M:
        if D[n].get('approval')=='D-285' or n.startswith(('C02_BENT_E','C02_E_','V003_PURLIN_')):
            if M[n][:,:,0].min()<2218.5<M[n][:,:,0].max() and not meshsection(n,2218.5):print("empty section",n)

from geom import *
from collections import Counter
from itertools import product
exec(open('check/verify.py').read().split('for nm,ix,x in')[0])
def exact_faces(n,lo,hi,z):
    tri=M[n]
    # A closed, consistently oriented triangle mesh is required for the separation test.
    v,inv=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True)
    t=inv.reshape(-1,3)
    eds=Counter((a,b) for f in t for a,b in zip(f,np.roll(f,-1)))
    assert all(k==1 and eds[b,a]==1 for (a,b),k in eds.items())
    # The XY overlap sits exactly on triangle edges, so every face whose projected bounding box
    # overlaps the open footprint with positive area can be tested conservatively, without clipping.
    normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    mask=((tri[:,:,:2].max(axis=1)>lo)&(tri[:,:,:2].min(axis=1)<hi)).all(axis=1)&(abs(normal[:,2])>1e-9)
    r=tri[mask]
    s=r[(r[:,:,2]==z).all(axis=1)]
    assert len(s)==2
    assert set(map(tuple,s.reshape(-1,3)[:,:2])) == set(product(*zip(lo,hi)))
    a=np.cross(s[:,1]-s[:,0],s[:,2]-s[:,0])[:,2]/2
    assert abs(a.sum())==np.prod(hi-lo)
    return r[:,:,2].min(),r[:,:,2].max(),a.sum()
def inspect_pair(lower,upper,printout=True):
    h,l=M[lower],M[upper]
    lo=np.maximum(h[:,:,:2].min((0,1)),l[:,:,:2].min((0,1)))
    hi=np.minimum(h[:,:,:2].max((0,1)),l[:,:,:2].max((0,1)))
    x,y=(lo+hi)*.5
    p,q=second(lower,x,y),second(upper,x,y)
    lz=np.unique(h[:,:,2]); uz=np.unique(l[:,:,2]);z1=lz[np.argmin(abs(lz-p[1]))]; z2=uz[np.argmin(abs(uz-q[0]))]
    a,b,s=exact_faces(lower,lo,hi,z1)
    c,d,t=exact_faces(upper,lo,hi,z2)
    assert b==z1 and c==z2 and s==-t and s>0
    if printout:
        print(lower,upper, 'footprint',lo,hi,'size',hi-lo,'area',s,'z heights', [round(float(k),5) for k in [a,b,c,d]],'gap',c-b)
    return c-b
if __name__=='__main__':
    for name in ['east','west']:
        for order in ['FRONT','REAR']:
            lower=name+':HUAGONG_'+order;upper=name+':LINGGONG_'+order
            assert inspect_pair(lower,upper)==0
            for dz in [-1,1]:
                M['control']=M[upper]+[0,0,dz]
                assert inspect_pair(lower,'control',False)==dz
            xx=2218.5 if name=='east' else -2218.5;yy=1836 if order=='FRONT' else -1836
            tname='C02_BENT_'+name[0].upper()+'_LOWER_SIX_CHUANFU'
            t=second(tname,xx,yy); q=second(upper,xx,yy)
            print('temporary beam',t,'upper overlap',min(t[1],q[1])-max(t[0],q[0]))
    print('4 pairs tested. 8 negative controls detected.')

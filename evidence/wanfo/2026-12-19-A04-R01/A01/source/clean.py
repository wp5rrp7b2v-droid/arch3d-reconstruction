import oidn as o, numpy as np
a=np.ascontiguousarray(np.load('raw.npy')[:,:,:3])
# Cycles linear radiance in a normalized range for OIDN
scale=max(float(np.max(a)),1.)
a/=scale
h,w,_=a.shape
d=o.NewDevice();o.CommitDevice(d);f=o.NewFilter(d,'RT');b=np.empty_like(a)
o.SetSharedFilterImage(f,"color",a,o.FORMAT_FLOAT3,w,h)
o.SetSharedFilterImage(f,"output",b,o.FORMAT_FLOAT3,w,h)
o.CommitFilter(f);o.ExecuteFilter(f)
print('OIDN',scale,o.GetDeviceError(d));o.ReleaseFilter(f);o.ReleaseDevice(d)
assert np.all(np.isfinite(b)) and np.mean(b)>0
np.save('smooth.npy',(b*.945+a*.055)*scale)

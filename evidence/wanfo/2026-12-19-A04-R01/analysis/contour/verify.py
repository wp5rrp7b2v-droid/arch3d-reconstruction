from status import *
exec(open('check/verify.py').read().split('for nm,ix,x in')[0])
for prefix in ['','test_']:
 data=[]
 for x in [2218.5-56,2218.5,2218.5+56]:
    p=second(prefix+f1,x,-6100)
    q=second(prefix+f2,x,-6100)
    h=second(H,x,-6100)
    print(x,p,q,h,over(p,q),over(p,h))
    data.append((over(p,q),over(p,h)))
 assert np.all(np.ptp(data,axis=0)<.001)
assert abs(over(p,q)-42.32)<.01

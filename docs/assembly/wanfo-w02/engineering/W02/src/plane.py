import numpy as np,json,shapely as s
from pathlib import Path
from math import sqrt
P=Path('W02/data');D=json.load(open('R02/work/r01_pair_reopen.json'));F=15.3
def cut(k,t):
 v=np.array(D[k]['v']);x,y,z=v.T;pts=np.c_[((x+375)+(y-700))/sqrt(2),z,((y-700)-(x+375))/2-t]
 lines=[]
 for f in D[k]['f']:
  tri=pts[f];inter=[]
  for a,b in zip(tri,np.roll(tri,-1,0)):
   if (a[2]<0)!=(b[2]<0):inter.append((a[:2]+(b[:2]-a[:2])*a[2]/(a[2]-b[2])).round(8))
  if len(inter)==2 and not np.array_equal(*inter):lines.append(s.LineString(inter))
 return s.union_all(list(s.polygonize(lines).geoms))
L='A15R01_LOWER_GAUGE'
def possible(t):
 for k,d in D.items():
  if k.startswith('A15R'):continue
  v=np.array(d['v']);x,y,z=v.T; u=(x+375+y-700)/sqrt(2);tt=(y-700-x-375)/2
  if tt.min()<=t<=tt.max() and u.min()<=8 and u.max()>=-8 and z.max()>=20 and z.min()<=150:yield k
if __name__=='__main__':
 for t in [-48,-24,-8,-57,-60,-64,-72,-80]:
  base=cut(L,t)
  print(t,base.bounds)
  region=s.box(-94/F,20,94/F,150)
  a={k:cut(k,t).intersection(region) for k in possible(t)}
  print([(k,tuple(round(x,2) for x in p.bounds),round(p.area,1))for k,p in a.items() if p.area>1e-6])
  print([(tuple(round(q,3)for q in p.bounds),round(p.area,2)) for p in s.get_parts(region.difference(s.union_all(list(a.values()))))if p.area>.01])

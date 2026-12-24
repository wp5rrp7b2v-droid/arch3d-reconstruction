import numpy as np,json,shapely as s
from pathlib import Path
from math import sqrt
P=Path('W01/data');D=json.load(open('R02/work/r01_pair_reopen.json'));F=15.3
def cut(k,t):
 v=np.array(D[k]['v']);x,y,z=v.T;pts=np.c_[((x+375)+(y-700))/sqrt(2),z,((y-700)-(x+375))/2-t]
 lines=[]
 for f in D[k]['f']:
  tri=pts[f];inter=[]
  for a,b in zip(tri,np.roll(tri,-1,0)):
   if (a[2]<0)!=(b[2]<0):inter.append((a[:2]+(b[:2]-a[:2])*a[2]/(a[2]-b[2])).round(8))
  if len(inter)==2 and not np.array_equal(*inter):lines.append(s.LineString(inter))
 return s.union_all(list(s.polygonize(lines).geoms))
out=[]
for part,t,ids in [('LOWER',-48,['NW_R1X','NW_R1Y','NW_I3B','NW_R2X']),('UPPER',-24,['NW_BA1','NW_BA2'])]:
 for station in ([t-.5,t,t+.5] if part=='LOWER' else [t]):
  base=cut('A15R01_'+part+'_GAUGE',station);assert base.area>250
  used={j:cut(j,station).intersection(base) for j in ids}
  free=base.difference(s.union_all(list(used.values()))).area*F**2
  print(part,station,base.area*F**2,free)
  if station==t:
   old=json.load(open(P/(part+str(t)+'.json')))
   for j,g in used.items():assert (g.symmetric_difference(s.from_geojson(old[j])).area*F**2)<.01
  out.append(dict(part=part,t=station,area_mm2=base.area*F**2,free_mm2=free,used={j:p.area*F**2 for j,p in used.items()}))
  if part=='LOWER':assert free<.01
(P/'independent.json').write_text(json.dumps(out,indent=2))

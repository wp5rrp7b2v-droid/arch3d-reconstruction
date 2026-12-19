"""Compare 6 rim observations per side against the boundary of the actual projected mesh.
All are manual readings, same scan source. Excludes hidden interfaces from any historical inference.
"""
from pathlib import Path
import json, csv
import numpy as np, manifold3d as m
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
from trace import controls,get
F=15.3
raw={'R':[(888,394),(888,413),(885,420),(873,425),(868,436),(870,450)],
     'L':[(536,381),(536,403),(541,411),(555,418),(560,430),(557,447)]}
sl=21/47
def frame(side):
 d=controls[side];r=get(d);f=np.array(r['head_axis']);n=np.array([f[1],-f[0]])*d['side']
 local=np.stack([f,n]);po=np.array(r['A']);sc=r['px_mm1']
 return local,po,sc
MN=np.array([[-1,-sl],[-sl,1]])/np.hypot(1,sl);pivot=np.array([-56.5,54])
def deproject(side,p):
 local,po,sc=frame(side)
 return pivot+(np.array(p)-po)@local.T@MN/(sc*F)
def in_page(side,u):
 local,po,sc=frame(side)
 return po+(np.array(u)-pivot)@MN.T@local*(sc*F)
def silhouette(a):
 h=a['A01'];mesh=m.Manifold(m.Mesh64(np.array(h['v']),np.array(h['f'],np.uint64)))
 z=mesh.transform(((0,1,0,0),(0,0,1,0),(1,0,0,0))).project()
 return [np.vstack((q,q[0])) for q in z.to_polygons()]
def edges(a):return unary_union([LineString(p)for p in silhouette(a)])
def interfaces(f):
 return {tuple(r[:2]) for r in json.load(open(f+'_check.json'))['contacts'] if r[2]>=100}
if __name__=='__main__':
 d={};table=[]
 for ver,f in [('A01','baseline'),('A02','reopen')]:
  source=json.load(open(f+'.json'));g=edges(source)
  d[ver]={}
  for side,pp in raw.items():
   pts=deproject(side,pp)
   assert abs(in_page(side,pts)-pp).max()<1.e-7
   delta=[g.distance(Point(t))*F for t in pts]
   rms=float(np.mean(np.square(delta))**.5)
   d[ver][side]=dict(observed_px=pp,est_yz_fen=pts.tolist(),nearest_mm=delta,rms_mm=rms)
   print(ver,side,'rms %.3f'%rms, np.round(delta,1))
   for i,(p,t,v)in enumerate(zip(pp,pts,delta)):table.append([ver,side,i+1,*p,*np.round(t,4),round(v,3)])
 Path('shoulder.json').write_text(json.dumps(d,indent=1))
 with open('shoulder.csv','w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f);w.writerow('版本 侧别 读点编号 图像x 图像y 推定Y分 推定Z分 距投影外缘最近距离mm'.split());w.writerows(table)
 assert all(d['A01'][s]['rms_mm']>d['A02'][s]['rms_mm'] for s in 'RL') and d['A02']['L']['rms_mm']<F
 assert len(interfaces('baseline'))==137 and interfaces('reopen')==interfaces('baseline')
 for key in ('stock','reopen'):
  j=json.load(open(key+'_check.json'));assert not j['missing'] and not j['blocked']

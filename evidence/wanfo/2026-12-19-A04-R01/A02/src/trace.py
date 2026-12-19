"""2D chart reads of Appendix 1-5. Working pixel coordinates only. Photographic evidence is separate."""
import numpy as np, math, json,csv
from pathlib import Path
from math import hypot
# x right, y down. Anchor points on the printed red guides, not the circle centers.
# Each scale is solved from two neighbouring annotated heights. Markers from the same image.
controls={
'R':dict(a1=[415,326],a2=[980,606],b1=[528,69],b2=[1175,441],au=[680,354],ad=[667,458],bu=[1068,237],bd=[1061,325],t1=[978,604],t2=[1159,542],dims=[[174,321],[172,311],[162,297],[174,320]],side=1),
'L':dict(a1=[1369,170],a2=[479,594],b1=[950,6],b2=[23,534],au=[774,340],ad=[784,457],bu=[327,176],bd=[336,306],t1=[441,612],t2=[223,551],dims=[[192,317],[197,313],[193,312]],side=-1)}
def line_inter(p,q,u,v):
 p,q,u,v=map(lambda x:np.array(x,dtype=float),(p,q,u,v))
 e=(q-p)/np.linalg.norm(q-p)
 r=np.linalg.solve(np.stack((e,u-v),axis=1),u-p)
 return p+e*r[0],e
def get(d):
 A,f=line_inter(d['a1'],d['a2'],d['au'],d['ad'])
 B,g=line_inter(d['b1'],d['b2'],d['bu'],d['bd'])
 # horizontal and vertical drawing scale assumed equal
 s=sum(w for w,k in d['dims'])/sum(k for w,k in d['dims'])
 sc1=sum(w for w,k in d['dims'][:2])/sum(k for w,k in d['dims'][:2])
 sc2=sum(w for w,k in d['dims'][2:])/sum(k for w,k in d['dims'][2:])
 out={'A':A.tolist(),'B':B.tolist(),'head_axis':f.tolist(),'upper_axis':g.tolist(),'px_mm':s,'px_mm1':sc1,'px_mm2':sc2,'delta_deg':math.degrees(math.acos(np.dot(f,g)))}
 for i,(o,k,sc) in enumerate(((A,f,sc1),(B,g,sc2)),1):
  z=(np.array(d['t'+str(i)])-o)/sc
  out['along%d'%i]=float(np.dot(z,k))
  out['normal%d'%i]=float(np.dot(z,[-k[1]*d['side'],k[0]*d['side']]))
 return out
if __name__=='__main__':
 reads={}
 for side,d in controls.items():
  q=get(d);print(side,q)
  rng=np.random.default_rng(2702)
  res=[]
  for _ in range(2000):
   z={k:(np.array(v)+rng.uniform(-3.,3.,2)) if k not in ('side','dims') else v for k,v in d.items()}
   z['dims']=[[w+rng.uniform(-4.,4.),v] for w,v in d['dims']]
   m=get(z);res.append([m[k] for k in ['along1','along2','delta_deg']])
  q['simulation_05_95']=np.quantile(res,[.05,.95],axis=0).tolist()
  print(q['simulation_05_95'])
  reads[side]=q
 Path('traces.json').write_text(json.dumps(dict(control=controls,result=reads),indent=1))

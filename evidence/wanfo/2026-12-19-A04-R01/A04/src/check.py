"""Read only declared units and independent contacts. Every route uses direct measured bearings."""
import json,sys
import numpy as np
from pathlib import Path
from collections import Counter
F=15.3
tag=sys.argv[1]
A=json.load(open('A03.json'))
D=json.load(open(tag+'.json'))
C=json.load(open(tag+'_check.json'))
pilot=tag=='pilot'
edges={(a,b):t for a,b,t,g,r in C['contacts'] if t>=100}
req={(i,k) for k,d in D.items() for i in d['parents']}
assert len(req)==C['requested'] and req<=edges.keys()
assert C['reachable']==len(D)==len(C['order'])==len(set(C['order']))
assert not C['blocked'] and not C['missing']
if tag!='reopen':assert C['vol_mm3']<.01
def dims(d):v=np.array(d['v']);return np.array([v.min(0),v.max(0)])
def dim(k):return dims(D[k])
def center(k):return dim(k).mean(0)
def near(a,b,t=.003):
 assert np.all(np.abs((np.array(a)-b)*F)<t),(a,b)
def route(k,delete=None):
 s={k}
 for parent in C['order']:
  if parent in s and parent!=delete:
   s.update(b for a,b in edges if a==parent and b!=delete)
 return s
roots={s+n+'P01' for s in ('E_','W_')for n in ([''] if pilot else ['','N'])}
assert {k for k in D if not D[k]['parents']}==roots
assert set.union(*[route(a)for a in roots])==set(D)
report=dict(objects=len(D),specified=len(req),found=len(edges),min_mm2=min(edges[q] for q in req),vol_mm3=C['vol_mm3'],over_001=len(C['above_0_01mm3']),pairs=C['pairs'],projected=C['common_xy'],reached=C['reachable'])
report['controls_mm']={k:round((290-np.ptp(dims(A[k])[:,0]))*F,4)for k in ('P02','T02')}
report['paths']={}
for n,p,y,sign in [('','I_',0,1)]+([] if pilot else [('N','NI_',700,-1)]):
 x='X_'+n; post={s+n+'P01'for s in ('W_','E_')}
 for s,v in [('W_',-145),('E_',145)]:
  near(center(s+n+'P01')[:2],[v,y])
  assert p+'P' in route(s+n+'P01')
 near(center(p+'D0')[:2],[0,y])
 near(dim(p+'H1')[:,2],[33,47]);near(dim(p+'H2')[:,2],[54,68])
 near(center(p+'D2A')[1],y-sign*48);near(center(p+'D3B')[1],y+sign*48)
 assert (dim(p+'H1')[:,1]-y).dot([.5,.5])*sign<0
 assert not any(k.startswith(p) and k[len(p):] in ['A01','A02'] for k in D)
 chains=[['@P02','P','D0','G','H1','D1A','H2','D2A','L','D3E','@F04','D4A','@F07'],['@P02','P','D0','G','H1','D1A','H2','D2B','Y','D3B','@F05','D4B'],['@P02','P','D0','G','D1E','@F01','D2E','@F02','Y','D3C','@F03','D4C','@F06','D5C','@F08']]
 for j,ch in enumerate(chains):
  seq=[x+c[1:] if c[0]=='@' else p+c for c in ch]
  if not pilot and j!=1:seq.append(n+'R14')
  report['paths'][p+str(j)]=[ [a,b,edges[a,b]] for a,b in zip(seq,seq[1:])]
 assert {a for a,b in edges if b==x+'F07'}=={p+'D4A','E_'+n+'DA','W_'+n+'DA'}
 near(dim(x+'F07')[0,2],117)
 for g in [p+'D4A','E_'+n+'DA','W_'+n+'DA']:
  assert (x+'F04',g) in edges
 remove=p+'P'
 assert {a for a,b in edges if b==p+'D0'}=={remove}
 assert p+'D0' not in set.union(*(route(a,remove)for a in roots))
 report[p+'removed']=sorted(set(D)-{remove}-set.union(*(route(a,remove)for a in roots)))
 if not pilot:
  assert not any(a.startswith(p) and b==x+'T02' for a,b in edges)
  for t in ['P02']+['F%02d'%i for i in range(1,9)]+['JF','KF','UF','VF']:
   near(dim(x+t)[:,0],[-219,219])
   assert x+t in route('W_'+n+'P01') and x+t in route('E_'+n+'P01'),x+t
print({a:b for a,b in report.items() if a!='paths'})
if pilot:
 Path('pilot_verified.json').write_text(json.dumps(report,indent=1))
 sys.exit()
poles=['T02','UQ','VQ','MQ','NVQ','NUQ','NT02']
seats=[];ends=[]
for k,(y,z) in zip(poles,[(-48-703/F,113),(115,201),(230,262),(350,344),(470,262),(585,201),(748+731/F,113)]):
 name='X_'+k
 near(center(name),[0,y,z])
 near(dim(name)[:,0],[-221,221])
 for s in ['W_','E_']:
  q=s+A[k]['parents'][0]
  seats.append([q,name,edges[q,name]])
for n in ('','N'):
 for j,x in enumerate(range(-208,209,16),1):
  for i,k in enumerate(('R','S','W')):
   r=n+k+('%02d'%j)
   near(center(r)[0],x)
   for t in (poles if not n else poles[::-1])[i:i+2]:
    a='X_'+t;ends.append([a,r,edges[a,r]])
  assert (n+'R%02d'%j,n+'E%02d'%j) in edges
assert len(seats)==14 and len(ends)==324
report.update(purlin_bearings=seats,rafter_bearing_count=len(ends),rafter_min_mm2=min(q[-1] for q in ends),fly=54)
west={'T01':1760,'NT01':1790,'UT':1740,'VT':1760,'MT':1755,'UX':1007,'NUX':1009,'VX':1001,'MF':980,'KY':893,'JX':1013,'JY':963,'JH':1721,'JV':1729}
for k,length in west.items():near(np.ptp(dim('W_'+k)[:,int(k in ['JY','JV','KY'])]),length/F)
report['west_mm']=west
east=[]
for k,d in D.items():
 if k.startswith('E_'):
  h=k[2:]
  if h in ['DA','NDA']:continue
  ea=A[h];near(np.array(d['v'])-[145,0,0],np.array(ea['v']));assert ea['f']==d['f'];east.append(k)
report['fixed_east']=len(east)
report['sets']=dict(Counter(k.split('_')[0] if '_' in k else 'roof' for k in D))
if tag=='reopen':
 r=json.load(open('stock.json'))
 orig=json.load(open('stock_check.json'))
 assert {(a,b)for a,b,t,*_ in orig['contacts'] if t>=100}==set(edges)
 drift={k:np.linalg.norm(np.array(v['v'])-r[k]['v'],axis=1).max()*F for k,v in D.items()}
 report['max_vertex_mm']=max(drift.values());assert report['max_vertex_mm']<.003
 report['worst_vertex']=max(drift,key=drift.get)
 assert C['order']==orig['order']
 report['min_obstruction_gap_mm']=min(g for a,b,t,g,r in C['contacts'])
 print(report['max_vertex_mm'],report['min_obstruction_gap_mm'])
print(report['fixed_east'],report['sets'],len(seats),len(ends))
Path(tag+'_verified.json').write_text(json.dumps(report,indent=1))

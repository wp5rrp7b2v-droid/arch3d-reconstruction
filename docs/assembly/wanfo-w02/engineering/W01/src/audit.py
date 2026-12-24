import json,hashlib,glob,zipfile,math
import numpy as np,manifold3d as m,shapely as sh
from pathlib import Path
P=Path('W01/data');F=15.3;R=2**.5
B=json.load(open('prior/A14/actual.json'));contacts=json.load(open('prior/A14/actual_all_check.json'))['contacts']
K=['NW_BA1','NW_BA2']
def solid(d):
 a=m.Manifold(m.Mesh64(np.array(d['v'],float),np.array(d['f'],np.uint64)));assert a.status()==m.Error.NoError;return a
def verts(a):return a.to_mesh64().vert_properties[:,:3]
def tz(v):
 x,y,z=v.T;return np.c_[((y-700)-(x+375))/2,z]
def extent(a):
 v=tz(verts(a));return [*v.min(0),*v.max(0)]
def section(a,side=False,t=0):
 # diagonal section: (+t = outward NW, z up); slice central width u=0
 A=a.translate((375,-700,0))
 if side:M=[[1/R,1/R,0,0],[0,0,1,0],[-1/R,1/R,0,0]]
 else:M=[[-1/R,1/R,0,0],[0,0,1,0],[1/R,1/R,0,0]]
 s=A.transform(M).slice(t*R if side else t)
 g=sh.Polygon()
 for poly in s.to_polygons():g=g.symmetric_difference(sh.Polygon(poly).buffer(0))
 return g
def dump(n,a): (P/n).write_text(json.dumps(a,ensure_ascii=False,indent=2))
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
orig=json.load(open('W01/ref/a06.json'))
out={};profiles={}
def coords(k,v):
 a=np.array(v['v'],float);a[:,0]*=1 if k.startswith(('NW','SW')) else -1
 if k.startswith(('K','SW')):a[:,1]=700-a[:,1]
 return a
def hd(a,b):
 d=np.linalg.norm(a[:,None]-b[None,:],axis=2);return max(d.min(0).max(),d.min(1).max())*F
for k in K:
 a=solid(B[k]);p=section(a);v=np.array(B[k]['v']);c=k[3:]
 delta={i:hd(v,coords(i,B[i+'_'+c])) for i in ['K','SW','Q']}
 delta['A06_K']=hd(v,coords('K',orig['K_'+c]))
 def cut(t):return p.intersection(sh.LineString([(t*R,0),(t*R,200)])).bounds
 tail=extent(a);cuts=[cut(t) for t in (15,32,37)]
 out[k]=dict(max_vertex_dist_mm=delta,extent_tz=tail,run_in_mm=-tail[0]*R*F,cuts=cuts,angle_deg=math.degrees(math.atan((cuts[0][1]-cuts[2][1])/(22*R))),h32=cuts[1][3]-cuts[1][1],vol_l=a.volume()*F**3/1e6)
 print(k,out[k])
 profiles[k]=sh.to_geojson(p)
for k in ['NW_C4','NW_C6','NW_B2','NW_C2','NW_C3','NW_XF05','NW_YF05','NW_I3B','NW_I4B','NW_BY','NW_XF01','NW_YF01','NW_XF02','NW_YF02','NW_D2BN']:
 if k in B:profiles[k]=sh.to_geojson(section(solid(B[k])))
dump('profiles.json',profiles)
dump('tails.json',out)
def face(k,z,up):
 v=np.array(B[k]['v']);a=v[np.array(B[k]['f'])];n=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);sel=(np.max(abs(a[:,:,2]-z),axis=1)<1e-4)&(n[:,2]*up>0)
 return sh.union_all(sh.polygons(a[sel,:,:2])) if sel.any() else sh.Polygon()
ledger=[r for r in contacts if r[0] in K or r[1] in K]
dump('original_contacts.json',ledger)
for j in ['NW_XF05','NW_YF05']:
 g=face(K[0],105,-1).intersection(face(j,105,1));print('SEAT',j,g.area*F**2, (tz(np.c_[sh.get_coordinates(g),np.zeros(len(sh.get_coordinates(g)))])[:,0]).tolist()[:10])
for tag in ['r01_pair','endplane','core']:
 D=json.load(open('R02/work/'+tag+'_reopen.json'));assert all(B[k]==D[k] for k in B)
 result={};res=[]
 for k in sorted(set(D)-set(B)):
  a=solid(D[k]);lo=verts(a).min(0);hi=verts(a).max(0)
  obstacles={};rows=[]
  for j,d in B.items():
   v=np.array(d['v'])
   if (np.minimum(v.max(0),hi)-np.maximum(v.min(0),lo)<=0).any():continue
   b=solid(d);x=a^b;vol=x.volume()*F**3
   if vol>.01:
    obstacles[j]=b;rows.append(dict(id=j,name=d['name'],mm3=vol,tz=extent(x)))
  q=json.load(open('R02/work/'+tag+'_reopen_check.json'))
  assert set(obstacles)==set(r['a'] for r in q['overlaps'] if r['b']==k)
  rec=dict(overlaps=rows,portion=sum(x['mm3'] for x in rows if x['id'] in K)/sum(x['mm3'] for x in rows),residual={})
  for case,exclude in [('all',[]),('ignore_BA',K),('only_BA',list(set(obstacles)-set(K)))]:
   if not set(obstacles)&set(K) and case!='all':continue
   remainder=a
   for j,b in obstacles.items():
    if j not in exclude:remainder=remainder-b
   parts=[dict(extent=extent(x),mm3=x.volume()*F**3) for x in remainder.decompose() if x.volume()*F**3>.01]
   parts.sort(key=lambda q:-q['mm3'])
   rec['residual'][case]=dict(parts=parts,removed_l=(a.volume()-remainder.volume())*F**3/1e6)
   print(tag,k,case,len(parts),[np.round(x['extent'],2).tolist() for x in parts[:4]])
  result[k]=rec
  if tag=='r01_pair':
   profiles[k]=sh.to_geojson(section(a))
   for j,b in obstacles.items():profiles[j]=sh.to_geojson(section(b))
   for t in [-48,-40,-30,-24,-20,-15,-10,-6,-3,-1]:
    g=section(a,True,t);pr={j:section(b,True,t).intersection(g) for j,b in obstacles.items()};free=g.difference(sh.union_all(list(pr.values())))
    r=dict(k=k,t=t,stock=g.area*F**2,free=free.area*F**2,ids={j:p.area*F**2 for j,p in pr.items() if p.area>1e-7})
    res.append(r)
    if t in (-48,-24,-15,-6,-1):print(t,round(r['free']),list(r['ids']))
    if t in (-48,-24,-15,-6,-1):dump(k.split('_')[1]+str(t)+'.json',{j:sh.to_geojson(geo) for j,geo in dict(pr,stock=g,free=free).items() if geo.area>1e-7})
 dump(tag+'.json',result)
 if res:dump('transverse.json',res)
dump('profiles.json',profiles)

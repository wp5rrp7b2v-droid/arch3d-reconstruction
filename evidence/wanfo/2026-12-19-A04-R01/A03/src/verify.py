"""No import from the generator. Evaluate the geometry saved and re-opened by Blender."""
import numpy as np, json,hashlib,csv
from pathlib import Path
from itertools import combinations
get=lambda n:json.load(open(n+'.json'))
A,S,O=get('A02'),get('stock'),get('reopen')
J=get('reopen_check');T=get('stock_check')
assert all(not h['blocked'] and not h['missing'] and h['reachable']==h['objects']==len(S) and h['pairs']==len(S)*(len(S)-1)//2 for h in [T,J])
assert J['order']==T['order'] and T['vol_mm3']<.01
assert J['sha256']==hashlib.sha256(Path('reopen.json').read_bytes()).hexdigest()
F=15.3
V={k:np.array(t['v']) for k,t in O.items()}
assert all(O[k]['f']==S[k]['f'] for k in S)
assert all(np.isfinite(v).all() for v in V.values())
equal=[k for k in A if A[k]==S[k]]
assert len(equal)==55 and set('A01 A02 D20S P02 Y01 Y02 L01 T01'.split())<=set(equal)
shifts={k:float(abs(V[k]-np.array(S[k]['v'])).max())*F for k in S}
assert max(shifts.values())<.001
ar={(a,b):x for a,b,x,g,l in J['contacts'] if x>=100}
ar0={(a,b) for a,b,x,g,l in T['contacts'] if x>=100}
assert set(ar)==ar0
# Directed lower-to-upper paths determined from surfaces. Require every body to touch a path from a post.
roots={};Aorder=J['order']
for i,k in enumerate(Aorder):
 below=[a for a,b in ar if b==k]
 assert all(a in Aorder[:i] for a in below)
 if k in ('P01','NP01'):roots[k]={k};continue
 assert set(S[k]['parents'])<=set(below) and below,k
 roots[k]=set.union(*(roots[b] for b in below))
assert all(len(roots[k])==2 for k in ['B01','B02','B03','B04','UQ','VQ','MQ','NVQ','NUQ','MP'])
def mid(k):return (V[k].min(0)+V[k].max(0))*.5
def bounds(k):return V[k].min(0),V[k].max(0)
axes=['T02','UQ','VQ','MQ','NVQ','NUQ','NT02']
# Infer purlin centres at the free cut ends, outside the rebates.
ys=np.array([-(48+703/F),115,230,350,470,585,700+48+731/F])
zs=np.array([113,201,262,344,262,201,113])
coords=[]
for k,y,z in zip(axes,ys,zs):
 a=V[k];a=a[a[:,0]==a[:,0].max(),1:]
 c=(a.min(0)+a.max(0))*.5
 assert np.allclose(np.linalg.norm(a-c,axis=1)*F,9*F,atol=.004)
 assert max(abs(c-[y,z]))*F<.02,(k,c)
 coords.append(c)
p0,p1=[mid(k)[1] for k in ['P01','NP01']]
assert abs(F*(p1-p0)-10710)<.02
zbase=V['P01'][:,2].max()
assert zbase==V['NP01'][:,2].max()==0
for k,dims in zip(['B01','B02','B03','B04'],[[29,-25,725,54,86],[16,-16,716,117,139],[20,110,590,163,191],[18,225,475,224,250]]):
 a,b=bounds(k)
 assert max(abs(np.array([b[0]-a[0],a[1],b[1],a[2],b[2]])-dims))*F<.02
# Count both ends independently of design parent lists.
landings=[]
for side in ('','N'):
 for num in range(1,10):
  for row,lower in zip('RSW',[(side+'T02',side+'UQ'),(side+'UQ',side+'VQ'),(side+'VQ','MQ')]):
   k=side+row+str(num).zfill(2)
   assert all((i,k) in ar for i in lower)
   landings.extend(ar[i,k] for i in lower)
  assert (side+'R%02d'%num,side+'E%02d'%num) in ar
assert len(landings)==108
# A02 negative control. Fit the plane to the original low flat of the actual R05.
v=np.array(A['R05']['v'])
f=lambda y:min(z for x,t,z in v if abs(t-y)<1e-5)
y1,y2=min(v[:,1]),max(v[:,1])
k0=(f(y2)-f(y1))/(y2-y1)
zold=f(y1)+(115-y1)*k0
assert -7.65<(zold-208)*F<-7.45
# Figure 11 on printed p.277. Rectify only the two pillar crowns. Picks in the rotated raster.
picks=[[445,1025],[998,792],[1299.5,635],[1616.5,417],[1932,632],[2235,790],[2787,1022]]
a=np.array([696,1313]);b=np.array([2536,1310])
sz=np.array([(b-a),[(b-a)[1],-(b-a)[0]]],float)/700
projs=np.array(coords)@sz+a
res=projs-picks
D=dict(mesh_count=len(S),pairs=J['pairs'],common_xy=J['common_xy'],faces=sum(len(q['f'])for q in S.values()),requested=J['requested'],all_ge100=len(ar),unchanged=equal,changed=[k for k in A if k not in equal],purlin_centres_fen=dict(zip(axes,np.array(coords).tolist())),post_pitch_mm=F*(p1-p0),height_mm=F*(coords[3][1]-coords[0][1]),projected_seats=len(landings),min_rafter_seat_mm2=min(landings),min_design_mm2=min(x for a,b,x,g,l in J['contacts'] if l=='design'),max_delta_mm=max(shifts.values()),max_contact_penetration_mm=-min(g for a,b,x,g,l in J['contacts']),max_intersection_mm3=J['vol_mm3'],over_0_01mm3=len(J['above_0_01mm3']),A02_extrapolation_error_mm=(zold-208)*F,plate11=dict(column_picks=[a.tolist(),b.tolist()],picks=picks,projs_px=projs.tolist(),differences_px=res.tolist(),dist_px=np.linalg.norm(res,axis=1).tolist()))
Path('verified.json').write_text(json.dumps(D,indent=2,ensure_ascii=False))
with open('../parts.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['几何顺序','编号','名称','指定下承件','直接接触的下方构件','通至柱','依据','限定','X包围尺寸 mm','Y包围尺寸 mm','Z包围尺寸 mm'])
 for i,k in enumerate(Aorder,1):
  t=O[k];w.writerow([i,k,t['name'],' '.join(t['parents']),' '.join(a for a,b in ar if b==k),' '.join(sorted(roots[k])),t['ref'],t['note'],*np.round((V[k].max(0)-V[k].min(0))*F,3)])
with open('../contacts.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['下件','下件名称','上件','上件名称','共面接触水平投影 mm²','最小竖向间隔 mm','类别'])
 for a,b,x,g,l in J['contacts']:
  w.writerow([a,O[a]['name'],b,O[b]['name'],x,g,'指定'if l=='design' else '附带'])
print('Checks passed',D['mesh_count'],D['faces'],D['min_rafter_seat_mm2'],D['A02_extrapolation_error_mm'],np.around(res,2))

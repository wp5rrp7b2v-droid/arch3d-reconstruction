from plane import *
import manifold3d as m
from shapely.affinity import translate
from functools import lru_cache
import hashlib
B=json.load(open('prior/A14/actual.json'))
assert len(B)==1695 and all(D[k]==d for k,d in B.items())
E=json.load(open('R02/work/endplane_reopen.json'))
assert all(E[k]==d for k,d in B.items())
R=sqrt(2);G='A15R02_LOWER_GAUGE'
def save(n,a): (P/(n+'.json')).write_text(json.dumps(a,ensure_ascii=False,indent=2))
def mesh(d):
 a=m.Manifold(m.Mesh64(np.array(d['v'],float),np.array(d['f'],np.uint64)));assert a.status()==m.Error.NoError;return a
@lru_cache(None)
def obj(k):return mesh(D[k])
def loc(a):
 v=a.to_mesh64().vert_properties[:,:3];x,y,z=v.T
 return np.c_[(x+375+y-700)/R,z,(y-700-x-375)/2]
def sec(k,t):
 a=obj(k).translate((375,-700,0)).transform([[1/R,1/R,0,0],[0,0,1,0],[-1/R,1/R,0,0]])
 g=s.Polygon()
 for p in a.slice(t*R).to_polygons():g=g.symmetric_difference(s.Polygon(p).buffer(0))
 return g
def face(a,z,direction):
 q=a.to_mesh64();v=q.vert_properties[:,:3];tr=v[q.tri_verts];n=np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0])
 sel=(np.max(abs(tr[:,:,2]-z),axis=1)<1e-5)&(n[:,2]*direction>1e-9)
 return s.union_all(s.polygons(tr[sel,:,:2])) if sel.any() else s.Polygon()
def proj(g):
 x,y=s.get_coordinates(g).T;t=(y-700-x-375)/2;return [float(t.min()),float(t.max())]
def footprint(a,z):
 q=face(a,z,-1); hits={}
 for k in fits:
  if bounds[k][0][2]-1e-5<=z<=bounds[k][1][2]+1e-5:
   g=q.intersection(face(obj(k),z,1))
   if g.area*F**2>.01:
    masks={}
    for j in fits:
     if j==k or not bounds[j][0][2]<=z<bounds[j][1][2]:continue
     u=s.Polygon()
     for p in obj(j).slice(z+1e-5).to_polygons():u=u.symmetric_difference(s.Polygon(p).buffer(0))
     if g.intersection(u).area*F**2>.01:masks[j]=u
    hits[k]=dict(area=g.area*F**2,t=proj(g),covered_by=list(masks),free_area=g.difference(s.union_all(list(masks.values()))).area*F**2)
 return hits
bounds={k:(np.min(d['v'],0),np.max(d['v'],0)) for k,d in B.items()}
a=mesh(E[G]);ax=np.array(obj(L).bounding_box()).reshape(2,3)
fits=[k for k,(lo,hi) in bounds.items() if np.all(hi[:2]>=ax[0,:2]) and np.all(lo[:2]<=ax[1,:2])]
def trial(bar,z):
 hit={};rem=bar;bb=np.array(bar.bounding_box()).reshape(2,3)
 for k in fits:
  lo,hi=bounds[k]
  if np.any(hi<=bb[0]) or np.any(lo>=bb[1]):continue
  x=bar^obj(k);vol=x.volume()*F**3
  if vol>.01:
   t=loc(x)[:,2];hit[k]=[vol,t.min(),t.max()];rem=rem-obj(k)
 return dict(z=z,count=len(hit),cross=hit,parts=[u.volume()*F**3 for u in rem.decompose() if u.volume()*F**3>.01],seats=footprint(bar,z))
key=['NW_D2BN','NW_R1X','NW_R1Y','NW_I3B','NW_R2X','NW_R2Y','NW_I4B','NW_XF05','NW_YF05']
# Outer end plane includes only t <= limit. Clip by halfspace in (x,y) coordinates.
def limit(bar,t):
 # y - x - 1075 <= 2t
 return bar.trim_by_plane((1,-1,0),(-1075-2*t)/R)
out={'base':trial(obj(L),58),'end58':trial(a,58),'end54':trial(a.translate((0,0,-4)),54)}
assert out['base']['count']==14 and out['end58']['count']==13
limit_t=min(v[1]for v in out['end58']['cross'].values())
print('FIRST',limit_t)
for t in [limit_t,-72]:
 q=limit(a,t);print(loc(q)[:,2].min(),loc(q)[:,2].max());assert abs(loc(q)[:,2].max()-t)<.0001
 out['limit'+str(t)]=trial(q,58)
for tag,r in out.items():print(tag,r['count'],len(r['parts']),r['seats'])
save('trials',out)
records={}
for t in [-48.5,-48,-47.5,-24]:
 width=94/F;box=s.box(-width,51,width,105)
 ids=list(possible(t))
 raw={k:sec(k,t).intersection(box) for k in ids}
 other={k:cut(k,t).intersection(box) for k in ids}
 diff={k:raw[k].symmetric_difference(other[k]).area*F**2 for k in ids}
 print(t,'two-method max difference',max(diff.values()))
 assert max(diff.values())<.01
 free=box.difference(s.union_all(list(raw.values()))).area*F**2
 free2=box.difference(s.union_all(list(other.values()))).area*F**2
 print(t,'free',free,free2)
 records[t]={'bands':{k:[g.area*F**2,*g.bounds]for k,g in raw.items() if g.area>1e-7},'free_mm2':free,'free2_mm2':free2,'max_diff_mm2':max(diff.values())}
 if t==-48:
  assert free<.01 and free2<.01
  save('station',{k:s.to_geojson(g) for k,g in raw.items() if g.area>1e-7})
  old=s.union_all([raw[k] for k in key[1:7]])
  records[t]['shift_up_four_free_mm2']=cut(L,t).difference(translate(old,yoff=4)).area*F**2
  print(records[t])
save('sections',records)
# 2D boundary at west beam and central vertical trace
west=sec('W_B01',-216);print('West at -216',west.bounds)
profiles={}
for k in list(possible(-48))+['NW_C2','NW_C3','NW_XF01','NW_YF01','NW_XF02','NW_YF02','NW_B2','NW_B1',L,'W_B01']:
 q=obj(k).translate((375,-700,0)).transform([[-1/R,1/R,0,0],[0,0,1,0],[1/R,1/R,0,0]])
 g=s.Polygon()
 for p in q.slice(0).to_polygons():g=g.symmetric_difference(s.Polygon(p).buffer(0))
 profiles[k]=s.to_geojson(g)
save('profiles',profiles)
C=json.load(open('prior/A14/actual_all_check.json'))['contacts'];affected=[r for r in C if set(r[:2])&set(key[1:7])]
save('contact_dependencies',affected);print('contacts',len(affected))
tops={}
for t in [-48,-24]:
 u,v=sec('NW_B2',t),cut('NW_B2',t)
 tops[t]=[u.bounds,v.bounds];assert abs(u.bounds[3]-v.bounds[3])<1e-5
slab=m.Manifold.cube((188/F,54,R),center=True).transform([[1/R,0,1/R,-327],[1/R,0,-1/R,652],[0,1,0,78]])
left=slab;parts={}
for k in key:
 parts[k]=(slab^obj(k)).volume()*F**3;left=left-obj(k);assert left.status()==m.Error.NoError
check=dict(tops=tops,slab_mm3=slab.volume()*F**3,by_part_mm3=parts,remaining_mm3=left.volume()*F**3,distances_mm=[v*R*F for v in [48,56.25,39.33795166015625,56.25-39.33795166015625]],diff_58_only=sorted(set(out['end58']['cross'])-set(out['end54']['cross'])),diff_54_only=sorted(set(out['end54']['cross'])-set(out['end58']['cross'])))
save('volume',check);print(check)
assert left.volume()*F**3 < .01 and np.isclose(slab.volume()*F**3,188*54*F*R*F)
assert all(records[t]['free_mm2']<.01 and records[t]['free2_mm2']<.01 for t in [-48.5,-48,-47.5])
assert all(v['count']==0 and not v['seats'] for k,v in out.items() if k.startswith('limit'))
out['end51']=trial(a.translate((0,0,-7)),51)
out['end64max']=trial(a.translate((0,0,86-325/F-58)),86-325/F)
for k in ('end51','end64max'):print(k,out[k]['count'],len(out[k]['parts']),out[k]['seats'])
save('trials',out)
# In transformed frame, z is normal to an end plane. Only opposing coplanar faces count.
def flat_contact(bar,k,mat,z):
 b=bar.transform(mat);c=obj(k).transform(mat)
 return face(b,z,1).intersection(face(c,z,-1)).area*F**2
xmat=[[0,1,0,0],[0,0,1,0],[1,0,0,0]]
tmat=[[-1/R,-1/R,0,0],[0,0,1,0],[-1/R,1/R,0,-1075/R]]
short=limit(a,limit_t)
endtest={k:flat_contact(short,k,tmat,limit_t*R) for k in fits}
inner={k:flat_contact(short,k,xmat,-159.5) for k in fits}
checks=dict(pairs=len(fits),outer_mm2={k:v for k,v in endtest.items() if v>.01},inner_mm2={k:v for k,v in inner.items() if v>.01},inner_beam_x_bounds=[b[0]for b in bounds['W_B01']])
save('endcontacts',checks);print(checks)
def plan(g):
 def mapxy(x,y):return ((y-700-x-375)/R,(x+375+y-700)/R)
 return s.transform(g,mapxy,interleaved=False)
foot=face(a,58,-1)
save('plan',{k:s.to_geojson(plan(g)) for k,g in {'full':foot,'stop':face(short,58,-1),'seat':foot.intersection(face(obj('NW_B2'),58,1)),'seat2':foot.intersection(face(obj('NW_C2'),58,1))}.items()})
assert not checks['outer_mm2'] and abs(checks['inner_mm2']['W_B01']-24948.123)<.01
assert [(out[n]['count'],len(out[n]['parts'])) for n in ('end51','end54','end58','end64max')]==[(9,2),(13,2),(13,2),(12,2)]
print('W02_DIAGNOSTICS_REPRODUCED_NO_ASSEMBLY_APPROVAL')

"""Re-evaluate the actual projected positions and every geometrical bearing (source and Blender)."""
from common import *
from form import F,box
import sys
tag=sys.argv[1]
D=read(tag);C=read(tag+'_check');A=read('R01');J=read('R01_check');S=read('measurements')
assert checksum(tag+'.json')==C['sha256'] and checksum('R01.json')==J['sha256']
pilot=tag=='pilot';back=tag=='reopen'
if back:
 assert checksum('R01_back.json')=='1cd2e1975084673153b3efc6e00dc30fd818879ede5d9854fa30540584c6f9ce'
 A=read('R01_back')
H=locs(D);old=locs(A)
assert sorted(H)==[26,47,68,89,110,131]
def stations(h,i):return sorted({p[i]for p in H[h]})
def compare(mode,data,expected):
 assert len(data)==len(expected),(mode,data,expected)
 return round(float(max(abs(a-b)for a,b in zip(data,expected))),4)
err={}
for i,name in enumerate(['front','side']):
 diff={z:compare(name,stations(z,i),s['fen'])for z,s in zip(H,S['samples'][name])}
 err[name]=diff
 assert max(diff[z]for z in H if z>=110)<1.5
assert max(err['front'].values())<1.5
for kind in ['top','bottom']:
 diff={}
 for y,r in zip([-48,0,48],S['samples'][kind]):
  xx=sorted({x for row in H.values()for x,yy in row if y==yy})
  diff[y]=compare(kind,xx,r['fen'])
 assert max(diff.values())<1.5
 err[kind]=diff
assert all(H[h]==old[h] for h in list(H)[:4])
assert {p for row in H.values() for p in row}=={p for row in old.values()for p in row}
assert [len(stations(h,0)) for h in H]==[1,3,3,3,5,3]
assert [len(H[h])for h in H]==[1,4,5,5,7,3]
assert set(H[110])-set(old[110])=={(-46,0),(46,0)} and set(H[131])-set(old[131])=={(-23,0),(23,0)}
assert all( len(i)==len(set(i)) for i in H.values())
if pilot:A={k:d for k,d in A.items()if local(k)}
assert set(A)==set(D)-set(add)
assert all(k in D for k in add)
def unchanged(k):return D[k]['v']==A[k]['v'] and D[k]['f']==A[k]['f']
assert sorted(k for k in A if not unchanged(k))==edits
assert all(D[k]==A[k] for k in A if k not in edits) if not pilot else True
cut={}
for k,(r,z0,z1) in zip(edits,[(52.5,96,110),(29,117,131),(31.5,131,138)]):
 b=solid(A[k]);a=solid(D[k])
 # No thickening, no changes beyond the agreed carving window. Compare sets rather than triangulation.
 plus=(a-b).volume()*F**3;outside=((b-a)-box(-r-.00001,r+.00001,694.99,705.01,z0-.00001,z1+.00001)).volume()*F**3
 assert abs(outside)<.01 and abs(plus)<.01,(k,plus,outside)
 cut[k]=[round(plus,7),round(outside,7)]
 assert np.allclose(dims(D[k]),dims(A[k]))
assert not C['blocked'] and not C['missing'] and C['reachable']==len(D)==len(C['order'])==len(set(C['order']))
if not back:assert not C['above_0_01mm3'] and C['vol_mm3']<=.01
geo=edges(C);base={e:a for e,a in edges(J).items()if set(e)<=set(A)}
requested={(i,k)for k,d in D.items()for i in d['parents']}
assert len(requested)==C['requested'] and requested<=set(geo)
assert not (set(base)-set(geo))
fresh=sorted(set(geo)-set(base))
assert len(fresh)==8 and all((a in add or b in add) and (a,b)in requested for a,b in fresh)
newrows=[[a,b,*geo[(a,b)]]for a,b in fresh]
assert all(abs(g)<.003 and ar>=100 for a,b,ar,g in newrows)
seats={}
for j,k in enumerate(add):
 l,u=edits[j//2:j//2+2];seats[k]=dict(lower=l,upper=u,foot=geo[l,k],top=geo[k,u])
 assert abs(geo[l,k][0]-12*10*F**2)<.2 and abs(geo[k,u][0]-17*10*F**2)<.2
roots={k for k in D if not D[k]['parents']}
assert roots==({'X_NP02'} if pilot else {'E_P01','W_P01','E_NP01','W_NP01'})
def reach(k):
 r={k}
 for a in C['order']:
  if a in r:r.update(b for q,b in geo if q==a)
 return r
assert set.union(*[reach(k)for k in roots])==set(D)
for k in add:
 assert k in reach('NI_P') and 'X_NF08' in reach(k)
 assert pilot or (k in reach('E_NP01') and k in reach('W_NP01') and 'NR14' in reach(k))
assert not any(a in ['NI_D4E','NI_D4W','NI_D4B']for a,b in geo)
diffarea=[[a,b,base[a,b][0],geo[a,b][0]]for a,b in base if abs(base[a,b][0]-geo[a,b][0])>1]
assert [(a,b)for a,b,_,__ in diffarea]==[('X_NF06','X_NF08')]
result=dict(source=C['sha256'],objects=len(D),pairs=C['pairs'],projected_pairs=C['common_xy'],requested=len(requested),found=len(geo),min_mm2=min(geo[q][0] for q in requested),all_reached=C['reachable'],missing=C['missing'],blocked=C['blocked'],vol_mm3=C['vol_mm3'],above_volume_threshold=len(C['above_0_01mm3']),unchanged=len(A)-3,addition_and_outside_mm3=cut,previous_contacts_retained=len(base),old_contact_area_changed_over_1mm2=diffarea,new_seats=seats,rows=H,scan_max_abs_station_delta_fen=err,front=[stations(z,0)for z in H],open_above=['NI_D4E','NI_D4B','NI_D4W'])
if not pilot:
 assert len(D)==727
 for k in (['X_'+p for p in ['T02','UQ','VQ','MQ','NVQ','NUQ','NT02']]+[c+r+'%02d'%i for c in ('','N')for i in range(1,28)for r in 'RSWE']):
  assert unchanged(k)
  assert {a for a,b in geo if b==k}=={a for a,b in base if b==k}
 assert all(unchanged(k)for k in A if k.startswith(('W_','E_','I_')))
 result['frozen']={'S_infill':sum(k.startswith('I_')for k in A),'purlins':7,'rafter_parts':216,'E_W':sum(k.startswith(('W_','E_'))for k in A)}
if back:
 orig=read('stock');q=read('stock_check')
 assert set(geo)==set(edges(q)) and q['order']==C['order']
 drift=max(np.linalg.norm(np.array(d['v'])-orig[k]['v'],axis=1).max()*F for k,d in D.items())
 assert drift<.003
 assert all(d['f']==orig[k]['f']for k,d in D.items())
 # F08 keeps the same *upper* surface touching the oblique rafters. Audit each inherited residual by pair.
 prev=read('R01_back_check')
 assert prev['sha256']==checksum('R01_back.json')
 def over(d):return {tuple(sorted([a,b])):v for a,b,v in d['above_0_01mm3']}
 ov=over(C);bv=over(prev)
 assert ov==bv and not any(set(ab)&set(add) for ab in ov)
 assert min(g for a,b,t,g,r in C['contacts'])==min(g for a,b,t,g,r in prev['contacts'])>-.003
 assert set(edges(prev))<=set(geo)
 result['float_residuals']=dict(inherited_pairs=len(ov),same_reported_volumes=True,involving_NF08=sum('X_NF08' in e for e in ov),new=0,added_dou=0)
 result.update(max_vertex_delta_mm=drift,min_gap_mm=min(g for a,b,t,g,r in C['contacts']))
from north import compare13
result['plate13']=compare13(H,old)
result['pass']=True
output(tag+'_verified',result)
print(tag,'PASS',{k:v for k,v in result.items()if type(v)in (int,float)},diffarea)

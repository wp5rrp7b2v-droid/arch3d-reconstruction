"""Independent negative controls on the north upper beam. The separate recesses are a local geometry test only."""
from common import *
from form import F,box
import subprocess,sys,tempfile
# Verify actual opened model against R01, including contact areas and the untouched inclined surface.
base=read('R01_back');d=read('reopen')
old=edges(read('R01_back_check'));new=edges(read('reopen_check'))
assert set(old)<=set(new)
assert [k for k in old if new[k]!=old[k]]==[('X_NF06','X_NF08')]
def plane(t,k):
 v=np.array(t[k]['v']);p=np.unique(v[v[:,2]>145,1:],axis=0)
 assert len(p)==2
 return sorted(map(list,p))
roof=plane(d,'X_NF08')
assert roof==plane(base,'X_NF08')
south=plane(d,'X_F08')
assert south==plane(base,'X_F08') and roof[0][1]!=south[1][1]
nr={('X_NF08','NR%02d'%j)for j in range(1,28)}
assert all(new[k]==old[k]for k in nr)
def dou_center(obj):return np.array([*centre(obj)[:2],dims(obj)[0,2]])
for k in add:
 r=dou_center(d[k]);assert r[1]==700 and r[0]==(1 if k.endswith('E')else -1)*(23 if k.startswith('NI_D5')else 46)
 src=k[1:]
 assert d[src]==base[src]
 # 180 degree rotation maps the nominal inboard profile, swapping east and west.
 other=src[:-1]+('W' if src.endswith('E')else'E')
 assert np.allclose(r,[-centre(d[other])[0],700-centre(d[other])[1],dims(d[other])[0,2]])
for k in ['X_NF03','X_NF06','X_NF08']:
 a=solid(base[k]);b=solid(d[k])
 sa=solid(d[k.replace('_N','_')]).rotate((0,0,180)).translate((0,700,0))
 # Compare only edited fields. Restrict the north NF08 comparison to the lower part.
 window=box(-55,55,694,706,90,138.05 if k=='X_NF08' else 140)
 e=((sa-b)^window).volume()+((b-sa)^window).volume()
 assert abs(e)*F**3<.01,(k,e)
# Compare an alternative that leaves two six-fen bridges between three pockets.
q=read('pilot');std=read('pilot_check');b=solid(read('R01')['X_NF08'])
alt=b
for x in (-23,23):alt=alt-box(x-8.5,x+8.5,694,706,130,138)
save(q['X_NF08'],alt)
with tempfile.TemporaryDirectory()as t:
 f=Path(t)/'pilot.json';f.write_text(json.dumps(q,ensure_ascii=False))
 subprocess.run([sys.executable,str(Path('order.py').resolve()),f.name],check=True,cwd=t,stdout=subprocess.PIPE)
 test=json.loads((Path(t)/'pilot_check.json').read_text())
for a in [test,std]:
 assert a['reachable']==len(q)==40 and not a['blocked'] and not a['missing'] and not a['above_0_01mm3']
assert set(edges(test))==set(edges(std))
pair=('X_NF06','X_NF08')
assert [k for k in edges(test)if edges(test)[k]!=edges(std)[k]]==[pair]
assert abs(edges(test)[pair][0]-edges(std)[pair][0]-120*F**2)<.01
summary=dict(note='Temporary 40-piece trial only. Both recess choices fit this geometry. The submitted model retains the continuous R01-type recess. No strength or historical inference.',
 north_top_YZ_fen=roof,south_top_YZ_fen=south,unchanged_northern_rafter_contacts=len(nr),south_approved_appearance_unchanged=True,
 preserved_contact_counts=dict(identical=len(old)-1,reduced=1,new=len(new)-len(old)),
 selected_mm2=edges(std)[pair][0],local_control_mm2=edges(test)[pair][0],before_mm2=old[pair][0],alternate_contacts=len(edges(test)),alternate_overlaps=test['vol_mm3'],alternate_blocked=test['blocked'],alternate_reached=test['reachable'],passed=True)
output('seating',summary)
print(summary)
